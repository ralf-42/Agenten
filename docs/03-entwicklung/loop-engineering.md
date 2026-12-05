---
layout: default
title: Loop Engineering
parent: "Entwicklung"
nav_order: 4
description: "Agentenschleifen entwerfen, begrenzen und mit Prüfung, Freigabe und Lernen verbinden"
has_toc: true
redirect_from: ["/04-agenten-implementierung/ablauf-zustand/loop-engineering.html"]
---

# Loop Engineering
{: .no_toc }

<a href="{{ '/02-architekturen/systemarchitektur.html' | relative_url }}"><img src="https://img.shields.io/badge/Systemarchitektur-Steuerung_und_Ablauf-4f46e5" alt="Systemarchitektur: Steuerung und Ablauf"></a>

> **Im Agent Lab ausprobieren:** [Loop Engineering]({{ '/visualisierungen/agent_patterns_lab/#loops' | relative_url }}){:target="_blank" rel="noopener"}  .

> **Loop Engineering gestaltet wiederholte Schritte so, dass ein Agent Fortschritt macht, Ergebnisse prüft und kontrolliert endet.**

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Warum Schleifen gestalten?

Ein Agent kann eine Aufgabe selten allein dadurch lösen, dass er einmal eine Antwort erzeugt. Er ruft ein Tool auf, beobachtet das Ergebnis und entscheidet anhand des aktualisierten Zustands über den nächsten Schritt. Diese Agentenschleife ist nützlich, wenn der Lösungsweg nicht vollständig vorgegeben ist. Sie braucht aber ein klares Ziel und Grenzen: Sonst wiederholt der Agent wirkungslose Schritte oder verbraucht unnötig Zeit und Geld.

Loop Engineering bezeichnet hier den Entwurf solcher Wiederholungen und ihrer Kontrollpunkte. Die folgende Einteilung ist eine **Orientierungshilfe**, keine allgemeingültige Taxonomie (systematische Einteilung). Schleifen können ineinandergreifen, und nicht jede Aufgabe braucht alle Typen. Ist die Schrittfolge bekannt, kann ein fester Workflow einfacher und verlässlicher sein; siehe [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}).

Interaktive Demo: [Agent Lab – Loop Engineering]({{ '/visualisierungen/agent_patterns_lab/#loops' | relative_url }}){:target="_blank" rel="noopener"} – sechs zentrale Leitfragen an einem Normalfall und vier Fehlerfällen vergleichen. Der Trace bleibt immer aktiv; Circuit Breaker ist eine optionale Vertiefung.

Tool- und Datenrechte sowie [indirekte Prompt Injection]({{ '/visualisierungen/agent_patterns_lab/#prompt_injection' | relative_url }}){:target="_blank" rel="noopener"} werden im Sicherheitsbereich des Agent Harness untersucht. Loop Engineering zeigt stattdessen eine begrenzte Prüfungs- und Überarbeitungsschleife: Ein fehlerhaftes Ergebnis erhält einen konkreten Korrekturhinweis und wird höchstens einmal neu erstellt. Inhaltliche Überarbeitung und technische Retries bleiben getrennte Mechanismen.

## Sieben Perspektiven auf Schleifen

| Perspektive (Schleifentyp) | Ebene und Akteur | Aufgabe und Beispiel |
|---|---|---|
| **Orchestration Loop** | System; Supervisor oder Planer | Teilaufgaben verteilen, Ergebnisse zusammenführen und bei Bedarf den Plan ändern. Beispiel: Ein Supervisor fordert nach einem unvollständigen Rechercheergebnis eine ergänzende Suche an. |
| **Agent Loop** | Einzelner Agent; Modell und Tools | Aktion wählen, Tool-Ergebnis beobachten und den nächsten Schritt bestimmen. Beispiel: Ein PMO-Agent sucht ein Dokument und verfeinert seine Suche. |
| **Verification Loop** | Ergebnisprüfung; etwa Tests, Linter oder ein Prüfmodell | Ergebnis prüfen und bei Fehlern gezielt überarbeiten. Beispiel: Ein Code-Agent führt Tests aus und korrigiert einen gemeldeten Fehler. Deterministische Prüfungen und Modellbewertungen haben unterschiedliche Stärken und Grenzen. |
| **Safety / Guardrail Loop** | Governance; Regeln, Filter oder Prüfmodell | Eine Aktion oder Ausgabe auf Risiken prüfen, gegebenenfalls blockieren oder zur sicheren Überarbeitung zurückgeben. Ein einzelnes Gate ist bereits eine Schutzmaßnahme, aber noch keine vollständige Schleife. |
| **HITL / Collaboration Loop** | Zusammenarbeit; Mensch und Agent | Rückfragen, Freigaben und Korrekturen aufnehmen. Beispiel: Ein Mensch prüft einen Briefing-Entwurf, gibt Hinweise und erhält eine überarbeitete Fassung. |
| **Event-Driven Loop** | Laufzeit; Orchestrator und gegebenenfalls Broker | Auf externe Ereignisse oder Zeitpläne reagieren und passende Abläufe anstoßen oder fortsetzen. Checkpointing kann dabei Zustand sichern, erzeugt aber selbst keinen externen Auslöser. |
| **Learning Loop** | Verbesserung über mehrere Läufe; Team oder Offline-Pipeline | Feedback und Evaluation auswerten, etwa Beispiele oder Prompts ändern und die neue Variante erneut prüfen. Das ist nicht automatisch ein Training der Modellgewichte. |

