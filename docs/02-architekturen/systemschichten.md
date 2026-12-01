---
layout: default
title: Systemschichten
parent: "Architekturen"
nav_order: 5
description: Bausicht auf den PMO-Assistenten — vier Verantwortungen und zwei Querschnitte als Landkarte für die Kursnotebooks
has_toc: true
---

# Systemschichten
{: .no_toc }

> [!NOTE] Kernfrage<br>
> Woraus besteht das System rund um den PMO-Assistenten — und welche Verantwortung baut das Notebook, an dem du gerade arbeitest?

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Wozu diese Seite

Der Kurs baut über viele Notebooks ein einziges System. Jedes Notebook ergänzt eine Fähigkeit, und jedes verweist auf Bausteine, die früher entstanden sind oder später folgen. Diese Seite gibt diesen Verweisen gemeinsame Namen.

Sie ergänzt damit die Verhaltenssicht des Kurses. **Planen – Handeln – Prüfen** beschreibt, was der Agent tut; die Systemschichten beschreiben, woraus er besteht. Beide Sichten gelten gleichzeitig: Der Prüfschritt im Verhalten entspricht hier der Kontrollkette, nicht einer einzelnen Schicht.

Die Seite eignet sich als **Einstieg in den Kurs**: Sie zeigt vorab, woraus das Zielsystem besteht und welcher Teil davon neu ist. Die **Baureihenfolge** folgt ihr dagegen nicht — siehe [Einstiegssicht, nicht Bauweg](#einstiegssicht-nicht-bauweg).

---

## Die Landkarte

```mermaid
flowchart LR
    A([Anfrage der Projektleitung]) --> Z["Zugang und Oberfläche<br>Eingabeprüfung · Anzeige · Freigabebedienung"]
    Z --> S["Steuerung und Ablauf<br>System-Prompt · State · Routing · Limits · Delegation"]
    S <--> F["Fähigkeiten und Aktionen<br>Werkzeuge · Protokollschnittstellen"]
    S <--> K["Kontext und Wissen<br>Projektkorpus · Suche · Gedächtnis"]
    S --> P["Kontrollkette<br>Schema · Gate · Bewertung · Freigabe"]
    P --> E([Belegtes Ergebnis mit Prüfstatus])
    P -.->|nicht freigegeben| S

    subgraph Q ["<b>Betrieb und Nachweis</b> — Querschnitt über alle Schichten"]
        T["Tracing · Kosten · Eval-Sets · Regression"]
    end

    Z -.-> T
    S -.-> T
    F -.-> T
    K -.-> T
    P -.-> T

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class A input;
    class E output;
    class P metric;
    class T target;
```

Die vier Verantwortungen sind absichtlich **nicht numeriert**. Eine Nummer liest sich als Rangfolge oder Bearbeitungsreihenfolge, und beides trifft hier nicht zu. Die Position im Bild zeigt den Datenfluss eines einzelnen Laufs, nicht die Aufbaureihenfolge.

---

## Die vier Verantwortungen

### Steuerung und Ablauf

Das eigentliche Agentenprogramm: Rolle und Regeln im System-Prompt, der gemeinsame Arbeitsstand eines Laufs, die Entscheidung über den nächsten Schritt, Aufruf- und Kostenlimits, Unterbrechungspunkte und die Aufteilung auf Rollen oder Teams.

Diese Schicht entscheidet, **ob** ein Werkzeug aufgerufen und **welcher** Kontext geladen wird. Sie beantwortet die Fachfrage nicht selbst.

**Im Kurs:** erste Agenten mit LangChain, Prompt Engineering, strukturierte Ausgaben, LCEL-Chains, der Übergang zu LangGraph, StateGraph-Grundlagen, bedingtes Routing, die Tool-Schleife, Checkpointing, Human-in-the-Loop, die Multi-Agent-Muster samt Supervisor, Reflection, Parallelisierung und Hierarchie sowie das DeepAgents-Harness mit seinen Skills.

### Fähigkeiten und Aktionen

Alles, womit der Agent nach außen wirkt: Werkzeuge mit beschriebenen Eingaben und begrenzten Aktionen, Datenbank- und API-Zugriffe, Code-Ausführung und Werkzeuge hinter einer Protokollschnittstelle.

Ein Werkzeug führt aus, was es kann — nicht, was erlaubt ist. Die Berechtigung liegt in der Steuerung und in der Kontrollkette, nicht im Werkzeug selbst.

**Im Kurs:** Werkzeuge als Python-Funktionen mit direkten Tests, mehrere Werkzeuge mit Fehlerbehandlung sowie lokale Server über das Model Context Protocol.

### Kontext und Wissen

Was der Agent heranzieht, um belegbar zu antworten: der kuratierte Projektkorpus, Chunking und Embeddings, die Suche samt Trefferbewertung und Neusortierung, dazu ausdrücklich ausgewählte Informationen für spätere Sitzungen.

Diese Schicht liefert Belege. Ob die Belege eine Aussage tragen, entscheidet sie nicht.

**Im Kurs:** RAG-Grundlagen, Retrieval als Werkzeug, begrenzte Nachrecherche, erweiterte RAG-Pipelines und das nutzerbezogene Gedächtnis über Sitzungen hinweg.

### Zugang und Oberfläche

Der Rand des Systems: Wie eine Anfrage hereinkommt, was von ihr geprüft wird, bevor sie den Agenten erreicht, und wie Antwort, Fundstellen und Prüfstatus angezeigt werden — einschließlich der Bedienelemente für Freigabe, Überarbeitung und Ablehnung.

**Im Kurs:** die Eingabeprüfung und die Reduktion sensibler Angaben aus dem Sicherheitsnotebook sowie die Gradio-Oberfläche, die Antwort, Fundstellen und offenen Prüfstatus zusammenführt.

**Im Kernpfad vertritt die Notebook-Umgebung diese Schicht.** Colab ist Eingabefeld, Anzeige und Bedienoberfläche in einem. Das ist kein Mangel des Gelernten: Der Kursfokus liegt auf den drei inneren Verantwortungen, und die eigene Oberfläche kommt erst dort hinzu, wo sie etwas Neues zeigt — nämlich die Unterscheidbarkeit von Evidenzstatus, automatischem Prüfergebnis und menschlichem Freigabestatus.

---

## Laufzeit-Zustand ist kein Gedächtnis

Die häufigste Fehlzuordnung betrifft die Grenze zwischen Steuerung und Kontext, weil der Kurs beides im selben Notebook behandelt.

| | Gehört zu | Lebensdauer |
|---|---|---|
| Arbeitsstand eines Laufs, Nachrichtenliste, Prüfstatus, Zähler | Steuerung und Ablauf | ein Lauf |
| Checkpointer und Fortsetzung nach einer Unterbrechung | Steuerung und Ablauf | eine Sitzung, technisch |
| Projektkorpus und abgerufene Passagen | Kontext und Wissen | unabhängig vom Lauf |
| Ausgewählte Präferenzen über Sitzungen hinweg | Kontext und Wissen | über Sitzungen |

Der Checkpointer speichert einen **Ausführungszustand**, damit ein unterbrochener Lauf weitergehen kann. Das Gedächtnis hält **fachlich ausgewählte Inhalte** bereit. Beides ist technisch benachbart und fachlich verschieden: Ein Checkpoint ist kein Wissen, und eine gespeicherte Präferenz setzt keinen Lauf fort.

---

## Die zwei Querschnitte

Zwei Verantwortungen lassen sich keiner Schicht zuordnen, weil sie an mehreren Stellen gleichzeitig greifen. Sie als eigene Schicht am Rand zu führen, wäre fachlich falsch — darum stehen sie hier als Querschnitte.

### Kontrollkette

Vier Prüfschritte, die der Kurs durchgängig auseinanderhält. Sie bauen aufeinander auf, und keiner ersetzt einen anderen:

| Schritt | Prüft | Prüft nicht |
|---|---|---|
| **Schemaprüfung** | Felder, Typen und definierte Feldregeln einer strukturierten Ausgabe | ob der Inhalt der Felder stimmt |
| **Quellen- und Formgate** | ob Fundstellen vorliegen, zu abgerufenen Dokumenten gehören und die Antwortform eingehalten ist | ob die Fundstellen die Aussage tragen |
| **Automatische Bewertung** | erwartete Quelldateien, Begriffe, erkennbare Evidenzgrenze, Regressionen gegen einen festen Testsatz | fachliche Richtigkeit |
| **Menschliche Freigabe** | fachliche Tragfähigkeit und die Entscheidung über die Weitergabe | nichts automatisch; sie dokumentiert eine Entscheidung und ersetzt keinen Quellenbeleg |

**Im Kurs:** strukturierte Ausgaben, die Nachbesserungsschleife im bedingten Routing, Quellen- und Formgate im Supervisor, Evaluationsgrundlagen und wiederholbare Tests, Human-in-the-Loop, der Compliance-Skill vor der Weitergabe sowie die Referenzimplementierung, in der alle vier Schritte zusammen vorliegen.

### Betrieb und Nachweis

Tracing über alle Schichten hinweg, Modellwahl und kontrollierte Ausweichpfade, Verbrauchsmessung und Budgetgrenzen, Eval-Sets, Regressionsvergleiche und der begründete Umgang mit Änderungen.

Dieser Querschnitt beginnt nicht am Ende des Kurses, sondern im ersten Notebook: Jeder Lauf trägt einen Projekt- und Laufnamen und ist im Trace nachvollziehbar. Die Modellwahl liegt an genau einer Stelle als Rollenkonstante, nicht als Name im Code.

**Im Kurs:** Evaluationsgrundlagen, Evaluation und Testing, Modell-Routing mit Kostenkontrolle und der Learning Loop.

---

## Leitplanken sind kein Rand

Die naheliegende Vereinfachung lautet: Eingabe filtern, Ausgabe filtern, fertig. Für Agenten trägt sie nicht.

Ein System, das nur Eingabe und Endantwort prüft, hat einen unerlaubten Werkzeugaufruf bereits ausgeführt, bevor es die Antwort betrachtet. Eine Anweisung, die in einem abgerufenen Projektdokument steht, passiert den Eingangsfilter überhaupt nicht — sie kommt über die Wissensschicht herein. Deshalb liegen Werkzeugberechtigung, Argumentprüfung und die Behandlung abgerufener Inhalte als Daten in der Steuerung und in der Kontrollkette, nicht am Zugang.

Der Zugang trägt, was dort hingehört: Authentifizierung, Eingabeprüfung, die Reduktion sensibler Angaben vor Weiterverarbeitung und Tracing sowie die Darstellung der Prüfstände. Mehr nicht.

---

## Einstiegssicht, nicht Bauweg

Diese Seite eignet sich als Orientierung **vor** dem ersten Notebook. Sie beantwortet die Frage, die zu Kursbeginn im Raum steht: Was ist an einem Agenten anders als an einem einzelnen Modellaufruf? Die Antwort lässt sich mit vorausgesetztem Wissen formulieren, ohne Begriffe des Kurses vorwegzunehmen:

| Verantwortung | In bekannten Begriffen |
|---|---|
| Fähigkeiten und Aktionen | Python-Funktionen, die das Modell aufrufen darf |
| Steuerung und Ablauf | der Code, der entscheidet, was in den nächsten Modellaufruf kommt |
| Kontext und Wissen | woher die Angaben stammen, die in diesen Aufruf gehören |
| Kontrollkette | wer prüft, bevor ein Ergebnis weitergegeben wird |
| Betrieb und Nachweis | woran sich ablesen lässt, was tatsächlich passiert ist |

Ein einzelner Modellaufruf braucht davon nichts. Genau deshalb ist die Landkarte als Einstieg brauchbar: Sie zeigt den Unterschied als Struktur, nicht als Definition.

**Der Bauweg folgt ihr nicht.** Der Kurs arbeitet von innen nach außen, und das ist Absicht:

1. Werkzeuge und der Agent, der sie wählt — Fähigkeiten und Steuerung zusammen am ersten Tag.
2. Zustand, Routing und Schleifen — die Steuerung wird explizit.
3. Projektkorpus und Suche — die Wissensschicht kommt hinzu.
4. Freigaben, Teams und Evaluation — Kontrollkette und Nachweis werden ausgebaut.
5. Oberfläche, Protokollschnittstellen und Skills — der Rand des Systems zuletzt.

Ein Bauweg von außen nach innen würde am ersten Tag eine Oberfläche für ein System erzeugen, das es noch nicht gibt, und eine Evaluation für Ergebnisse, die noch nicht entstehen. Die Landkarte sagt deshalb, **wo** etwas sitzt — nicht, in welcher Folge es entsteht.

Die Aufbaureihenfolge eines eigenen Projekts steht in der [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}).

