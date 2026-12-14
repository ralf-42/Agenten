---
layout: default
title: "LangChain/LangGraph-Cheatsheet"
parent: "Frameworks"
nav_order: 8
description: Kompakte Referenz für LangChain, LangGraph, State, Routing, Checkpointing, Memory und LangSmith im Agenten-Kurs
has_toc: true
redirect_from: ["/05-frameworks/langchain-langgraph-cheatsheet.html"]
---

# Cheatsheet

> **Kurzreferenz für Agenten-Notebooks: Wann reicht LangChain, wann braucht es LangGraph, und wo gehören State, Memory und LangSmith hin?**

---

Diese Seite ist eine kompakte Nachschlagehilfe für Notebooks. Erklärungen und Lernschritte stehen in den [Einsteiger-Guides]({{ '/04-frameworks/' | relative_url }}); verbindliche Muster stehen in [LangChain Best Practices](langchain/langchain-best-practices.html) und [LangGraph Best Practices](langgraph/langgraph-best-practices.html).

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<img src="https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/cheatsheet.png" class="logo" width="750"/>
<p><font color='black' size="2">
KI-generiertes Bild
</font></p>

## Schnellentscheidung

| Frage | Empfehlung |
|---|---|
| Einzelner Modellaufruf, Prompt oder Parser? | LangChain |
| Lineare Pipeline ohne Verzweigung? | LangChain LCEL |
| Agent mit wenigen Tools, ohne eigene Ablaufsteuerung? | LangChain `create_agent()` |
| LLM soll selbst Tools wählen, Ablauf aber sichtbar bleiben? | LangGraph `ToolNode` + `tools_condition` |
| Mehrere Schritte mit Routing, Schleifen oder Gates? | LangGraph `StateGraph` |
| Review, Freigabe oder Unterbrechung? | LangGraph `interrupt()` + `Command(resume=...)` |
| Gesprächsverlauf in einer laufenden Session? | LangGraph Checkpointer + stabile `thread_id` |
| Dauerhafte Präferenzen, Nutzerprofile oder Fakten? | Separates Memory-System |
| Debugging, Tracing oder Evaluation? | LangSmith |

## Import-Spickzettel

```python
from typing import Annotated, Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_core.caches import InMemoryCache
from langchain_core.globals import set_llm_cache
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.types import Command, interrupt
```

## Minimaler LangChain-Baustein

```python
from genai_lib.model_config import WORKER
llm = init_chat_model(WORKER)

prompt = ChatPromptTemplate([
    ("system", "Antworte kurz, konkret und auf Deutsch."),
    ("human", "{frage}"),
])

chain = prompt | llm | StrOutputParser()

antwort = chain.invoke({"frage": "Was ist ein KI-Agent?"})
print(antwort)
```

## LLM-Caching

```python
from langchain_core.caches import InMemoryCache
from langchain_core.globals import set_llm_cache

set_llm_cache(InMemoryCache())

antwort = llm.invoke("Erkläre Tool-Use bei Agenten in einem Satz.")
print(antwort.text)
```

**Regel:** Caching ist für wiederholte Demo-Aufrufe nützlich. Es ist kein Memory: Cache speichert Modellantworten zu identischen Requests, Checkpointing speichert Session- oder Graph-Zustand. Agenten- und Tool-Läufe mit Seiteneffekten nicht blind cachen.

Interaktive Demo: [LLM-Response-Caching]({{ '/visualisierungen/caching/' | relative_url }}){:target="_blank" rel="noopener"} – zeigt den Ablauf von InMemory- und SQLite-Caching bei wiederholten Modellaufrufen.

**Hierher gehören:** Modellaufrufe, Prompt-Vorlagen, Output Parser, Structured Output, lineare RAG-Chains und einfache Agenten mit `create_agent()`.

## Einfacher Agent mit Tools

```python
from langchain_core.prompts import ChatPromptTemplate

from genai_lib.model_config import WORKER
@tool
def quellen_check(thema: str) -> str:
    """Prüft grob, ob ein Thema zum Projektkorpus passt."""
    if thema.lower() in {"rag", "retrieval", "evaluation"}:
        return "Korpusnah: Antwort mit Quelle belegen."
    return "Korpusabdeckung unklar."


agent = create_agent(
    model=init_chat_model(WORKER),
    tools=[quellen_check],
    system_prompt="Du bist ein PMO-Assistent. Nutze Tools für Korpusfragen.",
)

request_prompt = ChatPromptTemplate([
    ('user', 'Prüfe RAG-Evaluation.'),
])
messages = request_prompt.format_messages()
result = agent.invoke({"messages": messages})
print(result["messages"][-1].text)
```

