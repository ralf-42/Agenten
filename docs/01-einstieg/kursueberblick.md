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

Dieser Einstieg beantwortet die Frage „Was ist an einem Agenten anders?" strukturell statt definitorisch — mit den vorausgesetzten Begriffen Python-Funktion, Modellaufruf und JSON, ohne Kursbegriffe vorwegzunehmen. Er erklärt außerdem, warum die LangSmith-Zugänge schon im ersten Block eingerichtet werden, bevor ein Agent existiert: Beobachtung und Nachweis sind ein Querschnitt über alle Verantwortungsbereiche, keine Abschlussstufe. Das erste Notebook selbst ruft noch kein Modell auf und läuft ohne Tracing; der erste Agentenlauf folgt noch am Vormittag, der erste Trace am Nachmittag.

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

Der gemeinsame Grundlagenpfad führt von M01 bis M17. M20–M33 bieten Aufbauaufgaben, M40–M45 vertiefen einzelne Themen. Zu M29 gehören zwei Notebooks. M80 begleitet das Leitprojekt. M90–M93 helfen bei Einrichtung und Projektpflege. M46 bleibt bis nach dem Pilotkurs reserviert.

[Alle Notebooks und Zuordnung der bisherigen Nummern](https://github.com/ralf-42/Agenten/blob/main/01_notebook/README.md)

**Begleitnotebook zum Leitprojekt** · [M80 · PMO-Assistent in Gradio](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M80_pmo_mockup.ipynb) · [Online-Mockup ansehen](https://ralf-42.github.io/Agenten/visualisierungen/pmo_assistent/)

| Tag | Gemeinsam | Grundlagen | Wahlangebote |
| --- | --- | --- | --- |
| Montag | Eigene Werkzeuge, erster Agent und Prompts | M01–M03 | M20, M80 als Demo |
| Dienstag | Strukturierte Ausgaben, mehrere Werkzeuge, Ketten, erster Graph und Routing | M04–M08 | M21, M40 |
| Mittwoch | Tool-Schleife, Checkpoints, Freigabe, erster Deep Agent und Suchindex | M09–M13 | M22, M23, M32, M45 |
| Donnerstag | Recherche, manipulierte Quellen, Evaluation und Supervisor | M14–M16 | M24–M29, M31 |
| Freitag | Skill ändern, Belege prüfen, Export ablehnen oder freigeben, MCP als Demo | M17 | Eigener Skill, M44 oder M30. M33 (nach der Demo) und M41–M43 im Selbststudium |

Am Donnerstag spielen die Teilnehmenden im Supervisor-Block eine KI-Delegation-Poker-Runde. Am Anwendungsfall **PMO-Assistenten** entscheiden sie, welche Schritte autonom laufen dürfen und wo eine menschliche Freigabe nötig ist.

### DeepAgents-Lernpfad

Am Mittwoch delegierst du in M12 die Recherche an einen Subagenten. Am Donnerstag bindest du in M14 die Suche als Werkzeug ein und vergleichst in M15 Antworten mit denselben Treffern. Am Freitag veränderst du in M17 einen Skill und prüfst das Briefing vor dem Export. M44 und M45 vertiefen die Arbeit mit mehreren Skills und die Laufzeitsteuerung.

### Kursprogression auf einen Blick

Der Zeitstrahl zeigt zuerst den Grundlagenpfad nach dem Entwicklungsstand des Agenten, vom ersten Werkzeugaufruf bis zum belegten, freigegebenen Briefing. Anschließend folgen getrennt davon die optionalen Module für Aufbau und Vertiefung.

```mermaid
timeline
    title Agenten-Progression im Kursverlauf
    section Agenten-<br>Grundlagen
        Erste handlungsfähige Agenten             : Agentenbegriff, Tools, erster LangChain-Agent
                                                  : M01–M02
    section Strukturierte Agenten
        Steuerbare Einzelschritte                 : Prompts, strukturierte Ausgaben, mehrere Tools, LCEL
                                                  : M03–M06
    section Kontrollierte Workflows
        Agenten mit Zustand und Freigabe          : LangGraph, Routing, Tool-Schleife, Checkpointing, Human-in-the-Loop, erster Deep Agent
                                                  : M07–M12
    section Wissensbasierte Agenten
        RAG als Evidence Tool                     : ChromaDB, Retrieval, RAG-Toolwahl, erste Evaluation
                                                  : M13–M15
    section Kontrollierte Zusammenarbeit
        Vom Supervisor zum freigegebenen Briefing : Supervisor, Skill, Belegprüfung, Export nach Freigabe
                                                  : M16–M17
    section Aufbau
        Agentensysteme erweitern                  : Memory, Advanced RAG, Evaluation, Multi-Agent-Patterns, Security, Kosten, MCP-Werkzeuge
                                                  : M20–M33
    section Vertiefung
        Vom Agenten zum produktiven System        : LCEL, UI, MCP-Server, Skills, Backends und Sandbox
                                                  : M40–M45
```

## Kursblöcke am PMO-Assistenten

Jeder Block ergänzt dasselbe Zielsystem: Tools und Prompts schaffen Handlungsmöglichkeiten, LangGraph macht Abläufe steuerbar, RAG liefert Quellen und HITL sowie Evaluation machen Ergebnisse prüfbar. Aufbau- und Vertiefungsnotebooks erweitern diese Fähigkeiten gezielt.

### Module und Systemarchitektur

Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) ordnet diese Blöcke ein: Sie beschreibt, woraus der PMO-Assistent besteht, während **Planen – Handeln – Prüfen** beschreibt, was er tut. Die Tabelle ordnet die Module ihrer Hauptverantwortung zu.

| Verantwortungsbereich / Querschnitt | Grundlagen | Aufbau und Vertiefung |
| --- | --- | --- |
| **Steuerung und Ablauf** | M02–M04, M06–M12, M14, M16–M17 | M20, M22–M23, M28–M29, M32, M40, M43–M45 |
| **Fähigkeiten und Aktionen** | M01, M05 | M21, M33, M42 |
| **Kontext und Wissen** | M10, M13–M14 | M23–M25 |
| **Zugang und Oberfläche** | M80 als Begleitdemo | M30, M41 |
| **Kontrollkette** | M04, M08, M11, M15–M17 | M26, M30, M32, M41, M43, M45 |
| **Betrieb und Nachweis** | M15 | M26–M27, M31, M90–M93 |

In M10 bleibt der Verlauf eines Threads erhalten. M13 und M14 liefern zusätzlich überprüfbare Quellen. In M17 führst du beides mit einer Freigabe zusammen und prüfst, ob eine Ablehnung den Export tatsächlich verhindert.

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

Alle drei Schlüssel werden in Google Colab als Secrets hinterlegt und nie in den Notebook-Code geschrieben. Das Notebook **Accounts und API-Keys einrichten und testen** legt sie an und prüft jeden Zugang einmal: [auf GitHub ansehen](https://github.com/ralf-42/Agenten/blob/main/01_notebook/M91_API_Keys_einrichten_und_testen.ipynb) oder [in Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M91_API_Keys_einrichten_und_testen.ipynb). Dieser Schritt gehört vor den Kurs — ein Schlüsselproblem mitten im Vormittag unterbricht sonst den inhaltlichen Faden.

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
