---
layout: default
title: DeepAgents Best Practices
parent: DeepAgents
grand_parent: Frameworks
nav_order: 2
description: "Skills auswählen, Quellen prüfen und die Wirkung von Werkzeugen begrenzen"
has_toc: true
---

# DeepAgents Best Practices
{: .no_toc }

Ein Bericht kann den richtigen Skill verwenden und trotzdem eine Freigabe erfinden. Prüfe deshalb drei Dinge getrennt. **Welche Anleitung wurde gelesen? Welche Quelle stützt die Aussage? Welche Aktion hat das System tatsächlich ausgeführt?**

Die Beispiele bauen auf [Einsteiger DeepAgents]({{ '/04-frameworks/deepagents/einsteiger-deepagents.html' | relative_url }}) auf. Sie beziehen sich auf die Kursversion `deepagents==0.7.55`. Die folgenden Abschnitte vertiefen Prüfregeln, Skill-Auswahl und Ausführungsumgebungen.

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

## Den Ablauf nach dem Risiko gestalten

Für die Frage nach dem Piloten reicht die Notiz P7. Ein Bericht für mehrere Teilprojekte braucht weitere Quellen. Die folgende Tabelle hilft, den kleinsten geeigneten Ablauf zu wählen.

| Situation | Umsetzung | Gegenprobe |
|---|---|---|
| Eine bekannte Quelle liefert den Status | Direkter Tool-Aufruf | Wie wird eine fehlende Quelle angezeigt? |
| Mehrere Dokumente erfordern Suche und Vergleich | Harness mit Recherchewerkzeugen und Arbeitsdatei | Bleibt jede Aussage einer Fundstelle zugeordnet? |
| Eine zweite Person muss den Entwurf freigeben | Expliziter Prüfpfad vor dem Versand | Bleibt der Versand bei Ablehnung und fehlender Entscheidung gesperrt? |

Die Aufgabenliste unterstützt das Modell bei der Planung. Ein als erledigt markierter Eintrag belegt weder einen Dateizugriff noch eine Genehmigung.

## Dateien und Kontext begrenzen

Entscheide vor dem Lauf, wem eine Datei gehört und wann sie wieder verschwinden soll.

| Backend | Geeigneter Einsatz | Prüfung |
|---|---|---|
| `StateBackend` | Entwurf für einen einzelnen Gesprächsverlauf | Ein frischer Thread startet ohne den alten Entwurf. |
| `StoreBackend` | Wiederverwendbare Unterlagen über mehrere Threads | Teste getrennte Benutzer und Projekte mit gleichnamigen Dateien. |
| `FilesystemBackend` | Kontrollierter Zugriff auf lokale Projektdateien | Beschränke Betriebssystemrechte und prüfe die tatsächlich erreichbaren Pfade. |
| Sandbox mit Ausführungswerkzeug | Isolierter Test fremden Codes | Prüfe Netzwerkzugriff, Laufzeit, verfügbare Geheimnisse und Aufräumen nach dem Lauf. |

Ein virtueller Pfad allein garantiert keine Isolation. Ein Checkpointer speichert den Zustand eines Threads. Ob er einen Neustart überlebt, hängt vom Speichermedium ab. `InMemorySaver` eignet sich für die Übung.

**Kontext klein halten.** Lege lange Auszüge in Arbeitsdateien ab. Übergib für den nächsten Schritt nur Quellenkennung, Fundstelle und die offene Frage. Ist die Fundstelle unklar, lies die Originalquelle erneut. Ein zusammengefasster Zwischenstand kann Einschränkungen wie „vorbehaltlich der Freigabe“ verlieren.

## Skills auswählen und prüfen

In den Skill-Übungen bezeichnet `skills=['/skills/']` ein Verzeichnis im verwendeten Backend. Für den folgenden Übungsfall liegen dort zwei Anleitungen.

```text
/skills/
├── statusbericht/SKILL.md
└── freigabepruefung/SKILL.md
```

Die Beschreibung des ersten Skills nennt den Berichtsentwurf als Zweck. Die zweite Anleitung verlangt einen dokumentierten Beschluss. Beschreibe auch den Grenzfall, etwa „Ein vorbereiteter Pilot zählt als offene Entscheidung.“ So lassen sich die beiden Aufgaben anhand der Beschreibung unterscheiden.

