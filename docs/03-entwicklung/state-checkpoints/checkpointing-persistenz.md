---
layout: default
title: Checkpointing & Persistenz
parent: "State & Checkpoints"
grand_parent: "Entwicklung"
nav_order: 2
description: Checkpointing und Persistenz in LangGraph für unterbrechbare und wiederaufnehmbare Agenten-Workflows
has_toc: true
redirect_from: ["/04-agenten-implementierung/ablauf-zustand/checkpointing-persistenz.html"]
---

# Checkpointing & Persistenz
{: .no_toc }

> **Im Agent Lab ausprobieren:** [State & Checkpoints]({{ '/visualisierungen/agent_patterns_lab/#checkpoints' | relative_url }}){:target="_blank" rel="noopener"}  .

> **Ein Checkpoint hält den Arbeitszustand eines Agenten fest: Nachrichten, Zwischenergebnisse und den nächsten Schritt.**

**Einstieg:** Wie Arbeitsdaten aufgebaut sind, erklärt [State Management](state-management.html). Übe im [Lab: State & Checkpoints]({{ '/visualisierungen/agent_patterns_lab/#checkpoints' | relative_url }}){:target="_blank" rel="noopener"}: vor der Freigabe speichern, die Seite neu laden, dieselbe Session-ID eingeben und den Checkpoint ausdrücklich laden. Erst danach wird der nächste Schritt ausgeführt oder die Freigabe erteilt. Die lokale Browsersimulation bewahrt einen Checkpoint pro Session-ID; erneutes Speichern ersetzt ihn. Sie führt keine Verlaufshistorie und ersetzt keine produktive LangGraph-Persistenz.

**Prüfregel für die Lernsimulation:** Arbeitsstand und gespeicherter Checkpoint werden getrennt angezeigt. Laden ersetzt den aktuellen Arbeitsstand und führt keinen Arbeitsschritt automatisch aus. Ein neuer Lauf verändert einen vorhandenen Checkpoint erst durch ausdrückliches Speichern. Checkpointing kann sitzungsbezogenes Kurzzeitgedächtnis bereitstellen; sitzungsübergreifendes Langzeit-Memory ist davon zu unterscheiden.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Warum Checkpointing überhaupt gebraucht wird

Flüchtiger State geht beim Prozessende verloren. Ein Checkpointer hält Zustände nach Ausführungsschritten fest und ermöglicht die Wiederaufnahme einer Sitzung. Damit die Daten auch einen Prozessneustart überstehen, braucht er einen persistenten Speicher; reiner In-Memory-Speicher genügt dafür nicht.

**Typischer Fehler:** Checkpointing mit Logging zu verwechseln. Logs beschreiben, was passiert ist. Checkpoints speichern, von wo aus ein Workflow exakt weiterlaufen kann.

## Ein einfaches Beispiel

Vor einer kritischen Aktion soll ein Agent auf Freigabe warten. Ohne Persistenz wäre der Zustand zwischen Anfrage und Freigabe verloren, sobald der Prozess endet oder neu startet. Mit Checkpointing bleibt der Graph an genau dieser Stelle erhalten.

Dasselbe gilt für längere Konversationen. Wenn ein Nutzer zuerst den eigenen Namen nennt und später danach fragt, muss dieser Zustand an eine Sitzung gebunden bleiben. In LangGraph geschieht das über Threads und Checkpoints.

## Was ein Checkpoint in LangGraph eigentlich ist

LangGraph speichert nach Ausführung eines Knotens einen Snapshot des aktuellen States. Dieser **Snapshot** gehört zu einer bestimmten Sitzung und kann später wieder aufgerufen werden. Praktisch entsteht dadurch eine Folge gespeicherter Zustände, über die sich ein Workflow vorwärts und bei Bedarf auch rückwärts nachvollziehen lässt.

```mermaid
flowchart LR
    S([START]) --> N1[Node A]
    N1 -->|Checkpoint 1| N2[Node B]
    N2 -->|Checkpoint 2| N3[Node C]
    N3 -->|Checkpoint 3| E([END])

    CP1[(Checkpoint 1)] -.->|gespeichert| N1
    CP2[(Checkpoint 2)] -.->|gespeichert| N2
    CP3[(Checkpoint 3)] -.->|gespeichert| N3

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class S input;
    class E output;
    class CP1,CP2,CP3 target;
```

