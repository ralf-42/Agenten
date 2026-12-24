---
layout: default
title: Einsteiger DeepAgents
parent: DeepAgents
grand_parent: Frameworks
nav_order: 1
description: "Mit einem Projektwerkzeug planen, Notizen ablegen und Aufgaben delegieren"
has_toc: true
redirect_from:
  - /04-frameworks/einsteiger-deepagents.html
  - /05-frameworks/einsteiger-deepagents.html
---

# Einsteiger DeepAgents
{: .no_toc }

„Ist der Pilot schon freigegeben?“ Dieses kleine Beispiel überträgt das Vorgehen aus der Harness-Übung von der Budgettabelle auf eine Projektnotiz. Ein Werkzeug liefert die Quelle. Das Modell entscheidet, wann es das Werkzeug aufruft und wie es das Ergebnis formuliert. Im PMO-Assistenten kommt ein Skill hinzu, der festlegt, wie ein Bericht aufgebaut sein soll.

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

## Was leistet das Harness?

Ein **Harness** ist der Rahmen, in dem das Modell arbeitet. DeepAgents baut auf LangGraph auf und stellt unter anderem Werkzeuge für Dateien und die Übergabe von Teilaufgaben bereit. Im Beispiel schalten wir die Aufgabenliste ausdrücklich hinzu.

| Aufgabe | Geeigneter Einstieg |
|---|---|
| Eine Notiz aus einer bekannten Quelle abrufen | Ein direkter Funktionsaufruf genügt. |
| Je nach Frage ein passendes Tool wählen | [LangChain]({{ '/04-frameworks/langchain/' | relative_url }}) mit eigenen Tools. |
| Mehrere Quellen prüfen, Zwischenergebnisse ablegen und Teilaufgaben verteilen | DeepAgents mit Dateizugriff und Sub-Agenten. |
| Vor jedem Versand eine bestätigte Freigabe verlangen | [LangGraph]({{ '/04-frameworks/langgraph/' | relative_url }}) mit einem festen Prüfschritt vor dem Versand. |

## Erster Lauf mit einer Projektquelle

Die folgenden Blöcke bauen aufeinander auf. Verwende die eingerichtete Kursumgebung mit `deepagents==0.7.55`, der Kursbibliothek `genai_lib` und dem konfigurierten Modellzugang. In einer eigenen Notebook-Umgebung installiert `%pip install deepagents==0.7.55` das Framework. Der Modellaufruf kann Kosten verursachen.

### Die Quelle bereitstellen

```python
from langchain_core.tools import tool

@tool
def read_project_note() -> str:
    '''Liest die Projektnotiz P7 zum Freigabestatus des Piloten.'''
    return 'P7: Der Pilot ist vorbereitet. Die Freigabe steht aus.'

print(read_project_note.invoke({}))
```

Dieser Aufruf liefert den Wortlaut von P7 direkt. Damit lässt sich die spätere Antwort des Modells vergleichen.

### Den Agenten erstellen

```python
from deepagents import create_deep_agent
from genai_lib.model_config import BASELINE
from langchain.agents.middleware import TodoListMiddleware
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

llm = init_chat_model(BASELINE)
agent = create_deep_agent(
    model=llm,
    tools=[read_project_note],
    system_prompt='Lies bei Fragen zum Piloten die Projektnotiz. Antworte auf Deutsch mit Quellenkennung.',
    middleware=[TodoListMiddleware()],
    checkpointer=InMemorySaver(),
)
```

Der Checkpointer hält den Gesprächsstand im Speicher des laufenden Prozesses. Die `thread_id` im nächsten Block ordnet die Nachrichten einem Gespräch zu. Für einen unabhängigen Versuch wählst du eine neue Kennung.

### Antwort und Werkzeugaufruf vergleichen

```python
run_cfg = {
    'configurable': {'thread_id': 'm12_pilot_01'},
    'run_name': 'm12_pilot_status',
    'recursion_limit': 30,
}
question = 'Ist der Pilot schon freigegeben? Nenne die Quelle.'
result = agent.invoke(
    {'messages': [{'role': 'user', 'content': question}]},
    config=run_cfg,
)

for message in result['messages']:
    if message.type == 'tool':
        print(message.name, message.content)
print(result['messages'][-1].text)
```

