---
layout: default
title: Tool Use & Function Calling
parent: "Prompts & Werkzeuge"
grand_parent: "Entwicklung"
nav_order: 3
description: "Tool Use und Function Calling für KI-Agenten: warum Werkzeuge nötig sind und wie sie sicher eingebunden werden"
has_toc: true
redirect_from: ["/04-agenten-implementierung/entwurf/tool-use-function-calling.html"]
---

# Tool Use & Function Calling
{: .no_toc }

> **Ein Agent wird erst dann handlungsfähig, wenn er mehr kann als Text erzeugen.**

> [!NOTE] Bezug zum Kursprojekt<br>
> Der [PMO-Assistent]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) braucht Werkzeuge, um Projektunterlagen zu durchsuchen und Ergebnisse kontrolliert vorzubereiten. Im passenden Notebook zeigt der **Praxis-Transfer: PMO-Assistent**, wie aus einer fachlichen Anfrage ein begrenzter Tool-Aufruf wird.

Interaktive Demo: [ReAct-Loop im Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#react' | relative_url }}){:target="_blank" rel="noopener"} – das Modell wählt seine Werkzeuge selbst; Schema-Prüfung und Iterations-Cap greifen sichtbar im Loop.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Warum ein Modell allein oft nicht reicht

Sprachmodelle sind stark im Formulieren, Zusammenfassen und Interpretieren von Text. Sie haben aber klare Grenzen. Sie kennen nicht automatisch aktuelle Informationen, können nicht zuverlässig rechnen, greifen nicht selbst auf Dateien zu und führen keine Aktionen in externen Systemen aus. Genau an dieser Stelle beginnt Tool Use.

Werkzeuge erweitern die Fähigkeiten eines Modells über reines Sprachwissen hinaus. Das Modell entscheidet, ob ein Werkzeug gebraucht wird und welche Parameter dafür sinnvoll sind. Der eigentliche Aufruf wird danach von der Anwendung oder dem Agentensystem ausgeführt.

| Grenze des Modells | Typisches Beispiel | Werkzeug löst das Problem |
|---|---|---|
| kein aktuelles Wissen | Risikostatus von heute, Aktienkurse, heutige Termine | API oder Websuche |
| keine verlässliche Berechnung | `17 * 243` | Rechen-Tool |
| kein Dateizugriff | PDF oder Textdatei lesen | Datei-Tool |
| keine echte Außenwirkung | Termin buchen, E-Mail senden | Kalender- oder Mail-Tool |

> [!NOTE] Das Modell führt das Tool nicht selbst aus<br>
> Es erzeugt nur die strukturierte Absicht, ein Tool zu verwenden. Die Anwendung validiert und führt den eigentlichen Code aus.

## Ein einfaches Beispiel

Ein Assistent soll die Anfrage `Multipliziere 7 mit 8` beantworten. Ohne Tool könnte das Modell korrekt antworten, aber die Antwort wäre nicht verlässlich aus einer kontrollierten Operation abgeleitet. Mit Tool Use erkennt das Modell, dass eine Berechnung nötig ist, erzeugt einen Aufruf an `multiply(a=7, b=8)` und nutzt das Ergebnis danach in der Antwort.

Genau dieses Muster skaliert später auf realere Fälle: Datenbankabfragen, Websuche, Dateilesen oder Freigabeprozesse.

## Was Function Calling eigentlich bedeutet

Function Calling ist der Mechanismus, mit dem ein Modell strukturiert angibt, welches Tool mit welchen Parametern ausgeführt werden soll. Statt freien Texts erzeugt das Modell einen maschinenlesbaren Aufruf.

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant LLM
    participant Tool

    User->>LLM: "Multipliziere 7 mit 8"
    LLM->>LLM: Anfrage analysieren
    LLM-->>Tool: multiply(a=7, b=8)
    Tool-->>LLM: 56
    LLM->>User: "Das Ergebnis ist 56."
```

Für das Modell ist ein Tool letztlich ein Schema mit Name, Beschreibung und Parametern. Anhand dieser Informationen entscheidet es, ob ein Tool passt.

```json
{
  "name": "multiply",
  "description": "Multipliziert zwei Zahlen.",
  "parameters": {
    "type": "object",
    "properties": {
      "a": {"type": "integer", "description": "Erste Zahl"},
      "b": {"type": "integer", "description": "Zweite Zahl"}
    },
    "required": ["a", "b"]
  }
}
```

**Typischer Fehler:** Zu denken, dass das Modell damit bereits sicher und korrekt gehandelt hat. In Wahrheit beginnt Sicherheit erst bei Validierung, Begrenzung und kontrollierter Ausführung.

## Tools definieren mit `@tool`

In LangChain werden Tools typischerweise mit dem `@tool`-Decorator definiert. Docstring und Type Hints erzeugen dabei das Schema, das das Modell später sieht.

```python
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multipliziert zwei ganze Zahlen.

    Args:
        a: Erste Zahl
        b: Zweite Zahl

    Returns:
        Das Produkt von a und b
    """
    return a * b
```

Dieses Minimalbeispiel zeigt bereits zwei Grundregeln: Type Hints sind notwendig und der Docstring steuert das Modell und dokumentiert nebenbei für Menschen.

## Warum gute Docstrings über die Tool-Auswahl entscheiden

Den Python-Code sieht das Modell nicht; die Wahl eines Tools beruht auf Name, Beschreibung und Parametern. Ein schlechter Docstring führt deshalb oft zu falscher oder ausbleibender Tool-Nutzung, selbst wenn die Implementierung technisch korrekt ist.

```python
@tool
def search(q: str) -> str:
    """Sucht etwas."""
    return do_search(q)
```

Dieses Beispiel ist zu vage. Es bleibt offen, wonach gesucht wird, in welchem Bereich gesucht wird und wann das Tool überhaupt verwendet werden soll.

Ein deutlich besserer Docstring grenzt den Zweck, die typischen Anwendungsfälle und die Ausschlüsse explizit ein.

```python
@tool
def search_project_documents(query: str) -> str:
    """🔍 PROJEKTDOKUMENTE – Durchsucht Protokolle, Entscheidungen und Risikolisten.

    Verwende dieses Tool für Fragen zu:
    - Entscheidungen und Beschlüssen des Steuerkreises
    - Risiken, Maßnahmen und offenen Punkten
    - Aufgaben und Verantwortlichkeiten

    NICHT geeignet für: Allgemeinwissen, aktuelle Nachrichten, Berechnungen.

    Args:
        query: Suchbegriff oder Frage in natürlicher Sprache

    Returns:
        Relevante Textpassagen aus den Projektdokumenten
    """
    return document_retriever.search(query)
```

Gute Docstrings helfen, wenn mehrere ähnliche Tools zur Wahl stehen. Sie erklären dem Modell, wofür jedes Werkzeug gedacht ist.

## Negative Boundaries verhindern Tool-Verwechslungen

Sobald ein Agent mehrere ähnliche Werkzeuge verwaltet, entsteht leicht Tool-Overlap. Zwei Tools „suchen“ beide etwas, aber in unterschiedlichen Datenräumen. Ohne klare Ausschlüsse kann das Modell schwer entscheiden, welches Werkzeug gemeint ist.

```python
@tool
def search_decisions(query: str) -> str:
    """📋 ENTSCHEIDUNGSSUCHE – Durchsucht die Entscheidungsprotokolle.

    NICHT geeignet für: Risiken, offene Aufgaben, Termine.
    Verändert KEINE Daten.
    """
    ...

@tool
def search_risks(query: str) -> str:
    """⚠️ RISIKOSUCHE – Durchsucht die Risikoliste.

    NICHT geeignet für: Entscheidungen, Aufgaben, Termine.
    Sendet KEINE E-Mails.
    """
    ...
```

Gerade bei Agenten mit vielen Tools gehört diese Negativabgrenzung zum Architekturentwurf. Sie reduziert Fehlgriffe des Modells deutlich.

## Type Hints sind Pflicht

Ohne Type Hints entsteht kein sauberes Schema. Das Modell weiß dann nicht zuverlässig, welche Parameter es liefern soll oder welche Datentypen erwartet werden.

```python
# Falsch
@tool
def add(a, b):
    """Addiert zwei Zahlen."""
    return a + b

# Richtig
@tool
def add(a: int, b: int) -> int:
    """Addiert zwei ganze Zahlen."""
    return a + b
```

> [!WARNING] Fehlende Type Hints erzeugen schwache Tool-Schemata<br>
> Wenn das Schema unvollständig ist, kann das Modell Parameter falsch oder gar nicht befüllen.

## Pydantic als Schema- und Validierungsschicht

Ein Docstring beschreibt ein Tool, prüft aber keine Eingaben. Bei produktionsnäheren Tools übernimmt deshalb ein Pydantic-Modell (Pydantic v2) über `args_schema` diese Aufgabe: Es legt Felder, Typen und Wertebereiche fest, validiert die Eingaben vor dem Aufruf und liefert dem Modell die Feldbeschreibungen als Teil des Tool-Schemas. Wird ein Wert verletzt, etwa eine Priorität außerhalb von 1–5, schlägt die Validierung fehl, bevor das Tool ausgeführt wird.

```python
from pydantic import BaseModel, Field
from langchain_core.tools import tool

class TaskUpdateRequest(BaseModel):
    task_id: str = Field(description="Eindeutige Aufgaben-ID, z. B. T-014")
    priority: int = Field(ge=1, le=5, description="Neue Priorität von 1 (hoch) bis 5 (niedrig)")
    reason: str = Field(description="Begründung der Änderung")

@tool(args_schema=TaskUpdateRequest)
def update_task_priority(task_id: str, priority: int, reason: str) -> dict:
    """✏️ PRIORITÄT ÄNDERN – Setzt die Priorität einer bereits geprüften Aufgabenänderung.

    NICHT geeignet für: Löschen von Aufgaben, Änderungen an Entscheidungen.
    Prüft KEINE Berechtigung – dafür zuerst die Freigaberegel prüfen.
    """
    return {"status": "processed", "priority": priority}
```

Der Vorteil liegt darin, dass Schema und Validierung nicht auseinanderdriften. Genau deshalb ist Pydantic für höherwertige Tool-Schnittstellen oft sinnvoll.

## Fehlerbehandlung gehört in jedes Tool

Ein Tool kann fehlschlagen: Datei nicht gefunden, Datenbank nicht erreichbar, Eingabe ungültig. Gute Tools liefern deshalb statt eines Absturzes eine verständliche Rückmeldung, mit der der Agent weiterarbeiten kann.

```python
@tool
def safe_divide(a: float, b: float) -> str:
    """Dividiert a durch b mit Fehlerbehandlung."""
    try:
        if b == 0:
            return "Fehler: Division durch Null ist nicht erlaubt."
        return f"Ergebnis: {a / b:.4f}"
    except Exception as e:
        return f"Fehler bei der Berechnung: {str(e)}"
```

Das gilt auch für externe Systeme:

```python
@tool
def query_database(sql: str) -> str:
    """🗄️ DATENBANK – Führt eine SQL-SELECT-Abfrage aus."""
    try:
        if not sql.strip().upper().startswith("SELECT"):
            return "Fehler: Nur SELECT-Anweisungen sind erlaubt."
        result = database.execute(sql)
        return f"Ergebnis: {result}"
    except ConnectionError:
        return "Fehler: Keine Verbindung zur Datenbank."
    except TimeoutError:
        return "Fehler: Abfrage hat zu lange gedauert."
    except Exception as e:
        return f"Unerwarteter Fehler: {str(e)}"
```

**Typischer Fehler:** Nur `Error` zurückzugeben. Ein Agent braucht eine informative Fehlermeldung, sonst kann er weder sinnvoll erklären noch sinnvoll weiterfragen.

## Tool-Ausgaben vor dem Weitergeben filtern

Was ein Werkzeug zurückgibt, ist nicht automatisch das, was in den Agenten-Kontext fließen sollte. Rohe API-Antworten enthalten oft Statusfelder, verschachtelte Metadaten oder große Mengen irrelevanter Daten. Fließt all das ungefiltert in das Kontextfenster, verbraucht es Token, kann das Modell ablenken und erhöht das Risiko, dass nachfolgende Entscheidungen auf Nebeninformationen statt auf dem Kern basieren.

**Typischer Fehler:** Die Rückgabe eines API-Aufrufs wird direkt als Tool-Ergebnis übergeben, ohne dass geprüft wird, welche Felder für den nächsten Schritt tatsächlich gebraucht werden. Ein Agent, der zehn Suchresultate mit je fünfzig Feldern erhält, wird keinen dieser Einträge besser auswerten als einen, der fünf Treffer mit drei relevanten Feldern bekommt — er wird es aber langsamer und unzuverlässiger tun.

```python
@tool
def search_tasks(query: str) -> str:
    """Sucht nach Aufgaben und gibt eine kompakte Liste zurück."""
    raw = task_api.search(query)
    results = [
        {"id": task["id"], "title": task["title"], "owner": task["owner"]}
        for task in raw.get("items", [])[:5]
    ]
    return json.dumps(results, ensure_ascii=False)
```

Das Filterverhalten gehört zur Tool-Implementierung, nicht zur Prompt-Gestaltung. Eine saubere Abgrenzung zwischen dem, was die externe API liefert, und dem, was der Agent für seine Entscheidung braucht, ist Teil des Harness-Designs.

## Werkzeuge zunächst isoliert testen

Bevor ein Tool an einen Agenten gebunden wird, sollte es einzeln geprüft werden. Dazu gehört die direkte Ausführung ebenso wie die Kontrolle von Name, Beschreibung und Schema.

```python
print(f"Name: {multiply.name}")
print(f"Beschreibung: {multiply.description}")
print(f"Schema: {multiply.get_input_schema().model_json_schema()}")

result = multiply.invoke({"a": 7, "b": 8})
print(f"Ergebnis: {result}")
```

Gerade in Entwicklerprojekten spart dieser Zwischenschritt viel Zeit, weil unklare Schemas oder fehlerhafte Parameter nicht erst im Agentenverbund auffallen.

## Tools an das Modell binden

Sobald Werkzeuge definiert sind, können sie an ein Modell gebunden werden. Das Modell entscheidet dann selbst, ob ein Tool sinnvoll ist. Mit `bind_tools()` wird zunächst nur die Tool-Absicht erzeugt.

```python
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE

llm = init_chat_model(BASELINE)
llm_with_tools = llm.bind_tools([multiply, safe_divide])

response = llm_with_tools.invoke("Was ist 15 mal 23?")
print(response.tool_calls)
```

Erst ein Agent oder eine umgebende Laufzeit führt diesen Aufruf wirklich aus.

```python
from langchain_core.prompts import ChatPromptTemplate

from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[multiply, safe_divide],
    system_prompt="Nutze die verfügbaren Tools für Berechnungen."
)

request_prompt = ChatPromptTemplate([
    ('user', 'Berechne 15 mal 23'),
])
messages = request_prompt.format_messages()
response = agent.invoke({
    "messages": messages
})
```

## Praktische Tool-Beispiele

Ein Datums-Tool ist nützlich, wenn aktuelle Zeitinformation gebraucht wird:

```python
from datetime import datetime

@tool
def get_current_date() -> str:
    """📅 DATUM – Gibt das aktuelle Datum zurück."""
    now = datetime.now()
    weekdays = ["Montag", "Dienstag", "Mittwoch", "Donnerstag",
                "Freitag", "Samstag", "Sonntag"]
    weekday = weekdays[now.weekday()]
    return f"{weekday}, {now.strftime('%d.%m.%Y')}"
```

Ein Datei-Tool zeigt gut, wie externe Operationen kontrolliert werden:

```python
from pathlib import Path

@tool
def read_file(filepath: str) -> str:
    """📄 DATEI LESEN – Liest den Inhalt einer Textdatei."""
    try:
        path = Path(filepath)
        if not path.exists():
            return f"Fehler: Datei '{filepath}' nicht gefunden."
        if not path.is_file():
            return f"Fehler: '{filepath}' ist keine Datei."

        content = path.read_text(encoding="utf-8")
        if len(content) > 5000:
            return content[:5000] + "\n\n[... Datei gekürzt ...]"
        return content
    except Exception as e:
        return f"Fehler beim Lesen: {str(e)}"
```

Ein Websuch-Tool ist besonders für aktuelle Informationen nützlich, die nicht im Modellwissen liegen:

```python
@tool
def web_search(query: str, num_results: int = 3) -> str:
    """🌐 WEBSUCHE – Durchsucht das Internet nach aktuellen Informationen."""
    return f"Suchergebnisse für '{query}': [Platzhalter für echte Ergebnisse]"
```

## Praktische Tool-Kategorien

Tools lassen sich nach ihrer Wirkung einordnen. Diese Einordnung hilft bei Sicherheitsgrenzen, Freigaben und Tests.

| Kategorie | Beispiele | Risiko |
|---|---|---|
| Lesen | Datei lesen, Datenbank abfragen, Websuche | Datenabfluss, Prompt Injection |
| Berechnen | Mathematik, Validierung, Transformation | falsche Parameter, stille Fehler |
| Schreiben | Datei erzeugen, Ticket erstellen, Datensatz ändern | unbeabsichtigte Änderung |
| Kommunizieren | E-Mail, Kalender, Chat-Nachricht | Außenwirkung, Datenschutz |
| Ausführen | Skript, Deployment, Zahlung, Löschung | hoher Schaden bei Fehlentscheidung |

Bewertet wird ein Tool nach der realen Wirkung, die es auslösen kann, nicht nach seinem Namen. Lesen, Schreiben und Ausführen brauchen unterschiedliche Schranken.

## Hochriskante Aktionen brauchen zusätzliche Schranken

Bei Operationen mit realen Folgen, etwa Änderung einer Entscheidung, Löschung oder Zahlung, reicht ein einzelnes Tool oft nicht aus. Ein sinnvolles Muster ist Two-Step Veto: Zuerst wird geprüft, danach erst ausgeführt.

```python
@tool
def propose_task_change(task_id: str, priority: int) -> dict:
    """💡 ÄNDERUNGSVORSCHLAG – Prüft, führt aber NICHT aus."""
    return ApprovalRules().check(task_id, priority)

@tool
def commit_task_change(task_id: str, priority: int) -> dict:
    """✅ ÄNDERUNG DURCHFÜHREN – Führt eine bereits geprüfte Änderung aus."""
    return task_system.update(task_id, priority)
```

```mermaid
flowchart LR
    A[Agent] --> B[propose_task_change]
    B --> C{approved?}
    C -->|Ja| D[commit_task_change]
    C -->|Nein| E[escalate_to_human]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef stop fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d;

    class A input;
    class C metric;
    class D output;
    class E stop;
```

Wenn nach einer Freigabeprüfung deterministisch feststeht, welches Tool als Nächstes aufgerufen werden muss, kann ein System den nächsten Tool-Schritt auch erzwingen.

```python
if tool_result.get("action_required") == "escalate_to_human":
    client.messages.create(
        model="claude-opus-5-5",
        messages=messages,
        tools=tools,
        tool_choice={"type": "tool", "name": "escalate_to_human"}
    )
```

| Risikostufe | Beispiel | Zusätzliche Schranke |
|---|---|---|
| niedrig | Risikostatus abrufen | keine besondere Freigabe |
| mittel | Datei zusammenfassen | Pfadbegrenzung und Leserechte |
| hoch | E-Mail senden | Vorschau und Nutzerfreigabe |
| kritisch | Daten löschen, Zahlung auslösen | Freigabeprüfung, Freigabe, Audit-Log |

Nicht geeignet, wenn: Tool-Auswahl generell durch Zwang gesteuert wird. Forced `tool_choice` ist für klare Sonderfälle gedacht, nicht als Dauerersatz für gutes Routing.

## Mit einem kleinen Toolset starten
Für einen ersten Agenten reichen meist wenige, klar benannte Werkzeuge mit guten Docstrings und sauberer Fehlerbehandlung. Zu viele Tools auf einmal überfordern das Modell und erschweren das eigene Debugging. Ein kleines, klar abgegrenztes Toolset ist fast immer der bessere Start.

Entwickler unterschätzen oft, dass Tool Use nicht nur neue Fähigkeiten bringt, sondern auch neue Verantwortung. Sobald ein Agent lesen, suchen, schreiben oder externe Systeme verändern kann, wird Tool-Design zur Sicherheitsfrage.

Progressive Disclosure eignet sich, wenn ein Agent viele Werkzeuge nutzen kann, aber pro Aufgabe nur wenige davon braucht. Gib ihm zuerst eine kleine Auswahl klar beschriebener Einstiegs-Tools. Lade spezialisierte Werkzeuge und Parameterschemata nach, sobald der erste Tool-Aufruf die Richtung erkennen lässt. So bleiben weniger Optionen gleichzeitig im Kontext; das senkt Token-Verbrauch und erleichtert die Fehlersuche.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) | Wie werden Werkzeuge in ReAct, Workflows oder Multi-Agent-Systeme eingebettet? |
| [Agenten-Sicherheit]({{ '/05-qualitaet-sicherheit/agent-security.html' | relative_url }}) | Wie werden Tool-Aufrufe abgesichert und Missbrauch begrenzt? |
| [RAG-Konzepte]({{ '/03-entwicklung/kontext-wissen/rag-konzepte.html' | relative_url }}) | Wann ist Retrieval die bessere Alternative zu direkten Tool-Aufrufen? |

---

**Version:** 1.5<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.


