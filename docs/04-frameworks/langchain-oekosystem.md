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

## Kontrollfluss: modellgetrieben vs. graphengetrieben

Die zentrale Architekturentscheidung im Zusammenspiel von LangChain, LangGraph und DeepAgents lautet: **Wer steuert den Kontrollfluss — das Modell oder expliziter Code?** Diese Unterscheidung gilt sowohl für **Tools** als auch für **Teilaufgaben (Sub-Agenten und Subgraphen)**.

Bei Teilaufgaben wirken dabei zwei getrennte Ebenen zusammen:

- **Aufruf-Ebene:** Entscheidet das Modell über die Delegation (z. B. per `task`-Tool) oder erzwingt ein Graph den Schritt über eine Kante?
- **Ausführungs-Ebene (Innenleben):** Läuft die delegierte Aufgabe intern als flexibler Agent-Loop oder als deterministischer `CompiledStateGraph`?

| Ebene & Variante                                | Aufruf / Innenleben                                 | LangChain (`create_agent`, LCEL)                                                                                                                                 | LangGraph (`StateGraph`)                                                                 | DeepAgents (`create_deep_agent`)                                                                                                     | Was dabei zu beachten ist                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ----------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Tools: modellgetrieben**                   | Modell entscheidet über Tool-Call                   | **Standard:** `create_agent(model, tools)` wählt Tools im ReAct-Loop                                                                                             | **Möglich:** LLM-Node (`.bind_tools()`) + `ToolNode` + `tools_condition`                 | **Standard:** Eigene `tools=` plus eingebaute Harness-Tools (Dateisystem, `task`)                                                    | Flexibel, aber keine Ausführungsgarantie; Tool-Namen und Docstrings steuern die Wahl; Loop-Limit (`recursion_limit`) und Tool-Fehler absichern. **Zwischenform:** Der Code erzwingt ein bestimmtes Tool (`tool_choice`), das Modell füllt nur die Argumente                                                                                                                                                                               |
| **2. Tools: graphengetrieben**                  | Code erzwingt Funktions-/Tool-Aufruf                | **Eingeschränkt:** Kein Graph, aber lineare/verzweigte LCEL-Chains (`RunnableLambda`, `RunnableBranch`); in `create_agent` zusätzlich Code-Hooks über Middleware | **Standard:** Fester Python-Node ruft Funktion/Tool direkt auf; Kanten erzwingen Ablauf  | **Nur indirekt:** Nicht im Haupt-Agenten selbst, sondern gekapselt in einem `CompiledSubAgent` oder via Middleware                   | Höchste Verlässlichkeit für Pflichtschritte (Validierung, Belegprüfung, Audit-Log); geringer Spielraum bei offenen Aufgaben                                                                                                                                                                                                                                                                                                               |
| **3. Teilaufgaben: Modell ruft Modell**         | Aufruf: modellgetrieben<br>Innen: modellgetrieben   | **Manuell:** Zweiten `create_agent()` als `@tool` wrappen („Agent-as-a-Tool“)                                                                                    | **Untypisch:** Nur über Tool-Wrapper; idiomatischer ist Variante 5 (Supervisor-Graph)    | **Standard:** Deklarativer `SubAgent` (Dict), Aufruf über `task`-Tool, eigenes `model` möglich                                       | Kontext-Isolation (kein Ballast aus Haupt-Thread); **Tool-Rechte:** Ohne eigenes `tools=` erbt ein deklarativer `SubAgent` die Tools des Haupt-Agenten, deshalb die erlaubten Tools ausdrücklich angeben; keine harte Garantie für Reihenfolge oder Runden; Endlosschleifen-Risiko durch Limit im Prompt **und** `recursion_limit` begrenzen; `structured_response` wird nicht als State-Feld durchgereicht (Rückgabe über `ToolMessage`) |
| **4. Teilaufgaben: Modell ruft Graph (Hybrid)** | Aufruf: modellgetrieben<br>Innen: graphengetrieben  | **Manuell:** Kompilierten `StateGraph` in ein `@tool` wrappen                                                                                                    | **Nur über Wrapper:** Agent-Node ruft zweiten Graphen als Tool auf                       | **Eingebaut:** `CompiledSubAgent` (`runnable=builder.compile()`), Aufruf über `task`-Tool                                            | **Nur das Innenleben ist deterministisch**, der Einstieg über `task` bleibt modellgetrieben; Subgraph-State **muss** `messages` enthalten; `state_schema` und `interrupt_on` werden nicht vom Haupt-Agenten geerbt und müssen im Subgraphen konfiguriert werden                                                                                                                                                                           |
| **5. Teilaufgaben: Graph ruft Modell (Hybrid)** | Aufruf: graphengetrieben<br>Innen: modellgetrieben  | **Nicht vorgesehen:** Kein `StateGraph` mit Zyklen und geteiltem State                                                                                           | **Standard:** Supervisor-, Pipeline- oder Evaluator-Optimizer-Graph mit Agent-/LLM-Nodes | **Nur umgekehrt:** Da ein DeepAgent selbst ein `CompiledStateGraph` ist, lässt er sich als Node in einen äußeren LangGraph einbetten | Sehr gute Balance aus Kontrolle und Flexibilität; Graph erzwingt Reihenfolge, Qualitäts-Gate und Abbruchlimit; erfordert explizites State- und Routing-Design                                                                                                                                                                                                                                                                             |
| **6. Teilaufgaben: Graph ruft Graph**           | Aufruf: graphengetrieben<br>Innen: graphengetrieben | **Nicht vorgesehen:** Keine zyklischen Subgraphen mit State-Management                                                                                           | **Standard:** Subgraph als Node (`agent_builder.add_node("sub", compiled_subgraph)`)     | **Nicht Zielmuster:** DeepAgents abstrahiert feste Graph-Verdrahtung bewusst weg                                                     | Maximal deterministisch, modular und reproduzierbar; State-Übergabe über geteilte State-Keys oder explizites Input-/Output-Mapping zwischen Eltern- und Subgraph; höchster Implementierungsaufwand                                                                                                                                                                                                                                        |