**Regel:** `create_agent()` ist gut für schnelle Agenten. Wenn Routing, Gates, Checkpointing oder HITL explizit sichtbar sein sollen, wechsle zu LangGraph.

## Structured Output

```python
class FrageTypResult(BaseModel):
    kategorie: Literal["definition", "retrieval", "out_of_corpus"] = Field(
        description="Kategorie der Research-Frage"
    )


structured_llm = llm.with_structured_output(FrageTypResult)
ergebnis = structured_llm.invoke("Warum verbessert RAG die Zuverlässigkeit?")
print(ergebnis.kategorie)
```

**Regel:** Für robuste Klassifikation oder Extraktion nicht nur JSON im Prompt verlangen, sondern `with_structured_output()` mit Pydantic-Schema nutzen.

## Minimaler LangGraph-State

```python
class PmoState(TypedDict):
    messages: Annotated[list, add_messages]
    routing: str
    antwort: str
```

**State enthält nur, was zwischen Nodes gebraucht wird.**

| Gehoert in den State | Besser nicht in den State |
|---|---|
| Nachrichtenverlauf | grosse Dokumente |
| Routing-Entscheidung | komplette Vektorindizes |
| Zwischenergebnis für nächste Node | temporäre lokale Hilfsvariablen |
| Freigabe-Status | API-Keys oder Secrets |
| Fehlerstatus | rohe Debug-Logs |

## Minimaler StateGraph

```python
def analyse_node(state: PmoState) -> dict:
    frage = state["messages"][-1].text
    routing = "retrieval" if "rag" in frage.lower() else "definition"
    return {"routing": routing}


def antwort_node(state: PmoState) -> dict:
    return {"antwort": f"Gewählter Pfad: {state['routing']}"}


agent_builder = StateGraph(PmoState)
agent_builder.add_node("analyse", analyse_node)
agent_builder.add_node("antwort", antwort_node)
agent_builder.add_edge(START, "analyse")
agent_builder.add_edge("analyse", "antwort")
agent_builder.add_edge("antwort", END)

agent = agent_builder.compile()
```

## Conditional Routing

```python
def category_router(state: PmoState) -> Literal["definition", "retrieval"]:
    return state["routing"]


def definition_node(state: PmoState) -> dict:
    return {"antwort": "Definitionspfad: kurz erklären."}


def retrieval_node(state: PmoState) -> dict:
    return {"antwort": "Retrievalpfad: Korpus abrufen und Quellen nennen."}


agent_builder = StateGraph(PmoState)
agent_builder.add_node("analyse", analyse_node)
agent_builder.add_node("definition", definition_node)
agent_builder.add_node("retrieval", retrieval_node)
agent_builder.add_edge(START, "analyse")
agent_builder.add_conditional_edges(
    "analyse",
    category_router,
    {
        "definition": "definition",
        "retrieval": "retrieval",
    },
)
agent_builder.add_edge("definition", END)
agent_builder.add_edge("retrieval", END)

agent = agent_builder.compile()
```

**Regel:** Router-Funktionen entscheiden nur. Die eigentliche Arbeit gehört in Nodes.

## Qualitätsgate mit Schleife

```python
class QualityState(TypedDict):
    antwort: str
    score: float
    versuche: int


def check_node(state: QualityState) -> dict:
    score = 0.9 if "Quelle:" in state["antwort"] else 0.4
    return {"score": score, "versuche": state["versuche"] + 1}


def revise_node(state: QualityState) -> dict:
    return {"antwort": state["antwort"] + " Quelle: kurs_korpus.md"}


def quality_router(state: QualityState) -> Literal["revise", END]:
    if state["score"] < 0.7 and state["versuche"] < 2:
        return "revise"
    return END


agent_builder.add_conditional_edges("check", quality_router)
agent_builder.add_edge("revise", "check")
```

**Regel:** Schleifen brauchen Abbruchbedingungen im State, zum Beispiel `versuche` oder `max_iter`.

