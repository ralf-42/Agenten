---
layout: default
title: Modellauswahl
parent: "Modelle & Zugang"
nav_order: 1
description: "Zentrale Modellauswahl für Agentensysteme: Rollen, Kurs-Defaults, Provider-Mapping, Qualität, Kosten und Latenz"
has_toc: true
redirect_from: ["/03-modelle-provider-anpassung/provider-modell-mapping.html", "/03-modelle-provider-anpassung/modellauswahl.html"]
grand_parent: "Entwicklung"
---

# Modellauswahl
{: .no_toc }

> **Im Agent Lab ausprobieren:** [Modellstufen-Routing]({{ '/visualisierungen/agent_patterns_lab/#model_tiers' | relative_url }}){:target="_blank" rel="noopener"}  .

> [!NOTE] Kernfrage<br>
> Welches Modell passt zur Aufgabe, zum Risiko, zum Budget und zur Latenzanforderung?

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Modellrollen
Modellauswahl ist keine Rangliste. Ein Modell ist passend, wenn Qualität, Latenz, Kosten, Kontextfenster, Tool-Unterstützung und Modalität zur Aufgabe passen. Deshalb wird nicht überall ein einzelnes Modell fest eingetragen, sondern eine Rolle verwendet: Baseline, Router, Worker, Planner, Judge, Coding, Frontier oder Embedding.

Diese Rollen stehen in `genai_lib.model_config.py`. Die Datei ist die technische Referenz. Wer ein Notebook liest, soll nicht zuerst konkrete Produktnamen interpretieren müssen, sondern erkennen, welche Aufgabe ein Modell im Agentensystem übernimmt.

**Typischer Fehler:** Das stärkste verfügbare Modell wird als Standard gewählt. Für viele Agentenschritte sind Kosten, Latenz, Tool-Zuverlässigkeit oder strukturierte Ausgabe wichtiger als maximale Benchmark-Leistung.

| Rolle                        | Konstante                                 | Modell                                | Einsatz                                               |
| ---------------------------- | ----------------------------------------- | ------------------------------------- | ----------------------------------------------------- |
| Baseline / Demo              | `BASELINE`                                | `openai:gpt-6-luna`                   | einfache Beispiele, erste Läufe, Kostenkontrolle      |
| Router / leichter Reasoner   | `ROUTER`                                  | `openai:gpt-6-luna`                   | klare Auswahlentscheidungen mit wenigen Wegen         |
| Worker / Synthese            | `WORKER`                                  | `openai:gpt-6.1-terra`                | RAG-Synthese, strukturierte Ausgaben, Standard-Worker |
| Coding-Worker                | `CODING`                                  | `openai:gpt-6.1-terra`                | begrenzte Codegenerierung, Refactoring, technische Agenten |
| Judge / starker Reasoner     | `JUDGE`                                   | `openai:gpt-6.2-sol`                  | Bewertung, Evaluation, Supervisor, Compliance         |
| Planner                      | `PLANNER`                                 | `openai:gpt-6.2-sol`                  | Aufgabenzerlegung, Schrittplanung, Agentic RAG        |
| Hochwertiger Worker          | `WORKER_PREMIUM`                          | `openai:gpt-6.2-sol`                  | komplexe Synthese, finale Reports                     |
| Frontier / maximale Qualität | `FRONTIER`                                | `openai:gpt-6.3-astra`                  | schwierigste Coding-, Judge- und Agenten-Aufgaben     |
| Bildgenerierung              | `IMAGE_GENERATION`                        | `gpt-image-2.6-flare`                         | Bildgenerierung über die OpenAI Images API            |
| Audio-Transkription          | `TRANSCRIPTION`                           | `gpt-transcribe`                      | Datei-Audiotranskription                              |
| Audio-Transkription (veraltet) | `TRANSCRIPTION_SEGMENTS`                | wie `TRANSCRIPTION`                   | nur noch für bestehende Importlisten; Zeitstempel entfallen |
| Embeddings                   | `EMBEDDINGS`                              | `text-embedding-3-small`              | Retrieval, Chunk-Suche, Vektorindizes                 |