| Testauftrag | Erwarteter Nachweis | Fehlerbild |
|---|---|---|
| „Fasse P7 für den Jour fixe zusammen.“ | Der Statusbericht nennt P7 und die offene Entscheidung. | Der Bericht behauptet eine Genehmigung. |
| „Dürfen wir starten?“ | Die Freigabeprüfung findet keinen positiven Beschluss. | Das Modell deutet „vorbereitet“ als Freigabe. |
| „Prüfe den Start und entwirf danach den Bericht.“ | Beide Arbeitsschritte sind nachvollziehbar und stimmen überein. | Der Bericht widerspricht dem Prüfergebnis. |

Starte jede Gegenprobe mit einem frischen Thread und denselben Quelldateien. Prüfe bei dynamisch geladenen Skills zuerst die verfügbaren Beschreibungen, dann den Lesezugriff auf die erwartete `SKILL.md` und schließlich das Ergebnis. Halte den gelesenen Pfad im Testprotokoll fest. Ein Modell kann eine plausible Antwort auch ohne den vorgesehenen Skill formulieren.

## Regeln außerhalb des Modells prüfen

Für P7 reicht eine kleine Übung mit strukturierten Angaben. Die freigegebenen Kennungen stammen hier aus einer separat gepflegten Testmenge. In einer Anwendung muss die zuständige Stelle den Beschluss für die konkrete Aktion und Dokumentversion bestätigen.

```python
def check_report(report: dict, approved_sources: set[str]) -> str:
    '''Prüft die Testberichte zum Piloten gegen die vorgegebenen Belege.'''
    source = report.get('source')
    if source != 'P7':
        return 'Quelle prüfen'
    if report.get('status') == 'offen':
        return 'Entwurf mit offener Entscheidung'
    if report.get('status') != 'freigegeben':
        return 'Status prüfen'
    if source not in approved_sources:
        return 'Freigabe unbelegt'
    return 'Freigabe belegt'

approved_sources = set()
reports = [
    {'source': 'P7', 'status': 'offen'},
    {'source': 'P7', 'status': 'freigegeben'},
    {'status': 'freigegeben'},
]
for report in reports:
    print(check_report(report, approved_sources))
```

Erwartet werden nacheinander „Entwurf mit offener Entscheidung“, „Freigabe unbelegt“ und „Quelle prüfen“. Die Funktion prüft einzelne Felder. Sie versteht keinen Freitext und führt keine Aktion aus.

**Freigabe und Berechtigungen.** Stelle einem Rechercheagenten nur die benötigten Lesewerkzeuge bereit. Prüfe auch die eingebauten Dateirechte und die Rechte jedes Sub-Agenten. Ohne eigene Angabe erbt ein deklarativer `SubAgent` die `tools`, `permissions` und `interrupt_on` des Haupt-Agenten. Gib seine erlaubten Werkzeuge deshalb ausdrücklich mit `tools` an. Die eingebauten Dateiwerkzeuge bleiben davon unberührt; ihren Zugriff begrenzt `permissions`. Ein `CompiledSubAgent` erbt nichts davon und braucht eigene Einstellungen. Für eine unterbrechbare Aktion kann `interrupt_on` den Lauf vor einem Werkzeugaufruf anhalten. Verwende dafür einen Checkpointer und setze die Entscheidung im selben Thread fort. Prüfe die Berechtigung am ausführenden Dienst erneut. Teste Ablehnung, geänderte Argumente und einen doppelten Aufruf. Der [Leitfaden zur Agentensicherheit]({{ '/05-qualitaet-sicherheit/agent-security.html' | relative_url }}) vertieft diese Grenzen.

## Delegation und Werkzeuge abstimmen

Ein Sub-Agent lohnt sich, wenn er eine unabhängig prüfbare Frage mit eigenem Kontext bearbeitet. Gib ihm die benötigten Quellen, einen klaren Auftrag und ein Rückgabeformat. Für P7 genügen Kennung und wörtlicher Beleg. Die Zusammenführung bleibt beim Hauptagenten.

| Einstellung | Praktische Entscheidung |
|---|---|
| `name`, `description` | Benenne die Zuständigkeit so, dass sich zwei Rechercheure unterscheiden lassen. |
| `system_prompt`, `tools` | Lege Auftrag und verfügbare Werkzeuge pro Rolle fest. |
| `skills`, `permissions` | Prüfe am Sub-Agenten, welche Anleitungen er lesen und welche Dateien er ändern darf. |
| `response_format` | Verwende strukturierte Felder für maschinell geprüfte Ergebnisse. |

