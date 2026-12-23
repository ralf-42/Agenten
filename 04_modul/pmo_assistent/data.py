"""
data.py — Projektsteckbrief, Dokumentenverzeichnis und Eval-Set des PMO-Assistenten

Zwei Datenquellen liegen im GitHub-Repository unter 02_daten/05_sonstiges/:
der Projektsteckbrief Kompass (projekt_kompass_steckbrief.md) für Module ohne
Dokumentensuche und das gemeinsame Eval-Set (eval_pmo.json) für Tests und
Evaluationen. Das Dokumentenverzeichnis nutzt die Pfade unter 02_daten/01_text/.

Import im Notebook:
    from pmo_assistent.data import load_project_facts, load_eval_cases
"""

import json
import re
from functools import lru_cache
from pathlib import Path

import requests

from pmo_assistent.korpus_metadaten import (
    IGNORED_FILENAMES, SUPPORTED_EXTENSIONS, derive_document_type, derive_path_metadata,
)


@lru_cache(maxsize=1)
def _github_document_paths() -> tuple[Path, ...]:
    """Merkt sich die relativen Pfade der GitHub-Dateiliste für die laufende Sitzung."""
    from genai_lib.utilities import copy_from_github

    root = Path('korpus_pmo_assistent')
    paths = copy_from_github(
        'ralf-42/Agenten/02_daten/01_text/korpus_pmo_assistent',
        target=str(root), branch='v5.0.1', dry_run=True,
    )
    if not paths:
        raise ValueError('GitHub hat keine Korpusdateien geliefert.')
    return tuple(Path(path).relative_to(root) for path in paths)


def load_project_documents(directory_path: str | Path | None = None) -> list[dict]:
    """Listet freigegebene Kompass-Dokumente anhand der Korpuspfade auf.

    Ohne lokalen Korpusordner werden nur die Dateipfade von GitHub abgerufen.
    Beispiel: load_project_documents('../02_daten/01_text/korpus_pmo_assistent')
    """
    if directory_path is None:
        paths = _github_document_paths()
    else:
        root = Path(directory_path)
        if not root.is_dir():
            raise FileNotFoundError(f'Korpusordner fehlt: {root}')
        paths = (path.relative_to(root) for path in root.glob('*/*/*') if path.is_file())

    documents = []
    for path in paths:
        if path.suffix.lower() not in SUPPORTED_EXTENSIONS or path.name in IGNORED_FILENAMES:
            continue
        metadata, _ = derive_path_metadata(path)
        if metadata.get('project_id') != 'projekt_kompass':
            continue
        if metadata['source_status'] not in ('approved_record', 'approved_current'):
            continue
        documents.append({
            'filename': path.name,
            'document_type': derive_document_type(path.name) or 'unbekannt',
            **metadata,
        })
    return sorted(documents, key=lambda doc: (doc['filename'], doc['source_status']))


# ============================================================================
# PROJEKTSTECKBRIEF
# ============================================================================

PROJECT_FACTS_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/v5.0.1/"
    "02_daten/05_sonstiges/projekt_kompass_steckbrief.md"
)


def _split_md_sections(content):
    """Zerlegt Markdown an ##-Überschriften in ein Dict Überschrift → Abschnittstext."""
    sections = {}
    for part in re.split(r"^##\s+", content, flags=re.MULTILINE)[1:]:
        heading = part.split("\n", 1)[0].strip()
        sections[heading] = ("## " + part).rstrip()
    return sections


def _parse_md_table(text):
    """Liest die erste Markdown-Tabelle eines Abschnitts als Liste von Dicts."""
    rows = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            rows.append(line.strip())
        elif rows:
            break
    if len(rows) < 3:
        return []

    def cells(line):
        """Zerlegt eine Tabellenzeile in bereinigte Zellen."""
        return [cell.strip() for cell in line.strip("|").split("|")]

    header = [name.lower().replace(" ", "_") for name in cells(rows[0])]
    return [dict(zip(header, cells(line))) for line in rows[2:]]


