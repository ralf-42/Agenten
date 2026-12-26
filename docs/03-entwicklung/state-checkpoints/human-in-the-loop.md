---
layout: default
title: Human-in-the-Loop
parent: "State & Checkpoints"
grand_parent: "Entwicklung"
nav_order: 4
description: Human-in-the-Loop als Designprinzip für Kontrolle, Freigabe und Eskalation in KI-Agenten
has_toc: true
redirect_from: ["/04-agenten-implementierung/ablauf-zustand/human-in-the-loop.html"]
---

# Human-in-the-Loop
{: .no_toc }

> **Nicht jede Entscheidung eines Agenten sollte ohne menschliche Kontrolle erfolgen.**

> [!NOTE] Bezug zum Kursprojekt<br>
> Der [PMO-Assistent]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) kann ein Briefing vorbereiten, soll unsichere oder folgenreiche Aussagen aber nicht ungeprüft als Entscheidung ausgeben. Human-in-the-Loop markiert die Stelle, an der ein Mensch prüft, freigibt oder den Fall übernimmt.

Interaktive Demo: [Human-in-the-Loop im Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#hitl' | relative_url }}){:target="_blank" rel="noopener"} – der Lauf hält am Gate tatsächlich an: Freigabe, Ablehnung mit Korrekturauftrag und das Speichern der Rückmeldung für den nächsten Durchlauf sind durchspielbar.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Warum Human-in-the-Loop kein Notbehelf ist

Ein Agent kann viele Aufgaben eigenständig vorbereiten oder ausführen. Vollständige Autonomie ist trotzdem nicht immer wünschenswert. Human-in-the-Loop, kurz HITL, bindet Menschen bewusst in den laufenden Prozess ein: An klar definierten Stellen pausiert das System, zeigt den aktuellen Stand und wartet auf Freigabe, Rückfrage oder Übernahme.

Das heißt nicht, dass ein System „noch nicht gut genug“ ist. In vielen produktiven Umgebungen gehört menschliche Kontrolle zur gewünschten Architektur. Bei teuren, rechtlich heiklen, schwer reversiblen oder erklärungsbedürftigen Entscheidungen ist HITL oft die vernünftigere Lösung.

**Typischer Fehler:** Nur zu fragen, ob ein Agent etwas technisch alleine könnte. Wichtiger ist meist, ob er es alleine entscheiden dürfen sollte.

## Ein einfaches Beispiel

Ein Agent soll eine E-Mail an Kunden vorbereiten. Das Formulieren kann er alleine übernehmen, das Versenden ist ein anderer Risikotyp. Hier hilft HITL: Der Agent erstellt einen Entwurf, der Mensch prüft Inhalt, Empfänger und Konsequenzen und gibt erst dann frei.

Ähnlich liegt der Fall bei Zahlungen, Löschvorgängen, Vertragsänderungen oder sicherheitsrelevanten Konfigurationsänderungen. Der Mensch muss nicht jeden Schritt selbst ausführen, bleibt aber an den kritischen Punkten Kontrollinstanz.

## Das Autonomie-Spektrum

Zwischen „manuell“ und „autonom“ liegen mehrere Abstufungen.

| Stufe | Charakteristik | Beispiel |
|---|---|---|
| Manuell | Mensch erledigt alle Schritte selbst | Formular vollständig per Hand bearbeiten |
| Assistiert | Agent schlägt vor, Mensch entscheidet | Entwurf schreiben, Mensch sendet |
| Überwacht | Agent arbeitet vor, Mensch gibt kritische Schritte frei | Buchung vorbereiten, Mensch bestätigt |
| Beaufsichtigt | Agent arbeitet weitgehend autonom, Mensch greift bei Ausnahmen ein | Support-Agent eskaliert Sonderfälle |
| Autonom | Agent handelt eigenständig ohne laufende Freigabe | vollautomatische Batch-Verarbeitung |

Viele brauchbare Systeme bewegen sich in der Mitte dieses Spektrums. An fehlender Technik liegt das nicht: Volle Autonomie ist in realen Organisationen oft nicht sinnvoll.

> [!NOTE] HITL ist eine Designentscheidung<br>
> Neben der Frage, was automatisiert werden kann, steht die Frage, welche Form von Kontrolle fachlich, rechtlich und organisatorisch gewollt ist.

## Wann HITL besonders sinnvoll wird

Je kritischer eine Entscheidung ist, desto eher lohnt sich HITL. Eine Textantwort lässt sich meist leicht korrigieren. Eine gesendete E-Mail, eine ausgelöste Zahlung oder ein gelöschter Datensatz ist schwerer oder gar nicht rückgängig zu machen und spricht deshalb für eine menschliche Freigabe.

Auch Unsicherheit des Agenten spricht für HITL. Wenn die Datenlage unklar ist, mehrere Optionen plausibel erscheinen oder Regeln an ihre Grenzen stoßen, ist eine Rückfrage oft besser als eine scheinbar souveräne Zufallsentscheidung. Hinzu kommen Compliance, Haftung und Vertrauensaufbau. Besonders neue Systeme sollten enger beaufsichtigt werden als bewährte.

| Aktion | Leicht reversibel? | HITL typischerweise sinnvoll? |
|---|---|---|
| Textantwort erzeugen | ja | meist nein |
| E-Mail-Entwurf schreiben | ja | optional |
| E-Mail versenden | nein | meist ja |
| Datensatz lesen | ja | meist nein |
| Datensatz löschen | nein | ja |
| Zahlung auslösen | nein | ja |

## Zwei Grundmuster: Freigabe und Eskalation

Beim Approval-Pattern arbeitet der Agent bis zu einer kritischen Stelle, stoppt und fragt um Freigabe. Der Mensch entscheidet dann bewusst über den nächsten Schritt.

```mermaid
flowchart LR
    A([Agent startet]) --> B[Aufgabe bearbeiten]
    B --> C{Kritische Aktion?}
    C -->|Nein| D[Direkt ausführen]
    C -->|Ja| E[Interrupt]
    E --> F[Mensch prueft]
    F -->|Genehmigt| G[Ausführen]
    F -->|Abgelehnt| H[Alternative oder Abbruch]
    D --> I([Fertig])
    G --> I
    H --> I

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef stop fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d;

    class A input;
    class C,E,F metric;
    class I output;
    class H stop;
```

Beim Eskalations-Pattern erkennt der Agent bei Unsicherheit, Risiken oder Regelverstößen seine Grenze und übergibt den Fall, statt eine kritische Entscheidung selbst zu treffen.

```mermaid
flowchart LR
    A([Agent arbeitet]) --> B{Sicher genug?}
    B -->|Ja| C[Entscheidung treffen]
    B -->|Nein| D[Eskalieren]
    D --> E[Mensch übernimmt]
    E --> F{Agent macht weiter?}
    F -->|Ja| G[Agent setzt fort]
    F -->|Nein| H([Mensch beendet])
    C --> I([Ergebnis])
    G --> I

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef stop fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d;

    class A input;
    class B,E,F metric;
    class I output;
    class D,H stop;
```

## HITL in Produktion ist etwas anderes als Debugging

LangGraph und ähnliche Frameworks setzen Unterbrechungen technisch oft gleich um. Trotzdem sollte feststehen, ob eine Unterbrechung der Freigabe im Produkt oder nur dem Debugging in der Entwicklung dient.

| Kontext | Zweck |
|---|---|
| Produktives HITL | Sicherheit, Compliance, Freigabe, Vertrauen |
| Debugging-HITL | State inspizieren, Knoten prüfen, Entwicklungsfehler finden |

## Gute HITL-Punkte müssen bewusst gewählt werden

Nicht jeder Schritt sollte unterbrochen werden, denn zu viele Interrupts zerstören den Automatisierungsgewinn. Gute HITL-Punkte sitzen dort, wo die Fehlerkosten hoch sind oder wo Regeln, Recht oder Vertrauen menschliche Beteiligung verlangen.

Der Mensch braucht an diesem Punkt genug Kontext. Eine gute HITL-Oberfläche zeigt, was der Agent bisher getan hat, welche Entscheidung jetzt ansteht und welche Folgen eine Freigabe oder Ablehnung hätte. Ohne diesen Kontext wird aus HITL schnell nur ein formaler Klickprozess ohne echte Kontrollfunktion.

**Grenze:** HITL ersetzt keine saubere Agentenarchitektur. Wenn ein System bei jeder zweiten Aktion nachfragt, ist oft die Automatisierung zu unscharf gestaltet.

## Was bei Ablehnung oder Nichtreaktion passieren muss

Ein gutes HITL-System regelt neben der Freigabe auch die Ablehnung. Der Agent sollte dann nicht abstürzen oder im Leerlauf hängen bleiben. Sinnvoll sind Alternativen, Rückfragen, Eskalation oder ein geordneter Abbruch.

Ein Agent, der unbegrenzt auf eine menschliche Reaktion wartet, blockiert Prozesse. Produktive Systeme brauchen deshalb eine Timeout-Strategie: erinnern, eskalieren oder beenden.

**Typischer Fehler:** Nur den Happy Path der Freigabe zu gestalten und Ablehnung oder Schweigen organisatorisch zu vergessen.

## Zusammenhang mit Checkpointing

Technisch wird HITL meist über Unterbrechung und Wiederaufnahme umgesetzt. Die Grundlage dafür ist Checkpointing: Das System speichert seinen Zustand, damit der Workflow an derselben Stelle fortgesetzt werden kann.

Erst mit diesem gespeicherten State werden Freigabe, Rückkehr und Nachvollziehbarkeit praktisch möglich.

## Freigaben im Workflow verankern
Meist reicht eine einfache Regel: Alles, was schwer reversibel ist oder Dritte direkt betrifft, sollte nicht ohne menschliche Freigabe laufen. Dazu gehören Versand, Löschung, Zahlungen, sensible Kommunikation und Regel- oder Compliance-Ausnahmen.

In vielen realen Projekten wird Automatisierung durch HITL überhaupt erst akzeptabel.

## Transfer: Delegationsgrenzen mit KI-Delegation-Poker

Nach der Arbeit mit menschlichen Freigaben lässt sich die Frage nach dem passenden Autonomiegrad gemeinsam erproben.      
Öffne dazu den [KI-Delegation-Poker für Teilnehmende](https://ki-delegation-poker.ralf42-2025.chatgpt.site/teilnehmen){:target="_blank" rel="noopener"}.

Für eine konkrete Runde teilt die Spielleitung den Teilnehmendenlink mit dem Rundencode. Entscheidet am PMO-Assistenten, welche Schritte selbstständig laufen dürfen und wo eine menschliche Freigabe nötig ist. Übertragt eure Entscheidungen anschließend auf das [Supervisor-Pattern]({{ '/02-architekturen/multi-agent-systeme.html' | relative_url }}).

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Wie bleiben Sitzungen und Zustände erhalten?]({{ '/03-entwicklung/state-checkpoints/checkpointing-persistenz.html' | relative_url }}) | Wie werden Unterbrechung und Wiederaufnahme technisch gespeichert? |
| [Wie werden Agenten gegen Missbrauch und Fehlverhalten abgesichert?]({{ '/05-qualitaet-sicherheit/agent-security.html' | relative_url }}) | Welche Sicherheitsgrenzen ergänzen oder ersetzen menschliche Kontrolle? |
| [Evaluation & Observability]({{ '/05-qualitaet-sicherheit/evaluation-observability.html' | relative_url }}) | Wie werden Agentenqualität und Fehlverhalten systematisch sichtbar gemacht? |

---

**Version:** 1.1<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.


