"""
rag.py — Wiederverwendbare Chroma-RAG-Kette für den PMO-Assistenten

Extrahiert aus der in M14_RAG_Tool_Selection.ipynb final genutzten Implementierung
(Dokumentladen, Zeichen-Chunking, Chroma-Erstellung/Indexierung),
damit LangSmith Evaluations Basics und die nachfolgenden Module (Advanced RAG Pipeline Patterns, Gradio UI für Agenten) dieselbe Kette wiederverwenden statt sie zu duplizieren.

RAG Grundlagen enthält die früheren Schritte zu Chroma-Indexing und RAG-Chain und baut die Kette weiterhin
Schritt für Schritt selbst als Inline-Code. RAG-Toolwahl nutzt den Mehrformat-Lader
dieses Moduls, damit der PMO-Korpus einschließlich Markdown- und CSV-Artefakten
indexiert werden kann. RAG-Nachrecherche nutzt
bewusst einen synthetischen In-Memory-Datensatz.

Nur für Google Colab: Die produktive Collection liegt auf Google Drive
(Agenten/02_daten/05_sonstiges/chroma_pmo). Vor dem ersten Zugriff muss
in JEDEM Notebook Google Drive gemountet sein:

    from google.colab import drive
    drive.mount("/content/drive")

Installation (einmalig):
    !uv pip install --system -q git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul

Import im Notebook:
    # Aufbau und Aktualisierung (Notebook RAG Grundlagen)
    from pmo_assistent.rag import build_or_update_pmo_database
    vectorstore = build_or_update_pmo_database(CORPUS_TARGET)

    # Lesende Folgemodule: nur öffnen, nichts anlegen
    from pmo_assistent.rag import open_existing_pmo_database
    vectorstore = open_existing_pmo_database()

    budget = read_pmo_table_as_markdown("budget", directory_path=CORPUS_TARGET)

Lokaler Test ohne Google Drive:
    vectorstore = build_or_update_pmo_database(CORPUS_TARGET, persist_directory="./chroma_pmo_local")

Bei einem lokalen Pfad wird kein Google-Drive-Mount vorausgesetzt. Der
Standardpfad bleibt für die Kurs-Notebooks die persistente Google-Drive-Collection.
"""

import csv
import hashlib
import re
import json
import tempfile
import urllib.request
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from genai_lib.model_config import EMBEDDINGS
from pmo_assistent.korpus_metadaten import (
    IGNORED_FILENAMES, SUPPORTED_EXTENSIONS, build_document_metadata, derive_path_metadata,
)
from genai_lib.utilities import copy_from_github, mprint

DEFAULT_COLLECTION_NAME = "pmo_korpus"
DEFAULT_PERSIST_DIRECTORY = "/content/drive/MyDrive/Agenten/02_daten/05_sonstiges/chroma_pmo"
KORPUS_SOURCE = "ralf-42/Agenten/02_daten/01_text/korpus_pmo_assistent"
KORPUS_METADATA_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/main/"
    "02_daten/01_text/korpus_pmo_assistent/metadata.json"
)

CHUNK_HEADER_PREFIX = "Dokument: "
DEFAULT_CHUNK_SIZE = 1200
DEFAULT_CHUNK_OVERLAP = 200
CHUNK_VERSION = 5  # Gemeinsame Konfiguration, Quellenbereinigung, überprüfbare Indexsignatur und abgeleitete Metadaten


def _require_drive_mounted(persist_directory: str) -> None:
    """Bricht hart ab, wenn ein Drive-Pfad verwendet wird, aber Google Drive nicht gemountet ist."""
    if not persist_directory.startswith("/content/drive"):
        return
    if not Path("/content/drive").is_mount():
        raise RuntimeError(
            "Google Drive ist nicht gemountet. Vor dem Zugriff auf die PMO-Collection "
            "muss zuerst 'from google.colab import drive; drive.mount(\"/content/drive\")' "
            "ausgeführt werden."
        )


def _strip_course_guidance(text: str) -> str:
    """Entfernt bekannte Kursanhänge aus abgeleiteten Dokumenten, nicht aus den Originaldateien."""
    headings = r"Nutzungshinweis(?:e)?|Hinweis für Briefings|Prüffragen für den Agenten|Prüffälle(?: für den Agenten)?|Relevanz für den Assistenten"
    match = re.search(r"(?im)^\s*(?:#{1,6}\s*)?(?:" + headings + r")\s*$", text)
    return text[:match.start()].strip() if match else text.strip()