Ein einzelner Agentenlauf kann mehrere dieser Perspektiven verbinden: Ein Supervisor startet einen Agent Loop, ein Gate prüft dessen Ergebnis und bei Bedarf folgt eine menschliche Freigabe. Der Learning Loop betrachtet dagegen die Verbesserung **über mehrere Läufe hinweg**. Er braucht kuratierte Daten und eine erneute Bewertung; gespeicherte Gesprächshistorie allein ist noch kein solcher Lernprozess.

Diese sieben Perspektiven beschreiben, **welche Art Schleife** vorliegt. Das Agent Lab bündelt die Gestaltung dagegen in **sechs Leitfragen**: Wann ist die Aufgabe erledigt? Wann muss der Lauf stoppen? Wie prüfen und überarbeiten wir Ergebnisse? Wie reagieren wir auf technische Fehler? Wie verhindern wir doppelte Aktionen? Wie endet ein erfolgloser Lauf sinnvoll? Ein Schalter bündelt die Mechanismen einer Frage; die Fragen sind keine standardisierte oder vollständige Taxonomie. Die Demo zeigt vor allem den einzelnen Agent Loop und seine Kontrollen. Circuit Breaker wird als Vertiefung behandelt; Kontext-Kompression gehört zum [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}).

**Prüfregel für Loop-Demos:** Jeder Schalter verändert einen beobachtbaren Ablauf oder dessen Ergebnis. Fortschritt wird an neuen Arbeitsergebnissen gemessen, nicht nur an wechselnden Aufrufen. Erfolgskriterien, technische Retries und fachliche Überarbeitung werden getrennt behandelt. Grenzen werden vor dem nächsten Schritt geprüft; Zeiten und Tokenverbrauch einer Lernsimulation werden als simuliert ausgewiesen. Der Trace bleibt immer aktiv. Ein sicherer Stopp ist kein fachlicher Aufgabenerfolg.

## Eine Schleife bewusst entwerfen

Vor der Implementierung helfen diese Fragen:

1. **Ziel und Ergebnis:** Was soll erreicht werden, und woran ist ein ausreichendes Ergebnis erkennbar?
2. **Zustand:** Welche Informationen, Tool-Ergebnisse, Prüfberichte und Versuche müssen für den nächsten Schritt erhalten bleiben?
3. **Fortschritt:** Was soll sich zwischen zwei Durchläufen ändern? Ein erneuter Versuch ohne neue Information oder Korrektur wiederholt häufig nur denselben Fehler.
4. **Prüfung:** Welche Kriterien lassen sich deterministisch prüfen, und wo braucht es fachliche oder menschliche Bewertung? Ein vorhandener Quellenhinweis beweist noch nicht, dass die Quelle eine Aussage stützt.
5. **Grenzen:** Wie viele Schritte, Tool-Aufrufe, Zeit und Kosten sind höchstens zulässig? Eine technische Rekursionsgrenze ist eine zusätzliche Notbremse, ersetzt aber keine fachliche Abbruchregel.
6. **Fehler und Eskalation:** Was geschieht bei Tool-Fehlern, fehlender Evidenz oder ausgeschöpftem Budget? Wann endet der Ablauf mit einer klaren Fehlermeldung oder einer menschlichen Entscheidung?
7. **Nachvollziehbarkeit:** Welche Entscheidungen, Prüfergebnisse und Abbruchgründe müssen im Trace sichtbar sein, ohne vertrauliche Daten unnötig zu speichern?

Ein Retry bei einem vorübergehenden technischen Fehler ist von einer inhaltlichen Überarbeitung zu unterscheiden: Beide brauchen eigene Grenzen. Seiteneffekte wie das Versenden einer Nachricht dürfen bei Wiederholungen nicht versehentlich mehrfach ausgelöst werden.

