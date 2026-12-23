---
layout: default
title: Kursüberblick
parent: "Start"
nav_order: 2
description: "Überblick über Zielgruppe, Kursstruktur, Modulprogression und roten Faden im Agenten-Kurs"
has_toc: true
redirect_from: ["/02-orientierung-entscheidung/kursueberblick.html"]
---

# Kursüberblick
{: .no_toc }

> **KI-Agenten. Planen. Handeln. Prüfen.**

---

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Worum es in diesem Kurs geht

Der Kurs zeigt, wie aus einzelnen KI-Funktionen kontrollierte Agentensysteme werden: Anwendungen, die planen, Werkzeuge nutzen, Zwischenergebnisse prüfen und bei Bedarf Menschen einbeziehen.

Der rote Faden ist ein **PMO-Assistent**. Er unterstützt die Meeting-Vorbereitung, die Aufbereitung von Besprechungs- und Projektdokumenten, die Aufgabenverfolgung sowie die Erstellung quellengebundener Briefings und Statusübersichten. Dazu arbeitet er mit einem kuratierten Projektkorpus, sucht relevante Passagen, erstellt belegbare Antworten, erkennt Grenzen des Wissens und macht kritische Ausgaben prüfbar. Er ersetzt kein vollständiges PMO-System und trifft keine verbindlichen Projektentscheidungen.

Der Fokus liegt auf praktischer Umsetzung mit Python, LangChain, LangGraph, LangSmith und ChromaDB. Theorie wird so weit erklärt, wie sie für Entwurf, Implementierung und Bewertung nötig ist.

## Zielgruppe

Der Kurs passt besonders für:

- Entwicklerinnen und Entwickler mit guten Python-Grundlagen,
- IT-Fachkräfte, die KI-Agenten in Arbeitsprozesse einordnen möchten,
- fortgeschrittene GenAI-Anwenderinnen und -Anwender, die von Prompts und Chains zu kontrollierten Workflows wechseln wollen.

Vorausgesetzt sind gute Python-Grundlagen — Funktionen, Klassen, Decorators, Type Hints und `try/except` — sowie AI- und API-Basics: LLM, Tokens, Requests, Responses und JSON. Hilfreich sind sichere Grundlagen in Jupyter und Colab.

**Der GenAI-Kurs ist keine Voraussetzung.** Erste Erfahrung mit LLMs ist hilfreich, zum Beispiel aus dem Kurs „Anwendung Generativer KI": Wer Prompting, Modellaufrufe, Chains, RAG und strukturierte Ausgaben bereits kennt, kann sich hier stärker auf kontrollierte Handlung, Zustand, Tool-Auswahl, Freigabe und Evaluation konzentrieren. Die dafür nötigen Grundlagen werden im Kurs eingeführt.

## Was der Kurs vermittelt

Nach dem Kurs ist es möglich:

- Agenten von Chatbots, Chains und klassischen Workflows abzugrenzen,
- Tools, Prompts, State und Routing gezielt zu kombinieren,
- sichtbare Planungs-, Tool- und Prüf-Artefakte statt versteckter Gedankengänge zu nutzen,
- RAG als Evidence Tool in Agenten einzubinden,
- LangGraph für kontrollierte mehrstufige Abläufe zu nutzen,
- Human-in-the-Loop im Grundlagenpfad umzusetzen und Evaluation, Security und Budgetkontrolle über die Aufbaumodule einzuplanen,
- einen PMO-Assistenten für Meeting-Vorbereitung, Dokumentenaufbereitung, Aufgabenverfolgung sowie quellengebundene Briefings und Statusübersichten weiterzuentwickeln.

Das praktische Ergebnis ist kein loses Beispielset, sondern ein **wachsendes Zielsystem**: ein Agent, der Projektmaterial durchsucht, Meeting-Briefings und Statusübersichten erstellt, offene Aufgaben strukturiert erfasst, relevante Evidenz sammelt, menschliche Freigaben einbezieht und am Ende als überprüfbarer Prototyp weitergeführt werden kann.

## Einstieg: die Bausicht vor dem ersten Notebook

