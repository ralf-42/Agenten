# Agent-Systeme mit LangChain, LangGraph & LangSmith

<table>
  <tr>
    <td><a href="./04_modul/requirements.txt"><img src="https://img.shields.io/badge/LangGraph-Workflows-brightgreen" alt="LangGraph für Workflows"></a></td>
    <td><a href="https://smith.langchain.com"><img src="https://img.shields.io/badge/LangSmith-Tracing-blue" alt="LangSmith für Tracing"></a></td>
    <td><a href="./docs/04-frameworks/deepagents/index.md"><img src="https://img.shields.io/badge/DeepAgents-Harness-brightgreen" alt="DeepAgents-Harness"></a></td>
    <td><a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License MIT"></a></td>
  </tr>
</table>

Ein deutschsprachiger, praxisorientierter Kurs zu **Agenten-Systemen** mit Fokus auf LangChain, LangGraph, LangSmith und agentenbasierte KI-Architekturen.

**Leitprofil:** Vom KI-Feature zum kontrollierten Arbeitssystem — Tools, State, Entscheidungen, Freigabe und Evaluation. Der Kurs baut auf GenAI-Grundlagen auf, geht aber über einzelne KI-Features hinaus: Es entsteht ein System, das **plant** (Routing, State, Tool-Auswahl, Supervisor), **handelt** (Tool-Use, RAG als Evidence Tool, Workflows) und **geprüft wird** (Human-in-the-Loop, Security, Evaluation).

Der durchgehende Anwendungsfall ist ein **PMO-Assistent**, den die Teilnehmenden schrittweise entwickeln. Die fiktive Projektleiterin Mara Vogt nutzt ihn für Meeting-Vorbereitung, Aufgabenverfolgung und Statusreporting. Das System durchsucht einen Projektkorpus aus Protokollen, Entscheidungen, Risiken und Aufgaben, belegt Antworten mit Quellen, macht Unsicherheit sichtbar und hält kritische Ausgaben zur menschlichen Prüfung an. Tool Use, Structured Output, RAG als Evidence Tool, Evaluation und Multi-Agent-Patterns werden dadurch nicht als Einzeltechniken, sondern als Bausteine desselben kontrollierten Arbeitssystems erarbeitet.

## 🚀 Kursordner einrichten

**[→ Kursordner in Google Drive einrichten (Colab)](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M90_Kursordner_einrichten.ipynb)**

