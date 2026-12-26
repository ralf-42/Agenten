---
layout: default
title: "GenAI Lib"
parent: "Frameworks"
nav_order: 7
description: "Projektspezifische Python-Bibliothek für Kursanwendungen"
has_toc: true
redirect_from: ["/05-frameworks/einsteiger-genai-lib.html"]
---

# GenAI_Lib - Projektspezifische Bibliothek
{: .no_toc }

> **Projektspezifische Bibliothek für KI-Agenten**

---

Die Kursbibliothek besteht aus zwei Python-Paketen, die gemeinsam installiert werden: `genai_lib` mit Modellrollen und allgemeinen Hilfsfunktionen, `pmo_assistent` mit der PMO-RAG-Kette und den Bausteinen des PMO-Assistenten.

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Kurzüberblick: Was ist GenAI_Lib?

Die Kursbibliothek trennt allgemeine Werkzeuge vom Fallbeispiel:

- **`genai_lib`** enthält, was jedes Kursnotebook unabhängig vom Anwendungsfall braucht: Environment-Checks, API-Key-Setup, Modellprofile, Modellrollen, Prompt-Loader und Trace-Analyse.
- **`pmo_assistent`** enthält alles, was zum durchgehenden Fallbeispiel gehört: Projektsteckbrief und Eval-Set, PMO-RAG-Kette, Korpus-Metadaten, Hilfsfunktionen für Tools, Zitatprüfung, Schemas, States und Briefing-Export.

Die Abhängigkeit läuft nur in eine Richtung: `pmo_assistent` nutzt `genai_lib` (zum Beispiel `EMBEDDINGS` aus `model_config`), `genai_lib` importiert nie aus `pmo_assistent`. Am Import ist damit erkennbar, ob ein Notebook ein allgemeines Werkzeug oder einen Baustein des Fallbeispiels verwendet. Beide Pakete sind keine externen Produktbibliotheken, sondern die gemeinsame Kursbibliothek für Notebooks und Beispiele.

---

## Zentrale Konzepte

| Konzept | Bedeutung |
|---|---|
| `genai_lib.utilities` | Setup-, Diagnose- und Komfortfunktionen für Notebooks |
| `genai_lib.model_config` | Rollenbasierte Modellwahl für Agenten-Komponenten |
| `pmo_assistent.rag` | Laden, Chunking, Chroma-Indexierung und Tabellenzugriff für den PMO-Korpus |
| `pmo_assistent` (übrige Module) | Gemeinsame Bausteine des PMO-Assistenten: Hilfsfunktionen, Zitatprüfung, Schemas, States und Briefing-Export |
| Projektsteckbrief | Vereinfachter Auszug aus dem PMO-Korpus, den Notebooks ohne Dokumentensuche mit den fachlichen Helfern aus `pmo_assistent.data` laden |
| Environment-Setup | Reproduzierbare Colab- und lokale Laufzeitumgebung |
| Model Roles | Trennung von Baseline, Worker, Judge, Planner und Router |

---

## Quickstart: Installation

Ein Aufruf installiert beide Pakete direkt aus dem GitHub-Repository:

```bash
# Mit pip
pip install git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul

# Mit uv (empfohlen für Google Colab)
uv pip install --system git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul
```

## Grundaufbau: Module im Überblick

```text
04_modul/
├── genai_lib/        allgemeine Kurswerkzeuge
└── pmo_assistent/    Fallbeispiel PMO-Assistent, nutzt genai_lib
```

**Paket `genai_lib`**

| Modul | Beschreibung | Hauptfunktionen |
|-------|-------------|----------------|
| **utilities.py** | Hilfsfunktionen für Environment-Setup | Environment-Checks, Paket-Installation, API-Keys, Prompt-Templates, LLM-Response-Parsing, Model-Profile, GitHub-Datei-Download, Trace-Analyse |
| **model_config.py** | Rollenbasierte Modell-Konfiguration | BASELINE, WORKER, JUDGE, PLANNER, ROUTER, CODING, WORKER_PREMIUM, FRONTIER, Medien-Rollen, EMBEDDINGS |

**Paket `pmo_assistent`**

| Modul | Beschreibung | Hauptfunktionen |
|-------|-------------|----------------|
| **data.py** | Projektdaten laden | `load_project_risks`, `load_project_roles` und weitere Helfer für den Steckbrief, `load_eval_cases` (gemeinsames Eval-Set) |
| **rag.py** | Wiederverwendbare PMO-RAG-Kette | Mehrformat-Lader, Chunking, Chroma-Vectorstore, Indexierung, Tabellenzugriff mit `read_pmo_table_as_markdown` |
| **korpus_metadaten.py** | Metadaten der Korpusdokumente | Projekt und Freigabestatus aus dem Ablageort, Datum, Dokumenttyp und IDs aus dem Dokument; aufgerufen von `rag` |
| **tools.py**, **evidence.py**, **schemas.py**, **state.py**, **report.py** | Gemeinsame Bausteine des PMO-Assistenten | Hilfsfunktionen, Zitatprüfung, Pydantic-Schemas, States, Briefing-Export |
| **demo.py**, **ui.py** | Gradio-Mockup des PMO-Assistenten | Demo-Szenarien und Quellenkarten, Oberfläche mit `build_pmo_mockup` (nur `ui.py` braucht Gradio) |

---

## Typische Workflows

Die folgenden Modulabschnitte zeigen typische Kurs-Workflows: Umgebung prüfen, API-Keys laden, Modellprofile vergleichen, die PMO-RAG-Kette aufbauen und Modellrollen zentral konfigurieren.

---

## utilities.py - Hilfsfunktionen

### Überblick

> [!NOTE] utilities.py auf einen Blick<br>
> Das `utilities`-Modul stellt grundlegende Hilfsfunktionen bereit, die in vielen Notebooks und Projekten wiederkehrend benötigt werden. Alle Funktionen sind über `from genai_lib.utilities import ...` importierbar.

### Hauptfunktionen

#### . `check_environment()`
Überprüft die Entwicklungsumgebung und zeigt installierte Pakete an.

```python
from genai_lib.utilities import check_environment

check_environment()
```

**Ausgabe:**
- Python-Version
- Alle installierten LangChain-Bibliotheken
- Unterdrückt automatisch Deprecation-Warnungen

#### . `install_packages(packages, upgrade=False)`
Installiert Python-Pakete automatisch, wenn sie noch nicht verfügbar sind.

```python
from genai_lib.utilities import install_packages

# Einfache Installation (überspringt bereits importierbare Pakete)
install_packages(['numpy', 'pandas'])

# Mit separaten Install- und Import-Namen
install_packages([
    ('markitdown[all]', 'markitdown'),
    'langchain_chroma'
])

# Versionspins erzwingen: immer installieren/aktualisieren
install_packages(['langchain-core>=1.7.6'], upgrade=True)
```

