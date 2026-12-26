# Kursbibliothek Agenten

Diese Bibliothek stellt Hilfsmittel und Funktionen für den Kurs **"KI-Agenten"** bereit. Sie unterstützt den durchgehenden Anwendungsfall des PMO-Assistenten: Umgebung einrichten, Modelle rollenbasiert auswählen, Prompts laden, Mermaid-Diagramme anzeigen, LangSmith-Traces prüfen und nur bei Bedarf zusätzliche Pakete installieren.

## 1. Installation

Die Bibliothek kann direkt aus GitHub installiert werden:

```bash
# Jupyter / lokal
pip install git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul

# Google Colab (mit uv)
!uv pip install -q git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul
```

Nach der Installation:

```python
from genai_lib.utilities import (
    mprint,
    mermaid,
    setup_api_keys,
    check_environment,
    show_trace,
)
```

## 2. Architektur und Module

Eine Installation liefert zwei Pakete nebeneinander:

| Paket | Inhalt | darf importieren |
|---|---|---|
| `genai_lib` | allgemeine Kurswerkzeuge, unabhängig vom Fallbeispiel | nur externe Pakete |
| `pmo_assistent` | Bausteine des durchgehenden Fallbeispiels PMO-Assistent | `genai_lib` und externe Pakete |

Die Abhängigkeit läuft nur in eine Richtung: `pmo_assistent` nutzt `genai_lib`, `genai_lib` importiert nie aus `pmo_assistent`.

**`genai_lib/`**

- **`utilities.py`** - Kernfunktionen: Markdown-Ausgabe, Mermaid-Diagramme, API-Key-Verwaltung, LangSmith Trace-Analyse, Model-Profile, Thinking-Parser, Prompt-Loader
- **`model_config.py`** - Rollenbasierte Modell-Konstanten (`BASELINE`, `ROUTER`, `WORKER`, `CODING`, `JUDGE`, `PLANNER`, `WORKER_PREMIUM`, `FRONTIER`, `EMBEDDINGS`)

**`pmo_assistent/`**

- **`data.py`** - `load_project_risks()`, `load_project_roles()`, `load_briefing_context()` (Projektsteckbrief Kompass) und `load_eval_cases()` (gemeinsames Eval-Set `eval_pmo.json`)
- **`rag.py`** - PMO-Datenbank auf Google Drive aufbauen und öffnen, Retrieval-Kontext formatieren, Korpustabellen lesen
- **`korpus_metadaten.py`** - Metadaten des PMO-Korpus aus Ablageort und Dokument (nur Standardbibliothek)
- **`evidence.py`** - Zitatprüfung und Ablehnungsantworten
- **`schemas.py`** - Pydantic-Modelle für strukturierte Ausgaben
- **`state.py`** - gemeinsame LangGraph-States
- **`report.py`** - Briefing rendern und freigegebene Briefings exportieren
- **`tools.py`** - deterministische PMO-Helfer (Termine, Aufgaben, Risikostatus, Fundstellen)
- **`demo.py`** - Demo-Szenarien und Quellenkarten für das Gradio-Mockup des PMO-Assistenten
- **`ui.py`** - Gradio-Oberfläche des Mockups (`build_pmo_mockup`); einziges Modul, das Gradio braucht

```python
from pmo_assistent.data import load_project_risks
from pmo_assistent.rag import open_existing_pmo_database, format_retrieval_context
from pmo_assistent.rag import restore_pmo_database  # nur bei fehlender oder unvollständiger Datenbank
from pmo_assistent.evidence import check_citations
```

## 3. Abhängigkeiten

Vollständige Liste in `requirements.txt`. Wichtigste Pakete:

- `langchain`, `langchain-openai`, `langchain-chroma`, `pypdf`
- `langgraph`
- `langsmith`
- `chromadb`

Modulspezifische Pakete wie `pypdf` oder `ragas` werden nicht global installiert, sondern im jeweiligen Notebook direkt nach der Umgebungseinrichtung über `install_packages(...)`. Dadurch bleiben Basismodule schlank.

## 4. Funktionen (utilities.py)

### Notebook-Ausgabe

```python
from genai_lib.utilities import mprint, mermaid

mprint("# Überschrift\n**fett** und *kursiv*")   # Markdown rendern

mermaid('''
flowchart TB
    START([START]) --> AGENT[Agent]
    AGENT --> TOOL[Tool Call]
    TOOL --> END([END])
''')                                               # Mermaid-Diagramm rendern
```

- `mprint(text="")` - Rendert Markdown in Jupyter/Colab; ohne Argument und außerhalb von Jupyter sicher mit Text-Fallback
- `mermaid(code, width=None, height=None)` - Rendert Mermaid-Diagramme via CDN
- `check(condition, label, detail=None)` - Zeigt das Ergebnis einer Prüfung als ✅/❌ an, ohne den Lauf abzubrechen
- `show_class(cls)` - Zeigt eine Klasse vollständig, von der obersten Basisklasse aus dem Paket bis zur eigenen, z. B. `show_class(QualityState)` nach `class QualityState(PMOCoreState)`; ohne verfügbaren Quellcode (Notebook-Zelle) mit nachgebauter Definition der eigenen Felder

