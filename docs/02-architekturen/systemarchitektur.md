---
layout: default
title: Systemarchitektur
parent: "Architekturen"
nav_order: 5
description: Bausicht auf den PMO-Assistenten — vier Verantwortungsbereiche und zwei Querschnitte als Landkarte für die Kursnotebooks
has_toc: true
redirect_from:
  - /02-architekturen/systemschichten.html
---

# Systemarchitektur
{: .no_toc }

> **Im Agent Lab einordnen:** [Systemarchitektur im Einstieg]({{ '/visualisierungen/agent_patterns_lab/#docs' | relative_url }}){:target="_blank" rel="noopener"}  .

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

**Begriffe im Kurs:** Die Systemarchitektur umfasst vier **Verantwortungsbereiche** und zwei **Querschnitte**. Auch ihre grafische Darstellung heißt Systemarchitektur. Die Bereichsnamen und Kennfarben werden in Dokumentation, Notebook-Badges und Agent Lab identisch verwendet.

Sie ergänzt damit die Verhaltenssicht des Kurses. **Planen – Handeln – Prüfen** beschreibt, was der Agent tut; die Systemarchitektur beschreibt, woraus er besteht. Beide Sichten gelten gleichzeitig: Der Prüfschritt im Verhalten entspricht hier der Kontrollkette, nicht einem einzelnen Verantwortungsbereich.

