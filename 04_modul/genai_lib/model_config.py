"""
model_config.py — Rollenbasierte Modell-Konfiguration

Definiert Modell-IDs als Konstanten. Die Instanziierung erfolgt im Notebook
mit init_chat_model(), sodass API Keys bereits gesetzt sind.

Installation (einmalig):
    pip install git+https://github.com/ralf-42/<Projekt>.git#subdirectory=04_modul

Standard-Import im Notebook (Kernrollen):
    from genai_lib.model_config import (
        BASELINE, ROUTER, WORKER, JUDGE, EMBEDDINGS,
    )

Verwendung:
    from langchain.chat_models import init_chat_model
    # Einzelnes Modell für eine Demo
    llm = init_chat_model(BASELINE, reasoning_effort="none")

    # Zwei Modelle für Zusammenfassung und Prüfung
    summary_llm = init_chat_model(WORKER, reasoning_effort="low")
    review_llm = init_chat_model(JUDGE, reasoning_effort="high")

Kernrollen (Luna → Terra → Sol); die Modell-ID steht jeweils nur an der Zuweisung:
    BASELINE         — Baseline / Demo (Luna-Tier)
    ROUTER           — Router / leichter Reasoner (= BASELINE)
    WORKER           — Worker / Synthese (Terra-Tier)
    JUDGE            — Judge / starker Reasoner (Sol-Tier)
    EMBEDDINGS       — Embeddings (Retrieval, Chunk-Suche)

Medien-Rollen (im GenAI-Kurs verwendet, in Agenten ungenutzt):
    IMAGE_GENERATION — Bildgenerierung
    TRANSCRIPTION    — Audio-Transkription

Kompatibilitäts-Aliase (für bestehende Notebooks und Importlisten):
    CODING (= WORKER), PLANNER (= JUDGE), WORKER_PREMIUM (= JUDGE),
    FRONTIER (Astra-Tier), TRANSCRIPTION_SEGMENTS (= TRANSCRIPTION)

Hinweis: GPT-6-Reasoning-Modelle nicht pauschal mit temperature konfigurieren.
Stattdessen reasoning.effort und text.verbosity verwenden.
temperature ist nur in bestimmten Konfigurationen mit reasoning.effort="none" erlaubt.
"""

# --- Kernrollen (3 Chat-Tiers) ---

# Die Rollen setzen keinen Reasoning Effort. reasoning_effort im Notebook explizit setzen.
# Empfehlungen: docs/03-entwicklung/modelle-zugang/modellauswahl.md#reasoning-effort

# Baseline / Demo — günstiges GPT-6-Modell für einfache Beispiele und Demos.
# Empfehlung für BASELINE: reasoning_effort="none". Kein temperature.
BASELINE = "openai:gpt-6-luna"

# Router / leichter Reasoner — einfache Routing- und Auswahlentscheidungen (2-3 Wege).
ROUTER = BASELINE

# Worker / Synthese — effizientes Workhorse für RAG, strukturierte Ausgaben, Tools, Code.
# reasoning.effort="low" bis "medium" je nach Ausgabe-Komplexität.
WORKER = "openai:gpt-6.1-terra"

# Judge / starker Reasoner — Supervisor, Security, Evaluation, Compliance, Planung.
# gpt-6.2-sol seit 05.12.2026 (Nachfolger von gpt-6.1-sol). reasoning.effort="high".
JUDGE = "openai:gpt-6.2-sol"

# --- Embeddings & Medien (gemeinsame Struktur in Agenten und GenAI) ---

# Embeddings — Retrieval, Chunk-Suche, Vektorindizes.
EMBEDDINGS = "text-embedding-3-small"

# Bildgenerierung — direkte OpenAI Images API, daher ohne Provider-Präfix.
# Flare ist für schnelle Iteration gedacht; gpt-image-2 wird am 2027-02-10 abgeschaltet.
IMAGE_GENERATION = "gpt-image-2.6-flare"

# Audio-Transkription — direkte OpenAI Audio API.
# Für normale Transkription aktueller und genauer als whisper-1.
TRANSCRIPTION = "gpt-transcribe"

# --- Kompatibilitäts-Aliase (keine Breaking Changes für bestehende Notebooks) ---

CODING = WORKER
PLANNER = JUDGE
WORKER_PREMIUM = JUDGE

# Astra-Tier: maximale Qualität (gpt-6.3-astra seit 13.12.2026; derzeit nicht aktiv genutzt).
FRONTIER = "openai:gpt-6.3-astra"

# Veraltet: Segment- und Wortzeitstempel entfallen (whisper-1 wird am 2027-02-26 abgeschaltet).
TRANSCRIPTION_SEGMENTS = TRANSCRIPTION