def load_project_facts(section=None, as_dict=False, path=None):
    """
    Lädt den Projektsteckbrief Kompass aus dem GitHub-Repository.

    Der Steckbrief ist ein vereinfachter Auszug aus dem PMO-Korpus für Module ohne
    Dokumentensuche. Er liegt außerhalb des RAG-Korpus unter
    02_daten/05_sonstiges/projekt_kompass_steckbrief.md.

    Args:
        section (str, optional): Abschnitt, z. B. "entscheidungen", "risiken",
            "offene punkte", "termine", "fundstellen". Groß- und Kleinschreibung
            egal; der Anfang der Überschrift genügt. Ohne Angabe: ganzer Steckbrief.
        as_dict (bool): Tabelle des Abschnitts als Daten statt als Text.
            Zweispaltige Tabellen (Projekt, Beteiligte, Fundstellen) ergeben ein
            Dict erste Spalte → zweite Spalte, alle anderen eine Liste von Dicts
            mit kleingeschriebenen Spaltennamen (z. B. "id", "status", "quelle").
        path (str, optional): Lokaler Pfad statt GitHub, z. B. für Tests.

    Returns:
        str, dict oder list[dict]

    Raises:
        ValueError: Abschnitt nicht eindeutig gefunden oder as_dict ohne section

    Beispiel:
        >>> kontext = load_project_facts()
        >>> fundstellen = load_project_facts("fundstellen", as_dict=True)
        >>> risks = {r["id"]: r["thema"] for r in load_project_facts("risiken", as_dict=True)}
    """
    if path is None:
        response = requests.get(PROJECT_FACTS_URL, timeout=30)
        response.raise_for_status()
        content = response.text
    else:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

    if section is None:
        if as_dict:
            raise ValueError("as_dict=True braucht einen Abschnitt (section).")
        return content.strip()

    sections = _split_md_sections(content)
    key = section.strip().lower()
    matches = [heading for heading in sections if heading.lower().startswith(key)]
    if len(matches) != 1:
        raise ValueError(
            f"Abschnitt {section!r} nicht eindeutig gefunden. Verfügbar: {', '.join(sections)}"
        )
    text = sections[matches[0]]
    if not as_dict:
        return text

    records = _parse_md_table(text)
    if records and len(records[0]) == 2:
        first, second = list(records[0])
        return {record[first]: record[second] for record in records}
    return records


# ============================================================================
# GEMEINSAMES EVAL-SET
# ============================================================================

EVAL_CASES_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/v5.0.1/"
    "02_daten/05_sonstiges/eval_pmo.json"
)


def load_eval_cases(ids=None, path=None):
    """
    Lädt Testfälle aus dem gemeinsamen Eval-Set eval_pmo.json im GitHub-Repository.

    Jeder Fall enthält id, set (main/edge), typ, frage, erwartete_antwort_kurz,
    erwartete_quellen, erwartete_begriffe und ablehnung_erwartet; optional
    verbotene_quellen, beispielantwort und erwartetes_urteil. Ein Eintrag in
    erwartete_quellen oder erwartete_begriffe ist ein Wert oder eine Liste
    gleichwertiger Alternativen.

    Args:
        ids (list[str], optional): Fall-IDs in der gewünschten Reihenfolge.
            Ohne Angabe: alle Fälle.
        path (str, optional): Lokaler Pfad statt GitHub, z. B. für Tests.

    Returns:
        list[dict]: die ausgewählten Fälle

    Raises:
        ValueError: Eine angefragte ID fehlt im Eval-Set.

    Beispiel:
        >>> test_cases = load_eval_cases(['q46', 'q47', 'e24'])
    """
    if path is None:
        response = requests.get(EVAL_CASES_URL, timeout=30)
        response.raise_for_status()
        cases = response.json()
    else:
        with open(path, "r", encoding="utf-8") as f:
            cases = json.load(f)

    if ids is None:
        return cases
    by_id = {case["id"]: case for case in cases}
    missing = [case_id for case_id in ids if case_id not in by_id]
    if missing:
        raise ValueError(f"Fall-IDs nicht im Eval-Set: {', '.join(missing)}")
    return [by_id[case_id] for case_id in ids]