**Parameter:**
- `packages` (list): Paketnamen oder Tupel `(install_name, import_name)`
- `upgrade` (bool): `False` (Standard) — Skip wenn bereits importierbar. `True` — immer `uv pip install --upgrade` ausführen, nützlich für Versionspins.

**Features:**
- Prüft, ob Pakete bereits installiert sind
- Verwendet `uv pip install` für schnelle Installation in Google Colab
- Gibt klare Statusmeldungen (✅ ❌ ⚠️ 🔄)
- Unterstützt Tupel für verschiedene Install- und Import-Namen

#### . `setup_api_keys(key_names, create_globals=True)`
Lädt API-Keys aus Google Colab userdata und setzt sie als Umgebungsvariablen.

```python
from genai_lib.utilities import setup_api_keys

# Mit globalen Variablen (Standardverhalten)
setup_api_keys([
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "HF_TOKEN"
])

# Nur Umgebungsvariablen (keine globalen Variablen)
setup_api_keys(["OPENAI_API_KEY"], create_globals=False)
```

**Features:**
- Lädt Keys sicher aus Google Colab Secrets
- Erstellt optional globale Variablen für einfachen Zugriff
- Gibt Statusmeldungen für jeden Key aus
- Verhindert unbeabsichtigte Sichtbarkeit durch Return-Werte

#### . `get_ipinfo()`
Zeigt Geoinformationen zur aktuellen IP-Adresse an.

```python
from genai_lib.utilities import get_ipinfo

get_ipinfo()
```

**Ausgabe:**
- IP-Adresse
- Stadt, Region, Land
- Provider
- Koordinaten, Postleitzahl, Zeitzone

#### . `mprint(text)`
Gibt Markdown-formatierten Text in Jupyter Notebooks aus.

```python
from genai_lib.utilities import mprint

mprint("# Überschrift\n**Fett** und *kursiv*")
```

#### . `show_class(cls)`
Zeigt eine Klasse vollständig an, die auf einer Basisklasse aus dem Paket aufbaut: erst die geerbten Stufen, dann die eigene Definition. So lässt sich nach der Definition prüfen, welche Felder ein State insgesamt hat.

```python
from genai_lib.utilities import show_class
from pmo_assistent.state import PMOCoreState

class QualityState(PMOCoreState):
    draft: str

show_class(QualityState)   # zeigt PMOCoreState, dann QualityState
```

Klassen aus einer Notebook-Zelle haben in Colab nicht immer abrufbaren Quellcode. Dann erscheint eine nachgebaute Definition mit den eigenen Feldern und Typen, ohne Kommentare.

#### . `mermaid(code, width=None, height=None)`
Rendert Mermaid-Diagramme direkt im Notebook mit anpassbarer Größe.

```python
from genai_lib.utilities import mermaid

# Standard (automatische Größe)
mermaid('''
graph TD
    A[Start] --> B[Process]
    B --> C[End]
''')

# Mit angepasster Größe
mermaid('''
sequenceDiagram
    User->>Agent: Frage stellen
    Agent->>LLM: Query senden
    LLM-->>Agent: Antwort
    Agent-->>User: Ergebnis
''', width=800, height=600)
```

**Parameter:**
- `code` (str): Mermaid-Code für das Diagramm
- `width` (int, optional): Breite in Pixeln
- `height` (int, optional): Höhe in Pixeln

**Unterstützte Diagrammtypen:**
- Flowcharts (`graph TD`, `graph LR`)
- Sequenzdiagramme (`sequenceDiagram`)
- Gantt-Charts (`gantt`)
- State Machines (`stateDiagram`)

**Features:**
- Automatische oder manuelle Größenkontrolle
- Clientseitiges Rendering im Browser via Mermaid CDN (Emojis werden korrekt dargestellt)
- Robuste Fehlerbehandlung mit aussagekräftigen Fehlermeldungen
- Funktioniert in Google Colab und JupyterLab; nicht in VS Code Notebooks

#### . `load_prompt(path, mode="T")`
Lädt Prompt-Templates aus Markdown-Dateien (.md) als ChatPromptTemplate oder String.

```python
from genai_lib.utilities import load_prompt

# ChatPromptTemplate (default, mode="T")
prompt = load_prompt('05_prompt/mXX_sql_prompt.md')

# Nur als String ohne Frontmatter (mode="S")
text = load_prompt('05_prompt/mXX_sql_prompt.md', mode="S")

# Von GitHub (tree oder blob URLs werden automatisch konvertiert)
prompt = load_prompt(
    'https://github.com/ralf-42/Agenten/blob/main/05_prompt/m03_pmo_system_prompt.md'
)
```

**Parameter:**
- `mode="T"`: Gibt ein `ChatPromptTemplate` zurück (benötigt `## system` / `## human` Sections)
- `mode="S"`: Gibt den Inhalt als reinen String zurück. Ein vorhandenes YAML-Frontmatter (Metadaten-Block zwischen `---` am Dateianfang) wird dabei automatisch entfernt und das Ergebnis mit `strip()` von führenden/folgenden Leerzeichen bereinigt.

**Template-Format (Markdown):**
```markdown
---
name: rag_prompt
description: RAG-Prompt für Question-Answering
variables: [system_prompt, question, context]
---

## system

{system_prompt}

## human

Question: {question}

Context: {context}

Answer:
```

**Format-Konvention:**
- YAML-Frontmatter: Metadaten (name, description, variables)
- `## system` / `## human`: Message-Rollen als H2-Headings
- `{variable}`: Platzhalter wie bei ChatPromptTemplate

#### . `extract_thinking(response)` 🆕
Universeller Parser für verschiedene Thinking-Formate von LLMs. Extrahiert den Denkprozess und die eigentliche Antwort aus unterschiedlichen Response-Strukturen.

```python
from genai_lib.utilities import extract_thinking

# Response von beliebigem LLM
response = llm.invoke("Erkläre Schritt für Schritt, was 2+2 ergibt")

# Universeller Parser für alle Formate
thinking, answer = extract_thinking(response)

print(f"Denkprozess: {thinking[:200]}...")
print(f"Antwort: {answer}")
```

**Unterstützte Formate:**

| Provider/Modell | Format | Beispiel |
|-----------------|--------|----------|
| Claude (Extended Thinking) | Liste mit `{"type": "thinking"}` Blöcken | `content = [{"type": "thinking", "thinking": "..."}]` |
| Gemini | Liste mit `{"type": "thinking"}` Blöcken | `content = [{"type": "thinking", "thinking": "..."}]` |
| Qwen3, DeepSeek R1 | String mit `<think>` Tags | `"<think>Denkprozess</think>Antwort"` |
| DeepSeek | `additional_kwargs["reasoning_content"]` | Separates Feld im Response |

