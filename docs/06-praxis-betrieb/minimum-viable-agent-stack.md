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

Ein Agent ist nicht ein Chatbot mit mehr Prompts. Ein Chatbot braucht Inferenz und vielleicht RAG. Ein Agent benötigt Zustandsverwaltung über mehrstufige Ausführung, Werkzeugzugriff der von Protokollen gesteuert wird, Speicher der über Sitzungen hinweg erhalten bleibt, autonome Schlussschleifen und Leitplanken, die das Verhalten in Echtzeit einschränken. Das sind grundlegend andere Infrastrukturprobleme.

**Faustregel**: Komplexität wird hinzugefügt, wenn etwas Bestimmtes kaputtgeht — nicht vorher.

> [!NOTE] Abgrenzung<br>
> Diese Seite ordnet **Infrastruktur und Produkte** je Schicht ein: Einstiegspunkt, Anbieter, Wechselkriterium. Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) beschreibt die Verantwortungsbereiche im eigenen Code; dort steht auch die Zuordnung der Begriffe beider Modelle. Die Begriffe der beiden Modelle sind nicht deckungsgleich, weil die Leitfragen verschieden sind: hier „Welches Produkt wähle ich?", dort „Welche Verantwortung baue ich?".

### Die sechs Schichten

```text
1 · Models & Inference    →  Closed APIs · Open-weight APIs · Self-hosted
2 · Protocols & Tools     →  MCP · Browser Use · ACP / A2A
3 · Memory & Knowledge    →  pgvector · Pinecone · Neo4j · Mem0
4 · Frameworks & SDKs     →  LangGraph · OpenAI SDK · CrewAI · ADK
5 · Eval & Observability  →  LangSmith · Langfuse · Braintrust · Arize
6 · Guardrails & Safety   →  NeMo Guardrails · OWASP MCP Top 10
```

### Übersichtstabelle

| Schicht                     | Hier beginnen                                       | Wann aktualisieren                                               |
| --------------------------- | --------------------------------------------------- | ---------------------------------------------------------------- |
| **Model Serving**           | Anthropic oder OpenAI API                           | Selbst-hosten, wenn Kosten oder Latenz es erfordern              |
| **Protokolle & Werkzeuge**  | MCP                                                 | Nicht ändern — es ist der Standard                               |
| **Speicher & Wissen**       | ChromaDB, Postgres (pgvector) + In-Context-Speicher | Dedizierte Vektor-DB ab 10M+ Embeddings                          |
| **Frameworks**              | Provider SDK (einfach) oder LangGraph (komplex)     | Wenn das SDK zu eng wird                                         |
| **Eval & Observability**    | LangSmith, Langfuse oder Braintrust                 | Wenn benutzerdefinierte Evals im großen Maßstab gebraucht werden |
| **Guardrails & Sicherheit** | NeMo Guardrails + eigene Richtlinienschicht         | Wenn die Agentenzahl die manuelle Überprüfung übersteigt         |

### Bewertungsrahmen

Bei der Werkzeugauswahl auf jeder Schicht helfen drei Fragen:

**Wie viel Zustand muss verwaltet werden?** Ein zustandsloser Tool-Aufruf und ein Agent mit mehreren Sitzungen stellen unterschiedliche technische Anforderungen. Speicher und Frameworks verdienen besondere Aufmerksamkeit, wenn Zustand über mehrere Schritte oder Sitzungen erhalten bleiben soll.

**Wie viel Vendor-Lock-in ist tolerierbar?** MCP ist ein offener Standard, Provider-SDKs sind es nicht. Jede Werkzeugwahl erhöht oder verringert, wie schmerzhaft die nächste Migration sein wird.

**Wie groß ist die Lücke zwischen Demo und Produktion?** Einige Schichten (Modell-Serving) haben fast keinen Spalt. Andere (Bewertung, Leitplanken) haben eine erhebliche. Die Schicht, in der die Lücke am deutlichsten spürbar ist, verdient die erste Investition.

---

## Schicht 1: Modelle & Inferenz

Wie das Modell ausgeführt wird, das den Agenten antreibt: API-Aufruf, verwalteter Open-Weight-Anbieter oder selbst gehostet.

| Ansatz | Key Players | Am besten für |
|---|---|---|
| **Closed APIs** | OpenAI, Anthropic, Google | Schnellster Start, neueste Fähigkeiten |
| **Open-weight APIs** | Together AI, Fireworks, Groq | Günstigere Kosten, offene Modelle auf verwalteter Infrastruktur |
| **Self-hosted** | vLLM, SGLang, Ollama | Volle Kontrolle, niedrigste Stückkosten bei Skalierung |