## Tool-Loop im Graph

```python
@tool
def classify_briefing_request(text: str) -> str:
    """Extrahiert einfache Projektsignale."""
    begriffe = ["entscheidung", "risiko", "action item", "frist", "quelle"]
    treffer = [b for b in begriffe if b in text.lower()]
    return ", ".join(treffer) if treffer else "Keine klaren Signale."


tools = [classify_briefing_request]
llm_with_tools = llm.bind_tools(tools)


class ToolState(TypedDict):
    messages: Annotated[list, add_messages]


def agent_node(state: ToolState) -> dict:
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


agent_builder = StateGraph(ToolState)
agent_builder.add_node("agent", agent_node)
agent_builder.add_node("tools", ToolNode(tools))
agent_builder.add_edge(START, "agent")
agent_builder.add_conditional_edges("agent", tools_condition)
agent_builder.add_edge("tools", "agent")

agent = agent_builder.compile()
```

**Merksatz:** `bind_tools()` macht Tools dem Modell bekannt. `ToolNode` führt Tool-Calls aus. `tools_condition` routet zwischen Tool-Ausführung und `END`.

## Checkpointing ist Session-Gedaechtnis

```python
from langchain_core.prompts import ChatPromptTemplate

checkpointer = InMemorySaver()
agent = agent_builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "research-pia-rag-01"}}

request_prompt = ChatPromptTemplate([
    ('user', 'Merke: Thema ist RAG-Evaluation.'),
])
messages = request_prompt.format_messages()
agent.invoke(
    {"messages": messages},
    config=config,
)

request_prompt = ChatPromptTemplate([
    ('user', 'Was war das Thema?'),
])
messages = request_prompt.format_messages()
result = agent.invoke(
    {"messages": messages},
    config=config,
)
```

**Checkpointing speichert den Graph-State pro `thread_id`.** Das ist ideal für laufende Sessions, Wiederaufnahme und Human-in-the-Loop.

| Begriff | Bedeutung |
|---|---|
| `checkpointer` | Speicher für Graph-Zustände |
| `thread_id` | eindeutige Session-ID |
| `InMemorySaver` | flüchtiger Speicher für Notebooks und Demos |
| `SqliteSaver` | persistenter Speicher für lokale Prototypen |
| Postgres-Checkpointer | persistenter Speicher für produktionsnahe Umgebungen |

## Persistenter Checkpointer

```python
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver


conn = sqlite3.connect("agent_sessions.db", check_same_thread=False)
checkpointer = SqliteSaver(conn)
agent = agent_builder.compile(checkpointer=checkpointer)
```

**Regel:** `InMemorySaver()` ist für Demos. Sobald ein Notebook-Neustart oder mehrere Sessions relevant sind, persistenten Checkpointer nutzen.

## Human-in-the-Loop

```python
class ReviewState(TypedDict):
    entwurf: str
    genehmigt: bool
    finaler_text: str


def review_node(state: ReviewState) -> dict:
    entscheidung = interrupt({
        "frage": "Research-Antwort freigeben?",
        "entwurf": state["entwurf"],
    })
    return {"genehmigt": str(entscheidung).lower() == "ja"}


def publish_node(state: ReviewState) -> dict:
    if not state["genehmigt"]:
        return {"finaler_text": "Nicht veröffentlicht."}
    return {"finaler_text": state["entwurf"]}


agent = agent_builder.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "review-42"}}

agent.invoke(start_state, config=config)
result = agent.invoke(Command(resume="ja"), config=config)
```

**Wichtig:** `interrupt()` braucht einen Checkpointer und eine stabile `thread_id`, sonst kann der Graph nicht sauber fortgesetzt werden.

## Memory ist mehr als Chatverlauf

| Ebene | Zweck | Typische Umsetzung |
|---|---|---|
| Prompt-Kontext | Aktuelle Aufgabe steuern | Systemprompt, Beispiele |
| Message History | Bisheriger Dialog | `add_messages` |
| Checkpointing | Session fortsetzen | LangGraph Checkpointer |
| RAG-Memory | Wissen abrufen | ChromaDB, Retriever |
| Semantisches Memory | Präferenzen/Fakten suchen | Vektorstore + Regeln |
| Langzeit-Memory | Nutzerprofile, Policies | Datenbank + explizite Freigabe |