Der erste Block am Montag stellt Ziele und Ablauf vor, richtet die Umgebung ein und grenzt Agenten von Chatbots und einzelnen Modellaufrufen ab. Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) liefert dafür die Bausicht: Vier Verantwortungsbereiche und zwei Querschnitte zeigen, woraus das Zielsystem besteht, bevor das erste Notebook läuft.

Dieser Einstieg beantwortet die Frage „Was ist an einem Agenten anders?" strukturell statt definitorisch — mit den vorausgesetzten Begriffen Python-Funktion, Modellaufruf und JSON, ohne Kursbegriffe vorwegzunehmen. Er erklärt außerdem, warum die LangSmith-Zugänge schon im ersten Block eingerichtet werden, bevor ein Agent existiert: Beobachtung und Nachweis sind ein Querschnitt über alle Verantwortungsbereiche, keine Abschlussstufe. Das erste Notebook selbst ruft noch kein Modell auf und läuft ohne Tracing; der erste Agentenlauf mit Trace folgt am Nachmittag.

Die Landkarte ist keine Baureihenfolge. Der Kurs arbeitet von innen nach außen — Werkzeuge und Agentenschleife zuerst, eigene Oberfläche und Evaluation später.

## Lernwerkzeuge: Dokumentation, Agent Lab und Notebooks

Vier Bausteine begleiten den Kurs. Jeder beantwortet eine andere Frage, keiner ersetzt einen anderen:

| Baustein | Leitfrage | Rolle |
|---|---|---|
| **Kursüberblick** (diese Seite) und [PMO-Assistent]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) | Wohin arbeiten wir, und wann? | Fahrplan und Zielbild |
| [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) | Woraus besteht das Gesamtsystem, und woran arbeite ich gerade? | Landkarte: vier Verantwortungsbereiche, zwei Querschnitte. Sie erklärt die Badges über jedem Notebook. |
| [Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#docs' | relative_url }}){:target="_blank" rel="noopener"} | Wie verhält sich ein Muster im Ablauf — ohne Setup? | Interaktive Werkbank im Browser: Visualisierung vor Code, ohne API-Key und ohne Kosten |
| Notebooks in `01_notebook/` | Wie baue ich diesen Baustein in Python? | Bauweg von innen nach außen, Schritt für Schritt |

Das Agent Lab läuft im Mock-Modus ohne Modellaufruf. Der Start-Reiter zeigt dieselbe Landkarte wie die Systemarchitektur-Seite; von dort führen die Reiter zu Architekturmustern, Kontext und Wissen, Loop Engineering, State und Checkpoints, Agent Harness und Evaluation. Die farbigen Badges im Kopf jedes Notebooks sind der Standortanzeiger: Sie nennen Kurspfad, Verantwortungsbereich, Querschnitt und das passende Lab-Register.

## Kursstruktur

Der Kurs umfasst die Kursmodule M01–M27 (Grundlagen, Aufbau, Vertiefung) und die optionale Vertiefungsreihe M50–M53. Der gemeinsame Grundlagenpfad umfasst M01–M18. In diesen Notebooks sind die Grundlagenaufgaben das gemeinsame Mindestziel; Aufbau- und Vertiefungsaufgaben sind Wahlangebote.

**Begleitnotebook zum Leitprojekt:** [M40 · PMO-Assistent in Gradio](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M80_pmo_mockup.ipynb). Sechs Arbeitsbereiche als Demo erkunden und einzelne Bereiche mit eigenem Code verbinden. [Online-Mockup ansehen](https://ralf-42.github.io/Agenten/visualisierungen/pmo_assistent/).

| Kurstag   | Schwerpunkt                                                    | Grundlagen | Aufbau (optional)                                       | Vertiefung (optional)                                           |
| --------- | -------------------------------------------------------------- | ---------- | ------------------------------------------------------- | --------------------------------------------------------------- |
| **Tag 1** | Agentenbegriff, erste Tools und erster Agent                   | M01–M02    | —                                                       | —                                                               |
| **Tag 2** | Prompts, strukturierte Ausgaben, mehrere Tools und LCEL        | M03–M06    | —                                                       | —                                                               |
| **Tag 3** | LangGraph, State, Routing und Tool-Schleifen                   | M07–M10    | M20 Agent Security Best Practices                       | —                                                               |
| **Tag 4** | RAG, Retrieval als Tool und erste Evaluation                   | M11–M13    | M19 RAG-Nachrecherche, M21 Agent Evaluation, M23 Advanced RAG | —                                                               |
| **Tag 5** | Sessions, Freigaben, Delegation und Multi-Agent-Zusammenarbeit | M14–M18    | M27 Learning Loop nach M21                              | M24 Gradio UI, M26 Agent Skill Compliance, M51 DeepAgents Skill |

Die optionalen Module sind keine Voraussetzung für die gemeinsamen Kursziele. 

### DeepAgents-Lernpfad

Zuerst wird der Grundaufbau erarbeitet, dann ein einzelner PMO-Skill und anschließend die Kombination mehrerer Skills. Die Parameter- und Sandbox-Vertiefung ergänzt diese Schritte bei Bedarf.

### Kursprogression auf einen Blick

Die Timeline zeigt den Grundlagenpfad nach Themenblöcken. Anschließend folgen die optionalen Module für Aufbau und Vertiefung; die Modul-IDs entsprechen der Kurstabelle und der Zusatzübersicht.

```mermaid
timeline
    title Agenten-Progression im Kursverlauf
    section Agenten-Grundlagen
        Erste handlungsfähige Agenten : Agentenbegriff, Tools, erster LangChain-Agent
                                     : M01–M02
    section Strukturierte Agenten
        Steuerbare Einzelschritte     : Prompts, strukturierte Ausgaben, mehrere Tools, LCEL
                                     : M03–M06
    section Kontrollierte Workflows
        Agenten mit Zustand           : LangGraph, StateGraph, Routing, Tool-Schleifen
                                     : M07–M10
    section Wissensbasierte Agenten
        RAG als Evidence Tool         : ChromaDB, Retrieval, RAG-Toolwahl, erste Evaluation
                                     : M11–M13
    section Kontrollierte Zusammenarbeit
        Sessions, Freigabe und Teams  : Checkpointing, Human-in-the-Loop, Memory, Multi-Agent-Patterns
                                     : M14–M18
    section Aufbau
        Agentensysteme erweitern      : RAG-Nachrecherche, Security, Evaluation, Routing, Kosten, Advanced RAG
                                     : M19–M23
    section Vertiefung
        Vom Agenten zum produktiven System : UI, MCP, Skills und DeepAgents
                                           : M24–M26, M50–M53
```

Im Tag-5-Block spielen die Teilnehmenden nach Human-in-the-Loop eine KI-Delegation-Poker-Runde. Am Anwendungsfall **PMO-Assistenten** entscheiden sie, welche Schritte autonom laufen dürfen und wo eine menschliche Freigabe nötig ist.


## Kursblöcke am PMO-Assistenten

Jeder Block ergänzt dasselbe Zielsystem: Tools und Prompts schaffen Handlungsmöglichkeiten, LangGraph macht Abläufe steuerbar, RAG liefert Quellen und HITL sowie Evaluation machen Ergebnisse prüfbar. Aufbau- und Vertiefungsnotebooks erweitern diese Fähigkeiten gezielt.

### Module und Systemarchitektur

Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) ordnet diese Blöcke ein: Sie beschreibt, woraus der PMO-Assistent besteht, während **Planen – Handeln – Prüfen** beschreibt, was er tut. Die Tabelle ordnet die Module ihrer Hauptverantwortung zu.

| Verantwortungsbereich / Querschnitt | Grundlagen | Aufbau und Vertiefung |
| --- | --- | --- |
| **Steuerung und Ablauf** — System-Prompt, State, Routing, Limits, Delegation | M02–M04, M06–M10, M12 (Werkzeugwahl), M14 (Checkpointing), M15–M18 | M26, M50–M53 |
| **Fähigkeiten und Aktionen** — Werkzeuge und Protokollschnittstellen | M01, M05 | M25 |
| **Kontext und Wissen** — Projektkorpus, Suche, Gedächtnis | M11–M12, M14 (Gedächtnis) | M19, M23 |
| **Zugang und Oberfläche** — Eingabeprüfung, Anzeige, Freigabebedienung | im Grundlagenpfad durch Colab vertreten | M20, M24 |
| *Querschnitt* **Kontrollkette** — Schema, Gate, Bewertung, menschliche Freigabe | M04, M09, M13, M15, M17 | M20, M21, M24, M26, M53 |
| *Querschnitt* **Betrieb und Nachweis** — Tracing, Kosten, Eval, Regression | M13, ab M02 in jedem Agentenlauf | M21, M22, M27 |

Module erscheinen bewusst mehrfach: Die beiden Querschnitte greifen in mehrere Verantwortungsbereiche gleichzeitig, M12 verbindet Wissensabruf und Werkzeugwahl, M14 trennt Laufzeit-Zustand von fachlichem Gedächtnis, und Skills (M26, M51–M52) verbinden mehrere Verantwortungsbereiche. Das Abschlusskapitel von M18 („PMO-Assistent v1.0 im Zusammenspiel“) führt die Bausteine des Grundlagenpfads zusammen; die Hilfsnotebooks M90 und M91 unterstützen Einrichtung und Projektpflege außerhalb der regulären Kursmodule.


## Vorbereitung

Für die praktischen Übungen werden typischerweise benötigt:

- ein Google-Account für Google Colab und Google Drive,
- ein OpenAI-Account mit API-Key und kleinem API-Guthaben,
- ein Hugging-Face-Account mit Lesetoken — die RAG-Grundlagen und die Kursbibliothek greifen darauf zu,
- ein LangSmith-Account für Tracing, Debugging und Evaluation,
- ein Gerät, auf dem Browser, Notebook-Umgebung und Kursmaterial zuverlässig funktionieren,
- Solides Grundverständnis von Python-Funktionen, Decorators, Type Hints, Dictionaries und Fehlerbehandlung.

Google Colab und Google Drive sind vor allem für den gemeinsamen Kursbetrieb praktisch. Wer lokal arbeitet, braucht stattdessen eine funktionierende Python-Umgebung mit Zugriff auf die Kursnotebooks. LangSmith wird für Beobachtung und Evaluation empfohlen; einzelne Grundlagen lassen sich auch ohne LangSmith nachvollziehen, verlieren dann aber den Trace- und Bewertungsblick.

Bei Business-Laptops sollte vorab geprüft werden, ob Cloud-Dienste, API-Zugriffe, GitHub, Google Colab und LangSmith durch die IT-Richtlinien erlaubt sind.

Alle drei Schlüssel werden in Google Colab als Secrets hinterlegt und nie in den Notebook-Code geschrieben. Das Notebook **Accounts und API-Keys einrichten und testen** legt sie an und prüft jeden Zugang einmal: [auf GitHub ansehen](https://github.com/ralf-42/Agenten/blob/main/01_notebook/M90_API_Keys_einrichten_und_testen.ipynb) oder [in Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M90_API_Keys_einrichten_und_testen.ipynb). Dieser Schritt gehört vor den Kurs — ein Schlüsselproblem mitten im Vormittag unterbricht sonst den inhaltlichen Faden.

Nützliche Einstiege:

- [OpenAI Platform](https://platform.openai.com/)
- [Hugging Face](https://huggingface.co/settings/tokens)
- [LangSmith](https://smith.langchain.com/)
- [Google Colab](https://colab.research.google.com/)

## Arbeitsweise

Der Kurs ist als **Werkstatt** aufgebaut. Die Notebooks sind nicht nur Lesematerial, sondern sollen ausgeführt, verändert und kritisch geprüft werden. Jede größere Technik wird am PMO-Assistenten eingeordnet: Was plant der Agent, welche Handlung führt er aus, und wie wird das Ergebnis geprüft?

Sinnvoll ist es, eigene Fragen oder kleine Prozessideen mitzubringen. Dadurch wird schneller sichtbar, wann ein Agent wirklich hilft und wann ein klassischer Workflow, eine einfache Chain oder ein RAG-System ohne Agent ausreicht.

## Lernen mit KI

Generative KI darf im Kurs als Lern- und Entwicklungshilfe genutzt werden. Bei Fehlermeldungen, Verständnisfragen oder Varianten kann ein Modell Teilschritte erklären oder alternative Implementierungen vorschlagen.

Die Grenze bleibt wichtig: KI ersetzt nicht das eigene Verständnis. Der Schwerpunkt liegt darauf, Agentensysteme selbst zu entwerfen, auszuführen, zu beobachten und zu bewerten.

## Kompetenzillusion vermeiden

Beim Lernen mit KI kann bei Teilnehmenden eine *Kompetenzillusion* entstehen: Eine überzeugende Agenten-Demo oder eine plausible Erklärung des Sprachmodells fühlt sich schnell wie eigenes Verständnis an. Auch wenn ein Beispiel mit KI-Hilfe funktioniert, heißt das noch nicht, dass die zugrunde liegenden Schritte verstanden oder auf neue Aufgaben übertragbar sind.


<img src="https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/kompetenzillusion.png" alt="Kompetenzillusion beim Lernen mit KI" width="700">
<p><small>KI-generiertes Bild</small></p>


Deshalb prüfen die Teilnehmenden ihr eigenes Verständnis im Kurs aktiv:

- vor einer Ausführung erklären, was das System voraussichtlich tun wird, und die tatsächlichen Schritte anschließend mit der Erwartung vergleichen,
- Tool-Aufrufe, Quellen, State und Entscheidungen nachvollziehen und in eigenen Worten erläutern,
- Beispiele selbst verändern, Ergebnisse mit Tests oder Evaluation prüfen und erklären, was bei einem Fehler angepasst werden muss.

## Aufgaben nach Vorkenntnissen und Lerntempo bearbeiten

Die Aufgaben je Modul sind in **Grundlagen**, **Aufbau** und **Vertiefung** unterteilt. Die Auswahl richtet sich nach **Vorkenntnissen** und **Lerntempo**: Grundlagen sichern das zentrale Verständnis, Aufbau-Aufgaben vertiefen die Anwendung, und Vertiefungsaufgaben bieten zusätzliche Übung, Varianten oder Transferfragen.


## Zeitfenster für Aufgaben

Für Übungsaufgaben hat sich ein kurzer Arbeitsrhythmus bewährt: etwa **10 Minuten Bearbeitungszeit**, ein kurzer **Zwischenstopp** und anschließend weitere **10 Minuten oder mehr**. Die erste Phase ist lang genug für den *Einstieg* und kurz genug, damit *Blockaden* früh sichtbar werden.

Der Zwischenstopp sollte niedrigschwellig sein. Es erfolgt ein aktiver Check: zum Beispiel Daumen hoch/seitlich/runter oder eine kurze Zahl im Chat für den eigenen Fortschritt.

Der Check ist keine harte Pflicht-Unterbrechung für alle. Wer gut im Flow ist, kann weiterarbeiten; wer festhängt, bekommt früh Gelegenheit zur Klärung. Bei unterschiedlichem Tempo bleibt der Takt flexibel: Schnellere bearbeiten Aufbau- oder Vertiefungsaufgaben, langsamere sichern zunächst die Grundlagen.

Auch während der Übungszeit stehen Fragen jederzeit offen. Wer lieber ungestört im eigenen Flow bleiben möchte, schaltet dafür einfach den eigenen Lautsprecher **stumm**.

Statt der gestellten Aufgaben lässt sich bei Bedarf auch eine **eigene** Problemstellung bearbeiten. Unterstützung dafür gibt es, soweit es der Rahmen zulässt.

**Fehler gehören zum Lernprozess** dazu und sind kein Rückschlag: Eine Fehlermeldung zeigt oft genauer, wie ein System tatsächlich funktioniert, als ein Durchlauf ohne Probleme, und trägt damit direkt zum Lernerfolg bei.

## Nächste Schritte

| Dokument | Frage |
|---|---|
| [Lohnt es sich?](lohnt-es-sich.html) | Ist ein Agent für diese Aufgabe überhaupt sinnvoll? |
| [Aufgabenklassen & Lösungswege](../02-architekturen/aufgabenklassen-und-loesungswege.html) | Welche Lösungsklasse passt zur Aufgabe? |
| [PMO-Assistent](pmo-assistent.html) | Welches Kursprojekt verbindet die Module? |
| [Lernpfad](lernpfad.html) | Welche Dokumente passen zu meinem Lernziel? |

---

**Version:** 1.4<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