**Rückgabe:**
- `thinking` (str): Extrahierter Denkprozess (leer, wenn nicht vorhanden)
- `answer` (str): Eigentliche Antwort

**Features:**
- Provider-agnostisch (anbieterunabhängig): Ein Parser für alle LLMs
- Fallback-Logik: Prüft automatisch alle bekannten Formate
- Robust: Gibt leeren Thinking-String zurück, wenn kein Denkprozess vorhanden

#### . `get_model_profile(model, print_profile=True, **kwargs)` 🆕
Ruft Model-Profile von models.dev ab und zeigt die wichtigsten Capabilities eines LLM-Modells. Nutzt intern `init_chat_model()` und gibt detaillierte Informationen über Structured Output, Function Calling, Vision, Token-Limits, etc. zurück.

```python
from genai_lib.utilities import get_model_profile
from genai_lib.model_config import BASELINE, WORKER, JUDGE, FRONTIER

# Formatierte Ausgabe aller wichtigen Capabilities
profile = get_model_profile(BASELINE)

# Output:
# 🔍 Model Profile: openai:<Modell der Rolle BASELINE>
# ============================================================
#
# 📋 Core Capabilities:
#   ✓ Structured Output:  True
#   ✓ Function Calling:   True
#   ✓ JSON Mode:          True
#   ✓ Reasoning:          False
#
# 🎨 Multimodal Capabilities:
#   ✓ Input:  📝 Text, 🖼️ Image
#   ✓ Output: 📝 Text
#
# 📊 Token Limits:
#   ✓ Max Input Tokens:   128000
#   ✓ Max Output Tokens:  16384
#
# ⚙️ Model Configuration:
#   ✓ Temperature:        Yes
#   ✓ Knowledge Cutoff:   2023-10
#
# 🔧 Additional Features:
#   ✓ Streaming:          True
#   ✓ Async:              True
# ============================================================

# Ohne Ausgabe (nur Profile-Dict zurückgeben)
profile = get_model_profile(WORKER, print_profile=False)

# Verschiedene Models vergleichen (mit Fehlerbehandlung)
for model in [BASELINE, WORKER, JUDGE, FRONTIER]:
    print(f"\n{model}:")
    profile = get_model_profile(model, print_profile=False)

    if profile:  # Nur verarbeiten, wenn Model erfolgreich initialisiert
        print(f"  Context: {profile['max_input_tokens']} tokens")
        print(f"  Vision: {profile['image_inputs']}")
        print(f"  Reasoning: {profile.get('reasoning', False)}")
        print(f"  Knowledge: {profile.get('knowledge_cutoff', 'N/A')}")
    else:
        print(f"  ❌ Fehler beim Initialisieren des Modells (Provider-Bibliothek fehlt?)")
```

**Parameter:**
- `model` (str): Model-Name im Format "provider:model"
- `print_profile` (bool): Formatierte Ausgabe aktivieren (Standard: True)
- `**kwargs`: Zusätzliche Parameter für `init_chat_model()` (z.B. max_tokens)

**Rückgabe:**
- `dict`: Vollständiges Model-Profile mit allen Capabilities

**Profile-Attribute (Auswahl):**

**Core Capabilities:**
- `structured_output`: Native Structured Output API
- `tool_calling`: Function Calling Support
- `supports_json_mode`: JSON Mode Support
- `reasoning`: Extended Thinking/Reasoning Support

**Multimodal Input:**
- `text_inputs`: Text Input (Standard) - Anzeige: 📝 Text
- `image_inputs`: Bild Input (Vision) - Anzeige: 🖼️ Image
- `audio_inputs`: Audio Input Support - Anzeige: 🎵 Audio
- `video_inputs`: Video Input Support - Anzeige: 🎬 Video

**Multimodal Output:**
- `text_outputs`: Text Output (Standard) - Anzeige: 📝 Text
- `image_outputs`: Bild-Generierung - Anzeige: 🖼️ Image
- `audio_outputs`: Audio-Generierung (TTS) - Anzeige: 🎵 Audio
- `video_outputs`: Video-Generierung - Anzeige: 🎬 Video

**Token Limits:**
- `max_input_tokens`: Context Window Größe
- `max_output_tokens`: Max. Output-Länge

**Model Configuration:**
- `temperature`: Temperature-Parameter Support
- `knowledge_cutoff`: Knowledge Cutoff Date

**Additional Features:**
- `streaming`: Streaming Support
- `async_capable`: Async Support

**Features:**
- Quelle: models.dev (Open-Source Model-Index)
- Automatische Capability-Detection
- Formatierte Übersicht mit Symbolen (📝🖼️🎵🎬) oder Raw-Dict
- Reasoning/Thinking Support Detection
- Temperature-Support-Check
- Knowledge Cutoff Date
- Perfekt für Modellvergleiche in Notebooks

**Use Cases:**
- Modell-Fähigkeiten vor Verwendung prüfen (Reasoning, Vision, Audio, etc.)
- Verschiedene LLMs vergleichen (Context Window, Multimodal, Knowledge)
- Feature-Gates in Code (z.B. "nur wenn Vision verfügbar")
- Reasoning-Modelle identifizieren (Claude Extended Thinking, DeepSeek R1)
- Temperature-Unterstützung prüfen
- Debugging und Dokumentation

#### . `copy_from_github(source, target, mask="*", ...)` 🆕
Kopiert Dateien aus einem GitHub-Repository (oder Unterverzeichnis) in ein lokales Verzeichnis — ohne vollständigen Clone.

```python
from genai_lib.utilities import copy_from_github

# Alle Notebooks aus dem Root eines Repos
copy_from_github("ralf-42/Agenten", "./lokal", mask="*.ipynb")

# Nur ein Unterverzeichnis, alle Python-Dateien
copy_from_github("ralf-42/Agenten/04_modul", "./module", mask="*.py")

# Vorschau: anzeigen, was kopiert würde (keine Dateien schreiben)
copy_from_github("ralf-42/Agenten", "./ziel", dry_run=True)

# Private Repos: Token übergeben oder GITHUB_TOKEN setzen
copy_from_github("myorg/private-repo", "./ziel", token="ghp_...")
```

**Parameter:**

| Parameter | Typ | Beschreibung |
|-----------|-----|--------------|
| `source` | str | `owner/repo` oder `owner/repo/unterordner` (auch GitHub-URL) |
| `target` | str | Lokales Zielverzeichnis (wird erstellt) |
| `mask` | str | Dateimaske, z.B. `"*.ipynb"`, `"data_*.csv"` (Default: `"*"`) |
| `token` | str | GitHub-Token (alternativ: Env-Var `GITHUB_TOKEN`) |
| `recursive` | bool | Unterordner einschließen (Default: `True`) |
| `branch` | str | Branch-Name (Default: wird automatisch ermittelt) |
| `dry_run` | bool | Nur anzeigen, nichts kopieren |

