---
layout: default
title: "LangChain-Ökosystem"
parent: Frameworks
nav_order: 1
description: "Überblick über LangChain, LangGraph, DeepAgents und LangSmith"
has_toc: true
redirect_from: ["/05-frameworks/langchain-oekosystem.html"]
---

# LangChain-Ökosystem
{: .no_toc }

> **Werkzeuglandkarte für LangChain, LangGraph, DeepAgents und LangSmith**

---

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Kurzüberblick

Die Frameworks sind hier zunächst eine Werkzeuglandkarte, damit die spätere Progression einordbar bleibt.

Als erste Unterscheidung reicht:

- **LangChain** baut Bausteine: Modellaufrufe, Prompts, Tools, Retriever und einfache Agenten.
- **LangGraph** kontrolliert Abläufe: State, Routing, Schleifen, Unterbrechungen und Wiederaufnahme.
- **DeepAgents** liefert das Agent-Harness: vorgefertigte Infrastruktur für Dateizugriff, Skills, Sub-Agenten, optionale Planung und Tool-Freigaben auf Basis von LangGraph.
- **LangSmith** macht Verhalten prüfbar: Traces, Evaluation, Regressionen und Qualitätsvergleiche.

Für den PMO-Assistenten heißt das: LangChain liefert die Werkzeuge, LangGraph steuert verbindliche Abläufe, DeepAgents bündelt wiederverwendbare Skills und Delegation ohne manuellen Graph-Bau, und LangSmith zeigt, ob Quellen, Tool-Wahl und Freigaben nachvollziehbar funktionieren.

---

## Werkzeuglandkarte

```mermaid
graph TD
    %% Definition der Stile für die einzelnen Boxen
    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    subgraph Development ["<b>Entwicklung & Logik</b>"]
        LC_Core["<b>LangChain</b><br/>Basis & LCEL"]
        LC_Comm["<b>langchain-community</b><br/>Integrationen"]
        LC_Partner["<b>Provider-Pakete</b><br/>(OpenAI, etc.)"]
        LG["<b>LangGraph</b><br/>Agenten-Zyklen"]
        DA["<b>DeepAgents</b><br/>Harness, Skills & Sub-Agenten"]
    end

    subgraph Observability ["<b>Qualität & Monitoring</b>"]
        LS["<b>LangSmith</b><br/>Tracing & Testing"]
    end

    subgraph Deployment ["<b>Bereitstellung</b>"]
        LGP["<b>LangSmith Deployment</b>"]
    end

    %% Verbindungen
    LC_Core --> LC_Comm
    LC_Core --> LC_Partner
    LC_Core --> LG
    LG --> DA

    LC_Core --> LS
    LG --> LS
    DA --> LS

    LC_Core --> LGP
    LG --> LGP
    DA --> LGP

    %% Klassen zuweisen
    class LC_Core input;
    class LGP target;
```

---

## Die Bausteine im Zusammenspiel

| Baustein | Rolle im Ökosystem | Typische Kursfragen |
|---|---|---|
| **LangChain** | Einheitliche Schnittstelle für Modelle, Prompts, Tools, Retriever und einfache Agenten. | Wie rufe ich ein Modell auf? Wie definiere ich Tools? Wie kombiniere ich Schritte mit LCEL? |
| **langchain-community** | Sammlung von Integrationen für Datenquellen, Loader, Vector Stores und externe Dienste. | Wie binde ich ChromaDB, APIs oder Dokumentquellen an? |
| **Provider-Pakete** | Separate Pakete für konkrete Modellanbieter und Dienste, zum Beispiel OpenAI. | Wie wechsle ich Provider, ohne die übrige Logik neu zu schreiben? |
| **LangGraph** | Kontrollschicht für Agenten-Workflows mit State, Routing, Schleifen, Checkpointing und Human-in-the-Loop. | Wann reicht ein einfacher Agent nicht mehr? Wie wird ein Ablauf robust steuerbar? |
| **DeepAgents** | Vorgefertigtes Agent-Harness auf LangGraph-Basis mit virtuellem Dateisystem, nativen Skills (`SKILL.md`), Sub-Agent-Delegation, optionaler To-do-Planung und `interrupt_on`-Freigaben. | Wann spare ich mit einem Harness eigenen Graph-Code? Wie kombiniere ich Skills, Sub-Agenten und verbindliche Tool-Freigaben? |
| **LangSmith** | Beobachtbarkeit, Debugging, Evaluation und Regressionstests für LLM- und Agenten-Anwendungen. | Warum hat der Agent dieses Tool gewählt? Welche Runs sind besser? Wo entstehen Fehler oder Kosten? |
| **LangSmith Deployment** | Bereitstellung und Betrieb von LangGraph- und DeepAgents-Anwendungen. | Wie wird aus einem lokalen Graphen oder Harness eine nutzbare Anwendung? |

---

## Kurslogik

LangChain ist der Einstieg: Erst werden Modellaufrufe, Prompts, strukturierte Ausgaben und Tools verständlich. Danach kommt LangGraph hinzu, sobald ein Agent nicht mehr nur linear reagieren soll, sondern verbindliche Entscheidungen, Wiederholungen, Memory oder menschliche Freigaben braucht. DeepAgents setzt auf LangGraph auf und zeigt, welche Aufgaben sich über ein vorgefertigtes Harness mit Skills und Sub-Agenten lösen lassen — und welche Regeln weiterhin explizit im Graphen bleiben sollten. LangSmith begleitet alle Ebenen, weil Agentenverhalten ohne Traces und Evaluation schwer prüfbar bleibt.

Die praktische Faustregel:

| Aufgabe | Passendes Werkzeug |
|---|---|
| Ein Modell aufrufen, einen Prompt formatieren oder ein Tool definieren | **LangChain** |
| Mehrere Schritte mit verbindlichem State, Routing oder Freigabe-Nodes steuern | **LangGraph** |
| Mehrstufige Aufgaben mit Dateizugriff, Skills und Sub-Agenten ohne manuellen Graph-Bau umsetzen | **DeepAgents** |
| Nachvollziehen, was passiert ist und ob es besser wird | **LangSmith** |

---

## Weiterführende Dokumente

- [LangChain]({{ '/04-frameworks/langchain/' | relative_url }}) für Einstieg und Best Practices zu LangChain.
- [LangGraph]({{ '/04-frameworks/langgraph/' | relative_url }}) für StateGraph, Routing und robuste Graph-Patterns.
- [DeepAgents]({{ '/04-frameworks/einsteiger-deepagents.html' | relative_url }}) für Einstieg, Harness-Bausteine, Skills, Sub-Agenten und Abgrenzung zu LangGraph.
- [LangSmith]({{ '/04-frameworks/langsmith/' | relative_url }}) für Tracing, Evaluation, Datasets und Monitoring.
- [Cheatsheet]({{ '/04-frameworks/langchain-langgraph-cheatsheet.html' | relative_url }}) als kompakte Arbeitsreferenz.

---

**Stand:** Dezember 2026<br>