Das Notebook legt alle Kursdateien im eigenen Google Drive ab, ohne Herunterladen und Entpacken. Die [Anleitung](https://ralf-42.github.io/Agenten/01-einstieg/kursordner-einrichten.html) zeigt jeden Schritt.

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
├── 01_notebook/    # Jupyter Notebooks (KI-Agenten und Tool Use bis DeepAgents-Harness)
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
- **Deep Agents** begleiten den Kurs ab Mittwoch mit Recherche, Skills und menschlicher Freigabe. M44 und M45 vertiefen die Anwendung.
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

Der gemeinsame Kursweg führt von M01 bis M17. Im Abschlussprojekt erstellt der PMO-Assistent ein Briefing zu Budget, Forecast und Entscheidung D2. Die Gruppe prüft die Belege und testet Ablehnung und Freigabe vor dem Markdown-Export.

| Tag | Grundlagen | Schwerpunkt | Ergebnis |
|---|---|---|---|
| Montag | M01–M03 | Werkzeuge, erster Agent und Prompts | Ein eigenes Werkzeug aufrufen und das Ergebnis im Trace erklären. |
| Dienstag | M04–M08 | Schemas, mehrere Werkzeuge, erster Graph und Routing | Ein Briefing strukturieren und die Zustandsänderung im Graphen zeigen. |
| Mittwoch | M09–M13 | Checkpoints, Freigabe, erster Deep Agent und Suchindex | Einen Lauf pausieren und die Delegation an einen lesenden Subagenten prüfen. |
| Donnerstag | M14–M16 | Recherche, manipulierte Quellen, Evaluation und Supervisor | Eine Antwort am Beleg prüfen, eine manipulierte Quelle aussperren und zwei Architekturen vergleichen. |
| Freitag | M17 | Skill, Belegprüfung, Freigabe und Transfer | Einen falschen Beleg sperren, einen Export ablehnen und nach Freigabe ausführen. |

M20–M33 bieten Aufbauaufgaben, M40–M45 vertiefen einzelne Themen. M29 besteht aus zwei eigenständigen Notebooks. M80 zeigt die Oberfläche des PMO-Assistenten. M90–M93 helfen bei der Einrichtung und bei LangSmith.

**M46 · PMO-Assistent live mit Deep Agents** ist für die Zeit nach dem Pilotkurs reserviert. M18 und M19 bleiben frei.

[Alle Notebooks mit Colab-Links](01_notebook/README.md) · [Kursüberblick](https://ralf-42.github.io/Agenten/01-einstieg/kursueberblick.html)

## Übergang von der bisherigen Nummerierung

Die linke Spalte nennt die frühere Nummer. Bei geteilten Modulen steht der Grundlagenanteil zuerst.

| Bisher | Jetzt | Thema |
|---|---|---|
| M01–M02, M07 | unverändert | Einstieg, erste Agenten und LangGraph |
| M03, M04 | M03, M04 und M20 | Prompts und strukturierte Ausgaben |
| M05 | M05 und M21 | Mehrere Werkzeuge und Fehlerbehandlung |
| M06 | M06 und M40 | LCEL |
| M08 und M09 | M08 | StateGraph und Routing |
| M10 | M09 und M22 | Tool-Loop lesen und selbst bauen |
| M11 | M13 und M24 | RAG und Optimierung |
| M12 | M14 und M26 | Toolwahl und Tests |
| M13 | M15 und M26 | Evaluation |
| M14 | M10 und M23 | Threads und persistenter Speicher |
| M15 | M11 und M32 | Freigabe und Überarbeitung |
| M16 | M28 | Sequenzielle Pipeline |
| M17 | M16 und M29 Teil 2 | Supervisor und Delegation |
| M18 | M29 Teil 1 und 2, Abschlussfall in M17 | Reflection, Parallelisierung und Hierarchie |
| M19 | M25 | Nachrecherche |
| M20 | M30 | Agent Security |
| M21 | M26 | Evaluation und Tests |
| M22 | M31 | Routing und Kosten |
| M23 | M24 | RAG-Pipeline |
| M24, M25, M26 | M41, M42, M43 | Gradio, MCP-Server und Compliance |
| M27 | M27 | Learning Loop |
| M40 | M80 | PMO-Mockup |
| M50 | M12, M14 und M31 | Harness, Recherche und Kostenhinweis |
| M51 | M17 und M44 | Skill mit Freigabe und manuelle Prüfung |
| M52, M53 | M44, M45 | Multi-Skill, Backends und Sandbox |
| M90–M92 | M91–M93 | Hilfsnotebooks |
| neu | M90 | Kursordner in Google Drive einrichten |
| neu | M33 | MCP-Werkzeuge einbinden |

## 🔑 Voraussetzungen

- Python 3.11+ (Klassen, Decorators, Type Hints sicher beherrschen)
- Google Colab Account (primär) oder lokale Jupyter-Installation
- OpenAI API Key (ca. 5 EUR für gesamten Kurs)
- LangSmith Account (kostenlos, für Tracing/Debugging)

## 📦 Installation

Das `genai_lib` Modul kann direkt aus diesem Repository installiert werden:

```bash
# Mit pip
pip install git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul

# Mit uv (empfohlen für Google Colab)
uv pip install --system git+https://github.com/ralf-42/Agenten.git#subdirectory=04_modul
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

Im [Abschlussprojekt M17](01_notebook/M17_DeepAgents_Skill_PMO_Assistent.ipynb) prüft die Gruppe die Quellen und entscheidet über den Export.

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