def _contains_course_guidance(text: str) -> bool:
    """Prüft die gespeicherten Chunks zusätzlich zu ihrer Indexsignatur."""
    legacy_name = re.search(r"(?i)meeting-\s*(?:&|&amp;)\s*research-briefing-agent", text)
    return _strip_course_guidance(text) != text.strip() or legacy_name is not None


def _corpus_files(directory: Path) -> list[Path]:
    """Listet die indexierbaren Quelldateien in stabiler Reihenfolge auf."""
    files = []
    for path in directory.rglob("*"):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS and path.name not in IGNORED_FILENAMES:
            files.append(path)
    return sorted(files)


def load_pmo_documents(directory_path: str) -> list[Document]:
    """Lädt unterstützte Dokumentformate mit MarkItDown.

    Unterstützt werden PDF, Markdown/Text, CSV, XLSX, JSON, XML, HTML und
    Word-Dokumente. Verwaltungsdateien des PMO-Korpus werden nicht als
    Wissensquellen indexiert. Die Konvertierung erzeugt pro Datei ein
    LangChain-Document mit Dateiquelle und Dateityp als Metadaten.

    Projekt und Freigabestatus stammen aus dem Ablageort
    ``<project_id>/<source_status>/``; Datum, Dokumenttyp und erwähnte
    Entscheidungs- und Risiko-IDs werden aus dem Dokument abgeleitet
    (``pmo_assistent.korpus_metadaten``). Dateien außerhalb dieser Ordnerstruktur
    werden gemeldet und fallen aus den Quellenfiltern.
    """
    directory = Path(directory_path)
    return _load_corpus_files(_corpus_files(directory), directory)


def _load_corpus_files(files: list[Path], directory: Path) -> list[Document]:
    try:
        from markitdown import MarkItDown
    except ImportError as exc:
        raise ImportError(
            "Für den Mehrformat-Korpuslader wird markitdown[all] benötigt. "
            "Installieren Sie die Abhängigkeit aus requirements.txt."
        ) from exc

    converter = MarkItDown()
    documents: list[Document] = []
    # Übergang: Der Katalog gilt nur für einen noch flach abgelegten Korpus. Hat der Korpus
    # schon <project_id>/<source_status>/-Ordner, sind flache Dateien Altbestand (z. B. auf Drive)
    # und fallen aus den Quellenfiltern, statt doppelt als freigegeben zu erscheinen.
    metadata_path = directory / "metadata.json"
    strukturiert = any(len(path.relative_to(directory).parts) > 1 for path in files)
    metadata_by_file = (
        load_document_catalog(str(metadata_path)) if metadata_path.is_file() and not strukturiert else {}
    )
    for file_path in files:
        try:
            result = converter.convert(str(file_path))
            text = _strip_course_guidance(result.text_content or "")
            if not text:
                mprint(f"  ⚠ {file_path.name} übersprungen (kein Text)")
                continue
            abgeleitete_metadaten, warnungen = build_document_metadata(
                file_path.name, text, metadata_by_file.get(file_path.name), file_path.relative_to(directory)
            )
            for warnung in warnungen:
                mprint(f"  ⚠ {warnung}")
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(file_path),
                        "file_type": file_path.suffix.lower().lstrip("."),
                        **abgeleitete_metadaten,
                    },
                )
            )
        except Exception as exc:
            mprint(f"  ⚠ {file_path.name} übersprungen: {exc}")

    return documents