Diese Schicht wird zur Ware gemacht. Modellunterschiede sind jedes Quartal weniger wichtig — die eigentliche Entscheidung ist die Abwägung von Kosten und Latenz, nicht welches Modell "am klügsten" ist. API-Aufrufe sind zustandslos und damit die am einfachsten zu verwaltende Schicht. Das Lock-in-Risiko ist bei geschlossenen APIs hoch (ein Anbieterwechsel bedeutet, Prompts neu abzustimmen und die Eval-Suite erneut zu testen) und bei Open-Weight niedrig. Die Lücke zwischen Demo und Produktion ist die kleinste im Stack: der Demo-API-Aufruf ist identisch mit dem Produktions-Aufruf.

> [!TIP] Modellschicht<br>
> Selbsthosten lohnt sich, wenn der Umfang der Agentenanrufe API-Preise unmöglich macht oder wenn Latenzen unter 100 ms benötigt werden, die API-Roundtrips nicht liefern können.

---

## Schicht 2: Protokolle & Werkzeuge

Wie der Agent externe Tools und APIs aufruft — über MCP-Server, Browser-Automatisierung oder Agent-zu-Agent-Protokolle.

| Protokoll / Tool | Einsatz | Einordnung |
|---|---|---|
| **MCP** | Agenten mit externen Tools verbinden | Einheitliche Schnittstelle; Server und Berechtigungen müssen geprüft werden. |
| **Function Calling** | Tools über die jeweilige Modell-API aufrufen | Abhängig von Modell und Provider. |
| **Browser Use** | Webseiten über einen Browser bedienen | Nur mit klar begrenzten Aktionen und Berechtigungen einsetzen. |
| **ACP / A2A** | Agenten über definierte Nachrichten kommunizieren lassen | Implementierungen und Kompatibilität vor der Nutzung prüfen. |

MCP standardisiert die Verbindung zwischen Agent und Tool. Die Protokollwahl löst jedoch keine Sicherheitsfragen: Server, Tool-Beschreibungen, Eingaben und Berechtigungen bleiben Teil der Anwendung und müssen geprüft werden. Die Zustandsverwaltung liegt meist in einer übergeordneten Framework- oder Anwendungsschicht.

> [!TIP] Protokollschicht<br>
> MCP beschreibt die Verbindung zu Werkzeugen. Für Agent-zu-Agent-Kommunikation unterscheiden sich Protokolle und Implementierungen; die benötigte Koordination muss zur Anwendung passen.

---

## Schicht 3: Gedächtnis & Wissen

Wie der Agent speichert und abruft, was er weiß — In-Context-Zustand, Vektorsuche oder persistente Speicher über Sitzungen hinweg. Alle drei Stufen führen in denselben Bereich: das Kontextfenster, das der Agent bei jedem Aufruf sieht.

| Stufe | Key Players | Am besten für |
|---|---|---|
| **In-context memory** | Memory blocks, System-Prompt-Zustand | Strukturierter Zustand, der bei jeder Runde gelesen und geschrieben wird |
| **External recall** | pgvector, Pinecone, Qdrant, Neo4j GraphRAG | Relevanten Kontext auf Abruf abrufen (RAG) |
| **Persistent learned state** | Mem0, Zep, Letta | Agenten, die Nutzer und Aufgaben über Sitzungen hinweg erinnern |

Für einen ersten Agenten reicht oft der Gesprächsverlauf. Eine Vektorsuche wird sinnvoll, wenn der relevante Bestand nicht mehr in den verfügbaren Kontext passt. Sitzungsübergreifendes Gedächtnis braucht zusätzlich Regeln für Aktualität, Zugriff und Löschung. Vor der Wahl eines spezialisierten Speichers sollten Datenmodell, Exportmöglichkeiten und spätere Wechselkosten geprüft werden.

> [!TIP] Speicherschicht<br>
> Dedizierte Speicherinfrastruktur (Letta, Zep, Mem0) verdient sich dort, wo Agenten Speicher zwischen Instanzen teilen oder den Zustand zwischen Modellanbieter-Wechseln aufrechterhalten müssen.

---

## Schicht 4: Frameworks & SDKs

Wie Modellaufrufe, Werkzeugnutzung und Steuerfluss miteinander verbunden werden — über das integrierte Toolkit eines Anbieters, ein graphbasiertes Framework wie LangGraph oder Rohcode.

