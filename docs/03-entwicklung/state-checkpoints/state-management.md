---
layout: default
title: State Management
parent: "State & Checkpoints"
grand_parent: "Entwicklung"
nav_order: 1
description: "Zustandsverwaltung in LangGraph: State, Reducer, TypedDict und Routing für mehrstufige Workflows"
has_toc: true
redirect_from: ["/04-agenten-implementierung/ablauf-zustand/state-management.html"]
---

# State Management
{: .no_toc }

> **Im Agent Lab ausprobieren:** [State & Checkpoints]({{ '/visualisierungen/agent_patterns_lab/#checkpoints' | relative_url }}){:target="_blank" rel="noopener"}  .

> **State Management hält zusammen, was ein mehrstufiger Workflow wissen muss.**

> [!NOTE] Bezug zum Kursprojekt<br>
> Beim [PMO-Assistenten]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) hält der State zum Beispiel Anfrage, gefundene Quellen, Antwortentwurf und Prüfstatus zusammen. So lässt sich nachvollziehen, was der Agent bereits weiß und welcher Schritt als Nächstes ansteht.

**Einstieg:** Zunächst geht es darum, welche Felder ein State braucht und wie Knoten sie ändern. Das [Lab: State & Checkpoints]({{ '/visualisierungen/agent_patterns_lab/#checkpoints' | relative_url }}){:target="_blank" rel="noopener"} führt durch vier Schritte: Lauf starten, Arbeitsstand verändern, Checkpoint speichern und nach dem Neuladen fortsetzen. Klartext-Zusammenfassungen zeigen Phase, Prüfstatus, Freigabe und ungespeicherte Änderungen; vollständiges JSON bleibt als Detailansicht verfügbar. Die Demo verwendet keinen LangGraph-Checkpointer.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Warum State Management überhaupt nötig ist

Bei einem mehrstufigen Ablauf muss feststehen, welche Informationen vorhanden sind und welcher Knoten sie ändern darf. Der State bündelt diese Arbeitsdaten und führt sie von Schritt zu Schritt mit. Dadurch bleiben Tool-Ergebnisse, Entwürfe und Entscheidungen nachvollziehbar.

**Typischer Fehler:** State nur als technische Nebensache zu behandeln. Ein schlecht entworfener State macht einen LangGraph-Workflow oft schwer nachvollziehbar und fragil.

## Ein einfaches Beispiel

Ein Support-Agent soll eine Anfrage klassifizieren, dann entweder an einen Technikpfad oder einen Rechnungs-Pfad weiterleiten und am Ende eine Antwort erzeugen. Dafür muss er mindestens wissen, welche Nachricht zuletzt einging, welcher Typ erkannt wurde und ob die Bearbeitung bereits abgeschlossen ist. Diese Informationen entstehen erst nach und nach im Workflow.

Dafür braucht der Agent einen State, das gemeinsame Arbeitsgedächtnis des Graphen. Jeder Knoten liest daraus, was bisher bekannt ist, und schreibt zurück, was neu hinzugekommen ist.

## Was mit „State“ gemeint ist

Der State ist das zentrale Datenobjekt eines Workflows, vergleichbar mit einem **gemeinsamen Whiteboard des Graphen**. Knoten übergeben ihre Ergebnisse nicht direkt aneinander. Jeder Knoten liest die für ihn relevanten Felder vom Whiteboard ab und trägt am Ende nur seine neuen oder geänderten Werte ein.

```mermaid
flowchart LR
    WB[("State (Whiteboard)<br/>messages · summary · query_type")]
    NA[Node A] -->|liest und ergänzt| WB
    WB -->|aktueller Stand| NB[Node B]
    NB -->|schreibt Änderung| WB
    WB -->|prüft Feld| R{Router}
    R -->|wählt nächsten Schritt| NC([Node C])

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;

    class NA input;
    class WB target;
    class R metric;
    class NC output;
```

