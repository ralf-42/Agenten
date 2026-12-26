---
layout: default
title: Minimum Viable Agent Stack
parent: "Praxis & Betrieb"
nav_order: 2
description: Die sechs Schichten zwischen einem LLM und einem Produktionsagenten — Einstiegspunkt, Upgrade-Kriterien und ehrliche Einschätzung pro Schicht.
has_toc: true
redirect_from: ["/08-deployment-betrieb/minimum-viable-agent-stack.html"]
---

# Minimum Viable Agent Stack
{: .no_toc }

> [!NOTE] Kernfrage<br>
> Welche Mindestschichten braucht ein Agent, bevor aus einer Demo ein belastbares Produktionssystem wird?

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Überblick

Ein Agent stellt andere Anforderungen an die Infrastruktur als ein Chatbot. Ein Chatbot braucht Inferenz und vielleicht RAG. Ein Agent muss zusätzlich seinen Zustand über mehrere Schritte verwalten, über Protokolle auf Werkzeuge zugreifen, Wissen über Sitzungen hinweg speichern und in eigenen Schleifen über nächste Schritte entscheiden. Leitplanken begrenzen sein Verhalten in Echtzeit.

**Faustregel**: Eine Komponente kommt erst hinzu, wenn ein konkretes Problem sie nötig macht.

> [!NOTE] Abgrenzung<br>
> Diese Seite ordnet **Infrastruktur und Produkte** je Schicht ein: Einstiegspunkt, Anbieter, Wechselkriterium. Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) beschreibt die Verantwortungsbereiche im eigenen Code; dort steht auch die Zuordnung der Begriffe beider Modelle. Die Begriffe der beiden Modelle sind nicht deckungsgleich, weil die Leitfragen verschieden sind: hier die Wahl des Produkts, dort die Verantwortung im eigenen Code.

### Die sechs Schichten

```text
1 · Models & Inference    →  Closed APIs · Open-weight APIs · Self-hosted
2 · Protocols & Tools     →  MCP · Browser Use · A2A
3 · Memory & Knowledge    →  pgvector · Pinecone · Neo4j · Mem0
4 · Frameworks & SDKs     →  LangGraph · OpenAI SDK · CrewAI · ADK
5 · Eval & Observability  →  LangSmith · Langfuse · Braintrust · Arize
6 · Guardrails & Safety   →  NeMo Guardrails · OWASP Agentic Top 10
```

### Übersichtstabelle

| Schicht                     | Hier beginnen                                       | Wann wechseln                                                    |
| --------------------------- | --------------------------------------------------- | ---------------------------------------------------------------- |
| **Model Serving**           | Anthropic oder OpenAI API                           | Selbst hosten, wenn Kosten oder Latenz es erfordern              |
| **Protokolle & Werkzeuge**  | MCP                                                 | Kein Wechsel nötig, MCP ist Standard                               |
| **Speicher & Wissen**       | ChromaDB, Postgres (pgvector) + In-Context-Speicher | Wenn Latenz, Speicherbedarf oder Indexaufbau nicht mehr reichen  |
| **Frameworks**              | Provider SDK (einfach) oder LangGraph (komplex)     | Wenn das SDK zu eng wird                                         |
| **Eval & Observability**    | LangSmith, Langfuse oder Braintrust                 | Wenn benutzerdefinierte Evals im großen Maßstab gebraucht werden |
| **Guardrails & Sicherheit** | NeMo Guardrails + eigene Richtlinienschicht         | Wenn die Agentenzahl die manuelle Überprüfung übersteigt         |

### Bewertungsrahmen

Bei der Werkzeugauswahl auf jeder Schicht helfen drei Fragen:

**Wie viel Zustand muss verwaltet werden?** Ein zustandsloser Tool-Aufruf und ein Agent mit mehreren Sitzungen stellen unterschiedliche technische Anforderungen. Soll Zustand über mehrere Schritte oder Sitzungen erhalten bleiben, kommt es besonders auf Speicher und Framework an.

**Wie viel Vendor-Lock-in ist tolerierbar?** MCP ist ein offener Standard, Provider-SDKs sind es nicht. Jede Werkzeugwahl beeinflusst, wie aufwendig die nächste Migration wird.

**Wie groß ist die Lücke zwischen Demo und Produktion?** Beim Modell-Serving ist sie sehr klein, bei Bewertung und Leitplanken erheblich. Der Ausbau sollte bei der Schicht mit der größten Lücke beginnen.

