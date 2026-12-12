'''
schemas.py — Kanonische Pydantic-Schemas des PMO-Assistenten

Modelle für with_structured_output tragen eine Kommentarzeile statt eines
Docstrings, weil ein Docstring als Schemabeschreibung an das Modell geht.

Import im Notebook:
    from genai_lib.pmo_assistent.schemas import CitationResult, EvidenceResult

    structured_llm = llm.with_structured_output(EvidenceResult)
'''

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
