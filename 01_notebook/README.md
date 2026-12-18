# Jupyter Notebooks – Agenten Kurs

## Modulstruktur

Dieses Verzeichnis enthält aktuell **31 reguläre Kursmodule**: M01–M27 und M50–M53. Dazu kommen zwei Hilfsnotebooks.

**Begleitnotebook zum Leitprojekt:** [M40 · PMO-Assistent in Gradio](M40_pmo_mockup.ipynb). Sechs Arbeitsbereiche als Demo erkunden und einzelne Bereiche mit eigenem Code verbinden. [Online-Mockup ansehen](https://ralf-42.github.io/Agenten/visualisierungen/pmo_assistent/).

Der Kursweg gliedert sich in Grundlagen/Grundlagen (M01–M18), Aufbau (M19–M23 und M27) und Vertiefung (M24–M26 sowie M50–M53). Die Datei-IDs M50–M53 kennzeichnen eine optionale Vertiefungsreihe und setzen die Nummerierung M01–M27 nicht fort.

**Verbindlichkeit:** Alle Teilnehmenden arbeiten auf die gemeinsamen Mindestlernziele der Grundlagenmodule hin. In den Grundlagen-Notebooks sind die Grundlagenaufgaben verbindlich; Aufbau- und Vertiefungsaufgaben sind Wahlangebote. Ab Tag 3 wird nach Checkpoints differenziert. Die vollständige Bearbeitung aller Notebook-Zellen ist nicht Voraussetzung für das Grundlagenziel.

> **Kursplan-Referenz:** Kursplan v5.0 – `../00_admin/Kursplan_KI-Agenten_5-Tage_v5.0.md`

---

## Snippet-Sammlung

| Datei | Inhalt | Einsatz |
|---|---|---|
| `A00_snippets_agenten.ipynb` | Copy/Paste-Bausteine für LangChain, LangGraph, Checkpointing, HITL, Multi-Agent-Patterns und LangSmith | Referenz für Übungen und eigene Varianten |



---

Der rote Faden der Grundlagen-, Aufbau- und Vertiefungsmodule ist ein **PMO-Assistent** (Meeting-Vorbereitung, Dokumentenaufbereitung, Aufgabenverfolgung, quellengebundene Briefings und Statusübersichten). Die vorhandenen Module bauen vom ersten Agentenverständnis bis zu RAG, Sessions, Memory, Multi-Agent-Patterns, Security, Evaluation, Routing, Kostenkontrolle, Skills und Deployment auf dasselbe Zielsystem hin.

## Phase  1 – Konzepte & erste Agenten

| Nr. | Modul | Motto | Datei | Inhalt | Prio |
| ---: |-------|-------|-------|--------|------|
| 1 | KI-Agenten und Tool Use | *Klare Eingaben, erkennbare Fehler.* | `M01_KI_Agenten_und_Tool_Use.ipynb` | Agentenbegriff, PMO-Zielbild, ReAct/TAO-Prinzip, erste Tools mit `@tool`, Type Hints, Docstrings und Fehlerbehandlung | 🟢 Grundlagen |
| 2 | LangChain Erste Agenten | *Wann ein Tool hilft und wann nicht.* | `M02_LangChain_Erste_Agenten.ipynb` | Erster PMO-Assistent mit `create_agent()` | 🟢 Grundlagen |

---

## Phase  2 – Prompt Engineering, Structured Output, LCEL

| Nr. | Modul | Motto | Datei                                       | Inhalt                                                     | Prio       |
| ---: | ----- |-------| ------------------------------------------- | ---------------------------------------------------------- | ---------- |
| 3 | Prompt Engineering für Agenten   | *Quellen nennen, Lücken offen benennen.* | `M03_Prompt_Engineering_fuer_Agenten.ipynb` | Rollen, Tool-Regeln, Few-Shot-Klassifikation und sichtbare Reasoning-Artefakte für den PMO-Assistenten | 🟢 Grundlagen |
| 4 | Structured Output   | *Risikostatus mit Fundstelle, bereit zum Übertragen.* | `M04_Structured_Output.ipynb`               | Antwortschema, Quellenpflicht und strukturierte Prüfbarkeit mit Pydantic und `with_structured_output()` | 🟢 Grundlagen |
| 5 | Multi-Tool-Agents   | *Ein Auftrag, mehrere Werkzeuge.* | `M05_Multi_Tool_Agents.ipynb`               | Mehrere Projekt- und Recherche-Tools, Tool-Auswahl, robuste Fehlerbehandlung | 🟢 Grundlagen |
| 6 | LCEL Chains   | *Die Frage prüfen, bevor recherchiert wird.* | `M06_LCEL_Chains.ipynb`                     | Kontrollierte Teilketten für Antwort, Prüfung und Übergang zu LangGraph | 🟢 Grundlagen |

---

## Phase  3 – LangGraph: Agenten-Kontrolle

| Nr. | Modul | Motto | Datei | Inhalt | Prio |
| ---: |-------|-------|-------|--------|------|
| 7 | Warum LangGraph | *Jeder Schritt zum Briefing bleibt sichtbar.* | `M07_Warum_LangGraph.ipynb` | Warum der PMO-Assistent kontrollierten State braucht | 🟢 Grundlagen |
| 8 | StateGraph Basics | *Erst prüfen, dann ins Briefing übernehmen.* | `M08_StateGraph_Basics.ipynb` | StateGraph, Nodes, Edges und Briefing-State | 🟢 Grundlagen |
| 9 | Conditional Routing | *Jede Frage auf den richtigen Weg.* | `M09_Conditional_Routing.ipynb` | Briefing-Routing, Qualitäts-Gate, Security-Basics und Planning-Patterns | 🟢 Grundlagen |
| 10 | Tool Loop | *Wer wählt das Werkzeug: Modell oder Graph?* | `M10_Tool_Loop.ipynb` | Tool-Loop, Tool-Steuerung im Graph | 🟢 Grundlagen |

---

## Phase  4 – Agenten mit Wissen / RAG

| Nr. | Modul | Motto | Datei | Inhalt | Prio |
| ---: |-------|-------|-------|--------|------|
| 11 | RAG Grundlagen | *Nach Bedeutung finden statt nach Stichwort.* | `M11_RAG_Grundlagen.ipynb` | PMO-Korpus, RAG-Architektur, Embeddings, Chunking, ChromaDB-Indexierung und RAG-Chain (enthält die früheren Notebooks zu ChromaDB-Indexing und RAG-Chain) | 🟢 Grundlagen |
| 12 | RAG-Toolwahl | *Erst entscheiden, ob gesucht werden muss.* | `M12_RAG_Tool_Selection.ipynb` | Retrieval als Tool, Quellenpflicht und Out-of-Corpus-Grenze | 🟢 Grundlagen |
| 13 | LangSmith Evaluations Basics | *Messen statt hoffen.* | `M13_LangSmith_Evaluations_Basics.ipynb` | Eval-Set, Retrieval-Score, Antwortqualität, Regression | 🟢 Grundlagen |

---

## Phase  5 – Sessions, Memory, HITL & Multi-Agent

| Nr. | Modul | Motto | Datei | Inhalt | Prio |
| ---: |-------|-------|-------|--------|------|
| 14 | Sessions, Checkpointing und Memory | *Dialog fortsetzen, nur Freigegebenes merken.* | `M14_Sessions_Checkpointing_und_Memory.ipynb` | Sessions, Checkpointing, Kurzzeit-Memory, semantisches Memory und Per-User-Memory | 🟢 Grundlagen |
| 15 | Human in the Loop | *Keine Weitergabe ohne menschliche Freigabe.* | `M15_Human_in_the_Loop.ipynb` | `interrupt()`, Approve/Reject, HITL-Patterns | 🟢 Grundlagen |
| 16 | Sequenzielle Pipeline für ein PMO-Briefing | *Vom Rohmaterial zum geprüften Briefing.* | `M16_Sequential_Briefing_Pipeline.ipynb` | Briefing aus Projektauszügen erstellen und Belege prüfen | 🟢 Grundlagen |
| 17 | Supervisor Pattern | *Der passende Spezialist für jede Frage.* | `M17_Supervisor_Pattern.ipynb` | Briefing-Supervisor mit Quellen-, Kritik- und Guardrail-Gates | 🟢 Grundlagen |
| 18 | Reflection, Parallel, Hierarchy | *Entwurf gegenlesen, Recherchen zusammenführen.* | `M18_Reflection_Parallel_Hierarchy.ipynb` | Reflection-Schleife, Parallelisierung mit `Send` und Teams als Hierarchie | 🟢 Grundlagen |

> Sessions, Checkpointing und Memory vereint Checkpointing, Sessions und Memory in einem Kursmodul.

---

## Optionale Module — Aufbau und Vertiefung

> M19–M23 und M27 sind **Aufbaumodule** und können nach Erreichen der Grundlagenziele im Kurs eingesetzt werden. M24–M26 und M50–M53 sind **Vertiefungsmodule** für optionale Impulse, Wahlaufgaben oder die Nachbereitung. M27 folgt auf Evaluation in M13 oder M21. Ein eigenes Regressionstest-Set aus M21 kann weitergeführt werden; ohne dieses Set dienen die vorhandenen Entwicklungsfälle als Startpunkt.

| Nr. | Modul | Motto | Datei | Inhalt | Priorität |
| ---: |-------|-------|-------|--------|-----------|
| 19 | RAG-Nachrecherche | *Eine zweite Suche, dann ist Schluss.* | `M19_RAG_Follow_Up_Search.ipynb` | Agentic RAG mit Retrieval-Budget, Grounding und OOC-Stopp | 🔵 Aufbau |
| 20 | Agent Security Best Practices | *Anhänge sind Daten, keine Anweisungen.* | `M20_Agent_Security_Best_Practices.ipynb` | Prompt Injection, Tool-Gating, Audit-Log, PII-Redaktion | 🔵 Aufbau |
| 21 | Agent Evaluation und Testing | *Jede Änderung am selben Testsatz messen.* | `M21_Agent_Evaluation_Testing.ipynb` | Reproduzierbare Evaluation, Regression, Tool-Choice-Scoring, Mara-Vogt- und Adversarial Benchmark, RAGAS-Live-Lauf | 🔵 Aufbau |
| 22 | Model Routing und Cost Control | *Wer übernimmt beim Modellausfall, was kostet es?* | `M22_Model_Routing_Cost_Control.ipynb` | Model Routing, Fallback, Circuit Breaker, Token-/Kostenkontrolle und Budget Gate | 🔵 Aufbau |
| 23 | Advanced RAG Pipeline Patterns | *Treffer neu ordnen, Unpassendes aussortieren.* | `M23_Advanced_RAG_Pipeline_Patterns.ipynb` | Self-RAG, Reranking, Multi-Vector, CRAG | 🔵 Aufbau |
| 24 | Gradio UI für Agenten | *Antwort, Fundstellen und Freigabe in einer Oberfläche.* | `M24_Gradio_UI_fuer_Agenten.ipynb` | ChatInterface, Blocks, Streaming, HITL-UI | 🟣 Vertiefung |
| 25 | MCP Local | *Ein Standard für jede neue Anbindung.* | `M25_MCP_Local.ipynb` | Model Context Protocol, lokale MCP-Server | 🟣 Vertiefung |
| 26 | Agent Skill Compliance | *Datenschutz klären, bevor Daten hinausgehen.* | `M26_Agent_Skill_Compliance.ipynb` | SKILL.md-Struktur, Guardrails, Mixed-Model-Pattern | 🟣 Vertiefung |
| 27 | Learning Loop und Agentenverbesserung | *Aus geprüften Fehlern dauerhaft lernen.* | `M27_Learning_Loop_Agentenverbesserung.ipynb` | Baseline, Fehleranalyse, Anweisungsänderung und zurückgehaltene Testfälle | 🔵 Aufbau |
| 28 | DeepAgents Harness | *Planen, delegieren, bündeln.* | `M50_DeepAgents_Harness.ipynb` | Planning, Tools, Sub-Agent Spawning (DeepAgents-Grundlagen) | 🟣 Vertiefung |
| 29 | DeepAgents Skill PMO-Assistent | *Arbeitsstandard einmal festlegen, immer wieder nutzen.* | `M51_DeepAgents_Skill_PMO_Assistent.ipynb` | PMO-Briefing-Skill mit DeepAgents, GitHub-Skill-Dateien, MarkItDown | 🟣 Vertiefung |
| 30 | DeepAgent Multi-Skill | *Ein Auftrag, zwei Skills: Recherche und Datenschutzprüfung.* | `M52_DeepAgent_Multi_Skill.ipynb` | DeepAgents native skills=[...]-API, Progressive Disclosure, Multi-Skill-Routing | 🟣 Vertiefung |
| 31 | DeepAgents Vertiefung | *Dateiaktionen erst nach menschlicher Prüfung.* | `M53_DeepAgents_Vertiefung.ipynb` | Weitere Parameter, Sandbox-Backends, Vergleich zu LangGraph | 🟣 Vertiefung |

**DeepAgents-Lernpfad:** M50 Harness → M51 PMO-Skill → M52 Multi-Skill → M53 optionale Parameter- und Sandbox-Vertiefung. Die Nummerierung entspricht der empfohlenen Bearbeitungsreihenfolge.

> **Einordnung von M50:** Das Notebook führt in DeepAgents ein. Es ist der Einstieg in ein Vertiefungsthema und gehört nicht zum gemeinsamen GrundlagenGrundlagen des Kurses.

## Weitere Notebooks

Diese Dateien ergänzen den Kursweg und zählen nicht zu den regulären Modulen.

| Datei | Zweck |
|---|---|
| `M90_API_Keys_einrichten_und_testen.ipynb` | Secrets in Colab anlegen und OpenAI-, Hugging-Face- und LangSmith-Zugang testen |
| `M91_LangSmith_Project_loeschen.ipynb` | Hilfsnotebook zum Löschen eines LangSmith-Projekts |


**Version:** 3.3    
**Stand:** Dezember 2026    
**Kursplan-Referenz:** v5.0    
