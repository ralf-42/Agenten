'''
state.py — Geschichtete State-Hierarchie des PMO-Assistenten

Jede Stufe erbt die Felder der vorigen und wird in dem Notebook eingeführt, das sie
braucht (Entscheidung vom 12.12.2026):

    PMOCoreState      Warum LangGraph          query, context, answer, log
    PMORoutingState   Conditional Routing      + request_type, draft, quality, feedback, attempts
    PMOEvidenceState  RAG-Toolwahl             + evidence, diagnostics
    PMOReviewState    Human in the Loop        + approval_status, approval_reason
    PMOFullState      Supervisor / Reflection  + findings, route, source_status

Feldkommentare nach der Regel `# <Node>: <Kurztext>`: vorne steht der Node, der das
Feld schreibt, nicht wer es liest. Die Namen sind die Standardnamen der Kurs-Nodes;
ein Notebook mit anderen Node-Namen kommentiert seinen eigenen State entsprechend.

Nur Standardbibliothek, damit Prüfskripte das Modul ohne LangGraph laden können.

Import im Notebook:
    from genai_lib.pmo_assistent.state import PMOCoreState
'''

from typing import TypedDict


# Grundstufe: Frage, aufbereiteter Kontext, Antwort und Ablaufprotokoll
class PMOCoreState(TypedDict):
    query: str                   # Start: Nutzerfrage
    context: str                 # retrieval_node: aufbereitete Quellen für das Modell
    answer: str                  # answer_node: freigegebene Ausgabe an Mara
    log: list[str]               # alle: Ablaufprotokoll


# Routing und Qualitäts-Gate: Anfragetyp, Entwurf und begrenzte Nachbesserung
class PMORoutingState(PMOCoreState):
    request_type: str            # classification_node: Anfragetyp aus RequestTypeResult
    draft: str                   # writer_node: aktueller Entwurf vor der Freigabe
    quality: dict                # quality_node: Urteil aus QualityResult
    feedback: str                # quality_node: Änderungshinweis für die Überarbeitung
    attempts: int                # writer_node: Zahl der Entwürfe


# Belegprüfung: geprüfte Zitate und Prüfgrund der Zitatprüfung
class PMOEvidenceState(PMORoutingState):
    evidence: list[dict]         # evidence_node: geprüfte Belege (source, quote)
    diagnostics: dict            # evidence_node: Prüfgrund und abgerufene Quellen


# Menschliche Freigabe: Entscheidung und Begründung des Prüfpunkts
class PMOReviewState(PMOEvidenceState):
    approval_status: str         # approval_node: pending, approved, revise oder rejected
    approval_reason: str         # approval_node: Begründung der Entscheidung


# Gesamtstand v1.0: Delegation an Worker und Quellenstatus der Antwort
class PMOFullState(PMOReviewState):
    findings: list[dict]         # Worker: Befunde je Teilaufgabe mit Belegen
    route: str                   # supervisor_node: nächster Node, FINISH beendet
    source_status: str           # answer_node: belegt oder nicht_belegt


STATE_HIERARCHY = (PMOCoreState, PMORoutingState, PMOEvidenceState, PMOReviewState, PMOFullState)