Das Modell hinter `TRANSCRIPTION_SEGMENTS` wird am 26. Februar 2027 abgeschaltet; die Segment-Zeitstempel benötigen eine gesonderte Migration.

Diese Rollen machen die Modellwahl überprüfbar. Entwickler vergleichen nicht beliebige Modellnamen, sondern entscheiden, ob ein Schritt Baseline, Router, Worker, Planner oder Judge ist. Die konkreten Modell-IDs sind Projektkonfiguration, nicht allgemeine Marktberatung. Vor produktiven Projekten muss die aktuelle Provider-Dokumentation geprüft werden, weil Modellverfügbarkeit, Preise und API-Parameter regelmäßig wechseln.

> [!IMPORTANT] Standard vor Produktname<br>
> In Notebooks werden nach Möglichkeit Rollen aus `model_config.py` verwendet. Harte Modellnamen stehen nur dort direkt im Notebook, wo ein bestimmter Endpunkt oder ein bewusstes Vergleichsexperiment gezeigt wird.


## Aktueller Modellsteckbrief: GPT-6.1 Terra

Modellangaben: Stand Dezember 2026, laut OpenAI-Modellseite.

`gpt-6.1-terra` ist im Kurs das Standardmodell für Worker- und Coding-Aufgaben. OpenAI beschreibt es als schnelles, effizientes Modell für visuelles Reasoning, präzise Computerbedienung und klare, natürliche Texte.