Für den Einstieg genügen vier Begriffe. Ein Thread ist eine Sitzung, typischerweise identifiziert durch eine `thread_id`. Ein Checkpoint ist ein gespeicherter Snapshot dieses States. Jede gespeicherte Version besitzt eine eigene Checkpoint-ID. Ein Namespace dient zur zusätzlichen organisatorischen Trennung mehrerer Thread-Gruppen.

| Begriff | Bedeutung |
|---|---|
| Thread | eine Sitzung oder Konversation |
| Checkpoint | gespeicherter Snapshot des States |
| Checkpoint-ID | eindeutige Kennung eines Snapshots |
| Namespace | organisatorische Trennung mehrerer Thread-Bereiche |

## Warum die Thread-ID entscheidend ist

Die `thread_id` entscheidet, ob ein neuer Aufruf als Fortsetzung oder als neue Sitzung behandelt wird. Wird dieselbe ID erneut verwendet, lädt LangGraph den dazugehörigen Verlauf. Wird eine andere ID verwendet, beginnt ein neuer Thread.

```python
from langchain_core.prompts import ChatPromptTemplate

config = {"configurable": {"thread_id": "nutzer-123-session-1"}}

request_prompt = ChatPromptTemplate([
    ('user', 'Mein Name ist Mara Vogt.'),
])
messages = request_prompt.format_messages()
result1 = agent.invoke(
    {"messages": messages},
    config=config
)

request_prompt = ChatPromptTemplate([
    ('user', 'Wie heisse ich?'),
])
messages = request_prompt.format_messages()
result2 = agent.invoke(
    {"messages": messages},
    config=config
)
```

In diesem einfachen Beispiel bleibt der Gesprächskontext erhalten, weil beide Aufrufe dieselbe Thread-ID verwenden. Genau daran hängen in der Praxis Sitzungsfortsetzung, Zuordnung zu Nutzern und spätere Wiederaufnahme.

Ein Checkpointer lohnt sich bei parallelen Nutzern, unterbrochenen Sitzungen oder Gesprächen über mehrere Anfragen hinweg.

## Welche Checkpointer-Typen es gibt

LangGraph bietet unterschiedliche Checkpointer für unterschiedliche Reifestufen eines Projekts. Für erste Demos reicht In-Memory-Speicherung. Für lokale Prototypen ist SQLite oft ausreichend. Für produktive Umgebungen mit mehreren Nutzern wird typischerweise eine persistente Datenbank wie PostgreSQL benötigt.

### InMemorySaver

`InMemorySaver` ist schnell und ohne externe Abhängigkeit nutzbar, verliert aber alle Daten beim Neustart. Deshalb eignet er sich gut für Entwicklung, Tests und kleine Demos, aber nicht für echte Sitzungsfortsetzung nach Prozessende.

```python
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()
agent = agent_builder.compile(checkpointer=checkpointer)
```

### SqliteSaver

`SqliteSaver` speichert Checkpoints dateibasiert und ist damit ein sinnvoller Zwischenschritt für lokale Anwendungen oder Prototypen. Der Einrichtungsaufwand bleibt niedrig, die Persistenz ist aber bereits real.

```python
from langgraph.checkpoint.sqlite import SqliteSaver

with SqliteSaver.from_conn_string("checkpoints.db") as checkpointer:
    agent = agent_builder.compile(checkpointer=checkpointer)
    result = agent.invoke(inputs, config=config)
```

### AsyncSqliteSaver und PostgresSaver

Für asynchrone Anwendungen gibt es `AsyncSqliteSaver`. Für produktive Mehrnutzerumgebungen ist `PostgresSaver` meist die naheliegende Wahl, weil Persistenz, Skalierung und paralleler Zugriff dort besser aufgehoben sind.

```python
from langgraph.checkpoint.postgres import PostgresSaver
import psycopg

with psycopg.connect("postgresql://user:pass@host/db") as conn:
    checkpointer = PostgresSaver(conn)
    checkpointer.setup()
    agent = agent_builder.compile(checkpointer=checkpointer)
```

| Checkpointer | Geeignet für | Grenze |
|---|---|---|
| InMemorySaver | Entwicklung, Tests, Demos | kein Zustand nach Neustart |
| SqliteSaver | lokale Prototypen, kleinere Anwendungen | begrenzter als echte Produktionsdatenbank |
| PostgresSaver | Produktionssysteme, mehrere Nutzer | höherer Betriebsaufwand |

## Eine einfache Entscheidungshilfe