Auch die weiteren Bausteine von LangGraph lassen sich mit diesem Bild einordnen:
- **Standard-Update (Wegwischen und Überschreiben):** Gibt ein Knoten einen neuen Wert für ein einfaches Feld wie `current_step` zurück, wird der alte Eintrag auf dem Whiteboard ersetzt.
- **Reducer (Werte zusammenführen):** Ein Reducer legt fest, wie ein neues Feld mit seinem bisherigen Wert zusammengeführt wird. Ohne Reducer wird der bisherige Wert ersetzt.
- **Router (Nur ablesen):** Ein Router schreibt selbst nichts auf das Whiteboard. Er liest ein Feld (z. B. `query_type`) und entscheidet, welcher Knoten als Nächstes an die Reihe kommt.
- **Checkpointer (Foto vom Whiteboard):** Nach jedem abgeschlossenen Schritt wird der aktuelle Stand des Whiteboards fotografiert und gespeichert (siehe [Checkpointing & Persistenz](checkpointing-persistenz.html)).

Ein guter State enthält nur, was wirklich benötigt wird. Er ist typisiert, bleibt möglichst serialisierbar und vermeidet unnötige Seiteneffekte.

| Eigenschaft | Warum sie wichtig ist |
|---|---|
| Minimal | unnötige Daten machen Debugging und Persistenz schwerer |
| Typisiert | Fehler werden früher sichtbar |
| Serialisierbar | State muss für Checkpointing speicherbar bleiben |
| Änderungsfreundlich | Knoten sollen gezielt neue Werte zurückgeben können |

## Ein erster State in LangGraph

Ein einfacher Chat-State kann neben dem Nachrichtenverlauf in `messages` bereits eine Benutzerkennung und einen kleinen Zähler oder Statuswert enthalten.

```python
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class ChatState(TypedDict):
    messages: Annotated[list, add_messages]
    user_id: str
    step_count: int
```

Gesprächsverlauf und zusätzliche Ablaufdaten bleiben so getrennt.

## Warum TypedDict für den Graph-State meist die beste Wahl ist

Für den internen State eines LangGraph-Workflows ist `TypedDict` in der Regel die beste Wahl. Es ist leichtgewichtig, gehört zur Standardbibliothek und gibt dem Code klare Feldnamen und Typen. In mehrstufigen Graphen verbessert das Lesbarkeit und IDE-Unterstützung.

```python
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class ApprovalState(TypedDict):
    messages: Annotated[list, add_messages]
    context: str
    approved: bool
```

Pydantic eignet sich dagegen besonders für Schnittstellen, also für API-Eingaben oder strukturierte LLM-Ausgaben. Dort ist Laufzeitvalidierung wichtiger als ein möglichst schlanker Typ.

```python
from pydantic import BaseModel, Field

class UserInput(BaseModel):
    query: str = Field(description="Die Benutzerfrage")
    temperature: float = Field(default=0.7, ge=0, le=2)
```

| Einsatz | Naheliegende Wahl |
|---|---|
| Interner Graph-State | TypedDict |
| API-Eingaben | Pydantic |
| Strukturierte LLM-Ausgabe | Pydantic |

> [!TIP] Faustregel<br>
> TypedDict für den laufenden Graphen, Pydantic für valide Ein- und Ausgaben.

## Reducer: warum Werte nicht einfach überschrieben werden dürfen

Arbeiten mehrere Knoten an denselben Feldern, reicht „letzter Wert gewinnt“ oft nicht mehr aus. Ein Reducer bestimmt dann, wie neue Werte mit bestehenden kombiniert werden.

Ohne Reducer wird ein Feld bei jeder Rückgabe ersetzt. Für Nachrichtenverläufe ist das meist unerwünscht, weil frühere Nachrichten verloren gehen können. `add_messages` fügt neue Nachrichten normalerweise hinzu, aktualisiert aber eine vorhandene Nachricht, wenn ihre ID übereinstimmt; mit `RemoveMessage` lassen sich Nachrichten gezielt entfernen.

```python
# Ohne Reducer
state = {"messages": ["Hallo"]}
return_value = {"messages": ["Wie geht's?"]}
# Ergebnis: ["Wie geht's?"]  # die erste Nachricht ist weg
```