Die Seite eignet sich als **Einstieg in den Kurs**: Sie zeigt vorab, woraus das Zielsystem besteht und welcher Teil davon neu ist. Die **Baureihenfolge** folgt ihr dagegen nicht — siehe [Einstiegssicht, nicht Bauweg](#einstiegssicht-nicht-bauweg).

---

<a id="die-landkarte"></a>

## Systemarchitektur im Überblick

Die Systemarchitektur zeigt vier Verantwortungsbereiche und zwei Querschnitte. Kontrollkette sowie Betrieb und Nachweis gelten für alle vier Bereiche. Prüfungen greifen auch vor Werkzeug- und Datenzugriffen, nicht erst vor der Ausgabe. Die Anordnung der Kästen legt weder eine Ausführungs- noch eine Baureihenfolge fest.

```mermaid
flowchart TB
    subgraph SYSTEM["<b>PMO-Assistent</b> — vier Verantwortungsbereiche"]
        direction LR
        Z["<b>Zugang und Oberfläche</b><br>Eingabeprüfung · Anzeige<br>Freigabebedienung"]
        S["<b>Steuerung und Ablauf</b><br>System-Prompt · State<br>Routing · Limits<br>Delegation"]
        F["<b>Fähigkeiten und Aktionen</b><br>Werkzeuge · APIs<br>Protokollschnittstellen"]
        K["<b>Kontext und Wissen</b><br>Projektkorpus · Suche<br>Ausgewähltes Gedächtnis"]
        Z ~~~ S
        F ~~~ K
    end

    subgraph QUER["<b>Zwei Querschnitte</b> — gelten für alle vier Verantwortungsbereiche"]
        direction LR
        KK["<b>Kontrollkette</b><br>Schema<br>Quellen- und Formgate<br>Automatische Bewertung<br>Menschliche Freigabe"]
        BN["<b>Betrieb und Nachweis</b><br>Tracing · Kosten<br>Eval-Sets · Regression"]
        KK ~~~ BN
    end

    SYSTEM ~~~ QUER

    %% Unsichtbare Verbindungen dienen nur der Anordnung.
    %% Ausnahme vom Mermaid-Master: Kennfarben je Verantwortung und Querschnitt,
    %% damit Systemarchitektur und Notebook-Badges dieselbe Farbe tragen.
    classDef default fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#1e293b;
    classDef zugang fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef steuerung fill:#e0e7ff,stroke:#4f46e5,stroke-width:2px,color:#1e1b4b;
    classDef faehigkeiten fill:#ffedd5,stroke:#ea580c,stroke-width:2px,color:#7c2d12;
    classDef kontext fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b;
    classDef kontrollkette fill:#fef9c3,stroke:#ca8a04,stroke-width:2px,color:#713f12;
    classDef betrieb fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class Z zugang;
    class S steuerung;
    class F faehigkeiten;
    class K kontext;
    class KK kontrollkette;
    class BN betrieb;
```


---

## Die vier Verantwortungsbereiche

### Kennfarben

Jeder Verantwortungsbereich und jeder Querschnitt hat eine feste Kennfarbe. Sie gilt im Diagramm oben und im Badge jedes Kursnotebooks:

| Badge                                                                                                                                | Verantwortungsbereich / Querschnitt | Kennfarbe     | Hell (Badge, Diagrammrand) | Dunkel    |
| ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------- | ------------- | -------------------------- | --------- |
| <img src="https://img.shields.io/badge/Systemarchitektur-Zugang_und_Oberfläche-0284c7" alt="Systemarchitektur: Zugang und Oberfläche">       | Zugang und Oberfläche            | Sky-Blau      | `#0284c7`                  | `#38bdf8` |
| <img src="https://img.shields.io/badge/Systemarchitektur-Steuerung_und_Ablauf-4f46e5" alt="Systemarchitektur: Steuerung und Ablauf">         | Steuerung und Ablauf             | Indigo        | `#4f46e5`                  | `#6366f1` |
| <img src="https://img.shields.io/badge/Systemarchitektur-Fähigkeiten_und_Aktionen-ea580c" alt="Systemarchitektur: Fähigkeiten und Aktionen"> | Fähigkeiten und Aktionen         | Kupfer-Orange | `#ea580c`                  | `#f97316` |
| <img src="https://img.shields.io/badge/Systemarchitektur-Kontext_und_Wissen-059669" alt="Systemarchitektur: Kontext und Wissen">             | Kontext und Wissen               | Smaragdgrün   | `#059669`                  | `#10b981` |
| <img src="https://img.shields.io/badge/Querschnitt-Kontrollkette-ca8a04" alt="Querschnitt: Kontrollkette">                           | Querschnitt Kontrollkette        | Gold-Amber    | `#ca8a04`                  | `#eab308` |
| <img src="https://img.shields.io/badge/Querschnitt-Betrieb_und_Nachweis-c026d3" alt="Querschnitt: Betrieb und Nachweis">             | Querschnitt Betrieb und Nachweis | Fuchsia       | `#c026d3`                  | `#d946ef` |

Die Badges verwenden den Hell-Wert, weil die Farbfläche weiße Schrift trägt: Auf den helleren Dunkelmodus-Tönen wäre sie kaum lesbar. Im Diagramm ist der Hell-Wert die Randfarbe, die Fläche eine aufgehellte Variante derselben Farbe.

### Steuerung und Ablauf

Das eigentliche Agentenprogramm: Rolle und Regeln im System-Prompt, der gemeinsame Arbeitsstand eines Laufs, die Entscheidung über den nächsten Schritt, Aufruf- und Kostenlimits, Unterbrechungspunkte und die Aufteilung auf Rollen oder Teams.

Dieser Verantwortungsbereich entscheidet, **ob** ein Werkzeug aufgerufen und **welcher** Kontext geladen wird. Er beantwortet die Fachfrage nicht selbst.

**Im Kurs:** erste Agenten mit LangChain, Prompt Engineering, strukturierte Ausgaben, LCEL-Chains, der Übergang zu LangGraph, StateGraph-Grundlagen, bedingtes Routing, die Tool-Schleife, Checkpointing, Human-in-the-Loop, die Multi-Agent-Muster samt Supervisor, Reflection, Parallelisierung und Hierarchie sowie das DeepAgents-Harness mit seinen Skills.

### Fähigkeiten und Aktionen

Alles, womit der Agent nach außen wirkt: Werkzeuge mit beschriebenen Eingaben und begrenzten Aktionen, Datenbank- und API-Zugriffe, Code-Ausführung und Werkzeuge hinter einer Protokollschnittstelle.

Ein Werkzeug führt aus, was es kann — nicht, was erlaubt ist. Die Berechtigung liegt in der Steuerung und in der Kontrollkette, nicht im Werkzeug selbst.

**Im Kurs:** Werkzeuge als Python-Funktionen mit direkten Tests, mehrere Werkzeuge mit Fehlerbehandlung sowie lokale Server über das Model Context Protocol.

### Kontext und Wissen

Was der Agent heranzieht, um belegbar zu antworten: der kuratierte Projektkorpus, Chunking und Embeddings, die Suche samt Trefferbewertung und Neusortierung, dazu ausdrücklich ausgewählte Informationen für spätere Sitzungen.

Dieser Verantwortungsbereich liefert Belege. Ob die Belege eine Aussage tragen, entscheidet er nicht.

**Im Kurs:** RAG-Grundlagen, Retrieval als Werkzeug, begrenzte Nachrecherche, erweiterte RAG-Pipelines und das nutzerbezogene Gedächtnis über Sitzungen hinweg.

### Zugang und Oberfläche

Der Rand des Systems: Wie eine Anfrage hereinkommt, was von ihr geprüft wird, bevor sie den Agenten erreicht, und wie Antwort, Fundstellen und Prüfstatus angezeigt werden — einschließlich der Bedienelemente für Freigabe, Überarbeitung und Ablehnung.

**Im Kurs:** die Eingabeprüfung und die Reduktion sensibler Angaben aus dem Sicherheitsnotebook sowie die Gradio-Oberfläche, die Antwort, Fundstellen und offenen Prüfstatus zusammenführt.

**Im Grundlagenpfad vertritt die Notebook-Umgebung diesen Verantwortungsbereich.** Colab ist Eingabefeld, Anzeige und Bedienoberfläche in einem. Das ist kein Mangel des Gelernten: Der Kursfokus liegt auf den drei inneren Verantwortungsbereichen, und die eigene Oberfläche kommt erst dort hinzu, wo sie etwas Neues zeigt — nämlich die Unterscheidbarkeit von Evidenzstatus, automatischem Prüfergebnis und menschlichem Freigabestatus.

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

Kontrollkette sowie Betrieb und Nachweis wirken in allen vier Verantwortungsbereichen. Sie werden deshalb als Querschnitte geführt und sind keine zusätzlichen Verantwortungsbereiche am Rand des Systems.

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

Tracing über alle Verantwortungsbereiche hinweg, Modellwahl und kontrollierte Ausweichpfade, Verbrauchsmessung und Budgetgrenzen, Eval-Sets, Regressionsvergleiche und der begründete Umgang mit Änderungen.

Dieser Querschnitt beginnt nicht am Ende des Kurses, sondern mit dem ersten Agentenlauf: Von da an trägt jeder Lauf einen Projekt- und Laufnamen und ist im Trace nachvollziehbar. Das erste Notebook arbeitet noch mit reinen Python-Funktionen und ruft kein Modell auf; dort ist das Tracing bewusst abgeschaltet. Die Modellwahl liegt an genau einer Stelle als Rollenkonstante, nicht als Name im Code.

**Im Kurs:** Evaluationsgrundlagen, Evaluation und Testing, Modell-Routing mit Kostenkontrolle und der Learning Loop.

---

## Leitplanken sind kein Rand

Die naheliegende Vereinfachung lautet: Eingabe filtern, Ausgabe filtern, fertig. Für Agenten trägt sie nicht.

Ein System, das nur Eingabe und Endantwort prüft, hat einen unerlaubten Werkzeugaufruf bereits ausgeführt, bevor es die Antwort betrachtet. Eine Anweisung, die in einem abgerufenen Projektdokument steht, passiert den Eingangsfilter überhaupt nicht — sie kommt über den Verantwortungsbereich Kontext und Wissen herein. Deshalb liegen Werkzeugberechtigung, Argumentprüfung und die Behandlung abgerufener Inhalte als Daten in der Steuerung und in der Kontrollkette, nicht am Zugang.

Der Zugang trägt, was dort hingehört: Authentifizierung, Eingabeprüfung, die Reduktion sensibler Angaben vor Weiterverarbeitung und Tracing sowie die Darstellung der Prüfstände. Mehr nicht.

---

## Einstiegssicht, nicht Bauweg

Diese Seite eignet sich als Orientierung **vor** dem ersten Notebook. Sie beantwortet die Frage, die zu Kursbeginn im Raum steht: Was ist an einem Agenten anders als an einem einzelnen Modellaufruf? Die Antwort lässt sich mit vorausgesetztem Wissen formulieren, ohne Begriffe des Kurses vorwegzunehmen:

| Verantwortungsbereich / Querschnitt | In bekannten Begriffen |
|---|---|
| Zugang und Oberfläche | wo Anfragen eingegeben und Ergebnisse mit Prüfstatus angezeigt werden |
| Fähigkeiten und Aktionen | Python-Funktionen, die das Modell aufrufen darf |
| Steuerung und Ablauf | der Code, der entscheidet, was in den nächsten Modellaufruf kommt |
| Kontext und Wissen | woher die Angaben stammen, die in diesen Aufruf gehören |
| *Querschnitt* **Kontrollkette** | wer prüft, bevor ein Ergebnis weitergegeben wird |
| *Querschnitt* **Betrieb und Nachweis** | woran sich ablesen lässt, was tatsächlich passiert ist |

Ein einzelner Modellaufruf braucht davon nichts. Genau deshalb ist die Landkarte als Einstieg brauchbar: Sie zeigt den Unterschied als Struktur, nicht als Definition.

**Der Bauweg folgt ihr nicht.** Der Kurs arbeitet von innen nach außen, und das ist Absicht:

1. Werkzeuge und der Agent, der sie wählt — Fähigkeiten und Steuerung zusammen am ersten Tag.
2. Zustand, Routing und Schleifen — die Steuerung wird explizit.
3. Projektkorpus und Suche — der Verantwortungsbereich Kontext und Wissen kommt hinzu.
4. Freigaben, Teams und Evaluation — Kontrollkette und Nachweis werden ausgebaut.
5. Oberfläche, Protokollschnittstellen und Skills — der Rand des Systems zuletzt.

Ein Bauweg von außen nach innen würde am ersten Tag eine Oberfläche für ein System erzeugen, das es noch nicht gibt, und eine Evaluation für Ergebnisse, die noch nicht entstehen. Die Landkarte sagt deshalb, **wo** etwas sitzt — nicht, in welcher Folge es entsteht.

Die Aufbaureihenfolge eines eigenen Projekts steht in der [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}).

