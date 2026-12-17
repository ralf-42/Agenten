"""
korpus_metadaten.py — Metadaten des PMO-Korpus aus Ablageort und Dokument

Projekt und Quellenstatus stehen im Ablageort: Jede Datei liegt unter
``korpus_pmo_assistent/<project_id>/<source_status>/<datei>``. Dateien an anderer
Stelle oder in unbekannten Statusordnern erhalten keine Werte und fallen damit aus
den Quellenfiltern, statt ungeprüft als freigegeben zu gelten.

Übergang: Solange ``metadata.json`` noch existiert, gilt für flach abgelegte
Dateien ersatzweise der Katalogeintrag. Nach dem Umzug wird der Katalog entfernt.

Aus dem Dokument selbst abgeleitet werden:

- ``date``: aus dem Dokumentkopf (``Datum:``, ``Stand:``, ``Berichtsstand:``,
  ``Gültig ab:``, ``Entwurfsdatum:``, ``genehmigt am``), sonst aus dem Dateinamen
- ``document_type``: aus dem Dateinamen über ``DOCUMENT_TYPE_RULES``
- ``decision_ids`` und ``risk_ids``: aus dem Text (D1, R2 …)

Das Modul nutzt nur die Standardbibliothek, damit Prüfskripte es ohne die
RAG-Abhängigkeiten laden können.
"""

import re
from pathlib import Path

# Dokumentenansicht und Index berücksichtigen dieselben Quelldateien.
SUPPORTED_EXTENSIONS = {
    ".txt", ".md", ".pdf", ".docx", ".doc", ".xlsx",
    ".html", ".htm", ".csv", ".json", ".xml",
}
IGNORED_FILENAMES = {"README.md", "KORPUS_QUALITAET.md", "metadata.json"}

KATALOG_PFLICHTFELDER = ("project_id", "source_status")
KATALOG_OPTIONALE_FELDER = ("date",)

# Statusordner unter <project_id>/; andere Ordnernamen gelten als unbekannt.
SOURCE_STATUS_ORDNER = (
    "approved_record",
    "approved_current",
    "working_notes",
    "superseded_draft",
    "template",
)
PROJEKT_PRAEFIX = "projekt_"

# Erster passender Präfix des Dateinamens gewinnt; die Werte sind Filterwerte der Notebooks.
DOCUMENT_TYPE_RULES = (
    ("entscheidungsprotokoll", "decision_log"),
    ("protokoll_", "meeting_protokoll"),
    ("meeting_notizen_raw", "raw_meeting_notes"),
    ("follow_up_tracker", "tracker"),
    ("risikoliste", "risikoliste"),
    ("stakeholder_rollenliste", "rollenliste"),
    ("projektauftrag", "projektauftrag"),
    ("change_request", "change_request"),
    ("statusbericht", "project_status_report"),
    ("meilensteinplan", "milestone_plan"),
    ("projektbudget", "budget_tracker"),
    ("ressourcen_kapazitaetsmatrix", "capacity_matrix"),
    ("anforderungskatalog", "requirements_catalog"),
    ("agenda_vorlage", "template"),
    ("entwurf_", "decision_draft"),
)

# Reihenfolge = Vorrang. Großschreibung zählt: "Antragsdatum" ist kein "Datum".
DATUM_LABELS = ("Berichtsstand", "Stand", "Datum", "Gültig ab", "Entwurfsdatum", "genehmigt am")
KOPFZEILEN = 12


def derive_document_type(filename: str) -> str | None:
    """Ordnet den Dokumenttyp über den Präfix des Dateinamens zu."""
    name = Path(filename).name.lower()
    for praefix, typ in DOCUMENT_TYPE_RULES:
        if name.startswith(praefix):
            return typ
    return None


def _iso(datum: str) -> str:
    tag, monat, jahr = datum.split(".")
    return f"{jahr}-{monat}-{tag}"


def derive_date(text: str, filename: str | None = None) -> str | None:
    """Liest das Dokumentdatum aus dem Dokumentkopf, ersatzweise aus dem Dateinamen (ISO-Format)."""
    kopf = "\n".join([zeile for zeile in (text or "").splitlines() if zeile.strip()][:KOPFZEILEN])
    for label in DATUM_LABELS:
        treffer = re.search(
            rf"(?<![\wÄÖÜäöüß]){re.escape(label)}\**\s*:?\s*\**\s*(\d{{2}}\.\d{{2}}\.\d{{4}})", kopf
        )
        if treffer:
            return _iso(treffer.group(1))
    if filename:
        treffer = re.search(r"(\d{4}-\d{2}-\d{2})", Path(filename).name)
        if treffer:
            return treffer.group(1)
    return None


