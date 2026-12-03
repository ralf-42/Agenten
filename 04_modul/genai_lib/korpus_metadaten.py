"""
korpus_metadaten.py — Metadaten des PMO-Korpus: gepflegter Katalog plus Ableitung aus den Dokumenten

``metadata.json`` enthält nur noch Angaben, die sich nicht verlässlich aus einem
Dokument ablesen lassen:

- je Dokument: ``file``, ``project_id``, ``source_status``, ``source_authority``
- ``date`` nur für Dokumente ohne eigenes Datum im Dokumentkopf (zurzeit die
  beiden CSV-Tabellen)
- zentral: ``projektbeteiligte`` (Personen je Projekt)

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

KATALOG_PFLICHTFELDER = ("project_id", "source_status", "source_authority")
KATALOG_OPTIONALE_FELDER = ("date",)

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


def build_document_metadata(filename: str, text: str, katalog_eintrag: dict | None) -> tuple[dict, list[str]]:
    """Verbindet Katalogeintrag und abgeleitete Angaben; liefert (metadaten, warnungen).

    Fehlt der Katalogeintrag, bleiben ``project_id`` und ``source_status`` leer: Das
    Dokument fällt dann aus den Quellenfiltern heraus, statt ungeprüft als
    freigegeben zu gelten.
    """
    name = Path(filename).name
    eintrag = katalog_eintrag or {}
    warnungen = []
    if not katalog_eintrag:
        warnungen.append(f"{name}: kein Eintrag in metadata.json — Dokument fällt aus den Quellenfiltern")
    metadaten = {
        feld: eintrag[feld]
        for feld in KATALOG_PFLICHTFELDER
        if isinstance(eintrag.get(feld), (str, int, float, bool))
    }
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
        warnungen.append(f"{name}: kein Datum im Dokument — date in metadata.json eintragen")
    for feld, praefix in (("decision_ids", "D"), ("risk_ids", "R")):
        ids = derive_ids(text, praefix)
        if ids:
            metadaten[feld] = ids
    return metadaten, warnungen


def projektbeteiligte(katalog: dict) -> set[str]:
    """Alle im Katalog geführten Personen über alle Projekte."""
    return {person for personen in (katalog.get("projektbeteiligte") or {}).values() for person in personen}