**Rückgabe:**
- `list[str]`: Liste der kopierten (oder bei `dry_run=True`: gefundenen) Dateipfade

**Features:**
- Nutzt GitHub Contents API — kein `git clone` nötig
- Unterstützt Unterverzeichnisse großer Repos direkt
- Erhält die Verzeichnisstruktur im Zielverzeichnis
- Automatische Branch-Erkennung (`main`, `master`, etc.)

---

#### . `show_trace(project_name, limit=5, show_steps=False)` 🆕
Zeigt die letzten LangSmith-Runs eines Projekts als formatierte Markdown-Tabelle direkt im Notebook.

```python
import os
from genai_lib.utilities import show_trace

# Letzte 5 Runs als Tabelle
show_trace(os.environ["LANGSMITH_PROJECT"])

# Mit Step-Analyse des letzten Runs
show_trace(os.environ["LANGSMITH_PROJECT"], limit=3, show_steps=True)
```

**Parameter:**
- `project_name` (str): Im Setup gesetzter Projektname aus `os.environ["LANGSMITH_PROJECT"]`
- `limit` (int): Anzahl der anzuzeigenden Runs (Standard: 5)
- `show_steps` (bool): Child-Runs (Tool-Calls, LLM-Calls) des letzten Runs anzeigen (Standard: False)

**Ausgabe (Haupttabelle):**

| Run | Status | Dauer | Child-Runs |
|-----|--------|-------|------------|
| `RunnableSequence` | ✅ success | 2.3s | 4 |
| `RunnableSequence` | ❌ error | 1.1s | 2 |

**Ausgabe mit `show_steps=True` (Step-Analyse):**

| # | Typ | Name | Status | Dauer |
|---|-----|------|--------|-------|
| 1 | `llm` | `ChatOpenAI` | ✅ | 1.8s |
| 2 | `tool` | `firmenwissen_suchen` | ✅ | 0.4s |

**Erkannte Anti-Patterns (`show_steps=True`):**
- **Retry-Loops:** Wiederholter Tool-Call mit gleichen Argumenten nach Fehler
- **Over-Planning:** Viele interne Steps, wenig Ergebnis-Output
- **Missing Tool Use:** Agent antwortet ohne Tool-Call trotz verfügbarer Tools
- **Hohe Child-Run-Anzahl:** Deutet auf interne Loops oder Middleware hin

**Voraussetzung:** LangSmith muss konfiguriert sein (`LANGSMITH_TRACING=true`, `LANGSMITH_API_KEY`).

---

## pmo_assistent.rag – PMO-RAG-Kette

### Überblick

Das Modul `pmo_assistent.rag` bündelt die RAG-Kette des PMO-Assistenten: Dokumente laden, in Chunks teilen, in eine persistente Chroma-Collection indexieren. Das Notebook **RAG Grundlagen** zeigt die Schritte zuerst einzeln und baut am Ende mit `build_or_update_pmo_database()` die gemeinsame PMO-Datenbank auf Google Drive auf. Folgemodule wie RAG-Toolwahl, LangSmith Evaluations Basics, Advanced RAG Pipeline Patterns und Gradio UI für Agenten öffnen sie nur noch mit `open_existing_pmo_database()`. Das Notebook **RAG-Toolwahl** definiert sein Suchtool selbst.

### Architektur

```text
pmo_assistent.rag
├── Laden:       load_pmo_documents (MarkItDown)
├── Chunking:    split_documents_into_chunks (Standard 1200/200 Zeichen, Wortgrenzen)
├── Datenbank:   build_or_update_pmo_database (Aufbau) · open_existing_pmo_database (nur öffnen)
├── Metadaten:   korpus_metadaten (Ablageort + Ableitung aus dem Dokument)
├── Kontext:     format_retrieval_context
└── Tabellen:    read_pmo_table_as_markdown
```

### Hauptfunktionen

| Funktion | Zweck |
|---|---|
| `build_or_update_pmo_database(directory_path, persist_directory, collection_name, chunk_size=1200, chunk_overlap=200, force=False)` | Baut die Collection `pmo_korpus` auf, aktualisiert sie bei geänderten Quellen, Katalog oder Chunk-Parametern oder überspringt einen aktuellen Bestand. Meldet den Fall in einer Zeile und gibt die Collection zurück |
| `open_existing_pmo_database(persist_directory, collection_name)` | Öffnet eine vorhandene, befüllte Collection und legt nichts an. Fehlt sie oder ist sie leer, bricht der Aufruf mit `RuntimeError` und Hinweis auf den Aufbau in RAG Grundlagen ab |
| `load_pmo_documents(directory_path)` | Mehrformat-Lader für PDF, Markdown/Text, CSV, XLSX, JSON, XML, HTML und Word |
| `split_documents_into_chunks(documents, chunk_size, chunk_overlap)` | Chunking mit Zeichenlängen an Wortgrenzen (`RecursiveCharacterTextSplitter`); `chunk_index` und `chunk_version` in den Metadaten |
| `read_pmo_table_as_markdown(area, directory_path)` | Liest Budget- und Ressourcentabellen als Markdown |
| `compare_corpus_with_index(vectorstore, directory_path)` | Vergleicht Korpusdateien mit den indexierten Quellen |
| `korpus_metadaten.build_document_metadata(filename, text, katalog_eintrag=None, relative_path=None)` | Verbindet Ablageort und abgeleitete Angaben: Projekt und Freigabestatus aus `<project_id>/<source_status>/`, Datum aus dem Dokumentkopf oder Dateinamen, Dokumenttyp aus dem Dateinamen, erwähnte Entscheidungs- und Risiko-IDs aus dem Text |
| `format_retrieval_context(docs)` | Formatiert Treffer mit Quelle und Korpus-Metadaten |

### Typischer Ablauf im Notebook

```python
from google.colab import drive
drive.mount("/content/drive")

from pmo_assistent.rag import (
    format_retrieval_context,
    open_existing_pmo_database,
    read_pmo_table_as_markdown,
)

# Aufbau einmalig im Notebook RAG Grundlagen: build_or_update_pmo_database("/content/files")
vectorstore = open_existing_pmo_database()

budget = read_pmo_table_as_markdown("budget", directory_path="/content/files")
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
```

**Multi-Tool Agents** und **Supervisor Pattern** rufen die Tabellenfunktion direkt auf. **RAG-Toolwahl** definiert im Notebook ein Suchtool, das den Retriever und die Antwort-Chain verwendet.

Der RAG-Ablauf bleibt in drei Schritte getrennt:

```python
# 1. Dokumente explizit abrufen
retrieved = retriever.invoke(question)

# 2. Dokumente formatieren
kontext_text = format_retrieval_context(retrieved)

# 3. Reine Chain mit dem fertigen Dictionary aufrufen
antwort = rag_chain.invoke(
    {"context": kontext_text, "question": question},
    config={"run_name": "m24_rag_chain_antwort"},
)
```

Die Chain selbst umfasst ausschließlich:

```python
rag_chain = prompt | llm | parser
```

### Retriever und Relevanz-Score

Das Suchtool in **RAG-Toolwahl** verwendet den normalen Retriever-Aufruf
`retriever.invoke(question)`. Wenn in eigenen Experimenten zusätzlich Scores oder
Schwellwerte ausgewertet werden, gilt: Ein `score_threshold` bei
`as_retriever(search_type="similarity_score_threshold")` arbeitet mit einem
**Relevanz-Score** (höher = besser). Andere Chroma-Suchmethoden können dagegen
eine **Distanz** liefern (kleiner = ähnlicher). Beide Skalen dürfen nicht
gemischt werden.

### Grenzen und typische Fehler

- **Typischer Fehler:** Google Drive ist nicht gemountet. Bei Drive-Pfaden brechen `build_or_update_pmo_database()` und `open_existing_pmo_database()` mit `RuntimeError` ab, statt einen leeren Index anzulegen.
- **Typischer Fehler:** Ein Folgemodul läuft vor dem Aufbau. `open_existing_pmo_database()` meldet dann eine fehlende oder leere Collection und verweist auf die Zelle „PMO-Datenbank aufbauen“ in RAG Grundlagen.
- **Typischer Fehler:** `force=True` am falschen Vectorstore. Der Aufruf löscht alle vorhandenen Einträge der Collection und baut sie neu auf.
- **Metadaten:** Projekt und Freigabestatus kommen aus dem Ablageort `korpus_pmo_assistent/<project_id>/<source_status>/`, Datum, Dokumenttyp und IDs aus dem Dokument. Beim Indexieren landen sie in den Chunk-Metadaten; `format_retrieval_context` liest sie von dort. Dateien außerhalb dieser Ordnerstruktur meldet der Lader, sie fallen aus den Quellenfiltern.
- **Chunking:** Chunks werden an Absätzen, Zeilenumbrüchen und Leerzeichen geschnitten, nicht mitten im Wort. Änderungen an `chunk_size` oder `chunk_overlap` lösen beim nächsten Indexaufruf automatisch einen Neuaufbau aus.
- **Überlappung:** `chunk_overlap` greift nur, wenn ganze Zeilen oder Sätze hineinpassen. Bei kurzen Zeilen (zum Beispiel Tabellen in PDFs) fällt die tatsächliche Überlappung kleiner aus.
- **Chunk-Kopfzeile:** Jeder Chunk beginnt mit `Dokument: <Dateiname>` (zum Beispiel `Dokument: risikoliste v1`), damit Embeddings den Dokumenttyp abbilden. `build_or_update_pmo_database` erkennt Collections mit älterem Chunking (ohne Kopfzeile oder `chunk_version`) und baut sie automatisch neu auf.

---

## pmo_assistent – weitere Bausteine des PMO-Assistenten

### Überblick

Das Paket `pmo_assistent` liegt neben `genai_lib` und enthält neben der RAG-Kette die Teile des PMO-Assistenten, die mehrere Notebooks gleich brauchen: Projektsteckbrief und Eval-Set, Hilfsfunktionen für Tools, die Zitatprüfung, die Pydantic-Schemas für Structured Output, die State-Hierarchie für LangGraph und den Briefing-Export. Ein Baustein wird meist zuerst in einem Notebook ausgeschrieben eingeführt; die folgenden Notebooks importieren ihn von hier. So bleiben Schemas, States und Prüfregeln im ganzen Kurs gleich.

| Untermodul | Inhalt | Zusatzpakete |
|---|---|---|
| `data` | `load_project_risks`, `load_project_roles` und weitere Helfer für den Steckbrief, `load_eval_cases` (Eval-Set) | `requests` |
| `rag` | PMO-RAG-Kette (Abschnitt oben) | Chroma, OpenAI-Embeddings, MarkItDown |
| `korpus_metadaten` | Metadaten aus Ablageort und Dokument | keine |
| `tools` | Hilfsfunktionen `days_until_appointment`, `format_task`, `report_risk_status`, `find_project_source`, `classify_request`, `assess_risk` | keine; ohne übergebene Daten wird der Steckbrief über `load_project_risks` oder `load_source_index` geladen |
| `evidence` | Zitatprüfung `check_citations`, Ablehnungsantwort `build_rejection_answer` mit den Texten `NO_CORPUS` und `NO_EVIDENCE` | keine |
| `schemas` | Pydantic-Modelle `CitationResult`, `EvidenceResult`, `DecisionResult`, `RiskResult`, `ActionItemResult`, `RequestTypeResult`, `QualityResult`, `PMOBriefingResult` | `pydantic` |
| `state` | TypedDict-Hierarchie von `PMOCoreState` bis `PMOFullState` | keine |
| `report` | `render_briefing` (Markdown-Darstellung), `export_approved_briefing` (Export nur nach Freigabe) | keine |

### data – Projektsteckbrief und Eval-Set