**Nicht verwechseln:** Ein Checkpointer speichert Zustand. Er entscheidet nicht, was dauerhaft sinnvoll, erlaubt oder relevant ist.

## Multi-Agent Supervisor

```python
class SupervisorState(TypedDict):
    frage: str
    route: str
    tabellenbefund: str
    textbefund: str
    synthese: str
    log: list[str]


def supervisor_node(state: SupervisorState) -> dict:
    if not state["tabellenbefund"]:
        route = "tabellen_worker"
    elif not state["textbefund"]:
        route = "text_worker"
    elif not state["synthese"]:
        route = "synthese_worker"
    else:
        route = "FINISH"
    return {"route": route, "log": state["log"] + [f"Supervisor -> {route}"]}


def supervisor_router(
    state: SupervisorState,
) -> Literal["tabellen_worker", "text_worker", "synthese_worker", END]:
    return END if state["route"] == "FINISH" else state["route"]


agent_builder.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {
        "tabellen_worker": "tabellen_worker",
        "text_worker": "text_worker",
        "synthese_worker": "synthese_worker",
        END: END,
    },
)
```

**Regel:** Supervisor-Pattern nutzen, wenn mehrere spezialisierte Worker koordiniert werden müssen und die Entscheidung im Trace sichtbar sein soll.

## LangSmith im Agenten-Workflow

LangSmith gehört ins Cheatsheet, aber nicht als Memory- oder State-System. Es macht Runs, Node-Schritte, Tool-Calls, HITL-Unterbrechungen und Evaluationen sichtbar.

### Setup-Regel

```python
import os

# Vor dem ersten LangChain-/LangGraph-Import setzen.
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "m05_agenten_cheatsheet"
os.environ["LANGSMITH_ENDPOINT"] = "https://eu.api.smith.langchain.com"
```

**Regel:** `LANGSMITH_ENDPOINT` und `LANGSMITH_TRACING` müssen vor LangChain-/LangGraph-Imports gesetzt sein. `LANGSMITH_PROJECT` gehört in die Setup-Zelle, bevor der erste Trace entsteht.

### Run-Konfiguration

```python
run_cfg = {
    "run_name": "m05_pmo_assistent_demo",
    "tags": ["cheatsheet", "langgraph", "pmo_assistent"],
    "metadata": {
        "kurs": "agenten",
        "version": "1.0",
        "workflow": "pmo-assistent",
    },
}

result = agent.invoke(start_state, config=run_cfg)
```

Bei Sessions wird `thread_id` zusaetzlich in `configurable` gesetzt:

```python
run_cfg = {
    "run_name": "m05_pmo_assistent_demo",
    "tags": ["cheatsheet", "checkpointing"],
    "metadata": {"kurs": "agenten", "workflow": "session"},
}

result = agent.invoke(start_state, config={
    "configurable": {"thread_id": "research-demo-01"},
    **run_cfg,
})
```

### `with_config()` für wiederverwendbare Chains

```python
chain = (prompt | llm | StrOutputParser()).with_config({
    "run_name": "m05_kurzantwort_chain",
    "tags": ["langchain", "snippet"],
    "metadata": {"baustein": "prompt-llm-parser"},
})

antwort = chain.invoke({"frage": "Was ist Checkpointing?"})
```

**Regel:** `with_config()` eignet sich für wiederverwendbare Chains oder Sub-Komponenten. Pro konkretem Lauf kann `invoke(..., config=...)` weitere Tags, Metadaten oder `thread_id` ergänzen.

### Was LangSmith bei LangGraph zeigt

| Ebene | Sichtbar in LangSmith | Nutzen |
|---|---|---|
| Graph-Run | Input, Output, Laufzeit, Status | Gesamtablauf prüfen |
| Node-Run | ein Span pro Node | Routing und Gates nachvollziehen |
| LLM-Run | Prompt, Response, Token, Modell | Prompt-Debugging |
| Tool-Run | Tool-Name, Argumente, Ergebnis | Tool-Nutzung prüfen |
| HITL-Run | `interrupted` und Resume-Run | Freigabeprozesse nachvollziehen |
| Evaluation | Dataset, Experiment, Scores | Regressionen erkennen |

### Mini-Evaluation

