# Kursnotebooks · KI-Agenten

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

Alle Teilnehmenden arbeiten auf die gemeinsamen Mindestlernziele der Grundlagenmodule hin. In den Grundlagen-Notebooks sind die Grundlagenaufgaben verbindlich; Aufbau- und Vertiefungsaufgaben sind Wahlangebote. Ab Tag 3 wird nach Checkpoints differenziert. Die vollständige Bearbeitung aller Notebook-Zellen ist nicht Voraussetzung für das Grundlagenziel.

[Snippet-Sammlung](A00_snippets_agenten.ipynb) · [PMO-Mockup im Browser](https://ralf-42.github.io/Agenten/visualisierungen/pmo_assistent/)

## Grundlagen

| Modul | Notebook | Öffnen |
|---|---|---|
| M01 | [Was sind KI-Agenten? Tool Use & Function Calling](M01_KI_Agenten_und_Tool_Use.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M01_KI_Agenten_und_Tool_Use.ipynb) |
| M02 | [LangChain und erste Agenten](M02_LangChain_Erste_Agenten.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M02_LangChain_Erste_Agenten.ipynb) |
| M03 | [Prompt Engineering für Agenten](M03_Prompt_Engineering_fuer_Agenten.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M03_Prompt_Engineering_fuer_Agenten.ipynb) |
| M04 | [Structured Output](M04_Structured_Output.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M04_Structured_Output.ipynb) |
| M05 | [Multi-Tool Agents](M05_Multi_Tool_Agents.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M05_Multi_Tool_Agents.ipynb) |
| M06 | [LCEL kompakt — Brücke zu LangGraph](M06_LCEL_Chains.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M06_LCEL_Chains.ipynb) |
| M07 | [Warum LangGraph? Vom fertigen Agenten zum eigenen Ablauf](M07_Warum_LangGraph.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M07_Warum_LangGraph.ipynb) |
| M08 | [LangGraph · StateGraph und Routing](M08_StateGraph_and_Routing.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M08_StateGraph_and_Routing.ipynb) |
| M09 | [Tool-Loop & Agenten-Steuerung](M09_Tool_Loop.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M09_Tool_Loop.ipynb) |
| M10 | [Sessions, Checkpointing und Memory](M10_Sessions_Checkpointing_und_Memory.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M10_Sessions_Checkpointing_und_Memory.ipynb) |
| M11 | [Human-in-the-Loop](M11_Human_in_the_Loop.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M11_Human_in_the_Loop.ipynb) |
| M12 | [Deep Agents – Briefing mit einem Recherche-Subagenten](M12_DeepAgents_Harness.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M12_DeepAgents_Harness.ipynb) |
| M13 | [RAG: Grundlagen, Indexierung und Retrieval](M13_RAG_Grundlagen.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M13_RAG_Grundlagen.ipynb) |
| M14 | [RAG-Toolwahl](M14_RAG_Tool_Selection.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M14_RAG_Tool_Selection.ipynb) |
| M15 | [LangSmith Evaluations Basics](M15_LangSmith_Evaluations_Basics.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M15_LangSmith_Evaluations_Basics.ipynb) |
| M16 | [Vom Einzelagenten zur Delegation – Supervisor Pattern](M16_Supervisor_Pattern.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M16_Supervisor_Pattern.ipynb) |
| M17 | [Deep Agents – Vom PMO-Skill zum freigegebenen Briefing](M17_DeepAgents_Skill_PMO_Assistent.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M17_DeepAgents_Skill_PMO_Assistent.ipynb) |

## Aufbau

| Modul | Notebook | Öffnen |
|---|---|---|
| M20 | [Prompts und Ausgabeformate vertiefen](M20_Prompts_and_Output_Formats.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M20_Prompts_and_Output_Formats.ipynb) |
| M21 | [Robuste Multi-Tool-Agenten](M21_Robust_Multi_Tool_Agents.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M21_Robust_Multi_Tool_Agents.ipynb) |
| M22 | [Tool-Loop selbst bauen](M22_Tool_Loop_Implementation.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M22_Tool_Loop_Implementation.ipynb) |
| M23 | [Memory und Persistenz vertiefen](M23_Memory_and_Persistence.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M23_Memory_and_Persistence.ipynb) |
| M24 | [RAG-Pipeline und Optimierung](M24_Advanced_RAG_Pipeline_Patterns.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M24_Advanced_RAG_Pipeline_Patterns.ipynb) |
| M25 | [RAG-Nachrecherche](M25_RAG_Follow_Up_Search.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M25_RAG_Follow_Up_Search.ipynb) |
| M26 | [Evaluation und Testing vertiefen](M26_Agent_Evaluation_Testing.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M26_Agent_Evaluation_Testing.ipynb) |
| M27 | [Learning Loop: Agenten systematisch verbessern](M27_Learning_Loop_Agentenverbesserung.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M27_Learning_Loop_Agentenverbesserung.ipynb) |
| M28 | [Sequenzielle Pipeline für ein PMO-Briefing](M28_Sequential_Briefing_Pipeline.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M28_Sequential_Briefing_Pipeline.ipynb) |
| M29 · Teil 1 | [Parallel recherchieren und Entwürfe überarbeiten](M29_Reflection_Parallel_Hierarchy.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M29_Reflection_Parallel_Hierarchy.ipynb) |
| M29 · Teil 2 | [Hierarchie und Koordination](M29_Hierarchy_and_Coordination.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M29_Hierarchy_and_Coordination.ipynb) |
| M30 | [Agent Security](M30_Agent_Security_Best_Practices.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M30_Agent_Security_Best_Practices.ipynb) |
| M31 | [Model Routing & Cost Control](M31_Model_Routing_Cost_Control.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M31_Model_Routing_Cost_Control.ipynb) |
| M32 | [Briefings prüfen, überarbeiten und freigeben](M32_Review_and_Revision.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M32_Review_and_Revision.ipynb) |
| M33 | [MCP-Werkzeuge einbinden](M33_MCP_Tools.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M33_MCP_Tools.ipynb) |

## Vertiefung

| Modul | Notebook | Öffnen |
|---|---|---|
| M40 | [LCEL vertiefen](M40_LCEL_Advanced.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M40_LCEL_Advanced.ipynb) |
| M41 | [Gradio UI für Agenten](M41_Gradio_UI_fuer_Agenten.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M41_Gradio_UI_fuer_Agenten.ipynb) |
| M42 | [MCP Local](M42_MCP_Local.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M42_MCP_Local.ipynb) |
| M43 | [Agent Skill Compliance](M43_Agent_Skill_Compliance.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M43_Agent_Skill_Compliance.ipynb) |
| M44 | [Mehrere Skills auswählen und ihre Qualität prüfen](M44_DeepAgent_Multi_Skill.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M44_DeepAgent_Multi_Skill.ipynb) |
| M45 | [DeepAgents: Parameter, Sandbox & Einordnung](M45_DeepAgents_Vertiefung.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M45_DeepAgents_Vertiefung.ipynb) |

## Begleitnotebook

| Modul | Notebook | Öffnen |
|---|---|---|
| M80 | [PMO-Assistent – Gradio UI-Mockup](M80_pmo_mockup.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M80_pmo_mockup.ipynb) |

## Hilfsnotebook

| Modul | Notebook | Öffnen |
|---|---|---|
| M90 | [Kursordner in Google Drive einrichten](M90_Kursordner_einrichten.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M90_Kursordner_einrichten.ipynb) |
| M91 | [Accounts und API-Keys einrichten und testen](M91_API_Keys_einrichten_und_testen.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M91_API_Keys_einrichten_und_testen.ipynb) |
| M92 | [LangSmith-Project sicher löschen](M92_LangSmith_Project_loeschen.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M92_LangSmith_Project_loeschen.ipynb) |
| M93 | [LangSmith Tracing Count](M93_LangSmith_Tracing_Count.ipynb) | [Colab](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M93_LangSmith_Tracing_Count.ipynb) |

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