---

## Bausteine können mehrere Verantwortungsbereiche verbinden

Nicht jeder Baustein gehört in genau einen Verantwortungsbereich. Das ist eine Eigenschaft der Bausteine, kein Fehler der Landkarte:

- Ein **Skill** bündelt Anweisungen, Referenzen und Skripte und berührt damit Steuerung, Wissen und Fähigkeiten gleichzeitig. Genau das macht ihn als wiederverwendbaren Arbeitsstandard brauchbar.
- Ein **Server hinter einer Protokollschnittstelle** ist aus Sicht des Agenten ein Werkzeug. Als eigener Prozess ist er zugleich eine Systemgrenze mit eigenen Berechtigungen und eigener Prüfung.
- **Strukturierte Ausgaben** legen Felder für die Steuerung fest und sind gleichzeitig der erste Schritt der Kontrollkette.
- Die **Referenzimplementierung** des PMO-Assistenten ist das einzige Kursnotebook, in dem alle vier Verantwortungsbereiche und beide Querschnitte zusammen vorliegen. Sie prüft die Landkarte an einem Artefakt.

Wenn ein Baustein mehrere Verantwortungsbereiche verbindet, wird seine Aufgabe je Bereich getrennt betrachtet: Welchen Beitrag leistet er dort, und wer prüft das Ergebnis?