```python
from langsmith import Client

client = Client(api_url=os.environ["LANGSMITH_ENDPOINT"])

dataset_name = "m05_a00_briefing_agent_smoke_test"
dataset = client.create_dataset(
    dataset_name=dataset_name,
    description="Kleine Regressionstests für Research-Antworten.",
)

client.create_example(
    inputs={"frage": "Wann ist LangGraph sinnvoll?"},
    outputs={"must_contain": "Routing"},
    dataset_id=dataset.id,
)


def target(inputs: dict) -> dict:
    antwort = chain.invoke({"frage": inputs["frage"]})
    return {"antwort": antwort}


def contains_expected(outputs: dict, reference_outputs: dict) -> bool:
    return reference_outputs["must_contain"].lower() in outputs["antwort"].lower()
```

**Regel:** Evaluation gehört nicht in jede kleine Demo-Zelle. Sie lohnt sich für wiederkehrende Tests: Routing, Quellenpflicht, Out-of-Corpus-Regel, Tool-Gates und HITL-Entscheidungen.

## Typische Fehler

| Fehler | Besser |
|---|---|
| LangGraph für jeden kleinen Modellaufruf verwenden | Erst LangChain, bei Routing/State zu LangGraph wechseln |
| Riesigen State bauen | State klein, explizit und typisiert halten |
| Pydantic als internen Graph-State nutzen | `TypedDict` für State, Pydantic für Ein-/Ausgaben |
| Routing im Prompt verstecken | Routing als `add_conditional_edges` sichtbar machen |
| Router-Funktion laesst LLM arbeiten | Router liest State und entscheidet nur |
| Schleife ohne Abbruch bauen | `versuche`, `max_iter` oder Qualitätsgrenze im State |
| Checkpointing als Langzeit-Memory verstehen | Session-State und Langzeit-Memory trennen |
| `thread_id` jedes Mal neu erzeugen | stabile ID pro Gespräch/Sitzung verwenden |
| `interrupt()` ohne Checkpointer nutzen | Graph mit `checkpointer=...` kompilieren |
| Tools direkt riskante Aktionen ausführen lassen | HITL-Gate vor irreversible Aktionen setzen |
| API-Keys oder Rohdaten im State speichern | Secrets extern halten, State datensparsam gestalten |
| LangSmith als Speicher verstehen | LangSmith für Tracing, Evaluation und Monitoring nutzen |

## Mini-Checkliste für neue Agenten-Notebooks

- [ ] Reicht LangChain oder ist LangGraph wirklich noetig?
- [ ] State als `TypedDict` definiert?
- [ ] Nachrichtenliste mit `Annotated[list, add_messages]` modelliert?
- [ ] Routing als eigene Funktion sichtbar?
- [ ] `with_structured_output()` für Klassifikation/Extraktion genutzt?
- [ ] Tool-Loop mit `bind_tools`, `ToolNode` und `tools_condition` sauber getrennt?
- [ ] Checkpointer nur dort aktiviert, wo Session-State gebraucht wird?
- [ ] Stabile `thread_id` für mehrturnige Beispiele gesetzt?
- [ ] LangSmith `run_name`, `tags` und `metadata` gesetzt?
- [ ] RAG-Retriever ausserhalb des State gehalten?
- [ ] Riskante Aktion mit `interrupt()` oder HITL-Gate abgesichert?
- [ ] Beispiel läuft deterministisch genug für Kurs und Colab?

## Weiterführende Kursseiten

| Thema | Seite |
|---|---|
| LangChain Einstieg | [Einsteiger LangChain](langchain/einsteiger-langchain.html) |
| LangChain Standards | [LangChain Best Practices](langchain/langchain-best-practices.html) |
| LangGraph Einstieg | [Einsteiger LangGraph](langgraph/einsteiger-langgraph.html) |
| LangGraph Standards | [LangGraph Best Practices](langgraph/langgraph-best-practices.html) |
| LangSmith Einstieg | [Einsteiger LangSmith](langsmith/einsteiger-langsmith.html) |
| LangSmith Standards | [LangSmith Best Practices](langsmith/langsmith-best-practices.html) |
| Checkpointing | [Checkpointing & Persistenz](../03-entwicklung/state-checkpoints/checkpointing-persistenz.html) |
| Human-in-the-Loop | [Human-in-the-Loop](../03-entwicklung/state-checkpoints/human-in-the-loop.html) |

---

**Version:** 1.2<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.

