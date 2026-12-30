# Codierungsmuster aus M01 bis M10

Diese erste Sammlung zeigt, welche Entscheidungen sich beim Bau des PMO-Assistenten wiederholen. Die Modulverweise führen zu den Beispielen. Die Codeausschnitte setzen die Definitionen des jeweiligen Notebooks voraus.

## Welche Lösung passt zur Aufgabe?

| Wenn … | Dann … | Einstieg |
|---|---|---|
| sich das Ergebnis aus festen Regeln ergibt | eine Python-Funktion schreiben und mit Grenzfällen prüfen | [M01](M01_KI_Agenten_und_Tool_Use.ipynb) |
| die Verarbeitungsschritte feststehen | Prompt, Modell und Auswertung zu einer Chain verbinden | [M02](M02_LangChain_Erste_Agenten.ipynb), [M06](M06_LCEL_Chains.ipynb) |
| das Modell ein Werkzeug auswählen soll | Werkzeuge beschreiben und die tatsächlichen Aufrufe prüfen | [M03](M03_Prompt_Engineering_fuer_Agenten.ipynb), [M05](M05_Multi_Tool_Agents.ipynb) |
| Folgecode einzelne Felder benötigt | ein Ergebnisschema festlegen | [M04](M04_Structured_Output.ipynb) |
| eine Bedingung über den nächsten Schritt entscheidet | Zustand und Übergänge im Graphen ausdrücken | [M07](M07_Warum_LangGraph.ipynb), [M08](M08_StateGraph_and_Routing.ipynb) |
| alle vorgegebenen Risiken bearbeitet werden müssen | die Schleife anhand der erledigten Einträge steuern | [M09](M09_Tool_Loop.ipynb) |
| ein Gespräch später fortgesetzt werden soll | den Zustand je Thread speichern | [M10](M10_Sessions_Checkpointing_und_Memory.ipynb) |

## 1. Python

**Fachlogik und Ausgabe trennen (M01, M05).** Eine Funktion wie `format_task` benennt ihre Eingaben, dokumentiert ihren Zweck und gibt das Ergebnis zurück. Erst die aufrufende Zelle entscheidet über die Darstellung. So lässt sich dieselbe Logik direkt testen und später als Werkzeug nutzen.

**Eingabe vereinheitlichen und Sonderfälle früh behandeln (M01, M05, M08).** M01 ordnet ein Werkzeugergebnis in drei Kategorien ein. Die Reihenfolge ist wichtig, weil auch eine reine Leerzeichenfolge als leer gelten soll.

```python
def evaluate_tool_result(result: str) -> str:
    text = result.strip()
    if not text:
        return 'nicht_im_korpus'
    if text.lower().startswith('fehler:'):
        return 'unsicher'
    return 'ausreichend'
```

Diese einfache Heuristik erkennt das vereinbarte Fehlerformat. Ob der Text eine Aussage fachlich belegt, bleibt offen. M08 prüft ebenfalls nur, ob nach dem Entfernen von Leerraum Kontext übrig ist.

**Zwischenergebnisse sichtbar machen (M02, M06, M07).** M02 führt Prompt und Modell erst einzeln aus. M06 ergänzt die fertige Chain um eine Wortzählung. M07 ruft einen Node direkt auf und prüft mit `check()`, welche Schlüssel er liefert und ob der Eingabezustand unverändert bleibt. So lässt sich ein Fehler einem einzelnen Schritt zuordnen.

**Die Schleife passend zur Aufgabe wählen (M03, M05, M10).** Für Nachrichten und darin enthaltene Werkzeugaufrufe zeigen zwei verschachtelte Schleifen, welche Aufrufe zu welcher Nachricht gehören. Für eine einzelne Berechnung wie die Wortzahl in M10 genügt `sum(len(message.text.split()) for message in messages)`.

## 2. LangChain

**Modell nach Rolle wählen (M02, M04–M07, M09, M10).** Die Rollen aus `genai_lib.model_config` bestimmen das Modell. Den Denkaufwand legst du beim Erstellen von `llm` fest. M06 verwendet für die einfache Chain `llm = init_chat_model(BASELINE, reasoning_effort="none")`. M09 nutzt für die Werkzeugschleife `llm = init_chat_model(WORKER, reasoning_effort="low")`.

**Die Ausgabe vom nächsten Schritt her planen.** Der Aufruf heißt häufig `invoke()`. Was der Aufrufer erhält, hängt vom letzten Verarbeitungsschritt ab.

| Gewünschtes Ergebnis | Aufbau | Zugriff |
|---|---|---|
| Lesbarer Text (M02, M06) | `prompt \| llm \| StrOutputParser()` | Rückgabewert direkt verwenden |
| Typisierter Datensatz (M04) | `record_prompt \| llm.with_structured_output(RiskResult)` | Felder des zurückgegebenen Pydantic-Objekts lesen |
| Antwort nach Werkzeugwahl (M03, M05) | `create_agent(...)` mit Werkzeugen | `result['messages'][-1].text` |
| Datensatz nach Werkzeugwahl (M04) | `create_agent(..., response_format=RiskResult)` | `agent_result['structured_response']` |

**Werkzeuge einzeln prüfen (M02, M05).** Ein mit `@tool` dekorierter Einstieg beschreibt über Namen, Typen und Docstring, wann das Werkzeug passt. `find_project_source` delegiert die Suche an `pmo_helpers`. M05 ruft `read_pmo_table.invoke({'area': 'budget'})` und die Variante mit `'unbekannt'` direkt auf. Erst danach kommt die Frage, ob der Agent das richtige Werkzeug auswählt.