---

## Schicht 1: Modelle & Inferenz

Diese Schicht legt fest, wie das Modell ausgeführt wird: per API-Aufruf, über einen verwalteten Open-Weight-Anbieter oder selbst gehostet.

| Ansatz | Anbieter | Am besten für |
|---|---|---|
| **Closed APIs** | OpenAI, Anthropic, Google | Schnellster Start, neueste Fähigkeiten |
| **Open-weight APIs** | Together AI, Fireworks, Groq | Günstigere Kosten, offene Modelle auf verwalteter Infrastruktur |
| **Self-hosted** | vLLM, SGLang, Ollama | Volle Kontrolle, niedrigste Kosten pro Aufruf bei hohem Volumen |

Für viele Aufgaben kommen mehrere Modelle infrage. Bei der Auswahl zählt neben der Qualität vor allem die Abwägung von Kosten und Latenz. API-Aufrufe sind zustandslos, das macht diese Schicht am einfachsten zu verwalten. Bei geschlossenen APIs ist das Lock-in-Risiko hoch, weil nach einem Anbieterwechsel Prompts neu abgestimmt und die Eval-Suite erneut ausgeführt werden müssen. Bei Open-Weight-Modellen ist es niedrig. Die Lücke zwischen Demo und Produktion ist hier am kleinsten: Der API-Aufruf ist in beiden Fällen derselbe.

> [!TIP] Modellschicht<br>
> Eigenes Hosting lohnt sich, wenn API-Preise bei der Zahl der Agentenaufrufe nicht mehr tragbar sind oder sehr niedrige Latenzen nötig sind, die ein API-Roundtrip nicht erreicht.

---

## Schicht 2: Protokolle & Werkzeuge

Diese Schicht regelt, wie der Agent externe Tools und APIs aufruft: über MCP-Server, Browser-Automatisierung oder Agent-zu-Agent-Protokolle.

| Protokoll / Tool | Einsatz | Einordnung |
|---|---|---|
| **MCP** | Agenten mit externen Tools verbinden | Einheitliche Schnittstelle; Server und Berechtigungen müssen geprüft werden. |
| **Function Calling** | Tools über die jeweilige Modell-API aufrufen | Abhängig von Modell und Provider. |
| **Browser Use** | Webseiten über einen Browser bedienen | Nur mit klar begrenzten Aktionen und Berechtigungen einsetzen. |
| **A2A** | Agenten über definierte Nachrichten kommunizieren lassen | Offener Standard, in dem auch ACP aufgegangen ist. Implementierungen und Kompatibilität vor der Nutzung prüfen. |