```mermaid
flowchart TD
    A{Persistenz nötig?}
    A -->|Nein| B[InMemorySaver]
    A -->|Ja| C{Produktionsumgebung?}
    C -->|Nein| D[SqliteSaver]
    C -->|Ja| E[PostgresSaver]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;

    class A,C metric;
    class B,D,E output;
```

Nicht geeignet, wenn: Ein In-Memory-Checkpointer für einen produktiven Agenten mit echter Sitzungsfortsetzung oder HITL-Freigaben eingesetzt wird. Dann wäre der zentrale Vorteil von Checkpointing beim Neustart sofort verloren.

## Ein vollständiges Beispiel für eine Multi-Turn-Konversation

Das folgende Minimalbeispiel zeigt, wie ein Checkpointer an einen einfachen Chat-Graphen gebunden wird. Die eigentliche Fachlogik ist klein. Entscheidend ist, dass die Sitzung über die `thread_id` wiedergefunden werden kann.

```python
from langchain_core.prompts import ChatPromptTemplate

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE

class BriefingState(TypedDict):
    messages: Annotated[list, add_messages]

llm = init_chat_model(BASELINE)

def chat_node(state: BriefingState) -> BriefingState:
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

agent_builder = StateGraph(BriefingState)
agent_builder.add_node("chat", chat_node)
agent_builder.add_edge(START, "chat")
agent_builder.add_edge("chat", END)

checkpointer = InMemorySaver()
briefing_agent = agent_builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "user-42"}}

request_prompt = ChatPromptTemplate([
    ('user', 'Mein Name ist Mara Vogt.'),
])
messages = request_prompt.format_messages()
briefing_agent.invoke(
    {"messages": messages},
    config=config
)

request_prompt = ChatPromptTemplate([
    ('user', 'Wie heisse ich?'),
])
messages = request_prompt.format_messages()
result = briefing_agent.invoke(
    {"messages": messages},
    config=config
)
```

Dieses Beispiel ist didaktisch einfach, aber es zeigt den Kern: Der zweite Aufruf setzt denselben Thread fort, statt neu zu beginnen.

## Den aktuellen State und die Historie abrufen

Checkpointing wird besonders nützlich, wenn der gespeicherte Zustand aktiv inspiziert wird, statt nur im Hintergrund zu laufen. LangGraph erlaubt es, den aktuellen State eines Threads abzurufen und frühere Checkpoints durchzugehen.

```python
state = briefing_agent.get_state(config)
print(state.values)
print(state.next)
print(state.config)

for checkpoint in briefing_agent.get_state_history(config):
    cid = checkpoint.config["configurable"]["checkpoint_id"]
    n_msgs = len(checkpoint.values.get("messages", []))
    print(f"Checkpoint {cid}: {n_msgs} Nachrichten")
```

Gerade für Debugging, Nachvollziehbarkeit und spätere Fehleranalyse ist diese Sicht oft wichtiger als eine bloße Erfolgs- oder Fehlermeldung.

## Warum Human-in-the-Loop ohne Checkpointing nicht sauber funktioniert

Sobald ein Agent an einer kritischen Stelle pausieren und auf eine menschliche Entscheidung warten soll, braucht der Workflow eine persistente Stelle zum Anhalten. `interrupt()` ist genau dafür gedacht. Der Graph stoppt, der State bleibt erhalten und kann später mit einer Entscheidung fortgesetzt werden.

```python
from langgraph.types import interrupt, Command

def critical_action_node(state: BriefingState) -> BriefingState:
    decision = interrupt({
        "question": "Soll ich das Briefing wirklich an den Steuerkreis senden?",
        "recipient": "steuerkreis@example.org"
    })

    if decision == "ja":
        return {"messages": [{"role": "assistant", "content": "Briefing gesendet."}]}
    return {"messages": [{"role": "assistant", "content": "Briefing abgebrochen."}]}

briefing_agent.invoke(inputs, config=config)
briefing_agent.invoke(Command(resume="ja"), config=config)
```

```mermaid
flowchart LR
    A([START]) --> B[Aufgabe bearbeiten]
    B --> C{Kritische Aktion}
    C -->|interrupt| D[(Checkpoint gespeichert)]
    D --> E[Mensch entscheidet]
    E -->|resume| F[Aktion ausfuehren]
    F --> G([END])

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class A input;
    class C,E metric;
    class G output;
    class D target;
```

