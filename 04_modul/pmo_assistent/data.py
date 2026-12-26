"""
data.py — Projektsteckbrief, Dokumentenverzeichnis und Eval-Set des PMO-Assistenten

Zwei Datenquellen liegen im GitHub-Repository unter 02_daten/: der
Projektsteckbrief Kompass (01_text/projekt_kompass_steckbrief.md) für Module ohne
Dokumentensuche und das gemeinsame Eval-Set (05_sonstiges/eval_pmo.json) für Tests
und Evaluationen. Das Dokumentenverzeichnis nutzt die Pfade unter 02_daten/01_text/.

Import im Notebook:
    from pmo_assistent.data import load_project_risks, load_eval_cases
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
        target=str(root), branch='main', dry_run=True,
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
    "https://raw.githubusercontent.com/ralf-42/Agenten/main/"
    "02_daten/01_text/projekt_kompass_steckbrief.md"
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


def load_briefing_context(path=None) -> str:
    '''Liest den vollständigen Projektsteckbrief als Markdown für ein Briefing.'''
    if path is not None:
        return Path(path).read_text(encoding='utf-8').strip()
    response = requests.get(PROJECT_FACTS_URL, timeout=30)
    response.raise_for_status()
    return response.text.strip()


def load_decision_context(path=None) -> str:
    '''Liefert den Abschnitt mit den Entscheidungen als Markdown.'''
    return _split_md_sections(load_briefing_context(path))['Entscheidungen']


def load_risk_context(path=None) -> str:
    '''Liefert den Abschnitt mit den Risiken als Markdown.'''
    return _split_md_sections(load_briefing_context(path))['Risiken']


def load_project_risks(path=None) -> list[dict]:
    '''Liest die Risikoliste mit ID, Thema, Status und weiteren Tabellenspalten.'''
    return _parse_md_table(load_risk_context(path))


def load_project_roles(path=None) -> dict:
    '''Ordnet jeder beteiligten Person ihre Projektrolle zu.'''
    sections = _split_md_sections(load_briefing_context(path))
    return {row['name']: row['rolle'] for row in _parse_md_table(sections['Beteiligte'])}


def load_source_index(path=None) -> dict:
    '''Ordnet den Stichwörtern im Steckbrief die zugehörigen Dateinamen zu.'''
    sections = _split_md_sections(load_briefing_context(path))
    return {row['stichwort']: row['quelldateien'] for row in _parse_md_table(sections['Fundstellen'])}


def load_demo_data(path=None):
    '''Liest Projektangaben, Markdown und Tabellen für das PMO-Mockup in einem Durchgang.'''
    sections = _split_md_sections(load_briefing_context(path))
    project = {row['feld']: row['wert'] for row in _parse_md_table(sections['Projekt'])}
    texts = {
        'entscheidungen': sections['Entscheidungen'],
        'risiken': sections['Risiken'],
        'offene punkte': sections['Offene Punkte und Action Items'],
        'termine': sections['Termine'],
    }
    tables = {name: _parse_md_table(text) for name, text in texts.items()}
    return project, texts, tables


# ============================================================================
# GEMEINSAMES EVAL-SET
# ============================================================================

EVAL_CASES_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/main/"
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