---

## Badges in den Notebooks

Jedes Kursnotebook trägt die Einordnung im Kopf, in einer eigenen Zeile über dem Absatz „Beitrag zum Leitprojekt". Vier Badge-Arten kommen vor:

| Badge | Bedeutung | Verlinkt auf |
|---|---|---|
| **Kurspfad** | Grundlagen, Aufbau, Vertiefung, Referenz oder Hilfsnotebook | Kursüberblick mit der Pfadtabelle |
| **Systemarchitektur** | der Verantwortungsbereich, den das Notebook bearbeitet | diese Seite |
| **Querschnitt** | Kontrollkette oder Betrieb und Nachweis | diese Seite, Abschnitt zu den Querschnitten |
| **Agent Lab** | das passende Register im Agent Lab | das Lab, mit vorgewähltem Register |

Drei Besonderheiten sind beabsichtigt:

- **Badges für zwei Verantwortungsbereiche** tragen die Notebooks, die bewusst über eine Grenze arbeiten: Sessions und Gedächtnis trennen Laufzeit-Zustand von fachlichem Wissen, und der dokumentengestützte Agent stellt den Korpus bereit und entscheidet zugleich über die Werkzeugwahl.
- **Die Referenzimplementierung** trägt statt einer Kennfarbe ein neutrales Badge, weil in ihr alle vier Verantwortungsbereiche zusammenkommen. Ihr Kurspfad-Badge lautet „Referenz": Sie gehört zu keinem der drei Kurspfade, sondern führt sie zusammen.
- **Vier Notebooks haben kein Agent-Lab-Badge** — Werkzeuge als Python-Funktionen, Prompt Engineering, die Gradio-Oberfläche und die Protokollschnittstelle. Für diese Themen hat das Lab kein Register. Ein Badge, das im falschen Register landet, wäre schlechter als keines.