def derive_ids(text: str, praefix: str) -> str:
    """Sammelt IDs wie D1 oder R2 als kommagetrennten Text (Chroma speichert nur Einzelwerte)."""
    ids = set(re.findall(rf"(?<![\w-]){praefix}(\d+)\b", text or ""))
    return ", ".join(f"{praefix}{nummer}" for nummer in sorted(ids, key=int))


def derive_path_metadata(relative_path: str | Path) -> tuple[dict, list[str]]:
    """Liest Projekt und Quellenstatus aus ``<project_id>/<source_status>/<datei>``.

    Liefert (metadaten, warnungen). Bei flacher Ablage, falscher Tiefe, fremdem
    Projektordner oder unbekanntem Statusordner bleiben die Metadaten leer.
    """
    teile = Path(relative_path).parts
    name = teile[-1] if teile else str(relative_path)
    if len(teile) == 1:
        return {}, [f"{name}: liegt nicht in <project_id>/<source_status>/ — Dokument fällt aus den Quellenfiltern"]
    if len(teile) != 3:
        return {}, [f"{Path(relative_path).as_posix()}: erwartet <project_id>/<source_status>/<datei> — Dokument fällt aus den Quellenfiltern"]
    projekt, status = teile[0], teile[1]
    if not projekt.startswith(PROJEKT_PRAEFIX):
        return {}, [f"{Path(relative_path).as_posix()}: Projektordner {projekt!r} beginnt nicht mit {PROJEKT_PRAEFIX!r} — Dokument fällt aus den Quellenfiltern"]
    if status not in SOURCE_STATUS_ORDNER:
        return {}, [f"{Path(relative_path).as_posix()}: unbekannter Statusordner {status!r} — Dokument fällt aus den Quellenfiltern"]
    return {"project_id": projekt, "source_status": status}, []


def build_document_metadata(
    filename: str, text: str, katalog_eintrag: dict | None = None, relative_path: str | Path | None = None
) -> tuple[dict, list[str]]:
    """Verbindet Ablageort, Katalogeintrag (Übergang) und abgeleitete Angaben; liefert (metadaten, warnungen).

    ``relative_path`` ist der Pfad relativ zum Korpusordner. Liegt die Datei in
    ``<project_id>/<source_status>/``, gelten diese Werte. Sonst greift der
    Katalogeintrag, solange es ihn gibt. Ohne beides bleiben ``project_id`` und
    ``source_status`` leer: Das Dokument fällt dann aus den Quellenfiltern heraus,
    statt ungeprüft als freigegeben zu gelten.
    """
    name = Path(filename).name
    eintrag = katalog_eintrag or {}
    warnungen = []
    pfad_metadaten, pfad_warnungen = derive_path_metadata(relative_path) if relative_path is not None else ({}, [])
    if pfad_metadaten:
        metadaten = dict(pfad_metadaten)
        for feld in KATALOG_PFLICHTFELDER:
            if feld in eintrag and eintrag[feld] != metadaten[feld]:
                warnungen.append(f"{name}: {feld} im Katalog ({eintrag[feld]}) weicht vom Ablageort ({metadaten[feld]}) ab")
    elif katalog_eintrag:
        metadaten = {
            feld: eintrag[feld]
            for feld in KATALOG_PFLICHTFELDER
            if isinstance(eintrag.get(feld), (str, int, float, bool))
        }
    else:
        metadaten = {}
        warnungen.extend(pfad_warnungen or [f"{name}: weder Ablageort noch Katalogeintrag — Dokument fällt aus den Quellenfiltern"])
    typ = derive_document_type(name)
    if typ:
        metadaten["document_type"] = typ
    else:
        warnungen.append(f"{name}: Dokumenttyp nicht ableitbar — Regel in DOCUMENT_TYPE_RULES ergänzen")
    datum = derive_date(text, name)
    katalog_datum = eintrag.get("date")
    if datum:
        metadaten["date"] = datum
        if katalog_datum and katalog_datum != datum:
            warnungen.append(f"{name}: Datum im Katalog ({katalog_datum}) weicht vom Dokument ({datum}) ab — Katalogdatum entfernen")
    elif katalog_datum:
        metadaten["date"] = katalog_datum
    else:
        warnungen.append(f"{name}: kein Datum im Dokument — Datum (JJJJ-MM-TT) in den Dateinamen aufnehmen")
    for feld, praefix in (("decision_ids", "D"), ("risk_ids", "R")):
        ids = derive_ids(text, praefix)
        if ids:
            metadaten[feld] = ids
    return metadaten, warnungen


def projektbeteiligte(katalog: dict) -> set[str]:
    """Alle im Katalog geführten Personen über alle Projekte."""
    return {person for personen in (katalog.get("projektbeteiligte") or {}).values() for person in personen}