| Merkmal | Angabe |
|---|---|
| Modell-ID | [`gpt-6.1-terra`](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| Veröffentlichung | 26. Oktober 2026 |
| Kursrollen | `WORKER`, `CODING` |
| Eingabe und Ausgabe | Text und Bilder als Eingabe; Text als Ausgabe; kein Audio oder Video |
| Kontextfenster / maximale Ausgabe | 1.050.000 / 128.000 Tokens |
| Wissensstand | 1. Juni 2026 |
| Reasoning-Stufen | `none`, `low`, `medium` (Standard), `high`, `xhigh`, `max` |
| Prompt Caching | Unterstützt |
| Funktionen | Function Calling, strukturierte Ausgaben, Web- und File Search, Code Interpreter, Computer Use und MCP |
| API für Tool-Aufrufe | Responses API erforderlich |
| Fine-Tuning | Nicht unterstützt |
| Standardpreis pro 1 Mio. Tokens (27. Oktober 2026) | Input 1 USD; gecachter Input 0,05 USD; Output 5 USD |

**Stärken und passende Aufgaben:** visuelle Analyse, klar umrissene Computerbedienung, Textentwürfe und -überarbeitung sowie häufige Alltags-Workflows. Im Kurs dient es außerdem als Standard-Worker und Coding-Worker. Für besonders komplexe Coding-Aufgaben empfiehlt OpenAI GPT-6.2 Sol oder GPT-6.2 Astra.

**Grenzen:** keine Audio- oder Videoverarbeitung und kein Fine-Tuning. Bei Anfragen mit mehr als 272.000 Input-Tokens gelten höhere Tokenpreise. Die Preise und Modellfunktionen sind eine Momentaufnahme vom 27. Oktober 2026; prüfe vor einer produktiven Nutzung die [aktuelle Modellkarte](https://developers.openai.com/api/docs/models/gpt-6.1-terra) und [Preise](https://platform.openai.com/pricing).

**Modellübersichten:**      
+ [Models.dev — Open-Source-Datenbank für AI-Modelle](https://models.dev/)
+ [LiteLLM-Anbieter & Modelle](https://models.litellm.ai/)



## OpenAI-Default und Designregeln

Der Kurs nutzt die in **Modellrollen** aufgeführten OpenAI-Modelle als Defaults. Diese Tabelle ist die maßgebliche Zuordnung; die folgenden Regeln erklären, wie sie auf konkrete Aufgaben angewendet wird.

### Entscheidungsregeln

1. **Baseline zuerst:** Mit einem günstigen Standardmodell starten und erst bei messbarem Bedarf upgraden.
2. **Rolle vor Modell:** Erst klären, ob ein Knoten Router, Worker, Judge oder Planner ist.
3. **Fehlerkosten beachten:** Je teurer eine Fehlentscheidung wird, desto eher lohnt sich ein stärkeres Modell.
4. **Tool- und JSON-Verhalten prüfen:** Für Agenten zählt nicht nur Textqualität, sondern auch stabiler Tool Use und strukturierte Ausgabe.
5. **Kosten und Latenz sichtbar machen:** Modellwahl ist Teil der Architektur, nicht nur Qualitätsoptimierung.

### Reasoning Effort

Wähle bei jeder neuen oder überarbeiteten LLM- oder Agentendefinition den Denkaufwand passend zur Aufgabe. Beginne mit der Empfehlung für die Modellrolle. Prüfe an typischen Beispielen, ob eine höhere Stufe die Antwortqualität so weit verbessert, dass sich zusätzliche Laufzeit und Kosten lohnen.

| Rolle | Empfohlener Wert für `reasoning_effort` | Wann passt die Stufe? |
|---|---|---|
| `BASELINE` | `none` | Eine einfache Demo oder Extraktion folgt klaren Vorgaben. |
| `ROUTER` | `none` oder `low` | Bei eindeutigen Kategorien genügt `none`. Bei mehrdeutigen Anfragen mit `low` beginnen. |
| `WORKER` | `low` oder `medium` | Für eine einfache Zusammenfassung mit `low` starten. Bei widersprüchlichen Quellen `medium` prüfen. |
| `CODING` | `medium` | Der Code muss mehrere Bedingungen und Randfälle berücksichtigen. |
| `PLANNER` | `medium` oder `high` | Für überschaubare Abläufe mit `medium` beginnen. Bei vielen Abhängigkeiten `high` prüfen. |
| `JUDGE` | `high` | Die Bewertung erfordert eine sorgfältige Abwägung mehrerer Kriterien. |

#### Modell im Notebook initialisieren

Setze bei jedem Aufruf von `init_chat_model` den Parameter `reasoning_effort` ausdrücklich, auch wenn der Wert der API-Voreinstellung entspricht. Die Rollenkonstanten legen nur das Modell fest. Verwende bei einem einzelnen Modell den Namen `llm`. Unterscheide mehrere Modelle nach ihrer Aufgabe, etwa `search_llm` und `review_llm`. Übergib die Instanz mit `model=llm` an den Agenten. Auch bei dynamischer Modellwahl erhält jede Stufe einen expliziten Wert.

Für eine einfache Demo genügt ein Modell.

```python
from langchain.chat_models import init_chat_model
from genai_lib.model_config import BASELINE, JUDGE, WORKER

llm = init_chat_model(BASELINE, reasoning_effort="none")
```

Wenn ein Agent Quellen sucht und ein zweites Modell den Entwurf bewertet, lassen sich die Aufgaben getrennt konfigurieren.

```python
search_llm = init_chat_model(WORKER, reasoning_effort="low")
review_llm = init_chat_model(JUDGE, reasoning_effort="high")
```

#### Unterstützte Reasoning-Stufen

Die Tabelle zeigt, welche Werte die **OpenAI Responses API** für die vier Kursmodelle akzeptiert (Stand 30.12.2026). Die Angaben stammen aus der [OpenAI API Deployment Checklist](https://developers.openai.com/api/docs/guides/deployment-checklist).

| Modell | none | low | medium | high | xhigh | max |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| GPT-6 Luna | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| GPT-6.1 Terra | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| GPT-6.2 Sol | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |
| GPT-6.3 Astra | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |

**Was unterscheidet `none` von `low`?**

- **`none`** deaktiviert Reasoning. Das Modell erzeugt keine zusätzlichen Reasoning-Tokens. Das passt etwa, wenn du aus einem Protokoll ein ausdrücklich genanntes Datum übernehmen möchtest.
- **`low`** lässt Reasoning mit geringem Aufwand zu. Das Modell kann zusätzliche Reasoning-Tokens verwenden, etwa um aus mehreren Terminen die passende Frist für eine bestimmte Aufgabe abzuleiten. Wie viele Tokens es dafür braucht, hängt von der Aufgabe ab.

Bei GPT-6.2 Sol und GPT-6.3 Astra ist `low` die niedrigste verfügbare Stufe. Reasoning bleibt dabei aktiv. Laut [OpenAI Reasoning Guide](https://developers.openai.com/api/docs/guides/reasoning) werden Reasoning-Tokens als Ausgabetokens abgerechnet, auch wenn sie in der Antwort unsichtbar bleiben.

#### API-Voreinstellungen und Tool-Aufrufe

Die folgenden Angaben gelten für die oben zugeordneten Modelle (Stand 30.12.2026). Prüfe sie bei jedem Modellwechsel. Die Kurswerte in der Entscheidungstabelle können davon abweichen.

| Kursrollen | API-Voreinstellung | Hinweise und Quellen |
|---|---|---|
| `BASELINE`, `ROUTER` | `medium` | [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) benötigt für Function Calling über Chat Completions `none`. Für Function Calling mit Reasoning die Responses API verwenden. |
| `WORKER`, `CODING` | `medium` | [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra) benötigt für Tool-Aufrufe die Responses API. |
| `JUDGE`, `PLANNER`, `WORKER_PREMIUM` | im Modellsteckbrief nicht angegeben | [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) lehnt `none` ab. Für die Synthese mit `WORKER_PREMIUM` im Evaluationsbeispiel verwenden wir `medium`. |
| `FRONTIER` | `medium` | Laut [OpenAI Reasoning Guide](https://developers.openai.com/api/docs/guides/reasoning) gilt diese Voreinstellung bei GPT-6.3 Astra für Chat Completions und die Responses API. |

**Explizit deaktiviert oder Voreinstellung?** Mit `reasoning_effort="none"` schaltest du Reasoning ausdrücklich aus. Lässt du den Parameter weg, gilt die Voreinstellung des Anbieters. Daraus allein kannst du nicht ableiten, ob Reasoning aktiv ist.

Tools, Skills, Structured Output oder der Einsatz eines Deep Agents sind für sich genommen kein Grund, Reasoning abzuschalten. Wenn eine technische Einschränkung einen anderen Wert oder das Weglassen des Parameters erfordert, kommentiere den Grund direkt am Modellaufruf.

## Entscheidungsbaum

```mermaid
flowchart TD
    START(["Welche Rolle hat der Knoten?"])
    START --> R{"Routing oder Supervisor?"}
    START --> J{"Judge oder Evaluation?"}
    START --> W{"Worker, Code oder Synthese?"}
    START --> D{"Demo oder Grundlagen?"}

    R -->|einfach| ROUTER["ROUTER"]
    R -->|kritisch| SUP["JUDGE"]
    J --> JUDGE["JUDGE oder FRONTIER"]
    W --> WORKER["WORKER"]
    D --> BASE["BASELINE"]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;

    class START input;
    class R,J,W,D metric;
    class ROUTER,SUP,JUDGE,WORKER,BASE output;
```

## Provider-Mapping

Für providerneutrale Architekturentscheidungen bleibt die Rollenlogik erhalten: **Erst die Rolle definieren, dann den Provider und erst zuletzt den konkreten Modellnamen wählen.** Der Providerwechsel ist eine Zuordnung von Rollen auf passende Modellfamilien. Weiterhin gilt der OpenAI-Default aus der Tabelle oben; die Zuordnung dient der Einordnung und Architekturplanung und ändert nicht automatisch die in den Modulen verwendeten Modelle.

| Rolle                              | [OpenAI](https://platform.openai.com/docs/models) | [Mistral](https://docs.mistral.ai/models/) | [Gemini](https://ai.google.dev/gemini-api/docs/models) | [Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview) | Kommentar                                                           |
| ---------------------------------- | ------------------------ | ---------------------------------------------------- | ----------------------------- | ------------------------------- | ------------------------------------------------------------------- |
| **Baseline / Demo**                | `gpt-6-luna`             | `mistral-small-2603`                                 | `gemini-3.5-flash-lite`       | `claude-haiku-5-5`              | schnell, günstig, gut für Grundlagen                                |
| **Router / leichter Reasoner**     | `gpt-6-luna`             | `mistral-small-2603`                                 | `gemini-3.5-flash-lite`       | `claude-haiku-5-5`              | für Routing und einfache Auswahlentscheidungen                      |
| **Judge / starker Reasoner**       | `gpt-6.2-sol`            | `mistral-large-4-0`                                  | `gemini-4-carbon`              | `claude-opus-5-6`                 | für Supervisor, Security, Bewertung                                 |
| **Worker / Synthese**              | `gpt-6.1-terra`          | `mistral-large-4-0`                                  | `gemini-helium`                | `claude-sonnet-5-6`               | Standard-Worker: starke Ausgabe, kostensensitiv                     |
| **Worker / Synthese (hochwertig)** | `gpt-6.2-sol`            | `mistral-large-4-0`                                  | `gemini-4-carbon`              | `claude-opus-5-6`                 | hohe Qualität: komplexe RAG, finale Reports                         |
| **Frontier / maximale Qualität**   | `gpt-6.3-astra`            | `mistral-large-4-0`                                  | `gemini-4-carbon`              | `claude-fable-5-2`                | maximale Qualität für schwierige Coding-, Judge- und Agenten-Aufgaben |
| **Coding-Worker**                  | `gpt-6.1-terra`          | `mistral-large-4-0`                                  | `gemini-helium`                | `claude-sonnet-5-6`               | Codestral wird am 31.12.2026 abgeschaltet; Large 4 übernimmt Coding |
| **Embeddings**                     | `text-embedding-3-small` | `mistral-embed`                                      | `gemini-embedding-2`          | externer Provider nötig         | Anthropic bietet hier keinen direkten Standardersatz |

Modellnamen: Stand Dezember 2026, geprüft am 23.12.2026 (Anthropic und Gemini; OpenAI und Mistral Stand 13.12.2026) auf den verlinkten offiziellen Modellübersichten. Abschaltungen und Ersatzmodelle stehen auf den Deprecation-Seiten der Anbieter.

> [!NOTE] Provider-Mapping ist Planung, keine automatische Migration<br>
> Das Mapping ist funktionsorientiert, nicht benchmark-orientiert. Ein anderes Chat-Modell ersetzt nicht automatisch Embeddings, Logging, Kostenmodell oder API-spezifische Parameter. Chat-Modell und Embedding-Modell sind **zwei getrennte Entscheidungen** — ein Wechsel des einen zieht den anderen nicht nach sich.



### Wie die Provider zu lesen sind

#### OpenAI

OpenAI ist im Projekt derzeit der **Kurs-Default**:

- starkes Rollenmodell im bestehenden Kurs
- konkrete Zuordnung in den Notebooks bereits umgesetzt
- Agent Builder als OpenAI-spezifisches Zusatzmodul
- Embeddings direkt im bestehenden RAG-Pfad verankert

**Geeignet, wenn**
- bestehende Kurslogik unverändert bleiben soll
- Notebooks 1:1 weiterlaufen sollen
- die Modellunterscheidung im Unterricht explizit gezeigt wird

#### Mistral

Mistral ist besonders interessant, wenn ein **breiter Single-Provider-Pfad** angestrebt wird:

- Generalmodelle (`mistral-small-2603`, `mistral-large-4-0`); `mistral-medium-3-5` ist abgekündigt (Abschaltung 30.04.2027), Mistral nennt Large 4 als Alternative
- `mistral-small-2603` vereint Instruct, Reasoning und Coding; die früheren `magistral-*`-Modelle sind abgekündigt
- Coding: `codestral-2508` wird am 31.12.2026 abgeschaltet, ein Nachfolger ist nicht genannt; `devstral-2512` ist ebenfalls abgekündigt
- Audio-Modelle
- Embeddings (`mistral-embed`)

**Geeignet, wenn**
- ein stärker providerneutraler oder europäischer Stack gewünscht ist
- Audio, Coding und Embeddings möglichst in einer Produktwelt liegen sollen
- man OpenAI nicht als alleinigen Standard setzen möchte

**Einschränkung**
- Nach dem Wegfall von Medium 3.5 fehlt ein Modell zwischen Small und Large; Lifecycle-Angaben stehen in der [Mistral Model Lifecycle Policy](https://docs.mistral.ai/inference/model-lifecycle)
- `-latest`-Aliase können auf wechselnde Versionen zeigen; für stabile Läufe die konkrete Versions-ID wie `mistral-large-4-0` verwenden

#### Gemini

Google Gemini eignet sich gut für **multimodale und skalierbare Workloads**:

- Flaggschiff für komplexe Reasoning- und Agenten-Aufgaben (`gemini-4-carbon`)
- Effizientes Mittelklasse-Modell für Coding-Agenten, parallele Subagenten und hohes Anfragevolumen (`gemini-helium`)
- Flash-Lite-Modell für günstige, schnelle Baseline- und Router-Läufe (`gemini-3.5-flash-lite`)
- Eigene Embedding-Modelle (`gemini-embedding-2`)
- Langer Kontext für Dokument-Handoffs
- Eingabe von Text, Bild, Video, Audio und PDF

**Geeignet, wenn**
- multimodale Inhalte (Bild, Video, Audio) im Agenten-System verarbeitet werden
- ein langer Kontextpfad für große Dokumente benötigt wird
- Google Cloud / Vertex AI als Deployment-Plattform geplant ist

**Einschränkung**
- Preview-Modelle können sich ändern; `gemini-embedding-2` ist die stabile Version. Die [Gemini Deprecations-Seite](https://ai.google.dev/gemini-api/docs/deprecations) führt Abschaltungen und Ersatzmodelle auf.
- ältere Modelle wie `gemini-3-pro-preview` und `gemini-2.0-flash` sind bereits abgeschaltet

#### Anthropic

Anthropic passt oft sehr gut auf die **Rollenlogik** des Kurses:

- Haiku als schnelle Baseline (`claude-haiku-5-5`)
- Sonnet als starker Standard-Worker (`claude-sonnet-5-6`)
- Opus als Judge / Supervisor / hochwertiger Worker (`claude-opus-5-6`)
- Fable als Frontier-Modell für anspruchsvolles Reasoning (`claude-fable-5-2`)

Anthropic veröffentlicht Status und Retirement-Termine auf der [Model Deprecations-Seite](https://platform.claude.com/docs/en/about-claude/model-deprecations); für die hier genannten IDs nennt die Modellübersicht Retirement-Termine frühestens ab dem 22. September 2027.

**Geeignet, wenn**
- die Modellrollen aus dem OpenAI-Setup möglichst klar nachgebildet werden sollen
- Tool Use und Reasoning im Vordergrund stehen

**Einschränkung**
- kein gleichwertiger Kurs-Standardpfad für Embeddings im bestehenden Projekt

### Minimalregel für providerneutrale Dokumentation

Wenn Modultexte, Architekturtexte oder Deployment-Dokumente providerneutral formuliert werden sollen, ist dieses Muster robust:

1. **Rolle benennen**
2. **Anforderung beschreiben**
3. **Provider-Mapping angeben**
4. **Kurs-Default explizit nennen**

**Beispiel**

```md
### Modellrolle: Judge / Evaluator

Für diese Rolle wird ein starkes Reasoning-Modell benötigt.
Es bewertet Antworten, prüft Regelkonformität oder entscheidet zwischen Alternativen.

Die passenden Provider-Modelle stehen in der Mapping-Tabelle oben. Für den Judge sind Reasoning-Stärke, zuverlässige Bewertung und das Fehlerrisiko der Entscheidung ausschlaggebend.

**Kurs-Default:**
Im Kurs wird hierfür die Rolle `JUDGE` verwendet.
```

Das erlaubt eine allgemeine Beschreibung, ohne die konkreten OpenAI-Implementierungen umzuschreiben.

## Modellauswahlprozess: Schritt für Schritt
Die Auswahl des optimalen KI-Modells erfordert einen strukturierten Prozess:

```mermaid
flowchart LR
    A[1. Anforderungs-<br>analyse] --> B[2. Bewertungs-<br>kriterien]
    B --> C[3. Recherche &<br>Vorauswahl]
    C --> D[4. Praktische<br>Bewertung]
    D --> E[5. Finale Auswahl &<br>Implementierung]

    A1[Aufgaben<br>Budget<br>Qualität] -.-> A
    B1[Effizienz<br>Kosten<br>Skalierbarkeit] -.-> B
    C1[Modelle<br>filtern] -.-> C
    D1[Benchmarks<br>Tests] -.-> D
    E1[Integration<br>Deployment] -.-> E

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    class A input;
    class D metric;
    class E output;
```

### Anforderungsanalyse
- **Definition der Aufgaben**: Festlegen, welche spezifischen Funktionen das Modell erfüllen soll (z. B. Textgenerierung, Fragebeantwortung).
- **Qualitätskriterien**: Bestimmen, welche Qualitätsstandards (Kohärenz – also inhaltlicher Zusammenhang –, Genauigkeit) erfüllt werden müssen.
- **Domänenkenntnisse**: Identifizieren, welches Fachwissen für die Aufgabe notwendig ist.
- **Antwortgeschwindigkeit**: Definieren, welche Reaktionszeit akzeptabel ist.
- **Budget**: Einen finanziellen Rahmen für die KI-Lösung setzen.

### Bewertungskriterien
- **Verständlichkeit**: Wie klar und nachvollziehbar sind die Modellausgaben?
- **Effizienz**: Wie schnell verarbeitet das Modell Eingaben und liefert Ausgaben?
- **Skalierbarkeit**: Kann das Modell mit steigenden Anforderungen mitwachsen?
- **Kosten**: Wie hoch sind die Betriebs- und Nutzungskosten des Modells?

### Recherche und Vorauswahl
- Verfügbare Modelle anhand der festgelegten Kriterien analysieren und eine Vorauswahl geeigneter Kandidaten bilden.

### Praktische Modellbewertung
- **Quantitative Methoden**: Benchmarks und Metriken verwenden, um die Leistung objektiv zu messen.
- **Qualitative Verfahren**: Nutzerfeedback zur praktischen Verwendbarkeit sammeln.
- **Testphase**: Die Modelle in einer realistischen Umgebung erproben.

### Finale Auswahl und Implementierung
- Eine begründete Entscheidung für das am besten geeignete Modell treffen und es in die eigenen Systeme integrieren.

Interaktive Demo: [Modellauswahl (LLM-Finder)]({{ '/visualisierungen/llm_selector/' | relative_url }}){:target="_blank" rel="noopener"}, [LLM-Parameter Simulator]({{ '/visualisierungen/llm_parameter/' | relative_url }}){:target="_blank" rel="noopener"}, [LLM-Training]({{ '/visualisierungen/llm_training/' | relative_url }}){:target="_blank" rel="noopener"}, [LLM-Inferenz]({{ '/visualisierungen/llm_inferenz/' | relative_url }}){:target="_blank" rel="noopener"} und [Mixture of Experts (MoE)]({{ '/visualisierungen/moe_demo/' | relative_url }}){:target="_blank" rel="noopener"} – veranschaulichen Modellwahl, Sampling-Parameter, die Trainingsphasen (Pre-Training, SFT, RL, Evaluation), die Inferenz-Pipeline (Prefill, KV-Cache, Decode, TTFT/ITL-Latenz) und effiziente MoE-Architekturen.

## Modellkaskade: Mehrere Modelle klug kombinieren
Die Modellkaskade kombiniert mehrere KI-Modelle, um ihre jeweiligen Stärken zu nutzen und Schwächen auszugleichen:

### Beispiel für eine Modellkaskade
1. **Datenanalyse mit pandas**: Analysiert große Datensätze und erstellt statistische Zusammenfassungen
2. **Planung mit `PLANNER`**: Strukturiert die Ergebnisse und erstellt eine logische Gliederung
3. **Synthese mit `WORKER` oder `WORKER_PREMIUM`**: Verfasst den Ergebnistext auf Basis der Struktur
4. **Multimodale Präsentation**: Ergänzt den Text mit visuellen Elementen

### Vorteile einer Modellkaskade
1. **Effizienzsteigerung**: Jedes Modell wird für seine Stärken optimal eingesetzt
2. **Kostenoptimierung**: Ressourcenschonende Modelle für einfache Aufgaben, teurere nur wo nötig
3. **Flexibilität**: Bearbeitung unterschiedlichster Anforderungen durch spezialisierte Modelle

## Bewertungsmethoden für KI-Modelle
### Benchmarks richtig einordnen

Öffentliche Benchmarks wie MMLU können eine erste Orientierung geben, ersetzen aber keine Kursevaluation. Für Agentensysteme ist entscheidend, ob ein Modell die konkrete Rolle zuverlässig erfüllt: Routing, Tool-Aufruf, Planung, Synthese oder Bewertung. Ein hoher allgemeiner Benchmark-Wert hilft wenig, wenn strukturierte Ausgabe instabil ist oder ein Router zu teuer und zu langsam wird.

**Grenze:** Statische Benchmark-Tabellen altern schnell. Deshalb werden hier keine konkreten Ranglisten gepflegt; die praktische Bewertung erfolgt anhand der Rollen aus `model_config.py`.

### Bewertungsdimensionen

Die Bewertung von KI-Modellen umfasst verschiedene Aspekte:

1. **Rollenqualität**: Erfüllt das Modell die konkrete Aufgabe, etwa Routing, Planung, Synthese oder Bewertung?
2. **Werkzeugverhalten**: Nutzt das Modell externe Tools zuverlässig und mit stabilen Argumenten?
3. **Ausgabeformat**: Hält das Modell JSON, Tabellen, Checklisten oder andere Strukturvorgaben ein?
4. **Sicherheit**: Bleibt das Modell bei Störungen, Injection-Versuchen und unklaren Anforderungen kontrollierbar?
5. **Kosten und Latenz**: Passt das Modell zur erwarteten Nutzungshäufigkeit?

### Konkrete Bewertungsmethoden

#### Automatisierte Metriken
- **BLEU**: Misst die Übereinstimmung zwischen generiertem und Referenztext durch Vergleich von Wortgruppen.
- **ROUGE**: Bewertet die Qualität von Zusammenfassungen durch Analyse übereinstimmender Wortsequenzen.

#### Menschliche Bewertung
- Bewertung nach Kriterien wie Grammatik, Zusammenhang, Lesbarkeit und Relevanz
- Elo-System für den direkten Vergleich verschiedener Modelle (ähnlich wie bei Schach-Ratings)

#### KI-basierte Bewertung
- Einsatz von `JUDGE` zur Bewertung anderer Modellrollen
- Automatische Erkennung von Fehlinformationen in KI-Antworten


## Modellrollen nach Aufgabe besetzen
Modellauswahl ist keine Rangliste, sondern eine Architekturentscheidung. Ein günstiges Modell kann für Routing, Klassifikation oder einfache Tool-Auswahl besser passen als ein großes Reasoning-Modell; ein stärkeres Modell lohnt sich vor allem dort, wo Fehler teuer sind oder mehrere Teilschritte wirklich verstanden werden müssen.

Wenn ein Agent mehrere Rollen umfasst, sollte jede Rolle ein Modell erhalten, das zu Qualitätsbedarf, Kostenrahmen und Latenzbudget passt.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Fine-Tuning]({{ '/03-entwicklung/modelle-zugang/fine-tuning.html' | relative_url }}) | Wann reicht Modellwahl nicht mehr und Training wird notwendig? |
| [Context Engineering]({{ '/03-entwicklung/kontext-wissen/context-engineering.html' | relative_url }}) | Welche Kontextstrategie entscheidet mit darüber, ob ein Modell genügt? |
| [Qualität & Sicherheit]({{ '/05-qualitaet-sicherheit/' | relative_url }}) | Wie werden Modellqualität, Tracing und Evaluation sichtbar gemacht? |

---

**Version:** 1.9<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