Der [Projektsteckbrief Kompass](https://github.com/ralf-42/Agenten/blob/main/02_daten/01_text/projekt_kompass_steckbrief.md) enthält einen vereinfachten Auszug aus dem Projektkorpus. Für die inhaltliche Prüfung bleiben die Originaldokumente maßgeblich.

#### Den passenden Helfer auswählen

| Aufgabe | Funktion in `pmo_assistent.data` | Rückgabe |
|---|---|---|
| Risiken verarbeiten | `load_project_risks()` | Liste mit einer Zeile pro Risiko |
| Rollen nachschlagen | `load_project_roles()` | Dictionary mit Namen und Rollen |
| Entscheidungen oder Risiken als Modellkontext verwenden | `load_decision_context()`, `load_risk_context()` | Jeweils ein Markdown-Abschnitt |
| Ein vollständiges Briefing vorbereiten | `load_briefing_context()` | Gesamter Steckbrief als Markdown |
| Die Oberfläche des PMO-Assistenten vorbereiten | `load_demo_data()` | Projektangaben, Abschnittstexte und Tabellen |
| Den Fundstellenindex für die Bibliothek laden | `load_source_index()` | Dictionary mit Stichwörtern und Dateinamen |

Die Helfer lesen den Steckbrief von GitHub oder mit `path` aus einer lokalen Datei. Für eine einzelne Fundstelle genügt `pmo_helpers.find_project_source(topic)`. Die Bibliothek lädt den Index bei Bedarf selbst.

```python
from pmo_assistent.data import load_project_risks
from pmo_assistent import tools as pmo_helpers

# Die Risikoliste enthält die Einträge selbst.
risks = load_project_risks()

# Die Suche nennt die Dokumente, in denen du R2 nachlesen kannst.
print(pmo_helpers.find_project_source('Risiko R2'))
```

#### . `load_eval_cases(ids=None, path=None)` 🆕
Lädt Testfälle aus dem gemeinsamen Eval-Set `02_daten/05_sonstiges/eval_pmo.json`. Evaluations-Notebooks verwenden so dieselben Fragen und Erwartungen, statt eigene Testfälle inline zu pflegen.

```python
from pmo_assistent.data import load_eval_cases

# Ausgewählte Fälle in der angegebenen Reihenfolge
test_cases = load_eval_cases(['q46', 'q47', 'e24'])
```

**Parameter:**
- `ids` (list[str], optional): Fall-IDs in der gewünschten Reihenfolge. Ohne Angabe: alle Fälle.
- `path` (str, optional): Lokaler Pfad statt GitHub, z. B. für Tests.

**Rückgabe:** Liste von Fall-Dicts mit `id`, `set` (`main`/`edge`), `typ`, `frage`, `erwartete_antwort_kurz`, `erwartete_quellen`, `erwartete_begriffe` und `ablehnung_erwartet`; optional `verbotene_quellen`, `beispielantwort` und `erwartetes_urteil`. Ein Eintrag in `erwartete_quellen` oder `erwartete_begriffe` ist ein Wert oder eine Liste gleichwertiger Alternativen. Fehlt eine angefragte ID im Eval-Set, löst die Funktion `ValueError` aus.

### tools – Hilfsfunktionen und das Importmuster `pmo_helpers`

Die Funktionen in `tools.py` sind gewöhnliches Python ohne LangChain. Die Beispiele verteilen sich auf mehrere Notebooks: `days_until_appointment`, `format_task` und `report_risk_status` in **KI-Agenten und Tool Use**, `find_project_source` in **LangChain Erste Agenten**, `classify_request` in **Prompt Engineering für Agenten** und `assess_risk` in **Multi-Tool Agents**. Die Notebooks importieren das Modul unter dem Namen `pmo_helpers` und machen daraus mit `@tool` ein Werkzeug.

[![Das Modell übergibt das Thema. Die Bibliothek lädt die Fundstellen bei Bedarf und sucht das erste passende Stichwort.](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/b3-pmo-helpers.png)](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/b3-pmo-helpers.png "Grafik in Originalgröße öffnen")

```python
from pmo_assistent import tools as pmo_helpers
from langchain_core.tools import tool

@tool
def find_project_source(topic: str) -> str:
    '''Prüft, ob zu einem Thema ein Projektdokument von Projekt Kompass vorliegt, und nennt die Fundstelle.'''
    return pmo_helpers.find_project_source(topic)
```

Das Muster hat drei Gründe:

- **Gleicher Name, sichtbare Herkunft:** Tool und Bibliotheksfunktion heißen gleich, das Präfix `pmo_helpers.` zeigt, dass der Aufruf in die Bibliothek geht. Ein direkter Import mit `from pmo_assistent.tools import find_project_source` würde vom gleichnamigen Tool überdeckt; das Tool riefe dann sich selbst auf und scheiterte.
- **Schmale Tool-Schnittstelle:** `@tool` übernimmt alle Parameter einer Funktion in das Tool-Schema. Direkt auf die Bibliotheksfunktion gesetzt, sähe das Modell auch `sources` und könnte eigene Fundstellen mitschicken. Die Hülle gibt nur `topic` frei und überlässt die Suche der Bibliothek.
- **Tool-Beschreibung im Notebook:** Der Docstring der Hülle ist die Tool-Beschreibung, nach der das Modell ein Tool auswählt. Er bleibt im Notebook sichtbar.

| Funktion | Zweck | Importiert in |
|---|---|---|
| `days_until_appointment(appointment, reference_date)` | Tage zwischen Stichtag und Termin (`TT.MM.JJJJ`) | LangChain Erste Agenten |
| `format_task(task, responsible, appointment)` | Aufgabe als Zeile mit Verantwortlichem und Termin | LangChain Erste Agenten |
| `report_risk_status(risk_id, status, risks=None)` | Statusmeldung zu einem Risiko der Risikoliste oder Fehlermeldung bei ungültiger Eingabe | LangChain Erste Agenten |
| `find_project_source(topic, sources=None)` | Fundstelle zu einem Thema aus der Fundstellen-Tabelle des Steckbriefs | LangChain Erste Agenten, Prompt Engineering für Agenten, Structured Output, Multi-Tool Agents und weitere |
| `classify_request(text)` | Briefing-Signale wie Entscheidung, Risiko oder Frist in einem Text | Multi-Tool Agents, Deep Agents, Prompts und Ausgabeformate und weitere |
| `assess_risk(question, has_sources)` | Risiko einer Antwort ohne ausreichende Quellen | Deep Agents |

Beim ersten Aufruf ohne `sources` lädt `find_project_source` die Fundstellen aus dem Projektsteckbrief. Weitere Aufrufe verwenden dieselbe Tabelle bis zum Neustart des Python-Kernels. Für Tests kannst du der Bibliotheksfunktion ein eigenes Dictionary übergeben. Die Suche liefert Dateinamen und öffnet keine PDFs.

`report_risk_status` prüft dagegen die Risiko-ID und den angegebenen Status und formuliert eine Meldung. Ohne `risks` lädt es die Risikoliste bei jedem Aufruf neu.

### evidence – Zitatprüfung

Das Notebook **RAG-Toolwahl** schreibt die Prüfung einmal vollständig aus; spätere Notebooks importieren sie.

`check_citations(result, documents)` prüft, ob jedes Zitat eines Befunds wörtlich in einer abgerufenen Quelle steht, und liefert `{'valid': bool, 'reason': str, 'checked': list[dict]}`. Die fachliche Schlussfolgerung bleibt Modellarbeit; geprüft wird nur, ob Quelle und Zitat belegbar sind. `build_rejection_answer(reason)` macht aus einem Ablehnungsgrund den Antworttext: `NO_CORPUS` („Nicht im Korpus.“), wenn keine Dokumente abgerufen wurden, sonst `NO_EVIDENCE`.

```python
from pmo_assistent.evidence import check_citations, build_rejection_answer

check = check_citations(result, documents)
finding = result.finding if check['valid'] else build_rejection_answer(check['reason'])
```

`NO_EVIDENCE` heißt nur, dass die abgerufenen Quellen nicht reichen, nicht, dass die Information im Korpus fehlt.

### schemas – Structured Output
{: #pmo-schemata }

Die Pydantic-Modelle werden mit `llm.with_structured_output(...)` verwendet. Sie tragen eine Kommentarzeile statt eines Docstrings, weil ein Docstring als Schemabeschreibung an das Modell geht. `CitationResult`, `DecisionResult`, `RiskResult` und `ActionItemResult` kommen erstmals in **Structured Output** vor, `QualityResult` in **LCEL vertiefen**, `EvidenceResult` in **RAG-Toolwahl** und `PMOBriefingResult` in der **Sequential Briefing Pipeline**.

Ein Briefing und eine Antwort auf eine einzelne Anfrage können dieselben Belege verwenden. Die Pfeile zeigen, dass sowohl `PMOBriefingResult` als auch `EvidenceResult` ihre Belege als Liste von `CitationResult` speichern.

[![Acht Pydantic-Modelle des PMO-Assistenten mit ihren Feldern und den Beziehungen zwischen den Modellen](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/pmo-schemata.png)](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/pmo-schemata.png "Pydantic-Schemata in Originalgröße öffnen")

### state – geschichtete State-Hierarchie
{: #pmo-state-hierarchie }

In `pmo_assistent.state` erbt jede weitere Stufe alle Felder der vorherigen. So hat `PMOEvidenceState` mit den beiden neuen Feldern `evidence` und `diagnostics` insgesamt elf Felder. Die Grafik zeigt auch, welcher Knoten die einzelnen Felder schreibt.

[![Fünf State-Klassen des PMO-Assistenten mit 4, 9, 11, 13 und 16 Feldern sowie den zuständigen Knoten](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/b1-langgraph-state-hierarchie.png)](https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/b1-langgraph-state-hierarchie.png "State-Hierarchie in Originalgröße öffnen")

| State | Aufgabe im Graphen | Zusätzliche Felder |
|---|---|---|
| `PMOCoreState` | Anfrage beantworten und Ablauf protokollieren | `query`, `context`, `answer`, `log` |
| `PMORoutingState` | Anfrage einordnen und Entwürfe prüfen | `request_type`, `draft`, `quality`, `feedback`, `attempts` |
| `PMOEvidenceState` | Belege und Prüfergebnisse festhalten | `evidence`, `diagnostics` |
| `PMOReviewState` | Freigabe und Begründung erfassen | `approval_status`, `approval_reason` |
| `PMOFullState` | Teilaufgaben koordinieren und Befunde zusammenführen | `findings`, `route`, `source_status` |

Der im Notebook **LangGraph · StateGraph und Routing** lokal definierte `BriefingState` steht außerhalb dieser Vererbungshierarchie.

### report – Briefing darstellen und exportieren

`render_briefing(briefing)` stellt ein Briefing (`PMOBriefingResult.model_dump()`) als Markdown dar; fehlende Werte erscheinen als `[offen]`. `export_approved_briefing(briefing, approval_status=..., approval_reason='', query='')` schreibt es als Markdown-Datei nach `EXPORT_VERZEICHNIS` (`/content/drive/MyDrive/Agenten/pmo_assistent/berichte`). Ohne `approval_status='approved'` bricht der Export mit `PermissionError` ab; ein nicht eingebundenes Google Drive führt zu `RuntimeError`.

### Grenzen und typische Fehler

- **Typischer Fehler:** Die Bibliotheksfunktion wird direkt importiert und das Tool erhält denselben Namen. Das Tool überdeckt die Funktion und ruft sich selbst auf. Abhilfe ist der Modulimport `tools as pmo_helpers`.
- **Typischer Fehler:** `@tool` direkt auf eine Funktion mit Datenparameter (`sources`, `risks`). Das Modell sieht den Parameter im Schema und kann Daten mitschicken.
- **Steckbrief statt Korpus:** Antworten aus dem Steckbrief sind ein vereinfachter Auszug. Belege mit Zitat liefert nur die Suche im PMO-Korpus.
- **Änderungen an der Bibliothek:** Colab installiert `genai_lib` und `pmo_assistent` in jeder Sitzung frisch von GitHub. Umbenennungen in `pmo_assistent` und die Notebooks, die sie verwenden, müssen deshalb gemeinsam gepusht werden.
- **Paketgrenze:** Ein neuer Baustein, der nur für das Fallbeispiel gebraucht wird, gehört nach `pmo_assistent`, nicht nach `genai_lib.utilities`. `genai_lib` importiert nie aus `pmo_assistent`; der Helfertest `test_genai_lib_helpers.py` prüft das.

---

## Best Practices

### . Environment-Setup in Notebooks
```python
from genai_lib.utilities import check_environment, setup_api_keys, install_packages

# . Environment checken
check_environment()

# . Pakete installieren
install_packages([
    'langchain',
    'langchain-openai',
    ('markitdown[all]', 'markitdown')
])

# . API-Keys setzen
setup_api_keys(["OPENAI_API_KEY"])
```

### . LangSmith Trace-Analyse
```python
import os
from genai_lib.utilities import show_trace

# Letzte Runs prüfen
show_trace(os.environ["LANGSMITH_PROJECT"])

# Step-Analyse für Debugging
show_trace(os.environ["LANGSMITH_PROJECT"], show_steps=True)
```

### . PMO-RAG-Kette
```python
from pmo_assistent.rag import (
    build_or_update_pmo_database,
    compare_corpus_with_index,
)

# Lokaler Test ohne Google Drive; aktualisiert nach geänderten Dokumenten oder geänderter Chunk-Größe
vectorstore = build_or_update_pmo_database(
    "./files", persist_directory="./chroma_pmo_local", chunk_size=1200, chunk_overlap=200
)

# Prüfen, ob alle Korpusdateien indexiert sind
print(compare_corpus_with_index(vectorstore, "./files"))
```

---

## Troubleshooting

### Installation schlägt fehl

Prüfe, ob `uv` verfügbar ist oder nutze den `pip`-Befehl aus dem Quickstart. In Colab muss die Installation vor Imports aus `genai_lib` erfolgen.

### API-Key wird nicht gefunden

Lege den Key in Google Colab Secrets an und rufe `setup_api_keys([...], create_globals=False)` erneut aus.

### Modellrolle liefert unerwartetes Modell

Prüfe die Rollen-Konfiguration in `model_config.py` und ob lokale Overrides oder Umgebungsvariablen gesetzt sind.

---

## Erweiterungen / Fortgeschrittene Themen

### Abhängigkeiten

### Kern-Abhängigkeiten
```text
# LangChain Stack
langchain>=1.7.1
langchain-core>=1.9.6
langchain-openai>=1.8.11
langchain-text-splitters>=1.2.0
langchain-chroma>=1.2.0
langchain-ollama>=1.2.0

# Dokumente laden (pmo_assistent.rag)
pypdf>=7.4.2
markitdown[all]>=0.1.10

# LangGraph Stack
langgraph>=1.3.5
langgraph-checkpoint>=4.4.1
langgraph-checkpoint-sqlite>=3.2.0
langgraph-prebuilt>=1.2.0
langgraph-sdk>=0.4.17

# LangSmith
langsmith>=0.18.2

# Agent Harness
deepagents>=0.7.55

# OpenAI
openai>=3.74.1

# Vektordatenbank
chromadb>=1.5.9

# Pillow-Pin (Colab-Basisimage, wird u.a. von Gradio importiert)
pillow>=11.0.0,<12.0.0

# Utilities
requests>=2.34.2

# Notebook-Tooling
nbformat>=5.11.1
```

Maßgeblich ist immer `04_modul/requirements.txt` im Repository; die Liste hier ist eine Abschrift mit Stand Dezember 2026.

---

### model_config.py - Rollenbasierte Modell-Konfiguration

### Überblick

> [!NOTE] model_config.py auf einen Blick<br>
> Das `model_config`-Modul definiert Modell-IDs als benannte Konstanten nach Rolle. Die Instanziierung (Erzeugung des konkreten Modell-Objekts) erfolgt im Notebook mit `init_chat_model()`, sodass API-Keys bereits gesetzt sind.

```python
from genai_lib.model_config import BASELINE, WORKER, JUDGE, FRONTIER
```

### Konstanten

| Konstante | Typischer Einsatz |
|-----------|------------------|
| `BASELINE` | Grundlagen, günstige Demos, kurze Modellaufrufe |
| `ROUTER` | Einfache Routing- und Auswahlentscheidungen |
| `WORKER` | RAG-Synthese, strukturierte Ausgaben, Tool-Agenten |
| `CODING` | Begrenzte Code-Generierung und Refactorings |
| `JUDGE` | Evaluation, Bewertung, LLM-as-Judge |
| `PLANNER` | Aufgabenzerlegung, Supervisor-Logik, Agentic RAG |
| `WORKER_PREMIUM` | Komplexe RAG, finale Reports |
| `FRONTIER` | Schwierigste Coding-, Judge- und Agenten-Aufgaben |
| `IMAGE_GENERATION` | Bildgenerierung |
| `TRANSCRIPTION` | Datei-Audiotranskription |
| `TRANSCRIPTION_SEGMENTS` | veraltet, gleich `TRANSCRIPTION`; bleibt nur für bestehende Importlisten |
| `EMBEDDINGS` | Retrieval, Chunk-Suche, Vektorindizes |

Welches Modell hinter einer Rolle steht, nennt [Modellauswahl]({{ '/03-entwicklung/modelle-zugang/modellauswahl.html' | relative_url }}).

GPT-6-Modelle mit Tool-Aufrufen werden mit `langchain-openai` ab Version 1.7.2 über die Responses API geroutet. Segment- und Wortzeitstempel werden im Kurs nicht mehr verwendet; `TRANSCRIPTION_SEGMENTS` zeigt deshalb auf dasselbe Modell wie `TRANSCRIPTION`.


### Verwendung

```python
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE, WORKER, JUDGE, FRONTIER

# Demo / Grundlagen
llm = init_chat_model(BASELINE)

# RAG-Synthese
worker_llm = init_chat_model(WORKER)

# Evaluation
judge_llm = init_chat_model(JUDGE)

# Frontier-Aufgaben
frontier_llm = init_chat_model(FRONTIER)
```

> [!DANGER] Modellrollen ohne temperature<br>
> Die aktuellen Modellzuordnungen für `BASELINE`, `WORKER`, `JUDGE`, `PLANNER`, `ROUTER`, `CODING`, `WORKER_PREMIUM` und `FRONTIER` stehen in `genai_lib.model_config`. Gemäß Kursstandard wird `temperature` für diese Rollen nicht gesetzt. Das gilt nicht automatisch für Medienmodelle wie `IMAGE_GENERATION` oder `TRANSCRIPTION`.

---

## Zusammenfassung

`genai_lib` ist die gemeinsame technische Basis für Kurs-Notebooks im Agenten-Projekt. Für Einsteiger sind zuerst Installation, Environment-Check und API-Key-Setup wichtig; danach folgen die Modellrollen. Das Nachbarpaket `pmo_assistent` enthält das Fallbeispiel: die PMO-RAG-Kette, Projektdaten sowie Schemas, States und Prüfregeln, die über alle Notebooks gleich bleiben.

---

## Lizenz

MIT License - Copyright (c) 2025 Ralf

Die Module stehen unter der MIT-Lizenz und können frei für eigene Projekte verwendet werden.



## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [LangChain Best Practices](langchain/langchain-best-practices.html) | Welche LangChain-Muster und Projektkonventionen gelten? |
| [Modell-Auswahl Guide](../03-entwicklung/modelle-zugang/modellauswahl.html) | Welche Modellrolle passt zu welchem Beispiel? |

---

**Version:** 3.8<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.



### Gemeinsames PMO-Chunking

Die Standardwerte sind `DEFAULT_CHUNK_SIZE = 1200` und `DEFAULT_CHUNK_OVERLAP = 200` (Zeichen). Der Aufbau der gemeinsamen PMO-Datenbank in RAG Grundlagen verwendet diese zentralen Werte, die Folgemodule öffnen dieselbe Collection; RAG Grundlagen zeigt das Chunking vorher zusätzlich in einer eigenen lokalen Lern-Collection. Alte Collections werden über eine Signatur aus Quellpfaden, Dateiinhalten, Katalog, Chunk-Konfiguration und Embedding-Modell erkannt und beim nächsten Indexaufruf neu aufgebaut. Jeder Chunk speichert die erwartete Gesamtzahl. Ein abgebrochener Aufbau wird beim nächsten Indexaufruf wiederholt. Der Anforderungskatalog mit Prüffallvorgaben wird nicht indexiert; bekannte Kursanhänge werden aus den abgeleiteten Dokumenten entfernt. Originaldateien bleiben erhalten.

`format_retrieval_context(docs, max_chars=None)` übernimmt vollständige Chunks. Ein optionales Zeichenlimit wird nur bei tatsächlicher Kürzung markiert. Größere Chunks sind ein begründeter Startwert für den PMO-Korpus, kein universell optimaler Wert. Die Qualität ist mit positiven, negativen und zeitabhängigen Korpusfragen zu prüfen.

Die Wiederverwendung des PMO-Index prüft zusätzlich seine gespeicherten Texte auf bekannte Kursanhänge und das alte Briefing-Agenten-Label. Solche Reste erzwingen auch bei passender Indexsignatur einen Neuaufbau. Unbereinigte neu geladene Chunks ersetzen den vorhandenen Index nicht.