def split_documents_into_chunks(
    documents: list[Document], chunk_size: int = DEFAULT_CHUNK_SIZE, chunk_overlap: int = DEFAULT_CHUNK_OVERLAP
) -> list[Document]:
    """Teilt Dokumente in überlappende Chunks, ohne Wörter zu zerschneiden.

    ``chunk_size`` und ``chunk_overlap`` zählen Zeichen. Geschnitten wird bevorzugt
    an Absätzen, dann an Zeilenumbrüchen und Leerzeichen (RecursiveCharacterTextSplitter).
    Jeder Chunk beginnt mit einer Kopfzeile ``Dokument: <Dateiname ohne Endung>``.
    Dadurch kann das Embedding auch den Dokumenttyp (z. B. "risikoliste v1")
    abbilden, der sonst nur in den Metadaten steht. Die Kopfzeile zählt nicht zu
    ``chunk_size``; ein Chunk ist daher bis zu etwa 30 Zeichen länger.

    Hinweis: Der Überlappungswert greift nur, wenn ganze Textstücke (Zeilen,
    Sätze) hineinpassen. Bei kurzen Zeilen kann die tatsächliche Überlappung
    kleiner ausfallen als ``chunk_overlap``.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    chunks: list[Document] = []
    for doc in documents:
        titel = Path(doc.metadata.get("source", "")).stem.replace("_", " ")
        kopfzeile = f"{CHUNK_HEADER_PREFIX}{titel}\n" if titel else ""
        for chunk_index, chunk_text in enumerate(splitter.split_text(doc.page_content or "")):
            metadata = dict(doc.metadata)
            metadata["chunk_index"] = chunk_index
            metadata["chunk_version"] = CHUNK_VERSION
            metadata["chunk_size"] = chunk_size
            metadata["chunk_overlap"] = chunk_overlap
            chunks.append(Document(page_content=kopfzeile + chunk_text, metadata=metadata))
    return chunks


def _get_pmo_vectorstore(
    persist_directory: str = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
) -> Chroma:
    """Erstellt/lädt die PMO-Collection (intern; im Kurs build_or_update_pmo_database verwenden).

    Bei Drive-Pfaden (Standard) muss Google Drive vorher gemountet sein,
    sonst wird ein RuntimeError ausgelöst statt eines leeren Fallback-Index.
    Für lokale Tests kann ein eigener Pfad außerhalb von ``/content/drive``
    übergeben werden; dafür ist kein Google-Drive-Mount erforderlich.
    """
    _require_drive_mounted(persist_directory)
    embeddings = OpenAIEmbeddings(model=EMBEDDINGS)
    return Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=persist_directory,
    )


def _corpus_fingerprint(directory: Path, files: list[Path], chunk_size: int, chunk_overlap: int) -> str:
    """Signatur der Quellen, des Katalogs und der Indexkonfiguration."""
    inputs = []
    metadata_path = directory / "metadata.json"
    paths = files + [metadata_path] if metadata_path.is_file() else files
    for path in paths:
        relative_path = path.relative_to(directory).as_posix()
        content_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        inputs.append((relative_path, content_hash))
    signature = [CHUNK_VERSION, EMBEDDINGS, chunk_size, chunk_overlap, inputs]
    return hashlib.sha256(json.dumps(signature).encode()).hexdigest()


def _index_pmo_corpus(
    vectorstore: Chroma,
    directory_path: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
    batch_size: int = 500,
    force: bool = False,
) -> int:
    """Indexiert unterstützte Dokumente aus directory_path in die Collection.

    Indexiert eine leere Collection und aktualisiert eine vorhandene, wenn sich
    Dateiinhalte, Dateibestand, Metadaten oder Chunk-Parameter geändert haben. Stammt sie aus einem
    älteren Chunking, wird sie ebenfalls neu aufgebaut. Mit ``force=True`` wird
    unabhängig vom erkannten Änderungsstand neu indexiert.

    Gibt die Anzahl neu indexierter Chunks zurück (0, wenn nichts zu tun war).
    """
    if chunk_size <= 0 or not 0 <= chunk_overlap < chunk_size or batch_size <= 0:
        raise ValueError("Chunk-Größe, Überlappung und Batch-Größe sind ungültig.")
    directory = Path(directory_path)
    files = _corpus_files(directory)
    fingerprint = _corpus_fingerprint(directory, files, chunk_size, chunk_overlap)
    existing = vectorstore.get(include=["metadatas"])
    existing_ids = existing["ids"]
    count = len(existing_ids)
    if count and not force:
        metadata = existing["metadatas"] or []
        if len(metadata) == count and all(
            entry and entry.get("index_fingerprint") == fingerprint and entry.get("expected_chunks") == count
            for entry in metadata
        ):
            mprint(f"Collection ist aktuell und vollständig ({count} Chunks).")
            return 0

    documents = _load_corpus_files(files, directory)
    loaded = {Path(document.metadata["source"]) for document in documents}
    missing = [str(path.relative_to(directory)) for path in files if path not in loaded]
    if missing:
        raise ValueError(f"Korpus unvollständig geladen: {', '.join(missing)}")
    chunks = split_documents_into_chunks(documents, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    if not chunks:
        raise ValueError("Keine indexierbaren Dokumente; vorhandene Collection bleibt unverändert.")
    if any(_contains_course_guidance(chunk.page_content) for chunk in chunks):
        raise ValueError("Quellenbereinigung unvollständig; vorhandener Index bleibt unverändert.")
    for chunk in chunks:
        chunk.metadata["index_fingerprint"] = fingerprint
        chunk.metadata["expected_chunks"] = len(chunks)
    if existing_ids:
        vectorstore.delete(ids=existing_ids)
    for start in range(0, len(chunks), batch_size):
        batch = chunks[start:start + batch_size]
        vectorstore.add_documents(batch)
        mprint(f"Batch {start // batch_size + 1}: {min(start + batch_size, len(chunks))}/{len(chunks)} Chunks indexiert")
    return len(chunks)


AUFBAU_HINWEIS = (
    "Zuerst im Notebook RAG Grundlagen die Zelle „PMO-Datenbank aufbauen“ ausführen. "
    "Schneller Ersatz in diesem Notebook: "
    "from pmo_assistent.rag import restore_pmo_database; restore_pmo_database()"
)


def build_or_update_pmo_database(
    directory_path: str,
    persist_directory: str = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
    force: bool = False,
) -> Chroma:
    """Baut die PMO-Datenbank auf, aktualisiert sie oder überspringt einen aktuellen Bestand.

    Lädt die Dokumente aus ``directory_path``, teilt sie in Chunks und indexiert sie in
    die Collection. Eine Zeile meldet, welcher Fall eingetreten ist:

    - Erstaufbau: Die Collection war leer.
    - Aktualisierung: Quelldateien, ihre Ablage oder Chunk-Parameter haben sich geändert.
    - Übersprungen: Der Bestand passt zu Quellen und Parametern.

    Mit ``force=True`` wird unabhängig vom Änderungsstand neu indexiert.
    Gibt die geöffnete Collection zurück.
    """
    vectorstore = _get_pmo_vectorstore(persist_directory, collection_name)
    vorher = vectorstore._collection.count()
    neu = _index_pmo_corpus(
        vectorstore, directory_path, chunk_size=chunk_size, chunk_overlap=chunk_overlap, force=force
    )
    if neu == 0:
        mprint(f"PMO-Datenbank übersprungen: Bestand ist aktuell ({vorher} Chunks).")
    elif vorher == 0:
        mprint(f"PMO-Datenbank erstmals aufgebaut: {neu} Chunks.")
    else:
        mprint(f"PMO-Datenbank aktualisiert: {neu} Chunks neu indexiert (vorher {vorher}).")
    return vectorstore


def restore_pmo_database(
    persist_directory: str = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
) -> Chroma:
    """Stellt eine fehlende oder unvollständige PMO-Datenbank mit einem Aufruf wieder her.

    Lädt den Korpus aus dem Kurs-Repository in ein temporäres Verzeichnis und ruft
    ``build_or_update_pmo_database`` auf. Ein vollständiger, aktueller Bestand bleibt
    unverändert. Bricht der Download ab, wird die vorhandene Datenbank nicht angetastet.
    """
    _require_drive_mounted(persist_directory)
    with tempfile.TemporaryDirectory(prefix="pmo_korpus_") as directory:
        copy_from_github(KORPUS_SOURCE, target=directory, mask="*")
        return build_or_update_pmo_database(directory, persist_directory, collection_name)


def open_existing_pmo_database(
    persist_directory: str = DEFAULT_PERSIST_DIRECTORY,
    collection_name: str = DEFAULT_COLLECTION_NAME,
) -> Chroma:
    """Öffnet eine vorhandene, befüllte PMO-Collection, ohne etwas anzulegen.

    Reihenfolge der Prüfungen: Google Drive gemountet (bei Drive-Pfaden), Datenbankdatei
    vorhanden, Collection vorhanden, Collection nicht leer. Schlägt eine Prüfung fehl,
    bricht der Aufruf mit RuntimeError und Hinweis auf den Aufbau ab.
    """
    _require_drive_mounted(persist_directory)
    if not (Path(persist_directory) / "chroma.sqlite3").is_file():
        raise RuntimeError(f"Keine PMO-Datenbank unter {persist_directory} gefunden. {AUFBAU_HINWEIS}")
    import chromadb

    client = chromadb.PersistentClient(path=persist_directory)
    try:
        collection = client.get_collection(collection_name)
    except Exception as exc:
        raise RuntimeError(
            f"Die Collection '{collection_name}' fehlt unter {persist_directory}. {AUFBAU_HINWEIS}"
        ) from exc
    if collection.count() == 0:
        raise RuntimeError(f"Die Collection '{collection_name}' ist leer. {AUFBAU_HINWEIS}")
    return Chroma(
        client=client,
        collection_name=collection_name,
        embedding_function=OpenAIEmbeddings(model=EMBEDDINGS),
    )


_KORPUS_METADATA_CACHE: dict[str | None, dict[str, dict]] = {}


def load_document_catalog(metadata_path: str | None = None) -> dict[str, dict]:
    """Lädt den Dokumentkatalog des Korpus als Dict {dateiname: eintrag}.

    Der Katalog enthält Projekt und Freigabestatus; ein Datum nur
    für Dokumente ohne eigenes Datum im Dokumentkopf. Alles Weitere wird beim Laden
    aus den Dokumenten abgeleitet und steht in den Chunk-Metadaten.

    Ohne metadata_path wird metadata.json aus dem Kurs-Repository (GitHub, main)
    geladen. Ist die Datei nicht erreichbar, wird ein leeres Dict zurückgegeben —
    die Suche funktioniert dann wie bisher, nur ohne Datum und Dokumenttyp.
    Nur der Repository-Abruf ohne lokalen Pfad wird zwischengespeichert. Lokale
    Metadaten werden bei jedem Aufruf frisch gelesen, damit Änderungen im Drive-
    oder Arbeitsverzeichnis sofort erkannt werden. Nach einem Abruffehler wird
    erneut versucht (ein kurzer Netzausfall bleibt so folgenlos).
    """
    if metadata_path is None and None in _KORPUS_METADATA_CACHE:
        return _KORPUS_METADATA_CACHE[metadata_path]
    try:
        if metadata_path:
            inhalt = Path(metadata_path).read_text(encoding="utf-8")
        else:
            with urllib.request.urlopen(KORPUS_METADATA_URL, timeout=10) as antwort:
                inhalt = antwort.read().decode("utf-8")
        ergebnis = {eintrag["file"]: eintrag for eintrag in json.loads(inhalt)["documents"]}
    except Exception as exc:
        mprint(f"  ⚠ Korpus-Metadaten nicht geladen: {exc}")
        return {}
    if metadata_path is None:
        _KORPUS_METADATA_CACHE[None] = ergebnis
    return ergebnis


def _format_document_metadata(eintrag: dict | None) -> str:
    """Formatiert Datum, Projekt, Quellenstatus und erwähnte IDs als eine Zeile."""
    if not eintrag:
        return ""
    bezeichnungen = {
        "date": "Datum",
        "document_type": "Typ",
        "project_id": "Projekt",
        "source_status": "Quellenstatus",
    }
    teile = [
        f"{bezeichnung}: {eintrag[feld]}"
        for feld, bezeichnung in bezeichnungen.items()
        if eintrag.get(feld) is not None
    ]
    for feld, bezeichnung in (("decision_ids", "Erwähnte Entscheidungen"), ("risk_ids", "Erwähnte Risiken")):
        ids = eintrag.get(feld)
        if ids:
            # In Chroma als Text gespeichert ("D1, D2"); ältere Kataloge lieferten Listen.
            teile.append(f"{bezeichnung}: " + (ids if isinstance(ids, str) else ", ".join(ids)))
    return " | ".join(teile)


def compare_corpus_with_index(vectorstore: Chroma, directory_path: str) -> dict[str, list[str]]:
    """Vergleicht Dateibestand und relevante Metadaten mit der Collection.

    Gibt zurück: {"fehlt_im_index": [...], "veraltet_im_index": [...],
    "metadaten_veraltet": [...]}.
    "veraltet_im_index" enthält Quellen, die im Ordner nicht mehr existieren.
    "metadaten_veraltet" nennt Quellen, deren Projekt oder Quellenstatus im Index
    fehlt oder vom Ablageort abweicht (Übergang: bei flacher Ablage vom Katalog).
    """
    directory = Path(directory_path)
    dateien = _corpus_files(directory)
    im_ordner = {path.name for path in dateien}
    metadaten = vectorstore.get(include=["metadatas"])["metadatas"]
    im_index = {Path((meta or {}).get("source", "")).name for meta in metadaten} - {""}
    strukturiert = any(len(path.relative_to(directory).parts) > 1 for path in dateien)
    katalog = (
        load_document_catalog(str(directory / "metadata.json"))
        if (directory / "metadata.json").is_file() and not strukturiert else {}
    )
    aktuelle_metadaten = {}
    for path in dateien:
        erwartet, _ = derive_path_metadata(path.relative_to(directory))
        aktuelle_metadaten[path.name] = erwartet or katalog.get(path.name, {})
    relevante_felder = ("project_id", "source_status")
    metadaten_veraltet = set()
    for meta in metadaten:
        meta = meta or {}
        dateiname = Path(meta.get("source", "")).name
        eintrag = aktuelle_metadaten.get(dateiname, {})
        if dateiname and any(
            meta.get(key) != eintrag.get(key)
            for key in relevante_felder
            if key in eintrag
        ):
            metadaten_veraltet.add(dateiname)
    ergebnis = {
        "fehlt_im_index": sorted(im_ordner - im_index),
        "veraltet_im_index": sorted(im_index - im_ordner),
        "metadaten_veraltet": sorted(metadaten_veraltet),
    }
    if any(ergebnis.values()):
        mprint(f"⚠ Index und Korpusordner weichen ab: {ergebnis}")
    else:
        mprint(f"Index passt zum Korpusordner ({len(im_ordner)} Dokumente)")
    return ergebnis


def format_retrieval_context(docs: list[Document], max_chars: int | None = None) -> str:
    """Formatiert vollständige Chunks; optionale Kürzung wird nur bei tatsächlicher Kürzung markiert."""
    if max_chars is not None and max_chars <= 0:
        raise ValueError("max_chars muss positiv oder None sein.")
    teile = []
    for doc in docs:
        quelle = doc.metadata.get("source", "?").replace("\\", "/").split("/")[-1]
        # Projekt, Status, Datum und IDs stehen seit dem Indexieren in den Chunk-Metadaten.
        info = _format_document_metadata(doc.metadata)
        content = doc.page_content.replace(chr(10), " ")
        truncated = max_chars is not None and len(content) > max_chars
        excerpt = content[:max_chars] if truncated else content
        suffix = " … [gekürzt]" if truncated else ""
        teile.append(
            f"Quelle: {quelle}\n"
            + (f"Metadaten: {info}\n" if info else "")
            + f"Ausschnitt: {excerpt}{suffix}"
        )
    return "\n\n---\n\n".join(teile)


def read_pmo_table_as_markdown(area: str, directory_path: str | Path) -> str:
    """Liest die Budget- oder Ressourcentabelle im PMO-Korpus als Markdown.

    Beispiel: read_pmo_table_as_markdown("budget", directory_path="/content/files")
    """
    korpus_dir = Path(directory_path)
    area_clean = area.strip().lower()
    if "budget" in area_clean or "kosten" in area_clean:
        praefix = "projektbudget_kostenstatus_q2_2026"
    elif "ressource" in area_clean or "kapazit" in area_clean or "allokation" in area_clean:
        praefix = "ressourcen_kapazitaetsmatrix_2026"
    else:
        return (
            f"Unbekannter Tabellenbereich '{area}'. "
            "Verfügbare Bereiche: 'budget' (Kostenstatus) und 'ressourcen' (Kapazitätsmatrix)."
        )

    # Der Dateiname trägt seit dem Umzug den Stand (…_stand_JJJJ-MM-TT.csv); die jüngste Fassung gilt.
    kandidaten = sorted(korpus_dir.rglob(f"{praefix}*.csv"), key=lambda pfad: pfad.name)
    if not kandidaten:
        return f"Tabelle {praefix}*.csv nicht im Verzeichnis {directory_path} gefunden."
    datei = kandidaten[-1]

    try:
        with open(datei, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            zeilen = list(reader)
        if not zeilen:
            return f"Tabelle {datei.name} ist leer."

        header = list(zeilen[0].keys())
        md_zeilen = [
            f"### Tabelle: {datei.name}",
            "",
            "| " + " | ".join(header) + " |",
            "| " + " | ".join(["---"] * len(header)) + " |",
        ]
        for row in zeilen:
            md_zeilen.append("| " + " | ".join(str(row.get(col, "")) for col in header) + " |")

        return "\n".join(md_zeilen)
    except Exception as exc:
        return f"Fehler beim Lesen der Tabelle {datei.name}: {exc}"