Das Register **Agenten-Architekturen** hat im Lab keinen eigenen Anker; es wird über ein Muster angesprochen. Die Badges nutzen deshalb das jeweils passende Muster, wählen damit das Register und zusätzlich die zum Notebook gehörende Architektur vor.

### Farben der Kurspfad-Badges

Der Kurspfad folgt den Markern der Notebook-README: grün für die Grundlagen, blau für Aufbau, violett für Vertiefung. Zwei Werte liegen außerhalb des Lernpfads und sind deshalb neutral beziehungsweise eigenständig gehalten:

| Badge | Wert | Farbe |
|---|---|---|
| <img src="https://img.shields.io/badge/Kurspfad-Grundlagen-15803d" alt="Kurspfad: Grundlagen"> | Grundlagen | `#15803d` Grün |
| <img src="https://img.shields.io/badge/Kurspfad-Aufbau-1e40af" alt="Kurspfad: Aufbau"> | Aufbau | `#1e40af` Tiefblau |
| <img src="https://img.shields.io/badge/Kurspfad-Vertiefung-7e22ce" alt="Kurspfad: Vertiefung"> | Vertiefung | `#7e22ce` Violett |
| <img src="https://img.shields.io/badge/Kurspfad-Referenz-1e293b" alt="Kurspfad: Referenz"> | Referenz | `#1e293b` Anthrazit |
| <img src="https://img.shields.io/badge/Kurspfad-Hilfsnotebook-92400e" alt="Kurspfad: Hilfsnotebook"> | Hilfsnotebook | `#92400e` Amber-Braun |

Die Werte „Referenz" und „Hilfsnotebook" bezeichnen keine Stufe des Lernpfads: Die Referenzimplementierung führt die drei Stufen zusammen, die beiden Hilfsnotebooks für Zugänge und Trace-Bereinigung stehen daneben.

### Farben der Agent-Lab-Badges

Jedes der sechs Register hat eine eigene Farbe, damit am Badge ablesbar ist, wohin der Link führt:

| Badge | Register | Farbe |
|---|---|---|
| <img src="https://img.shields.io/badge/Agent_Lab-Agenten--Architekturen-0f766e" alt="Agent Lab: Agenten-Architekturen"> | Agenten-Architekturen | `#0f766e` Teal |
| <img src="https://img.shields.io/badge/Agent_Lab-Kontext_%26_Wissen-4d7c0f" alt="Agent Lab: Kontext und Wissen"> | Kontext & Wissen | `#4d7c0f` Oliv |
| <img src="https://img.shields.io/badge/Agent_Lab-Loop_Engineering-b45309" alt="Agent Lab: Loop Engineering"> | Loop Engineering | `#b45309` Bernstein-Braun |
| <img src="https://img.shields.io/badge/Agent_Lab-State_%26_Checkpoints-007c91" alt="Agent Lab: State und Checkpoints"> | State & Checkpoints | `#007c91` Cyanblau |
| <img src="https://img.shields.io/badge/Agent_Lab-Agent_Harness-9f1239" alt="Agent Lab: Agent Harness"> | Agent Harness | `#9f1239` Karmin |
| <img src="https://img.shields.io/badge/Agent_Lab-Evaluation-86198f" alt="Agent Lab: Evaluation"> | Evaluation | `#86198f` Dunkelmagenta |
| <img src="https://img.shields.io/badge/Agent_Lab-Start-3f3f46" alt="Agent Lab: Start"> | Start (Übersichtskarte) | `#3f3f46` Zink |

Die Farbe für **State & Checkpoints** ist bewusst gesättigt: Sie muss sich von der grauen Beschriftungsfläche des Badges und den benachbarten Architektur-Badges unterscheiden. Weiße Schrift auf `#007c91` erreicht einen Kontrast von etwa 4,89:1.

Diese sechs Töne sind bewusst gedeckter als die Kennfarben der Verantwortungsbereiche und Querschnitte. Dadurch bleibt in der Badge-Zeile lesbar, was Einordnung ist und was auf ein Werkzeug verweist: helle Farbe für den Verantwortungsbereich, gedeckte Farbe für das Lab. Die Farben überschneiden sich mit keiner Kennfarbe und mit keiner Kurspfad-Farbe.

---

## Abgrenzung zu verwandten Seiten

Der Kurs beschreibt Agentensysteme aus mehreren Blickwinkeln. Diese Seite ersetzt keinen davon:

| Seite | Blickwinkel | Leitfrage |
|---|---|---|
| **Systemarchitektur** (diese Seite) | Bausicht auf das eigene System | Woraus besteht mein Agent, und welche Verantwortung baue ich gerade? |
| [Minimum Viable Agent Stack]({{ '/06-praxis-betrieb/minimum-viable-agent-stack.html' | relative_url }}) | Infrastruktur und Beschaffung | Welches Produkt wähle ich je Schicht, und wann wechsle ich es? |
| [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}) | Aufbaureihenfolge | Was ist in welcher Folge zu tun und zu belegen? |
| [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) | Laufzeit und Kontrolle | Wie wird ein einzelner Lauf begrenzt und geprüft? |
| [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) | Kontrollfluss | Wer bestimmt den Ablauf, und welche Rollen braucht die Aufgabe? |

Die Begriffe der beiden Modelle sind **nicht deckungsgleich**, weil die Fragen verschieden sind. Die Zuordnung:

| Systemarchitektur | Minimum Viable Agent Stack |
|---|---|
| Steuerung und Ablauf | Frameworks & SDKs |
| Fähigkeiten und Aktionen | Protocols & Tools |
| Kontext und Wissen | Memory & Knowledge |
| Zugang und Oberfläche | Teil von Guardrails & Safety |
| Kontrollkette | verteilt auf Guardrails & Safety und Eval & Observability |
| Betrieb und Nachweis | Eval & Observability, dazu Models & Inference als Beschaffungsentscheidung |

Die sechs Harness-Bausteine sind eine didaktische Bündelung der Laufzeit und ausdrücklich kein Modell des gesamten Systems. Sie beschreiben einen einzelnen Lauf; diese Seite beschreibt das System um ihn herum.

---

## Weiter im Kurs

- [Aufgaben & Lösungswege]({{ '/02-architekturen/aufgabenklassen-und-loesungswege.html' | relative_url }}) – ob überhaupt ein Agent nötig ist.
- [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) – Muster innerhalb der Steuerung.
- [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) – Begrenzung und Prüfung eines Laufs.
- [Kursüberblick]({{ '/01-einstieg/kursueberblick.html' | relative_url }}) – Zuordnung der Kursmodule zu den Verantwortungsbereichen und Querschnitten.

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