> [!WARNING] interrupt() braucht einen Checkpointer<br>
> Ohne kompilierten Checkpointer kann ein unterbrochener Workflow nicht zuverlässig wieder aufgenommen werden. `agent_builder.compile(checkpointer=...)` ist dafür zwingend.

## Time Travel: warum frühere Zustände nützlich sind

Der gespeicherte Verlauf erlaubt außerdem, zu einem früheren Punkt zurückzugehen und von dort einen neuen Pfad zu testen. Genau deshalb wird in LangGraph oft von Time Travel gesprochen.

```python
from langchain_core.prompts import ChatPromptTemplate

history = list(briefing_agent.get_state_history(config))
earlier = history[3]

request_prompt = ChatPromptTemplate([
    ('user', 'Versuche es anders.'),
])
messages = request_prompt.format_messages()
result = briefing_agent.invoke(
    {"messages": messages},
    config=earlier.config
)
```

Typische Anwendungsfälle sind Fehlerkorrektur, alternatives Routing, schrittweises Debugging oder der Vergleich zweier Varianten aus derselben Ausgangslage.

## Was in der Praxis schnell schiefgeht

Eine häufige Fehlerquelle ist eine zu generische `thread_id`. Wenn mehrere Nutzer versehentlich denselben Thread teilen, vermischen sich Zustände. Ebenso problematisch ist es, einen Checkpointer zu vergessen und dann `interrupt()` zu verwenden. Auch direkte Mutation des States ist riskant, weil dadurch schwer nachvollziehbare Seiteneffekte entstehen können.

```python
# Falsch: alle Nutzer teilen einen Thread
config = {"configurable": {"thread_id": "global"}}

# Richtig: pro Nutzer oder Session eigener Thread
config = {"configurable": {"thread_id": f"user_{user_id}"}}
```

```python
# Falsch: State direkt mutieren
def bad_node(state):
    state["messages"].append("neue Nachricht")
    return state

# Richtig: neue Werte zurückgeben
def good_node(state):
    return {"messages": [{"role": "assistant", "content": "neue Nachricht"}]}
```

## Best Practices für Entwicklerprojekte

Thread-IDs sollten eindeutig und nachvollziehbar sein. Der State sollte nicht unnötig groß werden, weil jeder Checkpoint den gesamten Zustand speichert. Deshalb kann es sinnvoll sein, ältere Nachrichten vor dem Speichern zu kürzen oder zu verdichten. Datenbank-Checkpointer sollten sauber über Context Manager geöffnet und geschlossen werden.

```python
from langchain_core.messages import trim_messages

def trim_node(state: BriefingState) -> BriefingState:
    trimmed = trim_messages(
        state["messages"],
        max_tokens=4000,
        strategy="last",
        token_counter=llm,
    )
    return {"messages": trimmed}
```

```python
with SqliteSaver.from_conn_string("db.sqlite") as checkpointer:
    briefing_agent = agent_builder.compile(checkpointer=checkpointer)
    result = briefing_agent.invoke(inputs, config=config)
```

Checkpointer sind nützlich, wenn Multi-Turn-Sitzungen wachsen, der State viele Nachrichten enthält oder mehrere Personen parallel arbeiten.

## Checkpointing in der Praxis
Für den Einstieg reicht meist schon ein klares mentales Modell: Ein Checkpointer macht aus einem flüchtigen Ablauf eine wiederaufnehmbare Sitzung. Wer Multi-Turn-Gespräche, HITL-Freigaben oder Fehlertoleranz bauen will, braucht diese Grundlage früh.

Entwickler unterschätzen oft, dass Checkpointing kein Luxus für große Produktionssysteme ist. Schon kleine Kursprojekte mit Unterbrechung, Freigabe oder Sitzungsfortsetzung profitieren sofort davon.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [State Management]({{ '/03-entwicklung/state-checkpoints/state-management.html' | relative_url }}) | Wie ist der State aufgebaut, der durch Checkpoints gespeichert wird? |
| [Memory-Systeme]({{ '/03-entwicklung/state-checkpoints/memory-systeme.html' | relative_url }}) | Wie unterscheidet sich langfristiges Gedächtnis von sitzungsbezogener Persistenz? |
| [Human-in-the-Loop]({{ '/03-entwicklung/state-checkpoints/human-in-the-loop.html' | relative_url }}) | Wie werden Unterbrechung, Freigabe und Wiederaufnahme praktisch gestaltet? |

---

**Version:** 1.2<br>
**Stand:** Oktober 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.


