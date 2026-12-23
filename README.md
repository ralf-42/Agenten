# Agent-Systeme mit LangChain, LangGraph & LangSmith

<table>
  <tr>
    <td><a href="./04_modul/requirements.txt"><img src="https://img.shields.io/badge/LangGraph-Workflows-brightgreen" alt="LangGraph für Workflows"></a></td>
    <td><a href="https://smith.langchain.com"><img src="https://img.shields.io/badge/LangSmith-Tracing-blue" alt="LangSmith für Tracing"></a></td>
    <td><a href="./docs/04-frameworks/einsteiger-deepagents.md"><img src="https://img.shields.io/badge/DeepAgents-Vertiefung-brightgreen" alt="DeepAgents-Vertiefung"></a></td>
    <td><a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License MIT"></a></td>
  </tr>
</table>

Ein deutschsprachiger, praxisorientierter Kurs zu **Agenten-Systemen** mit Fokus auf LangChain, LangGraph, LangSmith und agentenbasierte KI-Architekturen.

**Leitprofil:** Vom KI-Feature zum kontrollierten Arbeitssystem — Tools, State, Entscheidungen, Freigabe und Evaluation. Der Kurs baut auf GenAI-Grundlagen auf, geht aber über einzelne KI-Features hinaus: Es entsteht ein System, das **plant** (Routing, State, Tool-Auswahl, Supervisor), **handelt** (Tool-Use, RAG als Evidence Tool, Workflows) und **geprüft wird** (Human-in-the-Loop, Security, Evaluation).

Der durchgehende Anwendungsfall ist ein **PMO-Assistent**, den die Teilnehmenden schrittweise entwickeln. Die fiktive Projektleiterin Mara Vogt nutzt ihn für Meeting-Vorbereitung, Aufgabenverfolgung und Statusreporting. Das System durchsucht einen Projektkorpus aus Protokollen, Entscheidungen, Risiken und Aufgaben, belegt Antworten mit Quellen, macht Unsicherheit sichtbar und hält kritische Ausgaben zur menschlichen Prüfung an. Tool Use, Structured Output, RAG als Evidence Tool, Evaluation und Multi-Agent-Patterns werden dadurch nicht als Einzeltechniken, sondern als Bausteine desselben kontrollierten Arbeitssystems erarbeitet.

## 🌐 Kurs-Website