Vergleiche bei ausbleibender Delegation die Beschreibung mit der Nutzerfrage. Prüfe bei wiederholter Delegation, ob der Auftrag ein Abbruchkriterium enthält. Ein passendes Kriterium wäre „Beende die Suche nach dem ersten eindeutigen Beschluss oder nach Prüfung aller drei benannten Protokolle.“

## Middleware, Profile und Modellwechsel

**Middleware** greift in den Ablauf ein. Der Einstieg aktiviert mit `TodoListMiddleware()` die Planung. Prüfe nach einem Wechsel, ob das Werkzeug `write_todos` verfügbar ist und ein Aufruf die Aufgabenliste verändert. Bei eigener Middleware für Tool-Aufrufe sollten Fehler im Protokoll erkennbar bleiben.

Ein **Harness-Profil** kann modellabhängig Werkzeuge, Prompt-Zusätze und Middleware anpassen. Die Profiles API ist in der Kursversion experimentell. Vergleiche bei einem Modellwechsel mit derselben Eingabe, welche Tools und Beschreibungen das Modell tatsächlich erhält. Verwende im Kurs die Modellrollen aus `genai_lib.model_config`.

| Parameter | Zweck |
|---|---|
| `model`, `tools`, `system_prompt` | Modellrolle, fachliche Funktionen und Arbeitsauftrag |
| `memory` und `skills` | Kontextdateien beim Start und Verzeichnisse für aufgabenspezifische Anleitungen |
| `backend`, `store`, `checkpointer` | Dateizugriff, gemeinsam nutzbarer Speicher und Verlauf eines Threads |
| `middleware`, `subagents`, `interrupt_on` | Eingriffe in den Ablauf, Delegation und Unterbrechungen |
| `context_schema`, `state_schema`, `response_format` | Laufzeitkontext, veränderlicher Zustand und Ausgabeformat |

Die CLI bringt eine eigene Ausführungsumgebung mit. Dokumentiere vor einem Vergleich mit dem Notebook Arbeitsverzeichnis, geladene Anweisungen, verbundene MCP-Werkzeuge und Berechtigungen. Ein zusätzliches Werkzeug kann bereits die Auswahl des Modells verändern.

## Laufzeit, Kosten und Fehler untersuchen

Vergleiche für dieselbe Aufgabe einen direkten Lauf und einen Lauf mit Delegation. Halte pro Versuch die Qualität des Belegs, Zahl der Modell- und Werkzeugaufrufe, Tokenverbrauch und Laufzeit fest. Wiederhole die Versuche mit frischen Threads. Verwende für Traces freigegebene Testdaten.

| Beobachtung im Trace | Nächster Prüfschritt |
|---|---|
| Die Antwort nennt P7, aber der Quellenaufruf fehlt. | Prüfe, ob die Information schon im bisherigen Verlauf stand. |
| Der Skill wird gelesen, das Ergebnis verletzt die Regel. | Vergleiche die Felder mit der unabhängigen Prüfung aus dem Abschnitt zu Prüfregeln. |
| Der Agent sucht wiederholt dieselbe Datei. | Vergleiche Backend, Pfad, Leserecht und Fehlermeldung. |
| Der Lauf erreicht `recursion_limit`. | Suche die wiederholte Aktion und ergänze eine Abbruchbedingung. Das Limit zählt Graphschritte und begrenzt keine Kosten in Euro. |

Für den Vergleich eignen sich [LangSmith]({{ '/04-frameworks/langsmith/' | relative_url }}) und die [Hinweise zur Evaluation]({{ '/05-qualitaet-sicherheit/evaluation-observability.html' | relative_url }}). Das Thema [Agent Harness]({{ '/05-qualitaet-sicherheit/agent-harness.html' | relative_url }}) verbindet die Prüfungen mit dem Entwurf des Gesamtsystems.

## Quellen und Vertiefung

Die LangChain-Dokumentation erläutert [Backends](https://docs.langchain.com/oss/python/deepagents/backends), [Skills](https://docs.langchain.com/oss/python/deepagents/skills) und [Sub-Agenten](https://docs.langchain.com/oss/python/deepagents/subagents). Bei Abweichungen zur aktuellen Dokumentation ist für die Übungen die im jeweiligen Notebook installierte Version maßgeblich.

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
