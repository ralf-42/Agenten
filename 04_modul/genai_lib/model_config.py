"""
model_config.py — Rollenbasierte Modell-Konfiguration

Definiert Modell-IDs als Konstanten. Die Instanziierung erfolgt im Notebook
mit init_chat_model(), sodass API Keys bereits gesetzt sind.

Installation (einmalig):
    pip install git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul

Import im Notebook:
    from genai_lib.model_config import (
        BASELINE, ROUTER,
        WORKER, CODING,
        JUDGE, PLANNER, WORKER_PREMIUM, FRONTIER,
        IMAGE_GENERATION,
        TRANSCRIPTION, TRANSCRIPTION_SEGMENTS,
        EMBEDDINGS,
    )

Verwendung:
    from langchain.chat_models import init_chat_model
    llm        = init_chat_model(BASELINE)
    worker_llm = init_chat_model(WORKER)
    judge_llm  = init_chat_model(JUDGE)

    # Qualitätssteuerung über reasoning.effort (nicht temperature):
    llm = init_chat_model(JUDGE, model_kwargs={"reasoning": {"effort": "high"}})

Rollen (Luna → Terra → Sol → Astra); die Modell-ID steht jeweils nur an der Zuweisung:
    BASELINE           — Baseline / Demo
    ROUTER             — Router / leichter Reasoner
    WORKER             — Worker / Synthese
    CODING             — Coding-Worker
    JUDGE              — Judge / starker Reasoner
    PLANNER            — Planner / Aufgabenzerlegung
    WORKER_PREMIUM     — Worker / Synthese hochwertig
    FRONTIER           — Frontier / maximale Qualität
    IMAGE_GENERATION   — Bildgenerierung
    TRANSCRIPTION      — Audio-Transkription
    TRANSCRIPTION_SEGMENTS — veraltet, gleich TRANSCRIPTION (Zeitstempel entfallen)
    EMBEDDINGS         — Embeddings

Hinweis: GPT-6-Reasoning-Modelle nicht pauschal mit temperature konfigurieren.
Stattdessen reasoning.effort und text.verbosity verwenden.
temperature ist nur in bestimmten Konfigurationen mit reasoning.effort="none" erlaubt.

Die Medien-Rollen (IMAGE_GENERATION, TRANSCRIPTION, TRANSCRIPTION_SEGMENTS) sind
Teil der gemeinsamen Rollen-Struktur mit dem GenAI-Kurs, werden in den aktuellen
Agenten-Notebooks aber nicht verwendet. Diese Modelle würden teils direkt über
die OpenAI-API angesprochen, weil LangChain nicht alle Medien-Endpunkte abbildet.
"""

# --- Luna-Tier: günstig, schnell, einfache Aufgaben ---

# Baseline / Demo — günstiges GPT-6-Modell für einfache Beispiele und Demos.
# reasoning.effort="none" oder "low". Kein temperature; klare Prompts machen Ausgaben
# konsistenter, garantieren aber keine identischen Ergebnisse.
BASELINE = "openai:gpt-6-luna"

# Router / leichter Reasoner — einfache Routing- und Auswahlentscheidungen (2-3 Wege).
# reasoning.effort="low" reicht für klare Routing-Entscheidungen.
ROUTER = "openai:gpt-6-luna"

# --- Terra-Tier: effizientes Workhorse für Standardaufgaben ---

# Worker / Synthese — RAG-Synthese, strukturierte Ausgaben, Code.
# reasoning.effort="low" bis "medium" je nach Ausgabe-Komplexität.
WORKER = "openai:gpt-6.1-terra"

# Coding-Worker — Code-Generierung, Refactoring, technische Agenten.
# reasoning.effort="medium" bis "high" je nach Aufgabe.
CODING = "openai:gpt-6.1-terra"

# --- Sol-Tier: komplexe Aufgaben mit hohem Qualitätsanspruch ---

# Judge / starker Reasoner — Supervisor, Security, Evaluation, Compliance.
# gpt-6.2-sol seit 05.12.2026 (Nachfolger von gpt-6.1-sol); Ergebnisse im nächsten Lauf beobachten.
# reasoning.effort="high".
JUDGE = "openai:gpt-6.2-sol"

# Planner — Aufgabenzerlegung, Schritt-Planung, Agentic RAG.
# reasoning.effort="medium" bis "high".
PLANNER = "openai:gpt-6.2-sol"

# Worker / Synthese (hochwertig) — komplexe RAG, finale Reports.
# reasoning.effort="medium" bis "high".
WORKER_PREMIUM = "openai:gpt-6.2-sol"

# --- Astra-Tier: maximale Qualität für die schwierigsten Aufgaben ---
# Frontier — schwierige Coding-, Judge- und Agenten-Aufgaben.
# gpt-6.3-astra seit 13.12.2026 (Nachfolger von gpt-6.2-astra); Ergebnisse im nächsten Lauf beobachten.
# reasoning.effort="high" bis "max" bewusst einsetzen.
FRONTIER = "openai:gpt-6.3-astra"

# --- Multimodal / Medien-Endpunkte ---

# Bildgenerierung — direkte OpenAI Images API, daher ohne Provider-Präfix.
# Flare ist für schnelle Iteration gedacht; gpt-image-2 wird am 2027-02-10 abgeschaltet.
IMAGE_GENERATION = "gpt-image-2.6-flare"

# Audio-Transkription — direkte OpenAI Audio API.
# Für normale Transkription aktueller und genauer als whisper-1.
TRANSCRIPTION = "gpt-transcribe"

# Veraltet: Segment- und Wortzeitstempel entfallen im Kurs (whisper-1 wird am 2027-02-26
# abgeschaltet). Die Konstante bleibt nur, damit bestehende Importlisten und ältere
# Notebook-Kopien weiter laufen, und zeigt auf dasselbe Modell wie TRANSCRIPTION.
TRANSCRIPTION_SEGMENTS = TRANSCRIPTION

# --- Embeddings ---

# Embeddings — Retrieval, Chunk-Suche, Vektorindizes
EMBEDDINGS = "text-embedding-3-small"