**Promptvarianten am Verhalten vergleichen (M03, M05).** M03 schickt dieselbe Frage an `base_agent` und `briefing_agent`. Neben dem Antworttext zeigen die `tool_calls`, welches Werkzeug das Modell mit welchen Argumenten angefordert hat. Für die tatsächliche Ausführung zusätzlich das Werkzeugergebnis prüfen.

**Eine Chain gezielt erweitern (M06).** `checked_chain = chain | RunnableLambda(add_word_count)` verarbeitet den fertigen Text weiter. Wenn zwei Auswertungen dieselbe Eingabe unabhängig benötigen, zeigt `parallel_chain` die Verzweigung. Eine Wortzählung hängt dagegen vom bereits erzeugten Text ab.

## 3. LangGraph

**Zustand, Verarbeitung und Wegwahl trennen (M07, M08).** `BriefingState` beschreibt die verfügbaren Felder. Ein Node gibt nur die Änderungen zurück. Ein Router liest den Zustand und liefert ein Ziel. Der Builder verbindet die Schritte vor dem Kompilieren.

```python
def prepare_node(state: BriefingState) -> dict:
    return {'context': state['context'].strip(), 'log': ['prepare']}

def router(state: BriefingState) -> Literal['briefing', 'blocked']:
    if state['context']:
        return 'briefing'
    return 'blocked'

agent_builder.add_conditional_edges('prepare', router, ['briefing', 'blocked'])
```

**Prüfidee für M08.** Mit `'   '` als Kontext muss der Weg nach `blocked` führen, mit `'Auszug'` nach `briefing`. Der erste Fall prüft zugleich, ob die Vorbereitung vor dem Routing stattfindet.

**Festlegen, wie Listen fortgeschrieben werden (M07–M10).** Die Definition des Feldes bestimmt, was ein Node zurückgeben soll.

| Feld | Zusammenführung | Rückgabe des Nodes |
|---|---|---|
| `log` in M07/M08 | Der neue Wert ersetzt den alten. | Beim Fortschreiben die bisherige Liste mitgeben, etwa `state['log'] + ['briefing']`. |
| `findings` in M09 | `operator.add` verkettet die Listen. | Nur den neuen Befund als `{'findings': [finding]}` liefern. Sonst entstehen Duplikate. |
| `messages` in M09/M10 | `add_messages` führt Nachrichten anhand ihrer IDs zusammen. | Die neue Antwort in einer Liste liefern. |

**Den Abbruch der Schleife bewusst wählen (M09).** In der Modellschleife bindet `bind_tools` die Werkzeuge. `tools_condition` prüft, ob die Modellantwort Aufrufe enthält. `ToolNode` führt sie aus. In der zweiten Variante vergleicht `loop_router` die Anzahl der Befunde mit der Anzahl der Risiko-IDs. Dieser Vergleich setzt voraus, dass jeder Durchlauf genau einen Befund zur nächsten ID ergänzt. Ein technisches `recursion_limit` allein belegt keine Vollständigkeit.

**Gesprächsverlauf und Modelleingabe trennen (M10).** `compile(checkpointer=session_memory)` verbindet den Agenten mit einem `InMemorySaver`. Dieselbe `thread_id` setzt ein Gespräch fort. Zwei Threads derselben Person halten Briefing und Risikoanalyse getrennt. Mit `get_state()` lässt sich der gespeicherte Verlauf prüfen. `trim_messages` oder eine Zusammenfassung älterer Nachrichten verkürzen die Modelleingabe. Der Speicher besteht nur für die Lebensdauer des In-Memory-Objekts.

## 4. LangSmith

**Projekt einmal setzen und gezielt aufzeichnen.** Alle zehn Setup-Blöcke setzen `LANGSMITH_PROJECT` und starten mit `LANGSMITH_TRACING` auf `'false'`. M02, M05, M07 und M09 aktivieren Tracing für ausgewählte Aufrufe. Die Konfiguration im Setup allein erzeugt noch keinen Trace.

```python
with tracing_context(enabled=True):
    trace_result = agent.invoke({'messages': [('user', trace_request)]}, config=run_cfg)
```

**Läufe wiederfinden (M02, M05, M07, M09).** M02 und M05 bündeln Laufnamen, Tags und Metadaten in `run_cfg`. M07 und M09 vergeben pro Aufruf einen eigenen `run_name` und übernehmen die übrigen Angaben mit `**run_cfg`. Für die Anzeige stammt der Projektname aus derselben Umgebungsvariable wie beim Setup.

```python
show_trace(
    os.environ['LANGSMITH_PROJECT'],
    limit=5,
    show_steps=True,
    steps_for='m09_kap3_modell_schleife',
)
```

**Abläufe vergleichen (M09).** Im Lauf `m09_kap3_modell_schleife` prüfen, welche Werkzeuge das Modell anfordert. Im Lauf `m09_kap4_graph_schleife` prüfen, wie oft `find_node` vor `answer_node` läuft. Für die fachliche Kontrolle anschließend die Befunde mit den geforderten Risiko-IDs abgleichen.

## Drei Fragen für den Code-Review

1. Welche Entscheidung kann eine direkt testbare Python-Funktion treffen, welche erfordert ein Modell?
2. Welchen Wert erhält der nächste Schritt, und wer führt ihn mit dem bisherigen Zustand zusammen?
3. Woran lässt sich erkennen, dass der richtige Weg tatsächlich ausgeführt wurde und alle erforderlichen Ergebnisse vorliegen?