| Ansatz | Key Players | Am besten für |
|---|---|---|
| **Provider SDKs** | OpenAI Agents SDK, Google ADK | Binden die Anwendung an die jeweilige Anbieter-Schnittstelle. |
| **Graph-based orchestration** | LangGraph | Für zustandsbehaftete Abläufe und explizite Verzweigungen. |
| **Multi-agent frameworks** | CrewAI, AutoGen/AG2, Smolagents | Rollenbasierte Kollaboration, Multi-Agenten-Systeme |
| **Memory-first** | Letta | Agenten, die über Sitzungen hinweg lernen |
| **Build-it-yourself** | Provider API + MCP + thin wrapper | Einfache Agenten, maximale Kontrolle |

> [!WARNING] LangChain ≠ LangGraph<br>
> LangChain stellt unter anderem Modell-, Prompt- und Tool-Integrationen bereit. LangGraph bildet Zustand und Steuerfluss ab. Beide lassen sich kombinieren; ob das sinnvoll ist, hängt vom Ablauf und den benötigten Integrationen ab.

Ein einfacher Agent mit wenigen Tools benötigt nicht automatisch ein Graph-Framework. LangGraph wird interessant, wenn Zustand, Verzweigungen, Wiederaufnahme oder menschliche Freigaben explizit gesteuert werden sollen. Frameworks unterscheiden sich in ihren APIs; ein Wechsel kann deshalb Anpassungen am Orchestrierungscode erfordern. Für den Betrieb sind außerdem Fehlerbehandlung, Wiederholungen und Ausfallpfade einzuplanen.

> [!TIP] Framework-Schicht<br>
> Die Wahl des Frameworks beeinflusst spätere Wechselkosten. Für jede Integration ist zu prüfen, welche Teile sich unverändert übertragen lassen.

---

## Schicht 5: Bewertung & Beobachtbarkeit

Wie gemessen wird, ob der Agent seine Arbeit erfüllt — Läufe nachverfolgen, Ergebnisse bewerten und Regressionen erkennen, bevor Nutzer es tun.

Viele Teams überspringen Evaluation, bis in der Produktion etwas sichtbar schiefgeht. Bis dahin wird oft anhand einzelner Traces debuggt. Das Problem bei Agenten: Ein Lauf kann zwölf Schritte haben, in Schritt 3 das falsche Werkzeug wählen und danach trotzdem sauber weiterlaufen. Wer nur das Endergebnis prüft, findet die Ursache kaum. Das Lock-in-Risiko ist moderat, weil viele Tools OpenTelemetry-Traces exportieren. Die Demo-Produktions-Lücke ist auf dieser Schicht besonders groß.

> [!TIP] Evaluierungsschicht<br>
> Aktuelle Evaluierungswerkzeuge sind am stärksten für Einzelrunden- und Werkzeugaufruf-Bewertungen. Multi-Agenten-Bewertung und Long-Horizon-Task-Assessment sind ungelöste Probleme — wer diese Anforderungen hat, braucht eine maßgeschneiderte Evaluierungsinfrastruktur.

---

## Schicht 6: Leitplanken & Sicherheit

Wie der Agent davon abgehalten wird, Dinge zu tun, die er nicht sollte — Eingaben filtern, Toolaufrufe autorisieren und Ausgaben validieren.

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

Dies ist die am wenigsten ausgereifte Schicht im Stack. Es gibt noch kein dominantes Rahmenwerk und nur wenige breit etablierte Muster. 2024 bedeuteten Leitplanken oft Ein- und Ausgabefilter bei einem Modell. 2026 ruft ein Agent Werkzeuge auf, verändert Daten und startet Prozesse. Leitplanken müssen deshalb Tool-Aufrufe autorisieren, Raten begrenzen und prüfen, was der Agent tatsächlich getan hat. Die OWASP MCP Top 10 (Beta) liefern dafür eine erste Sicherheitscheckliste für tool-verbundene Agenten. Das Zustandsproblem: Leitplanken müssen wissen, was der Agent gerade tut, um den nächsten Schritt begrenzen zu können. Das erfordert Statusverfolgung zur Laufzeit.

> [!TIP] Sicherheitsschicht<br>
> Bei Multi-Agenten-Workflows, bei denen Agenten sich gegenseitig delegieren, ist die Leitplanken-Propagation über Agentengrenzen hinweg ein ungelöstes Problem. Es braucht benutzerdefinierte Autorisierungslogik.

---

## Stack nach Agententyp

Der Agententyp bestimmt, in welche Schichten investiert wird und welche Werkzeuge jeweils gewählt werden:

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


## Das große Ganze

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

**Version:** 1.2<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.