---

## Bausteine dürfen Schichten überspannen

Nicht jeder Baustein gehört in genau eine Schicht. Das ist eine Eigenschaft der Bausteine, kein Fehler der Landkarte:

- Ein **Skill** bündelt Anweisungen, Referenzen und Skripte und berührt damit Steuerung, Wissen und Fähigkeiten gleichzeitig. Genau das macht ihn als wiederverwendbaren Arbeitsstandard brauchbar.
- Ein **Server hinter einer Protokollschnittstelle** ist aus Sicht des Agenten ein Werkzeug. Als eigener Prozess ist er zugleich eine Systemgrenze mit eigenen Berechtigungen und eigener Prüfung.
- **Strukturierte Ausgaben** legen Felder für die Steuerung fest und sind gleichzeitig der erste Schritt der Kontrollkette.
- Die **Referenzimplementierung** des PMO-Assistenten ist das einzige Kursnotebook, in dem alle vier Verantwortungen und beide Querschnitte zusammen vorliegen. Sie prüft die Landkarte an einem Artefakt.

Wenn ein Baustein zwei Schichten berührt, ist die nützliche Frage nicht „wohin gehört er?", sondern: Welche Verantwortung trägt er in welcher Schicht, und wer prüft das Ergebnis?

---

## Abgrenzung zu verwandten Seiten