**Verzahnung in der Praxis:** Der Gegensatz lautet nicht „LangGraph oder DeepAgents“, sondern „Kontrollfluss im Code oder im Modell“. Da DeepAgents intern auf LangGraph aufbaut, lassen sich beide Ansätze an beiden Enden kombinieren:

- **Innen deterministisch:** Eine verbindliche Prüfschleife (z. B. Entwurf und Kritik mit fester Obergrenze) als `StateGraph` bauen und als `CompiledSubAgent` in einen DeepAgent einhängen (Variante 4).
- **Außen deterministisch:** Einen DeepAgent als Subgraph-Node in einen übergeordneten `StateGraph` einbetten, wenn vor- oder nachgelagerte Pflichtschritte (z. B. Freigabe oder Belegprüfung) garantiert laufen müssen (Variante 5).

### Weitere Entscheidungsachsen

Die Varianten 1 bis 6 sind Alternativen für einzelne Tools und Teilaufgaben. Die folgenden Themen sind dagegen bei jedem Agenten zu klären, unabhängig von der gewählten Variante:

| Aspekt                         | LangChain (`create_agent`)                                                           | LangGraph (`StateGraph`)                                                    | DeepAgents (`create_deep_agent`)                                                  | Was dabei zu beachten ist                                                                                                                                                      |
| ------------------------------ | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Planung**                    | Optional über `TodoListMiddleware` (`write_todos`), sonst nur implizit im ReAct-Loop | Plan als State-Feld und Node (Plan-and-Execute), Ablauf per Kante erzwungen | Optional über `TodoListMiddleware`, das Modell führt die Liste                    | Eine To-do-Liste gibt Orientierung, aber keine Garantie; verbindliche Schritte gehören in den Graphen                                                                          |
| **Kontext und State**          | Nachrichtenverlauf, Zusatzfelder über `state_schema` oder Middleware                 | Frei entworfenes, typisiertes State-Schema mit Reducern                     | Zusätzlich virtuelles Dateisystem und isolierte Kontexte der Sub-Agenten          | In DeepAgents verwaltet das Modell den Kontext weitgehend selbst, in LangGraph der Code; große Zwischenstände gehören nicht in den Prompt                                      |
| **Menschliche Freigabe**       | `HumanInTheLoopMiddleware` vor Tool-Aufrufen                                         | `interrupt()` an jeder Stelle im Graphen                                    | `interrupt_on` pro Tool                                                           | Alle drei brauchen einen Checkpointer für die Wiederaufnahme; ein deklarativer `SubAgent` erbt `interrupt_on`, sofern er keine eigene Angabe hat, ein `CompiledSubAgent` nicht |
| **Erweiterung und Guardrails** | Middleware (Hooks um Modell- und Tool-Aufruf)                                        | Nodes und Kanten                                                            | Middleware, Skills (`SKILL.md`), Backends und `permissions` für Dateizugriffe     | Middleware bringt Code-Kontrolle in eine modellgetriebene Schleife, ohne einen Graphen zu bauen                                                                                |
| **Gedächtnis**                 | Checkpointer (pro Thread) und Store (threadübergreifend) selbst anbinden             | Wie LangChain, Schema selbst gestaltet                                      | Zusätzlich `memory=` mit `AGENTS.md`-Dateien; dauerhaft nur mit passendem Backend | Der Standard `StateBackend` behält Dateien nur innerhalb eines Threads; threadübergreifend speichert zum Beispiel `StoreBackend`                                               |
| **Parallelität**               | Parallele Tool-Calls, vom Modell entschieden                                         | Parallele Kanten oder Fan-out über `Send`, vom Graphen festgelegt           | Zusätzlich parallele Sub-Agenten über `task`, vom Modell entschieden              | Auch hier zählt, wer die Parallelität auslöst: das Modell oder der Graph                                                                                                       |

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

**Lernreihenfolge und Projektwahl unterscheiden sich:** Der Kurs beginnt mit LangChain, weil die Grundlagen darauf aufbauen. Für ein eigenes Projekt [empfiehlt LangChain](https://www.langchain.com/blog/deep-agents-vs-langchain-vs-langgraph) den meisten, mit DeepAgents (`create_deep_agent`) zu starten. `create_agent` passt, wenn weniger eingebaute Kontextverwaltung und mehr Kontrolle über die Agentenschleife nötig sind. LangGraph passt, wenn der Ablauf feste Schritte braucht oder in keine Standardschleife passt. Die Frameworks lassen sich pro Teilaufgabe mischen.

---

## Weiterführende Dokumente

- [LangChain]({{ '/04-frameworks/langchain/' | relative_url }}) für Einstieg und Best Practices zu LangChain.
- [LangGraph]({{ '/04-frameworks/langgraph/' | relative_url }}) für StateGraph, Routing und robuste Graph-Patterns.
- [DeepAgents]({{ '/04-frameworks/deepagents/' | relative_url }}) für Einstieg, Harness-Bausteine, Skills, Sub-Agenten und Abgrenzung zu LangGraph.
- [LangSmith]({{ '/04-frameworks/langsmith/' | relative_url }}) für Tracing, Evaluation, Datasets und Monitoring.
- [Cheatsheet]({{ '/04-frameworks/langchain-langgraph-cheatsheet.html' | relative_url }}) als kompakte Arbeitsreferenz.

---

**Stand:** Dezember 2026<br>