## Beispiel: Ein PMO-Briefing mit begrenzter Überarbeitung

Ein PMO-Assistent soll ein Briefing aus einem Dokumentenkorpus erstellen. Der folgende Ablauf ist ein **Entwurf zur Veranschaulichung**, keine Behauptung über eine bereits vollständig implementierte Kurslösung:

```mermaid
flowchart TD
    A([Aufgabe]) --> B[Recherche und Entwurf]
    B --> C{Prüfung bestanden}
    C -->|Ja| D[Menschliche Freigabe]
    C -->|Nein| E{Versuche verfügbar}
    E -->|Ja| F[Mit Prüfbericht überarbeiten]
    F --> C
    E -->|Nein oder Evidenz fehlt| G([Mensch entscheidet])
    D -->|Freigegeben| H([Briefing fertig])
    D -->|Korrektur| E
    D -->|Abgelehnt| I([Ablauf beendet])

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef stop fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d;
    class A input;
    class C,E metric;
    class H output;
    class G,I stop;
```

1. Der Agent recherchiert im Korpus und erstellt einen Entwurf mit Quellenhinweisen.
2. Eine Prüfung kontrolliert etwa Pflichtfelder und Quellenformat. Eine fachliche Bewertung prüft, soweit möglich, ob die Aussagen tatsächlich durch die Fundstellen gestützt sind.
3. Bei konkreten Mängeln erhält der Agent den Prüfbericht und überarbeitet den Entwurf. Der Zustand speichert den Bericht und die Anzahl der Versuche.
4. Besteht der Entwurf die Prüfung, geht er zur menschlichen Freigabe. Bei Ablehnung kann die Person konkrete Korrekturen verlangen oder den Ablauf beenden.
5. Nach höchstens zwei Überarbeitungen oder bei fehlender Evidenz endet die automatische Schleife und legt den Fall mit Begründung zur menschlichen Entscheidung vor.

Die Zahl zwei ist hier eine beispielhafte Grenze. Für einen realen Anwendungsfall werden Budget, Prüfqualität und Eskalationsregeln anhand der Risiken und Evaluationsergebnisse festgelegt. Eine formale Prüfung allein garantiert keine sachliche Richtigkeit.

## Was der Kurs bereits zeigt

| Kursthema | Beitrag zum Thema |
|---|---|
| **Tool Loop** | Tool-Schleife und ein Beispiel mit begrenztem Tool-Budget. |
| **Sessions, Checkpointing und Memory** | Zustand sichern und fortsetzen; Memory und Kontext verwalten. Ein externer Ereignistrigger ist damit nicht automatisch gegeben. |
| **Human in the Loop** | Freigabe, Ablehnung, Korrektur und Genehmigung von Tool-Aufrufen. |
| **Supervisor Pattern** | Routing zu spezialisierten Workern und Iterationsschutz. |
| **Parallel recherchieren und Entwürfe überarbeiten** | Generator und Kritiker überarbeiten ein Ergebnis wiederholt bis zur Freigabe oder zum Limit. |
| **Agent Security Best Practices** | Sicherheitsprüfungen, Tool-Whitelist und Blockierung als einzelne Schutzbausteine. |
| **Agent Evaluation und Testing** | Deterministische Metriken und Regressionstests; eine Test-Korrektur-Schleife ist davon zu unterscheiden. |
| **Learning Loop und Agentenverbesserung** | Aus Antwortfehlern auf PMO-Fällen eine Arbeitsregel ableiten, sie testen und nur bei Erfolg in ein Lernprotokoll eintragen, das spätere Läufe laden. |

Die [Notebook-Übersicht](https://github.com/ralf-42/Agenten/blob/main/01_notebook/README.md) führt die Module und ihre Dateien auf. Ein Event-Driven Loop geht über die hier genannten Beispiele hinaus.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [State Management]({{ '/03-entwicklung/state-checkpoints/state-management.html' | relative_url }}) | Welche Informationen trägt der Ablauf zwischen Schritten mit? |
| [Checkpointing & Persistenz]({{ '/03-entwicklung/state-checkpoints/checkpointing-persistenz.html' | relative_url }}) | Wie lässt sich ein unterbrochener Ablauf fortsetzen? |
| [Human-in-the-Loop]({{ '/03-entwicklung/state-checkpoints/human-in-the-loop.html' | relative_url }}) | Wie werden Freigaben und Eingriffe eingebunden? |
| [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) | Welche Laufzeit- und Kontrollmechanismen umgeben den Agenten? |
| [Evaluation & Observability]({{ '/05-qualitaet-sicherheit/evaluation-observability.html' | relative_url }}) | Wie werden Verhalten und Ergebnisse überprüft? |

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
