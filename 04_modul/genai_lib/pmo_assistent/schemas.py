'''
schemas.py — Kanonische Pydantic-Schemas des PMO-Assistenten

Modelle für with_structured_output tragen eine Kommentarzeile statt eines
Docstrings, weil ein Docstring als Schemabeschreibung an das Modell geht.

Festgelegt am 12.12.2026 (Entscheidung „PMO-Assistent: Schemas, State-Hierarchie
und Drive-Stand“). Erstmals verwendet:
    CitationResult, DecisionResult, RiskResult, ActionItemResult   Structured Output
    RequestTypeResult, QualityResult                                Conditional Routing
    EvidenceResult                                                  RAG-Toolwahl
    PMOBriefingResult                                               Sequential Briefing Pipeline

Import im Notebook:
    from genai_lib.pmo_assistent.schemas import CitationResult, EvidenceResult

    structured_llm = llm.with_structured_output(EvidenceResult)
'''

from typing import Literal

from pydantic import BaseModel, Field


# Ein Beleg: Dateiname und wörtliches Zitat
class CitationResult(BaseModel):
    source: str = Field(description='Dateiname exakt wie im Kontext')
    quote: str = Field(description='Zusammenhängendes wörtliches Zitat aus dem Ausschnitt')


# Befund mit Belegen; supported=False bei fehlender Evidenz
class EvidenceResult(BaseModel):
    supported: bool = Field(description='Der Kontext trägt die Antwort auf die Frage')
    finding: str = Field(description='Kurzer deutscher Befund ausschließlich aus dem Kontext')
    citations: list[CitationResult] = Field(description='Belege für sämtliche Aussagen')


# Eine Entscheidung mit ID, Datum, Status und Quelle
class DecisionResult(BaseModel):
    decision_id: str = Field(description='Entscheidungs-ID oder [unbekannt]')
    statement: str = Field(description='Inhalt der Entscheidung in einem Satz')
    date: str = Field(description='Datum der Entscheidung oder [unbekannt]')
    status: str = Field(description='aktuell, historisch oder unklar')
    source: str = Field(description='Quellendatei')


# Ein Risiko mit fachlichem Status, Verantwortlichen und Quelle
class RiskResult(BaseModel):
    risk_id: str = Field(description='Risiko-ID oder [unbekannt]')
    statement: str = Field(description='Beschreibung des Risikos in einem Satz')
    status: str = Field(description='Fachlicher Risikostatus oder [offen]; nicht die Beleglage')
    owner: str = Field(default='[offen]', description='Verantwortliche Person oder [offen]')
    source: str = Field(description='Quellendatei')


# Eine Aufgabe mit Verantwortlichen, Termin und Status
class ActionItemResult(BaseModel):
    task: str = Field(description='Aktionsorientierte Aufgabe')
    owner: str = Field(description='Verantwortliche Person oder [offen]')
    due: str = Field(description='Termin oder [offen]')
    status: str = Field(description='Status, zum Beispiel offen oder erledigt')


# Ergebnis der Klassifikation: Anfragetyp aus fester Liste
class RequestTypeResult(BaseModel):
    request_type: Literal[
        'meeting_preparation',
        'meeting_follow_up',
        'action_tracking',
        'decision_lookup',
        'risk_lookup',
        'status_report',
        'general_project_question',
        'out_of_corpus',
    ]
    reason: str = Field(description='Begründung der Einordnung in einem Satz')


# Urteil der Qualitätsprüfung: Score, Quellenbindung, Befunde und Freigabebedarf
class QualityResult(BaseModel):
    score: float = Field(ge=0.0, le=1.0, description='Gesamturteil zwischen 0 und 1')
    grounded: bool = Field(description='Jede Aussage ist durch eine Quelle belegt')
    issues: list[str] = Field(default_factory=list, description='Konkrete Befunde, leer wenn keine')
    needs_approval: bool = Field(description='Menschliche Freigabe vor der Weitergabe nötig')


# Briefing des PMO-Assistenten: Zusammenfassung, Entscheidungen, Risiken, Aufgaben, offene Fragen, Belege
class PMOBriefingResult(BaseModel):
    summary: str = Field(description='Kurze Zusammenfassung ausschließlich aus den Quellen')
    decisions: list[DecisionResult] = Field(default_factory=list)
    risks: list[RiskResult] = Field(default_factory=list)
    action_items: list[ActionItemResult] = Field(default_factory=list)
    open_questions: list[str] = Field(default_factory=list, description='Fragen, die die Quellen nicht beantworten')
    citations: list[CitationResult] = Field(default_factory=list, description='Belege für sämtliche Aussagen')