MCP standardisiert die Verbindung zwischen Agent und Tool. Sicherheitsfragen löst die Protokollwahl nicht: Server, Tool-Beschreibungen, Eingaben und Berechtigungen müssen weiterhin in der Anwendung geprüft werden. Die Zustandsverwaltung liegt in einer übergeordneten Framework- oder Anwendungsschicht, zumal der Protokollkern seit der [Spezifikation vom 28. Juli 2026](https://blog.modelcontextprotocol.io/posts/2026-07-28/) zustandslos ist.

> [!TIP] Protokollschicht<br>
> MCP beschreibt die Verbindung zu Werkzeugen. Für Agent-zu-Agent-Kommunikation unterscheiden sich Protokolle und Implementierungen; die benötigte Koordination muss zur Anwendung passen.

---

## Schicht 3: Gedächtnis & Wissen

Diese Schicht regelt, wie der Agent Wissen speichert und abruft: als In-Context-Zustand, per Vektorsuche oder in persistenten Speichern über Sitzungen hinweg. In allen drei Fällen landet das Ergebnis im Kontextfenster, das der Agent bei jedem Aufruf sieht.

| Stufe | Beispiele | Am besten für |
|---|---|---|
| **In-context memory** | Memory blocks, System-Prompt-Zustand | Strukturierter Zustand, der bei jeder Runde gelesen und geschrieben wird |
| **External recall** | pgvector, Pinecone, Qdrant, Neo4j GraphRAG | Relevanten Kontext bei Bedarf abrufen (RAG) |
| **Persistent learned state** | Mem0, Zep, Letta | Agenten, die sich über Sitzungen hinweg an Nutzer und Aufgaben erinnern |

Für einen ersten Agenten reicht oft der Gesprächsverlauf. Eine Vektorsuche wird sinnvoll, wenn der relevante Bestand nicht mehr in den verfügbaren Kontext passt. Eine feste Zahl von Embeddings, ab der sich eine dedizierte Vektordatenbank lohnt, gibt es nicht. Maßgeblich sind Messungen mit den eigenen Daten. Sitzungsübergreifendes Gedächtnis braucht zusätzlich Regeln für Aktualität, Zugriff und Löschung. Vor der Wahl eines spezialisierten Speichers sollten Datenmodell, Exportmöglichkeiten und spätere Wechselkosten geprüft werden.

> [!TIP] Speicherschicht<br>
> Dedizierte Speicherinfrastruktur (Letta, Zep, Mem0) lohnt sich, wenn mehrere Agenteninstanzen einen Speicher teilen oder der Zustand einen Wechsel des Modellanbieters überstehen muss. Die Projekte verändern sich schnell: [Letta](https://github.com/letta-ai/letta) hat seinen V1-Server eingestellt und entwickelt in `letta-code` weiter. [Zep](https://github.com/getzep/zep) ist ein Cloud-Dienst, quelloffen ist das zugrunde liegende Framework Graphiti.

---

## Schicht 4: Frameworks & SDKs

Diese Schicht verbindet Modellaufrufe, Werkzeugnutzung und Steuerfluss: über das SDK eines Anbieters, ein graphbasiertes Framework wie LangGraph oder eigenen Code.

| Ansatz | Beispiele | Am besten für |
|---|---|---|
| **Provider SDKs** | OpenAI Agents SDK, Google ADK | Schneller Einstieg beim jeweiligen Anbieter; andere Modelle lassen sich über Adapter einbinden. |
| **Graph-based orchestration** | LangGraph | Für zustandsbehaftete Abläufe und explizite Verzweigungen. |
| **Multi-agent frameworks** | CrewAI, Microsoft Agent Framework, AG2, Smolagents | Rollenbasierte Kollaboration, Multi-Agenten-Systeme |
| **Memory-first** | Letta (`letta-code`) | Agenten, die über Sitzungen hinweg lernen |
| **Build-it-yourself** | Provider API + MCP + thin wrapper | Einfache Agenten, maximale Kontrolle |

> [!WARNING] LangChain ≠ LangGraph<br>
> LangChain stellt unter anderem Modell-, Prompt- und Tool-Integrationen bereit. LangGraph bildet Zustand und Steuerfluss ab. Beide lassen sich kombinieren; ob das sinnvoll ist, hängt vom Ablauf und den benötigten Integrationen ab.

Ein einfacher Agent mit wenigen Tools benötigt nicht automatisch ein Graph-Framework. LangGraph wird interessant, wenn Zustand, Verzweigungen, Wiederaufnahme oder menschliche Freigaben explizit gesteuert werden sollen. Frameworks unterscheiden sich in ihren APIs; ein Wechsel kann deshalb Anpassungen am Orchestrierungscode erfordern. Für den Betrieb sind außerdem Fehlerbehandlung, Wiederholungen und Ausfallpfade einzuplanen.

> [!TIP] Framework-Schicht<br>
> Die Wahl des Frameworks beeinflusst spätere Wechselkosten. Für jede Integration ist zu prüfen, welche Teile sich unverändert übertragen lassen. Auch die Lebensdauer zählt: [AutoGen](https://github.com/microsoft/autogen) wurde im November 2026 archiviert, Nachfolger ist das [Microsoft Agent Framework](https://github.com/microsoft/agent-framework).

---

## Schicht 5: Bewertung & Beobachtbarkeit

Auf dieser Schicht wird gemessen, ob der Agent seine Aufgabe erfüllt. Dazu werden Läufe nachverfolgt, Ergebnisse bewertet und Regressionen erkannt, bevor sie Nutzern auffallen.

Evaluation ist inzwischen verbreitet: In der LangChain-Umfrage [2027 State of Agent Engineering](https://www.langchain.com/state-of-agent-engineering) (1.106 Antworten, November bis Dezember 2026) nutzen 87 % der Teams Evals, im Vorjahr waren es 71 %. Regressionen in der Produktion zuverlässig zu erkennen, trauen sich die meisten trotzdem nicht zu. Bei Agenten sind Fehler auch schwer zu sehen: Ein Lauf kann zwölf Schritte ausführen, in Schritt 3 das falsche Werkzeug wählen und danach trotzdem sauber weiterlaufen. Am Endergebnis allein ist die Ursache kaum zu erkennen. Das Lock-in-Risiko ist moderat, weil viele Tools OpenTelemetry-Traces exportieren. Eigentümerwechsel sollten trotzdem eingeplant werden: 2026 gingen [Langfuse an ClickHouse](https://langfuse.com/blog/joining-clickhouse) und [Arize an Dynatrace](https://www.dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize/). Die Lücke zwischen Demo und Produktion ist auf dieser Schicht besonders groß.

> [!TIP] Evaluierungsschicht<br>
> Aktuelle Werkzeuge bewerten Werkzeugaufrufe und einzelne Gesprächsrunden, LangSmith auch [ganze Gespräche](https://docs.langchain.com/langsmith/online-evaluations-multi-turn). Für Multi-Agenten-Systeme und Aufgaben mit sehr vielen Schritten (Long-Horizon Tasks) gibt es noch keine etablierte Standardlösung. Dort ist meist eine eigene Evaluierungsinfrastruktur nötig.

---

## Schicht 6: Leitplanken & Sicherheit

Diese Schicht verhindert unerwünschte Aktionen des Agenten: Eingaben werden gefiltert, Tool-Aufrufe autorisiert und Ausgaben validiert.

Leitplanken können an mehreren Stellen eingreifen: bei Eingaben, im Dialog, beim Abruf von Wissen, bei Tool-Aufrufen und bei der Ausgabe.

```mermaid
flowchart LR
    %% Farbdefinitionen aus Ihrem Schema
    classDef offline fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0369a1;
    classDef precompute fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#6b21a8;
    classDef cache fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#92400e;
    classDef online fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#15803d;
    classDef io fill:#f1f5f9,stroke:#64748b,stroke-width:2px,color:#334155;

    %% Link-Standardstil
    linkStyle default stroke:#64748b,stroke-width:1.5px;

    %% 1. Externe Komponenten (Links)
    subgraph Col_Left [" "]
        direction TB
        App["Application<br/>Code"]:::io
        KB["Knowledge<br/>Base"]:::cache
        Act["Actions<br/>(a.k.a. tools)"]:::precompute
    end

    %% 2. Programmable Guardrails Container
    subgraph Guardrails ["Programmable Guardrails"]
        direction LR
        
        %% Retrieval & Execution Spalte
        subgraph Col_MidLeft [" "]
            direction TB
            RetRails["Retrieval<br/>rails"]:::cache
            ExecRails["Execution<br/>rails"]:::precompute
        end

        %% Hauptachse: Input -> Dialog -> Output
        subgraph Col_MidMain [" "]
            direction TB
            InRails["Input rails"]:::offline
            DiaRails["Dialog rails"]:::online
            OutRails["Output rails"]:::offline
        end
    end

    %% 3. LLM (Rechts)
    subgraph Col_Right [" "]
        direction TB
        LLM["LLM"]:::io
    end

    %% --- Datenfluss & Kanten ---
    App -.-> InRails
    OutRails -.-> App

    KB <.-> RetRails
    Act <.-> ExecRails

    InRails -.-> DiaRails
    DiaRails <-.-> RetRails
    DiaRails <-.-> ExecRails
    DiaRails -.-> OutRails

    DiaRails --> LLM
    LLM --> DiaRails

    %% Unsichtbare Kanten zur stabilen vertikalen Fixierung
    App ~~~ KB ~~~ Act
    InRails ~~~ DiaRails ~~~ OutRails
    RetRails ~~~ ExecRails

    %% Container-Styling
    style Guardrails fill:#f8fafc,stroke:#0284c7,stroke-width:2px,stroke-dasharray: 4 4,rx:8px,ry:8px,color:#0369a1;
    style Col_Left fill:none,stroke:none;
    style Col_Right fill:none,stroke:none;
    style Col_MidLeft fill:none,stroke:none;
    style Col_MidMain fill:none,stroke:none;

    %% Akzentuierte Kanten (Ausgabe- & LLM-Pfade farblich hervorheben)
    linkStyle 1 stroke:#0284c7,stroke-width:2px;
    linkStyle 8 stroke:#16a34a,stroke-width:2px;
```

Diese Schicht ist die am wenigsten ausgereifte im Stack. Es gibt noch kein dominantes Framework und nur wenige breit etablierte Muster. 2024 bedeuteten Leitplanken oft Ein- und Ausgabefilter bei einem Modell. 2026 ruft ein Agent Werkzeuge auf, verändert Daten und startet Prozesse. Leitplanken müssen deshalb Tool-Aufrufe autorisieren, ihre Häufigkeit begrenzen und prüfen, was der Agent tatsächlich getan hat. Dafür müssen sie zur Laufzeit verfolgen, was er gerade tut. Als Sicherheitscheckliste eignen sich die [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/). Speziell für MCP gibt es die [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/), die noch im Beta-Stadium sind.

NeMo Guardrails kann in [Version 0.25.0](https://docs.nvidia.com/nemo/guardrails/latest/about/release-notes.html) auch Argumente und Ergebnisse einzelner Tool-Aufrufe prüfen. Die ältere `LLMRails`-Engine und Colang gelten als veraltet und sollen frühestens mit Version 0.27.0 entfallen. Neue Projekte sollten darauf nicht mehr aufbauen.

> [!TIP] Sicherheitsschicht<br>
> Wenn Agenten Aufgaben aneinander delegieren, werden Leitplanken nicht automatisch weitergegeben. Dafür gibt es noch keine allgemeine Lösung, die Autorisierung muss selbst entwickelt werden.

---

## Stack nach Agententyp

Der Agententyp bestimmt, welche Schichten Aufwand brauchen und welche Werkzeuge infrage kommen:

```mermaid
flowchart TD
    START{{Was wird gebaut?}}

    START --> S1[Stateless<br>Tool Caller]
    START --> S2[Mehrstufiger<br>Workflow]
    START --> S3[Agent der<br>lernt]
    START --> S4[Multi-Agenten-<br>System]

    S1 --> T1[Provider SDK<br>+ MCP + Postgres]
    S2 --> T2[LangGraph<br>+ MCP + Eval]
    S3 --> T3[Memory-First<br>+ Vektordatenbank + Eval]
    S4 --> T4[LangGraph / CrewAI<br>+ Full Stack]

    T1 --> R1([Einfachster Weg<br>In Tagen deploybar])
    T2 --> R2([Produktionsstandard<br>Wochen bis Produktion])
    T3 --> R3([Schwierigste Speicherfrage<br>Orchestrierung ist einfach])
    T4 --> R4([Höchste Komplexität<br>Eval zuerst bauen])

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;

    class START input;
    class T1,T2,T3,T4 target;
    class R1,R2,R3,R4 output;
```

| Agententyp | Beispiele | Stack |
|---|---|---|
| **Stateless Tool Caller** | Fragen beantworten, Bestellung nachschlagen, Inventar prüfen | Provider SDK + MCP + Postgres. Kein Framework, keine Vektordatenbank. |
| **Mehrstufiger Workflow** | Rückerstattung End-to-End, PR-Überprüfung, Support-Ticket-Triage | LangGraph + MCP + Evaluierung. Evals vor dem Einsatz erstellen. |
| **Agent, der lernt** | Erinnert sich an Präferenzen, verfolgt Kontext über Wochen | Memory-First-Architektur + Vektordatenbank + Evaluierung. |
| **Multi-Agenten-System** | Agenten delegieren an andere Agenten, parallele Workflows | Full Stack. Evaluierungsinfrastruktur aufbauen, bevor der zweite Agent gebaut wird. |

---


## Schichten im Betrieb

Für den Betrieb braucht es wiederholbare Evaluation, Kontrollen an den Werkzeugaufrufen und eine bewusst gewählte Speicherstrategie. Einzelne gelungene Demos reichen nicht aus, um diese Punkte zu beurteilen.

Anbieter und Frameworks verändern ihre Schnittstellen laufend. Bei einer Störung hilft die Schichtentrennung, die Ursache einzugrenzen: Modell, Tool, Speicher, Orchestrierung oder Evaluation.

---

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) | Wie werden die Kontroll- und Qualitätsschichten eines Agentenlaufs verbunden? |
| [Produktionsreife Anwendung]({{ '/06-praxis-betrieb/aus-entwicklung-ins-deployment.html' | relative_url }}) | Wie wird der Übergang vom Jupyter Notebook zur produktionsreifen Anwendung technisch umgesetzt? |
| [Vom Modell zur Anwendung]({{ '/06-praxis-betrieb/vom-modell-zum-produkt-langchain-oekosystem.html' | relative_url }}) | Welche LangChain-Komponenten sind für den Produktionseinsatz relevant? |
| [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) | Welche Architekturpattern gibt es für Agenten auf konzeptioneller Ebene? |

---

**Version:** 1.3<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.