Mit `add_messages` wächst der Verlauf dagegen kontrolliert weiter.

```python
from typing import Annotated
from langgraph.graph.message import add_messages

class ChatState(TypedDict):
    messages: Annotated[list, add_messages]
```

> [!WARNING] Reducer sind kein Detail<br>
> Felder wie `messages` brauchen einen passenden Reducer, damit der Graph korrekt arbeitet.

## Welche Reducer typischerweise gebraucht werden

Für Chat-Verläufe wird meist `add_messages` verwendet. Für Zähler, Listen von Funden oder Log-Einträge reicht oft `operator.add`.

```python
from typing import Annotated
import operator

class AnalysisState(TypedDict):
    messages: Annotated[list, add_messages]
    findings: Annotated[list, operator.add]
    total_tokens: Annotated[int, operator.add]
```

Ein Knoten fügt damit neue Findings hinzu, ohne die vorhandenen zu ersetzen, und der Token-Zähler läuft über alle Schritte weiter.

## Wie ein Knoten mit State arbeitet

In LangGraph empfängt jeder Knoten den aktuellen State und gibt nur die Änderungen zurück. Das hält den Workflow übersichtlich.

```python
from langgraph.graph import StateGraph, START, END

class BriefingState(TypedDict):
    messages: Annotated[list, add_messages]
    current_task: str
    completed: bool

def process_node(state: BriefingState) -> BriefingState:
    task = state["current_task"]
    result = do_something(task)
    return {
        "messages": [result],
        "completed": True
    }

agent_builder = StateGraph(BriefingState)
agent_builder.add_node("process", process_node)
agent_builder.add_edge(START, "process")
agent_builder.add_edge("process", END)

briefing_agent = agent_builder.compile()
```

**Typischer Fehler:** Den gesamten State zurückzugeben oder ihn direkt zu mutieren, obwohl sich nur ein Feld geändert hat. Das macht den Code unnötig unübersichtlich und kann spätere Checkpoints oder Reducer-Mechanismen stören.

## Ein mehrstufiger Analyse-Workflow

Der folgende Workflow fasst ein Dokument zusammen, bestimmt danach ein Sentiment und extrahiert am Ende Schlüsselwörter. Die Knoten arbeiten nacheinander mit unterschiedlichen Feldern desselben States.

```mermaid
flowchart LR
    A[START] --> B[summarize_node]
    B -->|schreibt summary| C[sentiment_node]
    C -->|schreibt sentiment| D[keywords_node]
    D -->|schreibt keywords| E[END]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class A input;
    class E output;
    class C target;
```

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE

class AnalysisState(TypedDict):
    messages: Annotated[list, add_messages]
    document: str
    summary: str
    sentiment: str
    keywords: list[str]
    analysis_complete: bool

llm = init_chat_model(BASELINE)

def summarize_node(state: AnalysisState) -> AnalysisState:
    response = llm.invoke(f"Fasse zusammen: {state['document']}")
    return {"summary": response.text}

def sentiment_node(state: AnalysisState) -> AnalysisState:
    response = llm.invoke(f"Bestimme das Sentiment: {state['summary']}")
    return {"sentiment": response.text}

def keywords_node(state: AnalysisState) -> AnalysisState:
    response = llm.invoke(f"Extrahiere 5 Keywords: {state['document']}")
    keywords = response.text.split(", ")
    return {"keywords": keywords, "analysis_complete": True}
```

Der Sentiment-Knoten liest `summary`, das der erste Knoten geschrieben hat. Ohne dieses Feld könnte er nicht auf dessen Ergebnis aufbauen.

## Routing funktioniert über State

Auch Routing-Entscheidungen stützen sich auf den State. Soll ein Workflow nach einer Klassifikation unterschiedlich weiterlaufen, liest die Routing-Funktion den aktuellen State und wählt den nächsten Pfad.

```mermaid
flowchart LR
    A[classify_node] -->|schreibt query_type| B{router}
    B -->|technical| C[tech_agent]
    B -->|billing| D[billing_agent]
    B -->|sonst| E[general_agent]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class A input;
    class E output;
    class B target;