### Umgebung und API-Keys

```python
from genai_lib.utilities import check_environment, setup_api_keys

check_environment()                               # Python- und LangChain-Versionen anzeigen
setup_api_keys(["OPENAI_API_KEY"])               # API-Keys aus Colab userdata laden
```

- `check_environment()` - Zeigt Python-Version und installierte LangChain/LangGraph-Pakete
- `setup_api_keys(key_names, create_globals=True)` - Setzt API-Keys aus Google Colab `userdata` als Umgebungsvariablen
- `install_packages(packages)` - Installiert fehlende Pakete automatisch via `uv pip` (Colab)
- `get_ipinfo()` - Zeigt Geoinformationen zur aktuellen IP-Adresse

### LangSmith Trace-Analyse

```python
from genai_lib.utilities import show_trace

show_trace("m##_agent_evaluation", limit=5, show_steps=True)
```

- `show_trace(project_name, limit=5, show_steps=False)` - Analysiert LangSmith-Traces des angegebenen Projekts und zeigt Laufzeiten, Token-Nutzung und optional Einzelschritte

### Model-Profile

```python
from genai_lib.utilities import get_model_profile

from genai_lib.model_config import WORKER

profile = get_model_profile(WORKER)
```

- `get_model_profile(model, print_profile=True, **kwargs)` - Ruft Model-Capabilities von models.dev ab (Structured Output, Vision, Token-Limits, etc.)

### Thinking-Parser

```python
from genai_lib.utilities import extract_thinking

thinking, answer = extract_thinking(response)
```

- `extract_thinking(response)` - Extrahiert Denkprozess und Antwort aus LLM-Responses (unterstützt Claude, Qwen3, DeepSeek R1)

### Prompt-Template Loader

```python
from genai_lib.utilities import load_prompt

# ChatPromptTemplate aus Markdown-Datei laden
template = load_prompt("05_prompt/mXX_mein_prompt.md")           # lokal
template = load_prompt("https://github.com/.../prompt.md")  # GitHub-URL

# Als reinen String laden
text = load_prompt("05_prompt/mXX_mein_prompt.md", mode="S")
```

- `load_prompt(path, mode="T")` - Lädt Markdown-Prompt-Templates (lokal oder GitHub-URL)
  - `mode="T"` (Standard): gibt `ChatPromptTemplate` zurück
  - `mode="S"`: gibt Inhalt als String zurück (Frontmatter wird entfernt)

**Prompt-Format:**

```markdown
---
name: beispiel_prompt
variables: [text]
---

## system

Du bist ein hilfreicher Assistent.

## human

Bitte verarbeite folgenden Text: {text}
```

## 5. Typische Verwendung

```python
# 1. Setup
from genai_lib.utilities import setup_api_keys, check_environment
setup_api_keys(["OPENAI_API_KEY", "LANGSMITH_API_KEY"])
check_environment()

# 2. LLM initialisieren (LangChain 1.0+)
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE
llm = init_chat_model(BASELINE)

# 3. Agent mit LangGraph erstellen
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.tools import tool

@tool
def my_tool(query: str) -> str:
    """Verarbeitet eine Anfrage."""
    return f"Ergebnis: {query}"

# 4. Ergebnis anzeigen und Trace analysieren
from genai_lib.utilities import mprint, show_trace
mprint(result)
show_trace("m##_agent_evaluation", show_steps=True)
```

## 6. Entwicklung

```bash
# Installation im Entwicklungsmodus
pip install -e .

# Utilities testen
python -m genai_lib.utilities
```

## 7. Dateiorganisation

```
04_modul/
├── genai_lib/               # allgemeine Kursbibliothek
│   ├── __init__.py
│   ├── utilities.py         # Kernfunktionen (mprint, mermaid, setup_api_keys, show_trace, ...)
│   └── model_config.py      # Rollenbasierte Modell-Konstanten (BASELINE, ROUTER, WORKER, FRONTIER, ...)
├── pmo_assistent/           # Fallbeispiel PMO-Assistent, nutzt genai_lib
│   ├── __init__.py
│   ├── data.py              # Projektsteckbrief und Eval-Set laden
│   ├── rag.py               # PMO-Datenbank, Retrieval-Kontext, Korpustabellen
│   ├── korpus_metadaten.py  # Metadaten aus Ablageort und Dokument
│   ├── evidence.py          # Zitatprüfung, Ablehnungsantworten
│   ├── schemas.py           # Pydantic-Modelle
│   ├── state.py             # LangGraph-States
│   ├── report.py            # Briefing rendern und exportieren
│   ├── tools.py             # deterministische PMO-Helfer
│   ├── demo.py              # Demo-Szenarien für das Gradio-Mockup
│   └── ui.py                # Gradio-Oberfläche des Mockups (braucht Gradio)
├── README.md
├── requirements.txt
└── setup.py
```

## 8. Lizenz

MIT License - Copyright (c) 2025 Ralf

---

**Stand:** Dezember 2026
