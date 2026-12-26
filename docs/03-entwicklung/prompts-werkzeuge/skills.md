---
layout: default
title: Skills
parent: "Prompts & Werkzeuge"
nav_order: 4
description: Skills als wiederverwendbare Arbeitsrezepte für Agenten mit Regeln, Referenzen und deterministischen Hilfen
has_toc: true
grand_parent: "Entwicklung"
redirect_from: ["/06-multi-agent-erweiterungen/skills.html"]
---

# Skills
{: .no_toc }

> **Im Agent Lab ausprobieren:** [Skills]({{ '/visualisierungen/agent_patterns_lab/#skills' | relative_url }}){:target="_blank" rel="noopener"}  .

> [!NOTE] Kernfrage<br>
> Wann wird aus einem Prompt ein wiederverwendbarer Skill mit Regeln, Referenzen und Hilfslogik?

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Was ein Skill eigentlich ist

Ein Skill ist ein wiederverwendbarer Ablaufbaustein und damit mehr als ein einzelner Prompt. Er beschreibt, wann ein bestimmtes Vorgehen aktiviert werden soll, welche Schritte verpflichtend sind, welche Regeln gelten und welche Hilfsmittel oder Referenzen bei Bedarf nachgeladen werden dürfen.

Damit wird aus Fachwissen eine konkrete Arbeitsanweisung: Der Skill legt fest, `was` beantwortet werden soll und `wie` dabei vorzugehen ist.

**Typischer Fehler:** Einen langen Prompt automatisch als Skill zu betrachten. Ein Skill lohnt sich erst, wenn Wiederholung, Guardrails und stabile Arbeitslogik nötig werden.

## Ein einfaches Beispiel

Ein Agent soll wiederholt README-Dateien für Projekte erstellen. Einmalig genügt dafür ein einzelner Prompt. Sollen aber immer dieselben Abschnitte geprüft, dieselben Stilregeln eingehalten und vielleicht noch deterministische Linkprüfungen ausgeführt werden, lohnt sich ein Skill.

Der Prompt definiert eine Aufgabe, der Skill einen wiederholbaren Ablauf für die ganze Aufgabenkategorie.

## Prompt, Skill, Tool und MCP haben unterschiedliche Rollen

Ein Skill beschreibt Fachlogik und Ablauf, ein Tool führt eine konkrete Operation aus. MCP verbindet den Agenten mit externen Systemen, und ein Subagent übernimmt einen abgegrenzten Teilauftrag in eigenem Kontext. Ein Agentensystem wird verständlicher, wenn diese Ebenen getrennt bleiben.

| Baustein | Leitfrage | Rolle |
|---|---|---|
| Prompt | Wie soll diese einzelne Antwort formuliert werden? | konkrete Anweisung |
| Skill | Wie soll diese Aufgabenkategorie abgearbeitet werden? | Ablauf, Regeln, Guardrails |
| Tool | Welche konkrete Operation kann ausgeführt werden? | Funktion, API, Skript |
| MCP | Womit kann verbunden oder worauf zugegriffen werden? | externe Datenquellen und Systeme |

Ohne diese Trennung landet leicht zu viel Fachlogik im falschen Baustein.

## Wann Skills überhaupt sinnvoll werden

Skills lohnen sich vor allem, wenn derselbe fachliche Ablauf wiederkehrt, Pflichtschritte nicht ausgelassen werden dürfen oder Referenzen und Regeln regelmäßig in denselben Mustern gebraucht werden. Typische Bereiche sind Freigabeprüfung, Review, strukturierte Analyse, Protokollerstellung oder Dokumentation mit festen Anforderungen.

Weniger geeignet sind Skills für reine Einmalanfragen, hochkreative freie Aufgaben ohne feste Prüfkriterien oder sehr kleine Tätigkeiten, die ein normaler Prompt bereits zuverlässig löst.

## Wie ein Skill typischerweise aufgebaut ist

Ein praxistauglicher Skill trennt Kernlogik, Referenzwissen und deterministische Hilfslogik.

```text
skill-name/
  SKILL.md
  references/
    checklist.md
    risk_rules.md
  scripts/
    assess_risk.py
    validate.sh
  assets/
    template.docx
    sample_input.md
```

`SKILL.md` enthält den eigentlichen Einstiegspunkt. `references/` hält längere Regeln, Checklisten oder Beispiele außerhalb des Kernkontexts. `scripts/` übernimmt deterministische Teilaufgaben. `assets/` speichert Vorlagen und statische Ressourcen.

**Typischer Fehler:** Alles in eine einzige große `SKILL.md` zu schreiben. Das erschwert die Pflege, und der Vorteil gezielter Nachladung geht verloren.

## Warum die `description` wichtiger ist als viele glauben

In Claude Code und ähnlichen Umgebungen entscheidet die `description` im Frontmatter oft darüber, ob ein Skill überhaupt automatisch aktiviert wird. Das Feld beschreibt den Skill für Menschen und dient zugleich als Trigger-Bedingung für das Routing.

```yaml
---
name: review-pr
description: Prüft Pull Requests auf Code-Qualität und Sicherheit.
             Use when the user asks for a PR review.
context: fork
agent: general-purpose
allowed-tools: Read, Grep, Glob
---
```

Eine gute `description` nennt, was der Skill tut und wann er ausgelöst werden soll. Oft hilft zusätzlich eine Abgrenzung, wofür er nicht gedacht ist.

## Skills werden schrittweise geladen

Beim Start werden nur die Metadaten eines Skills in den Kontext geladen. Der Body von `SKILL.md` folgt bei Bedarf, Referenzen oder Skripte erst bei weiterer Relevanz.