```

```python
from typing import Literal

class SupportState(TypedDict):
    messages: Annotated[list, add_messages]
    query_type: str
    response: str

def classify_node(state: SupportState) -> SupportState:
    query = state["messages"][-1].text
    return {"query_type": "technical"}

def router(state: SupportState) -> Literal["tech_agent", "billing_agent", "general_agent"]:
    if state["query_type"] == "technical":
        return "tech_agent"
    elif state["query_type"] == "billing":
        return "billing_agent"
    return "general_agent"
```

Conditional Routing passt, wenn ein Graph nach Klassifikation, Freigabe, Risikostufe oder Tool-Ergebnis unterschiedliche Pfade nehmen muss.

## Was in der Praxis schnell schiefgeht

Viele Probleme gehen auf einen schlecht gepflegten State zurück und nicht auf das Modell. Häufig fehlt bei `messages` der Reducer, oder ein Knoten mutiert Listen direkt im bestehenden State. Bei untypisierten States fallen Fehler erst zur Laufzeit auf.

```python
# Falsch: State direkt mutieren
class InventoryState(TypedDict):
    items: list[str]

def mutating_node(state: InventoryState) -> InventoryState:
    state["items"].append("new")
    return {"items": state["items"]}

# Richtig: neue Liste erzeugen
def pure_node(state: InventoryState) -> InventoryState:
    new_items = state["items"] + ["new"]
    return {"items": new_items}
```

```python
# Falsch: kein Reducer für messages
class MessagesWithoutReducerState(TypedDict):
    messages: list

# Richtig: add_messages verwenden
class MessagesWithReducerState(TypedDict):
    messages: Annotated[list, add_messages]
```

**Grenze:** Auch ein sauberer State ersetzt keine gute Workflow-Logik. Er sorgt nur dafür, dass sie nachvollziehbar und stabil mit Daten arbeiten kann.

## Best Practices für Entwicklerprojekte

Der State sollte flach und sprechend benannt sein. Felder wie `user_query`, `current_step` oder `analysis_complete` sind hilfreicher als kryptische Kurzformen. Sensible personenbezogene Daten gehören nicht ungeprüft in den State, besonders wenn Checkpointing oder Logging aktiv ist.

Reducer sind nur dort nötig, wo tatsächlich akkumuliert wird. Knoten sollten nur Änderungen zurückgeben. Beim Debugging hilft es, eingehenden State und Rückgabe kurz zu protokollieren.

```python
def debug_node(state: InventoryState) -> InventoryState:
    print(f"[DEBUG] Eingehender State: {state}")
    result = process(state)
    print(f"[DEBUG] Rueckgabe: {result}")
    return result
```

## State und Nodes konsistent gestalten
Für einen ersten LangGraph-Workflow reichen meist drei Regeln: den State explizit definieren, statt mit beliebigen Dictionaries zu arbeiten, `messages` fast immer mit `add_messages` absichern und aus Knoten nur die Änderungen zurückgeben, nicht den gesamten State.

Diese Regeln zahlen sich bei Erweiterungen aus: Routing, Checkpointing, Human-in-the-Loop und Memory lassen sich dann wesentlich einfacher ergänzen.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Wie bleiben Sitzungen und Zustände erhalten?]({{ '/03-entwicklung/state-checkpoints/checkpointing-persistenz.html' | relative_url }}) | Wie wird State über Sitzungen hinweg gespeichert und wiederaufgenommen? |
| [Wie erinnern sich Agenten über mehrere Schritte und Sitzungen hinweg?]({{ '/03-entwicklung/state-checkpoints/memory-systeme.html' | relative_url }}) | Wie wird aus dem laufenden State ein längerfristiges Gedächtnis? |
| [Multi-Agent-Systeme]({{ '/02-architekturen/multi-agent-systeme.html' | relative_url }}) | Wie wird State zwischen mehreren Rollen oder Knoten eines Systems übergeben? |

---

**Version:** 1.3<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.

