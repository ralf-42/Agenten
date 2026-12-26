---
layout: default
title: Multi-Agent-Systeme
parent: "Architekturen"
nav_order: 3
description: Rollen, Kontextübergaben, gemeinsamer State und begrenzte Review-Schleifen am Briefing-Agenten mit LangGraph
has_toc: true
redirect_from: ["/06-multi-agent-erweiterungen/multi-agent-systeme.html"]
---

# Multi-Agent-Systeme
{: .no_toc }

<a href="{{ '/02-architekturen/systemarchitektur.html' | relative_url }}"><img src="https://img.shields.io/badge/Systemarchitektur-Steuerung_und_Ablauf-4f46e5" alt="Systemarchitektur: Steuerung und Ablauf"></a>

> **Ein Agententeam braucht klare Aufträge, begrenzte Kontexte und eine verantwortliche Stelle für das Ergebnis.**

Die [Architekturübersicht]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) erklärt die Auswahl zwischen Workflows, einzelnen Agenten und Agententeams. Dieses Kapitel setzt eine begründete Rollenaufteilung voraus und zeigt ihre Umsetzung am Meeting- und Research-Briefing-Agenten.

**Einstieg.** Den Anfang macht die feste Briefing-Pipeline in **Sequenzielle Pipeline für ein PMO-Briefing**. Die Variante mit begrenztem Review lässt sich danach im [Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#briefing_team' | relative_url }}){:target="_blank" rel="noopener"} vergleichen. Weitere Muster sind in der [Kurskarte in Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html#muster-vergleichen-und-auswählen' | relative_url }}) eingeordnet.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Wann rechtfertigt der Nutzen mehrere Agenten?

Vor der Umsetzung sollte feststehen, welches konkrete Problem die Aufteilung löst:

| Problem | Nutzen getrennter Rollen | Einfachere Alternative zuerst prüfen |
|---|---|---|
| Zu viele Dokumente und Regeln im aktiven Kontext | Jede Rolle erhält nur ihren Fachkontext. | Retrieval, Kontextauswahl oder Skills |
| Unterschiedliche Tools und Berechtigungen | Recherche darf lesen, Versand braucht eine Freigabe. | Tool-Berechtigungen in einem Workflow |
| Unabhängige Teilaufgaben | Fachanalysen können parallel laufen. | Parallele Modellaufrufe ohne eigenständige Agenten |
| Gesonderte Prüfung des Entwurfs | Eine Prüf-Rolle bewertet nach eigenen Kriterien. | Deterministischer Validator oder einzelner Review-Aufruf |

Beim Briefing sind Recherche, Schreiben und Prüfung getrennt. Das macht Arbeitsstände und Rückmeldungen sichtbar. Ob drei Agenten die Qualität gegenüber einem einfacheren Workflow verbessern, muss mit denselben Testaufgaben gemessen werden.

## Rollen, Aufträge und Berechtigungen festlegen

| Rolle | Auftrag | Erhält | Liefert | Darf nicht |
|---|---|---|---|---|
| Recherche | Fakten und Lücken ermitteln | Frage, erlaubte Quellen und Quellen-IDs | Belegte Notizen und offene Punkte | Fehlende Fakten erfinden |
| Schreiben | Kurzes Briefing formulieren | Frage, Recherche und Review-Feedback | Entwurf mit Quellen-IDs | Neue Quellen behaupten |
| Prüfung | Aussagen und Vollständigkeit bewerten | Frage, Originalquellen und Entwurf | Status und Korrekturhinweise | Externen Versand freigeben |
| Ablaufsteuerung | Schritte, Budget und Abschluss kontrollieren | Gemeinsamer State | Geprüfter Entwurf oder markierter Abbruch | Modellurteile als harte Berechtigung behandeln |

Ein Rollenprompt beschreibt die Aufgabe; Berechtigungen müssen technisch durchgesetzt werden. Ein Recherche-Agent erhält beispielsweise keine Versand-Tools. Die Prüf-Rolle braucht Originalquellen: Mit einer Zusammenfassung allein kann sie verlorene Details kaum erkennen.

## Delegation und Handoff unterscheiden

Bei **Supervisor / Orchestrator-Workers** bleiben Auftrag und Abschluss bei der zentralen Rolle. Worker liefern Teilergebnisse zurück. Der Supervisor kann dynamisch delegieren; bei bekannter Reihenfolge darf die Ablaufsteuerung vollständig im Code liegen.

Bei einem **Handoff** übernimmt die nächste Rolle die weitere Bearbeitung. Zur Übergabe gehören mindestens:

- Ziel und Umfang des Auftrags;
- Ergebnisse mit Quellenverweisen und Artefakten;
- offene Fragen und bekannte Unsicherheiten;
- zuständige Rolle und erlaubte nächste Aktionen;
- verbleibende Aufruf-, Zeit- und Kostenbudgets.

Ein Handoff überträgt weder automatisch neue Berechtigungen noch sämtliche bisherigen Nachrichten. Übergeben werden prüfbare Ergebnisse und benötigte Originalstellen. Interne Gedankengänge des Modells sind kein Übergabeformat.

Interaktive Demo: [Handoff im Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#handoff' | relative_url }}){:target="_blank" rel="noopener"} – vollständige und unvollständige Übergabepakete am PMO-Beispiel vergleichen.

## Gemeinsamen State und Fachkontexte trennen

Der **Shared State** hält den Arbeitsstand der Anwendung. Die einzelnen Agenten bekommen daraus jeweils nur die benötigten Felder. Ein gemeinsamer State bedeutet nicht, dass jede Rolle den gesamten Verlauf sehen muss.

Im folgenden Beispiel enthält der State Frage, Quellen, Recherche, Entwurf, Feedback, Qualität und Anzahl der Schreibversuche. Jeder Knoten gibt ausschließlich Änderungen zurück; er verändert den eingehenden State nicht direkt.

**Blackboard** nennt man eine Organisation, bei der mehrere Rollen einen gemeinsamen Arbeitsbereich beobachten und daraus ihre nächsten Aufgaben ableiten. Ein Shared State in einem fest gesteuerten Workflow ist noch kein Blackboard. Diese Variante braucht zusätzlich Aufgabenstatus, Schreibzuständigkeiten, Versionen und Konfliktregeln.

Details zu State-Schemata und Reducern stehen in [State Management]({{ '/03-entwicklung/state-checkpoints/state-management.html' | relative_url }}).

Interaktive Übung: [State und Checkpoints im Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#checkpoints' | relative_url }}){:target="_blank" rel="noopener"} – Feldänderungen beobachten, einen Checkpoint vor der Freigabe speichern und nach dem Neuladen ausdrücklich wiederherstellen. Die lokale Browsersimulation veranschaulicht das Konzept; sie ist kein LangGraph-Checkpointer und kein allgemeines Langzeit-Memory.

## Durchgängiges LangGraph-Beispiel

Die sequenzielle Pipeline erstellt Maras Briefing zu Projekt Kompass aus zwei wörtlichen Auszügen des Statusberichts. Die Auszüge liegen im Notebook. Für den Ablauf genügt der Zugang zum Kursmodell.

1. Der Rechercheknoten erhält die Frage und die beiden Auszüge. Er ermittelt strukturierte Befunde mit Quellen-ID und wörtlichem Zitat.
2. Der Schreibknoten erhält die Frage und die Befunde. Er formuliert das Briefing zu D1, D2 und der offenen Rechte- und Rollensteuerung.
3. Der Prüfknoten vergleicht Zitate mit den Originalauszügen und Quellenverweise mit den geprüften Zitaten. Der Abschluss zeigt den Entwurf und den Status „Belegprüfung bestanden“ oder „zur manuellen Prüfung“.

Der ausführbare Code steht in **Sequenzielle Pipeline für ein PMO-Briefing**, Kapitel **2 | Befunde ermitteln, Briefing schreiben und Belege prüfen** und **3 | Briefing ausführen und Prüfstatus lesen**. Kapitel 3 enthält außerdem einen Selbsttest mit gültigen Fundstellen und einem manipulierten Verweis. [Notebook auf GitHub ansehen](https://github.com/ralf-42/Agenten/blob/main/01_notebook/M28_Sequential_Briefing_Pipeline.ipynb) · [In Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M28_Sequential_Briefing_Pipeline.ipynb)

### Grenzen und Variante mit Review

Das Beleg-Gate prüft die Herkunft und den Wortlaut der Zitate. Vor der Weitergabe prüft Mara, ob die Fundstellen die Aussagen tragen. Technische Modellfehler beenden den Lauf mit einer Fehlermeldung. Der feste Ablauf führt regulär zwei Modellaufrufe und anschließend die Prüfung in Python aus.

Die [Lab-Variante mit Modell-Review]({{ '/visualisierungen/agent_patterns_lab/#briefing_team' | relative_url }}){:target="_blank" rel="noopener"} ergänzt einen Rücksprung zum Schreibschritt. Sie endet nach höchstens zwei Entwürfen und sperrt einen weiterhin beanstandeten Entwurf. Die [Kurskarte in Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html#muster-vergleichen-und-auswählen' | relative_url }}) verlinkt weitere Varianten.

## Parallel arbeiten und Ergebnisse zusammenführen

Die Schreib-Rolle benötigt die Recherche; die Prüfung benötigt den Entwurf. Diese Schritte laufen nacheinander. Für Parallelität eignen sich unabhängige Recherchen zu Terminen und Risiken.

Bei parallelen Workern sind festzulegen:

- **Getrennte Ausgaben:** Jeder Worker liefert Ergebnis, Quellen und Bearbeitungsstatus unter einer eindeutigen Aufgaben-ID.
- **Zusammenführung:** Ein Aggregator wartet auf erforderliche Beiträge, prüft Widersprüche und benennt fehlende Teile.
- **Schreibregeln:** Mehrere Worker dürfen nicht unkontrolliert dasselbe State-Feld überschreiben. Dafür eignen sich getrennte Felder oder passende Reducer.
- **Abschluss:** Sind alle Teilergebnisse erforderlich, oder genügt ein gekennzeichnetes Teilergebnis?

Weitere Details bietet die [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Fehler, Widersprüche und Budgets behandeln

| Situation | Vorab festgelegte Reaktion |
|---|---|
| Worker scheitert technisch | Begrenzte Wiederholung bei vorübergehenden Fehlern; danach Fehlerstatus und Eskalation |
| Pflichtquelle fehlt | Keine Vollständigkeit behaupten; Recherche nachholen oder abbrechen |
| Aussagen widersprechen sich | Beide Belege erhalten, Widerspruch prüfen und bei Bedarf menschlich klären |
| Review bleibt negativ | Nach festem Versuchslimit mit Feedback zur manuellen Prüfung geben |
| Handoffs laufen im Kreis | Übergabezähler, offene Aufgaben und Gesamtbudget prüfen; zentral abbrechen |
| Zeit-, Token- oder Kostenbudget ist erschöpft | Arbeit stoppen und erreichten Stand nachvollziehbar ausgeben |

Die Wahl zwischen **Fail Fast** und **Partial Results** muss ausdrücklich getroffen werden. Bei Fail Fast beendet ein fehlender Pflichtbeitrag den Lauf. Bei Partial Results liefert das System vorhandene Beiträge mit sichtbaren Lücken. Für ein entscheidungsrelevantes Briefing darf eine fehlende Pflichtprüfung nicht stillschweigend als Erfolg gelten.

Bei größeren Teams helfen Hierarchien erst, wenn Unterteams eigene Aufgaben und Abschlusskriterien besitzen. Bei dezentralen Teams muss trotzdem feststehen, wer Vollständigkeit prüft und den Gesamtlauf beendet. Eine weitere Rolle allein löst kein Verantwortungsproblem.

## Umsetzung prüfen

Vor der Erweiterung des Teams sollten diese Fragen beantwortet sein:

- Hat jede Rolle einen begrenzten Auftrag und passende Berechtigungen?
- Enthält jede Übergabe Ziel, Quellen, offene Punkte und einen Status?
- Sehen Prüfende die erforderlichen Originalbelege?
- Sind Wiederholungen, Handoffs und der gesamte Lauf begrenzt?
- Ist ein gesperrtes oder unvollständiges Ergebnis erkennbar?
- Werden fachliche Akzeptanz und Freigabe einer externen Aktion getrennt geprüft?
- Rechtfertigt der Gewinn an Qualität oder Laufzeit die zusätzlichen Aufrufe?

Die Auswertung beschreibt [Evaluation & Observability]({{ '/05-qualitaet-sicherheit/evaluation-observability.html' | relative_url }}). In den Trace gehören Aufgaben, Tool-Aufrufe, Übergaben und Prüfergebnisse, aber keine Secrets oder unnötigen vertraulichen Dokumentinhalte.

## Quellen und nächste Schritte

- [LangChain: Multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent) – Kontextgrenzen, Subagenten und Handoffs.
- [LangGraph: Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) – State, Knoten, bedingte Übergänge und Parallelität.
- [Agenten-Architekturen]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) – gemeinsame Auswahlhilfe.
- [Human-in-the-Loop]({{ '/03-entwicklung/state-checkpoints/human-in-the-loop.html' | relative_url }}) – Freigaben und Eskalation ergänzen.
- [Kommunikationsprotokolle]({{ '/02-architekturen/agenten-kommunikationsprotokolle.html' | relative_url }}) – Zusammenarbeit über Systemgrenzen hinweg.

---

**Version:** 2.1<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.