Der Kurs beschreibt Agentensysteme aus mehreren Blickwinkeln. Diese Seite ersetzt keinen davon:

| Seite | Blickwinkel | Leitfrage |
|---|---|---|
| **Systemschichten** (diese Seite) | Bausicht auf das eigene System | Woraus besteht mein Agent, und welche Verantwortung baue ich gerade? |
| [Minimum Viable Agent Stack]({{ '/06-praxis-betrieb/minimum-viable-agent-stack.html' | relative_url }}) | Infrastruktur und Beschaffung | Welches Produkt wähle ich je Schicht, und wann wechsle ich es? |
| [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}) | Aufbaureihenfolge | Was ist in welcher Folge zu tun und zu belegen? |
| [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) | Laufzeit und Kontrolle | Wie wird ein einzelner Lauf begrenzt und geprüft? |
| [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) | Kontrollfluss | Wer bestimmt den Ablauf, und welche Rollen braucht die Aufgabe? |

Die Begriffe der beiden Schichtenmodelle sind **nicht deckungsgleich**, weil die Fragen verschieden sind. Die Zuordnung:

| Systemschichten | Minimum Viable Agent Stack |
|---|---|
| Steuerung und Ablauf | Frameworks & SDKs |
| Fähigkeiten und Aktionen | Protocols & Tools |
| Kontext und Wissen | Memory & Knowledge |
| Zugang und Oberfläche | Teil von Guardrails & Safety |
| Kontrollkette | verteilt auf Guardrails & Safety und Eval & Observability |
| Betrieb und Nachweis | Eval & Observability, dazu Models & Inference als Beschaffungsentscheidung |

Die sechs Harness-Bausteine sind eine didaktische Bündelung der Laufzeit und ausdrücklich keine Schichtenarchitektur. Sie beschreiben einen einzelnen Lauf; diese Seite beschreibt das System um ihn herum.

---

## Weiter im Kurs

- [Aufgaben & Lösungswege]({{ '/02-architekturen/aufgabenklassen-und-loesungswege.html' | relative_url }}) – ob überhaupt ein Agent nötig ist.
- [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) – Muster innerhalb der Steuerung.
- [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) – Begrenzung und Prüfung eines Laufs.
- [Kursüberblick]({{ '/01-einstieg/kursueberblick.html' | relative_url }}) – Zuordnung der Kursmodule zu den Schichten.

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