**[→ Agenten Kurs-Website (GitHub Pages)](https://ralf-42.github.io/Agenten/)**

Die Kursdokumentation mit Konzepten, Frameworks-Guides und Ressourcen zu Multi-Agent-Systemen ist als interaktive Website verfügbar.

## 🎯 Zielgruppe

Teilnehmer mit **soliden Python-Kenntnissen** und ersten **AI/API-Basics**.

**Konkrete Voraussetzungen:**
- Python: Klassen, Decorators, Type Hints, try/except, Grundverständnis von async/await
- AI/API-Basics: Was ist ein LLM, Token, Kontextfenster; API-Aufrufprinzip (Key, Request, Response)
- Arbeitsumgebung: Erfahrung mit Jupyter/Colab (Notebooks ausführen, Runtime neu starten)


## 📁 Projektstruktur

```
Agenten/
├── 00_admin/       # Kursorganisation und Planung
├── 01_notebook/    # Jupyter Notebooks (KI-Agenten und Tool Use bis DeepAgents-Vertiefung)
├── 02_daten/       # Datasets (Text, Bild, Audio, Video)
├── 03_skript/      # Kursfolien & Intro-Präsentation
├── 04_modul/       # Python-Module (genai_lib)
├── 05_prompt/      # Prompt-Templates (Markdown-Format)
├── 06_skill/       # Agent Skills (compliance, pmo-briefing, dokumentenrecherche)
├── 07_image/       # Bilder und Visualisierungen
├── 08_podcast/     # Audio und Podcasts
├── 09_courses/     # Ergänzende Kursmaterialien
├── 10_certification/ # Materialien zur Zertifizierung
├── output/         # Erzeugte Ausgaben
└── docs/           # GitHub-Pages-Dokumentation, Lernpfad, Ressourcen
```

## 🛠️ Technologie-Stack

Die Mindestversionen der Python-Pakete stehen in den [Installationsanforderungen](./04_modul/requirements.txt).

### Kernframeworks

- **LangChain** – Orchestrierung, Chains, Agenten und RAG
- **LangGraph** – zustandsbasierte Workflows und Multi-Agent-Systeme
- **LangSmith** – Tracing, Debugging und Evaluation
- **OpenAI API** – Modellaufrufe und Embeddings

### Spezialisierte Tools

- **ChromaDB** – Vektordatenbank für RAG-Systeme
- **DeepAgents** – Framework für die optionale Vertiefungsreihe M50–M53 zu Planung, Dateisystem, Sub-Agenten und Skills. Die Installation von `genai_lib` schließt DeepAgents ein.
- **MCP / langchain-mcp-adapters** - lokale Tool-Server in MCP Local
- **genai_lib** (eigene Module in `04_modul/genai_lib/`) - Projektspezifische Utilities
  - `utilities.py` - `mprint()`, `mermaid()`, `setup_api_keys()`, `check_environment()`, `show_trace()`
  - `model_config.py` - Rollenbasierte Modell-Konstanten (`BASELINE`, `ROUTER`, `WORKER`, `CODING`, `JUDGE`, `PLANNER`, `WORKER_PREMIUM`, `FRONTIER`, `EMBEDDINGS`, `IMAGE_GENERATION`, `TRANSCRIPTION`, `TRANSCRIPTION_SEGMENTS`)

### Modell-Auswahl

Die Notebooks wählen das Modell über seine Rolle im Workflow. Die aktuelle Zuordnung steht in [`model_config.py`](./04_modul/genai_lib/model_config.py).

| Rolle | Einsatz |
|---|---|
| `BASELINE` | Konzepte in einfachen Beispielen demonstrieren |
| `ROUTER` | Den nächsten Verarbeitungsschritt auswählen |
| `WORKER` | Rechercheergebnisse zusammenführen und strukturierte Antworten erstellen |
| `CODING` | Code für abgegrenzte Aufgaben erzeugen oder überarbeiten |
| `JUDGE` | Ergebnisse bewerten und Freigabeentscheidungen treffen |
| `PLANNER` | Aufgaben zerlegen und Rechercheschritte planen |
| `WORKER_PREMIUM` | Komplexe Rechercheergebnisse zu Abschlussberichten verdichten |
| `FRONTIER` | Besonders anspruchsvolle Aufgaben bearbeiten |
| `EMBEDDINGS` | Texte für die semantische Suche als Vektoren darstellen |
| `IMAGE_GENERATION` | Bilder erzeugen |
| `TRANSCRIPTION` | Audiodateien transkribieren |
| `TRANSCRIPTION_SEGMENTS` | Transkripte mit Zeitstempeln pro Segment erstellen |


## 📚 Kursmodule

### Kursweg und Verbindlichkeit

Der Kurs unterscheidet die Notebook-Stufe vom Anspruch einzelner Aufgaben. In den Kern-Notebooks sind die Grundlagenaufgaben das gemeinsame Mindestziel. Aufbau- und Vertiefungsaufgaben sind Wahlangebote; ab Tag 3 wird nach Checkpoints differenziert. Die vollständige Bearbeitung aller Notebook-Zellen ist keine Voraussetzung für die gemeinsamen Kursziele.

| Stufe | Modul-IDs | Einsatz |
| --- | --- | --- |
| **Grundlagen / Kern** | M01–M18 | Gemeinsame Mindestlernziele für alle Teilnehmenden. |
| **Aufbau** | M19–M23 und M27 | Optionale Erweiterungen im Kurs, wenn die Grundlagenziele erreicht sind und Zeit bleibt. |
| **Vertiefung** | M24–M26 und M50–M53 | Optionale Impulse, Wahlaufgaben oder Nachbereitung. M50 ist der Einstieg in das Vertiefungsthema DeepAgents. |

**Begleitnotebook zum Leitprojekt:** [M40 · PMO-Assistent in Gradio](01_notebook/M40_pmo_mockup.ipynb). Sechs Arbeitsbereiche als Demo erkunden und einzelne Bereiche mit eigenem Code verbinden. [Online-Mockup ansehen](https://ralf-42.github.io/Agenten/visualisierungen/pmo_assistent/).

Die Modul-IDs verweisen auf die Notebook-Dateien. Details stehen in der [Notebook-Übersicht](./01_notebook/README.md); Tagesablauf und optionale Module sind im [Kursplan](./docs/01-einstieg/kursueberblick.md) beschrieben.

### Block 1: Agenten-Grundlagen
| Nr. | Modul | Thema                             | Beschreibung                                                    |
| ---: | ----- | --------------------------------- | --------------------------------------------------------------- |
| 1 | KI-Agenten und Tool Use   | Kurs-Intro, Was sind KI-Agenten? & Tool Use | Setup, Agent-Definition, ReAct/TAO-Prinzip, Agent-Typen, Python-Werkzeuge mit Typen, Docstrings und Fehlerbehandlung (noch ohne Modellaufruf) |
| 2 | LangChain Erste Agenten   | Erste Agenten mit LangChain       | create_agent(), Deprecated Patterns (EINMALIG)                  |

### Block 2: Strukturierte Agenten
| Nr. | Modul | Thema                             | Beschreibung                                                    |
| ---: | ----- | --------------------------------- | --------------------------------------------------------------- |
| 3 | Prompt Engineering für Agenten   | Prompt Engineering                | ChatPromptTemplate, System/Human Messages                       |
| 4 | Structured Output   | Structured Output                 | Pydantic, with_structured_output(), Paper-Signale               |
| 5 | Multi-Tool-Agents   | Multi-Tool Agents                 | Agent mit 3-4 Tools, Error Handling, Debugging                  |
| 6 | LCEL Chains   | LCEL Chains (Brücke → LangGraph)  | Pipe-Operator, Runnable Interface, Wann reicht LCEL nicht mehr? |

### Block 3: Kontrollierte Workflows
| Nr. | Modul | Thema | Beschreibung |
| ---: |-------|-------|-------------|
| 7 | Warum LangGraph | Warum LangGraph? | Limitierungen von create_agent(), State Machines |
| 8 | StateGraph Basics | StateGraph Basics | State, Nodes, Edges, compile() |
| 9 | Conditional Routing | Conditional Routing & Qualitäts-Gate | Routing-Funktionen, Security-Basics integriert |
| 10 | Tool Loop | Tool-Loop | Tool-Loop, Tool-Steuerung im Graph |

### Block 4: Wissensbasierte Agenten
| Nr. | Modul | Thema | Beschreibung |
| ---: |-------|-------|-------------|
| 11 | RAG Grundlagen | RAG-Konzepte, ChromaDB & RAG-Chain | RAG-Architektur, Vektoren, Token-Limits, Chunking, Embedding, Vektordatenbank, Retriever, LCEL-Chain |
| 12 | RAG-Toolwahl | RAG-Agent | RAG als Tool, Agent entscheidet wann RAG |
| 13 | LangSmith Evaluations Basics | LangSmith Evaluations Basics | Eval-Dataset, Quellen-Treffer, Out-of-Corpus-Checks |

### Block 5: Kontrollierte Zusammenarbeit

| Nr. | Modul | Thema | Beschreibung |
| ---: |-------|-------|-------------|
| 14 | Sessions, Checkpointing und Memory | Sessions, Checkpointing & Memory | Thread-ID, State, InMemorySaver/SQLite, Kurzzeit-, semantisches und Per-User-Memory |
| 15 | Human in the Loop | Human-in-the-Loop | interrupt(), Review und Freigabe vor finaler Research-Antwort |
| 16 | Sequential Briefing Pipeline | Sequenzielle Pipeline für ein PMO-Briefing | Feste Abfolge aus Recherche, Schreiben und Beleg-Gate, Fundstellen und Prüfstatus |
| 17 | Supervisor Pattern | Vom Einzelagenten zur Delegation – Supervisor Pattern | Worker nach Fragetyp, Iterationsschutz, modellgesteuerte Delegation mit Schrittbudget |
| 18 | Reflection, Parallel, Hierarchy | Parallel recherchieren und Entwürfe überarbeiten | Reflection mit Kritiker und Limit, parallele Recherche mit Synthese, optional Teams als Subgraphen |

Sessions, Checkpointing und Memory sind in einem gemeinsamen Notebook zusammengeführt.

### Block 6: Qualität und Betriebsvorbereitung

| Nr. | Modul | Thema | Beschreibung |
| ---: |-------|-------|-------------|
| 19 | RAG-Nachrecherche | Agentic RAG | Retrieval-Budget, Grounding und Out-of-Corpus-Stopp |
| 20 | Agent Security Best Practices | Agent Security & Best Practices | Prompt Injection, Tool-Gating, Audit-Log und PII-Redaktion |
| 21 | Agent Evaluation und Testing | Agent Evaluation & Testing | Reproduzierbare Evaluation, Regression und RAGAS-Live-Lauf |
| 22 | Model Routing und Cost Control | Model Routing & Cost Control | Fallback, Circuit Breaker, Token-/Kostenkontrolle und Budget Gate |
| 27 | Learning Loop und Agentenverbesserung | Optionaler Aufbau nach Evaluation | Arbeitsregeln aus Antwortfehlern ableiten, testen und in einem Lernprotokoll auf Drive für spätere Läufe sichern |

### Block 7: Integration und Produktion

| Nr. | Modul | Thema | Beschreibung |
| ---: |-------|-------|-------------|
| 23 | Advanced RAG Pipeline Patterns | Advanced RAG – Pipeline-Patterns | Self-RAG, Reranking, Multi-Vector und CRAG |
| 24 | Gradio UI für Agenten | Gradio UI für Agenten | ChatInterface, Blocks, Streaming und HITL-UI |
| 25 | MCP Local | MCP Local | Lokale MCP-Server und standardisierte Tool-Integration |
| 26 | Agent Skill Compliance | Compliance-Prüfung mit einem Skill | Der Skill bündelt `SKILL.md`, Referenzen und Skripte. Der Gate-Agent (`JUDGE`) entscheidet über Freigabe, Ablehnung oder Eskalation. Die Writer-Chain (`WORKER`) formuliert die Ausgabe. |
| 50 | DeepAgents Harness | DeepAgents: Autonomes Harness-Pattern | Planning, Tools und Sub-Agent Spawning |
| 51 | DeepAgents Skill PMO-Assistent | DeepAgents Skill: PMO-Briefing | PMO-Briefing als Skill für den PMO-Assistenten |
| 52 | DeepAgent Multi-Skill | DeepAgent Multi-Skill | Native Skills-API, Progressive Disclosure und Multi-Skill-Routing |
| 53 | DeepAgents Vertiefung | DeepAgents: Parameter, Sandbox & Einordnung | Weitere Parameter, Sandbox-Backends und Vergleich zu LangGraph |

**DeepAgents-Lernpfad:** M50 Harness → M51 PMO-Skill → M52 Multi-Skill → M53 optionale Vertiefung.

## 🔑 Voraussetzungen

- Python 3.11+ (Klassen, Decorators, Type Hints sicher beherrschen)
- Google Colab Account (primär) oder lokale Jupyter-Installation
- OpenAI API Key (ca. 5 EUR für gesamten Kurs)
- LangSmith Account (kostenlos, für Tracing/Debugging)

## 📦 Installation

Das `genai_lib` Modul kann direkt aus diesem Repository installiert werden:

```bash
# Mit pip
pip install git+https://github.com/ralf-42/Agenten.git@v5.0.1#subdirectory=04_modul

# Mit uv (empfohlen für Google Colab)
uv pip install --system git+https://github.com/ralf-42/Agenten.git@v5.0.1#subdirectory=04_modul
```

## 💡 Nutzung

Alle Notebooks sind eigenständig lauffähig und für Google Colab optimiert. Das `genai_lib` Utility-Paket übernimmt das automatische Setup der Umgebung.

## 🎓 Projektziel

Am Ende steht ein eigener **PMO-Assistent** als Capstone-Variante. Der Bauplan bleibt gleich, der Korpus oder die Persona kann variieren:

- PDF-Korpus reproduzierbar laden
- semantische Suche mit ChromaDB nutzen
- Antworten mit Quellen und Sicherheitshinweis strukturieren
- Out-of-Corpus-Fragen klar abgrenzen
- Human-in-the-Loop für kritische Ausgaben einsetzen
- optional Supervisor- und Worker-Rollen ergänzen

Wie diese Bausteine zusammenspielen, zeigt das Abschlusskapitel „PMO-Assistent v1.0 im Zusammenspiel“ in [M18](./01_notebook/M18_Reflection_Parallel_Hierarchy.ipynb).

## 📖 Dokumentation

- **Kurs-Website:** [https://ralf-42.github.io/Agenten/](https://ralf-42.github.io/Agenten/)
- **Agent Lab:** [https://ralf-42.github.io/Agenten/visualisierungen/agent_patterns_lab/](https://ralf-42.github.io/Agenten/visualisierungen/agent_patterns_lab/) – Interaktive Browser-Demo zu Agenten-Architekturen, Harness, Loop Engineering, Evaluation und State/Checkpoints

## ⚖️ Lizenzen

Der **Quellcode** steht unter der [MIT License](./LICENSE).       
Die **Kursmaterialien** (z. B. Folien, Texte, Grafiken) sind unter der [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) veröffentlicht.     

Die ausführliche Lizenzzuordnung für die Kurs-Website steht unter [Rechtliches → Lizenzen](./docs/11-rechtliches/lizenzen.md).

© 2025–2026 Ralf-42     

> [!NOTE]
> **Hinweis zur Entstehung:** Bei der Erstellung dieser Unterlagen wurden KI-Werkzeuge unterstützend eingesetzt, unter anderem für Recherche, Strukturierung, Formulierung und einzelne Medien. Die Inhalte wurden anschließend fachlich geprüft, eingeordnet und redaktionell überarbeitet.


---

**Stand:** Dezember 2026     
**Version:** 5.7     