```mermaid
flowchart TD
    A[Session startet] --> B[Metadaten laden]
    B --> C{Skill relevant?}
    C -->|Ja| D[SKILL.md laden]
    C -->|Nein| E[ohne Skill weiter]
    D --> F[Referenzen oder Skripte bei Bedarf]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef metric fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    classDef target fill:#fae8ff,stroke:#c026d3,stroke-width:2px,color:#701a75;

    class A input;
    class C metric;
    class E output;
    class D,F target;
```

So kann die Fachlogik umfangreicher werden, ohne den Kontext jeder Anfrage dauerhaft zu überladen.

## Rules und Skills sind nicht dasselbe

Rules gelten dauerhaft im Hintergrund, Skills werden kontextbezogen aktiviert. Davon hängt ab, wo Fachlogik in der Architektur landet.

| Aspekt | Rules | Skills |
|---|---|---|
| Geltung | immer im Projektkontext | nur bei passender Aufgabe |
| Inhalt | dauerhafte Projektregeln | wiederverwendbare Arbeitsabläufe |
| Beispiel | Namenskonventionen, verbotene Patterns | Review-Workflow, Dokumentationsablauf |

Was in jeder Session gelten soll, gehört eher in Rules. Was nur bei bestimmten Aufgaben gebraucht wird, gehört eher in einen Skill.


## Wie ein Agent einen Skill tatsächlich nutzt

Nach der Installation sind beim Start zunächst die Metadaten des Skills sichtbar. Bei einer Anfrage prüft das System, ob er relevant ist, lädt bei Bedarf den Body und danach nur die wirklich benötigten Zusatzdateien.

Body und Referenzen sollten deshalb getrennt bleiben: Der Body steuert, die Referenzen vertiefen.

## Wann aus einem Prompt ein Skill werden sollte

Für einen Skill spricht, dass dieselbe Fachlogik regelmäßig wiederkehrt, Pflichtschritte oder Eskalationen eingehalten werden müssen, Vorlagen oder Regeln nachgeladen werden sollen oder deterministische Teilprüfungen dazugehören.

| Frage | Wenn ja, spricht das für einen Skill |
|---|---|
| Wird derselbe Ablauf wiederholt gebraucht? | Fachlogik aus dem Einzelprompt herauslösen |
| Gibt es Pflichtschritte oder Eskalationen? | Guardrails explizit im Skill verankern |
| Werden Regeln, Beispiele oder Vorlagen wiederverwendet? | Referenzen und Assets nutzen |
| Gibt es deterministische Teilaufgaben? | Skripte oder Tools anbinden |

Trifft nichts davon zu, reicht oft ein normaler Prompt oder ein einfacher Workflow.

## Was in der Praxis schnell schiefgeht

Am häufigsten sind Undertriggering und Overtriggering. Im ersten Fall lädt ein Skill trotz passender Anfrage nicht, weil die `description` zu vage formuliert ist. Im zweiten lädt er zu oft, weil die Abgrenzung gegen ähnliche, aber unpassende Fälle fehlt.

Ebenfalls häufig steht zu viel Fachlogik direkt im Body statt in Referenzen. Der Skill wächst dann zu einer schwer pflegbaren Anweisungssammlung heran.

## Skills gezielt einsetzen
Skills sind kein Pflichtstartpunkt. Tool Use, gute Prompts, State Management und Checkpointing sind zunächst wichtiger. Interessant werden Skills, wenn aus einem einzelnen Agenten ein wiederverwendbarer, regelgeleiteter Prozess werden soll.

Ihr Nutzen ist vor allem organisatorisch: Ein Skill macht sichtbar, welche Fachlogik immer wieder gleich laufen soll.

## Praxisbezug im Projekt

Im Projekt liegen fertige Beispiele unter `06_skill/`, etwa für Freigabeprüfung (Compliance), Dokumentenrecherche und Meeting-Briefings. Sie folgen alle demselben Aufbau: Kernlogik in `SKILL.md`, Detailwissen in `references/`, deterministische Teilaufgaben in `scripts/`.

Eine Vorlage für eigene Skills liegt lokal unter `06_skill/README.md`. An den Beispielen lässt sich der Unterschied zwischen freiem Prompt und reproduzierbarem Skill direkt nachvollziehen.

> [!NOTE] Ausblick: Skills iterativ verbessern<br>
> Eine SKILL.md lässt sich wie ein Stück Code über Testfälle weiterentwickeln. Der Ansatz SkillOpt formalisiert das: Ein Lauf mit der aktuellen Skill-Version erzeugt Beispiele, Fehlschläge werden auf wiederkehrende Muster untersucht, daraus entsteht eine gezielte Ergänzung, Streichung oder Ersetzung einzelner Sätze. Geprüft wird auf einem separaten Testset, das bei der Analyse nicht verwendet wurde. Sonst wirkt eine Änderung nur auf den Beispielen, aus denen sie entstanden ist.

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Prompt Engineering]({{ '/03-entwicklung/prompts-werkzeuge/prompt-engineering.html' | relative_url }}) | Wie werden einzelne Anweisungen und System-Prompts wirksam formuliert? |
| [Tool Use & Function Calling]({{ '/03-entwicklung/prompts-werkzeuge/tool-use-function-calling.html' | relative_url }}) | Wie werden deterministische Hilfsoperationen eingebunden? |
| [State Management]({{ '/03-entwicklung/state-checkpoints/state-management.html' | relative_url }}) | Wie werden mehrstufige Abläufe kontrolliert ausgeführt? |
| [Multi-Agent-Systeme]({{ '/02-architekturen/multi-agent-systeme.html' | relative_url }}) | Wann ist ein eigener Spezialagent sinnvoller als ein Skill? |

---

**Version:** 1.7<br>
**Stand:** November 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.





