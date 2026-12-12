'''
tools.py — Deterministische PMO-Helfer des Assistenten

Die Funktionen entstehen im Kurs zuerst ausgeschrieben im Notebook (Grundlagen,
Multi-Tool Agents). Folgemodule importieren sie von hier und machen daraus bei
Bedarf mit @tool ein Werkzeug; der Docstring ist dann die Tool-Beschreibung.

Risiken und Fundstellen kommen aus dem Projektsteckbrief (load_project_facts).
Für Tests lassen sie sich als Dict übergeben. Nur Standardbibliothek, solange
kein Steckbrief geladen werden muss.

Import im Notebook:
    from genai_lib.pmo_assistent.tools import days_until_appointment, report_risk_status
'''

from datetime import datetime

DATUMSFORMAT = '%d.%m.%Y'
RISIKO_STATUS = {'offen', 'mitigiert'}


def _steckbrief(abschnitt: str):
    '''Lädt einen Abschnitt des Projektsteckbriefs als Daten (erst bei Bedarf importiert).

    Zweispaltige Tabellen kommen als Dict, breitere als Liste von Zeilen-Dicts.
    '''
    from genai_lib.utilities import load_project_facts
    return load_project_facts(abschnitt, as_dict=True)


def days_until_appointment(appointment: str, reference_date: str) -> int:
    '''Berechnet, wie viele Tage ein Termin (TT.MM.JJJJ) nach dem Stichtag liegt.'''
    return (datetime.strptime(appointment, DATUMSFORMAT) - datetime.strptime(reference_date, DATUMSFORMAT)).days


def format_task(task: str, responsible: str, appointment: str) -> str:
    '''Formatiert eine Aufgabe aus dem Follow-up-Tracker als Zeile mit Verantwortlichem und Termin.'''
    return f'{task} | Verantwortlich: {responsible} | Termin: {appointment}'


def report_risk_status(risk_id: str, status: str, risks: dict | None = None) -> str:
    '''Formatiert eine Statusmeldung zu einem Risiko der Risikoliste oder meldet ungültige Eingaben.'''
    if risks is None:
        risks = {risk['id']: risk['thema'] for risk in _steckbrief('risiken')}
    risk_normalized = risk_id.upper().strip()
    status_normalized = status.lower().strip()
    if risk_normalized not in risks:
        return f'Fehler: Risiko {risk_normalized} unbekannt. Verfügbare Risiken: {", ".join(sorted(risks))}.'
    if status_normalized not in RISIKO_STATUS:
        return f"Fehler: Status '{status_normalized}' nicht unterstützt. Erlaubt: offen, mitigiert."
    return f'{risk_normalized} ({risks[risk_normalized]}): {status_normalized}'


def check_project_document(topic: str, sources: dict | None = None) -> str:
    '''Prüft, ob zu einem Thema ein Projektdokument von Projekt Kompass vorliegt, und nennt die Fundstelle.'''
    sources = sources if sources is not None else _steckbrief('fundstellen')
    for keyword, source in sources.items():
        if keyword in topic.lower():
            return f'Fundstelle: {source}'
    return 'Keine Fundstelle in den Projektdokumenten erkennbar. Antwort als unsicher markieren.'