**Prüfpunkt** — In der Ausgabe sollte `read_project_note` mit dem Text von P7 erscheinen. Die Antwort muss zwischen „vorbereitet“ und „freigegeben“ unterscheiden. Fehlt der Werkzeugaufruf, ist selbst eine zutreffende Antwort für diese Übung unbelegt.

## Plan und Dateien beobachten

Ändere den Auftrag und führe ihn im selben Gespräch aus.

```python
task = (
    'Plane mit write_todos. Lies P7 erneut. Schreibe den Status mit Quelle '
    'in /pilot.md und lies die Datei zur Kontrolle zurück.'
)
follow_up = agent.invoke(
    {'messages': [{'role': 'user', 'content': task}]},
    config=run_cfg,
)
print(follow_up.get('todos', []))
print(list(follow_up.get('files', {})))
```

`write_todos` aktualisiert die Aufgabenliste. Ob der Agent einen Schritt ausgeführt hat, zeigen die einzelnen Werkzeugergebnisse. Suche im Verlauf nach `write_file` und `read_file`. Prüfe, ob die gelesene Datei die ausstehende Freigabe erwähnt. Beim hier verwendeten State-Backend liegt `/pilot.md` im Agentenzustand. Im Ordner des Notebooks erscheint keine Datei.

## Wann lohnt sich ein Sub-Agent?

Für P7 allein reicht ein Werkzeug. Bei mehreren Protokollen kann ein eigener Rechercheur die Fundstellen sammeln. Seine Beschreibung hilft dem Hauptagenten bei der Entscheidung, wann er diese Teilaufgabe übergibt.

```python
researcher = {
    'name': 'researcher',
    'description': 'Prüft den Freigabestatus anhand der Originalnotiz.',
    'system_prompt': 'Lies P7. Gib nur Kennung und wörtlichen Beleg zurück.',
    'tools': [read_project_note],
}
team = create_deep_agent(
    model=llm,
    subagents=[researcher],
    system_prompt='Delegiere die Quellenprüfung an researcher. Fasse den Befund auf Deutsch zusammen.',
    checkpointer=InMemorySaver(),
)
team_result = team.invoke(
    {'messages': [{'role': 'user', 'content': question}]},
    config={**run_cfg, 'configurable': {'thread_id': 'm12_team_01'}, 'run_name': 'm12_team'},
)
print(team_result['messages'][-1].text)
```

Suche im Verlauf des Hauptagenten nach dem Werkzeug `task`. Welchen Auftrag erhielt der Rechercheur? Vergleiche seinen Beleg mit P7. Wenn die Delegation ausbleibt, prüfe zuerst die Beschreibung und den Auftrag.

## Vom Werkzeug zum Skill

Das Werkzeug liefert die Projektnotiz. Ein **Skill** beschreibt, wie der Assistent sie verarbeitet. Für einen Statusbericht könnte die Anweisung lauten „Nenne Status, Quelle und offene Entscheidung in getrennten Zeilen.“

Die Übung zum PMO-Assistenten stellt die Datei `SKILL.md` unterhalb von `/skills/` bereit. Mit `skills=['/skills/']` erhält der Agent das Verzeichnis. Prüfe im Protokoll, ob er die passende Datei gelesen hat. Vergleiche danach alle drei geforderten Zeilen mit der Quelle. Auch ein formal vollständiger Bericht kann die Freigabe falsch darstellen.

## Weiterlernen

- [Skills]({{ '/03-entwicklung/prompts-werkzeuge/skills.html' | relative_url }}) erklärt den Aufbau der Arbeitsanweisung.
- [DeepAgents Best Practices]({{ '/04-frameworks/deepagents/deepagents-best-practices.html' | relative_url }}) zeigt, wie man falsche Skill-Wahl, fehlende Belege und unerlaubte Aktionen erkennt.
- [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) ordnet die Kontrollmechanismen ein.
- Der [offizielle Einstieg](https://docs.langchain.com/oss/python/deepagents/quickstart) zeigt weitere Beispiele. Die Kursbeispiele beziehen sich auf die oben angegebene Version.

---

**Version:** 3.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
