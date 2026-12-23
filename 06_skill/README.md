# 06_skill — Skill-Bibliothek

Fertige Skill-Beispiele für den Kurs **KI-Agenten. Planen. Handeln. Prüfen.** Der Hauptskill ist `pmo-briefing/` (Kern-Baustein des Leitprojekts PMO-Assistent); `dokumentenrecherche/` liefert die Dokumentenrecherche (Evidence Tool) als Teilbaustein, `compliance/` prüft die Freigabe von Briefings, Protokollen und Berichten.

---

## Vorhandene Skills

| Skill               | Beschreibung                                                       | Demo-Notebook                                         |
| ------------------- | ------------------------------------------------------------------ | ----------------------------------------------------- |
| `pmo-briefing/` | Hauptskill für PMO-Briefings sowie Meeting-Vorbereitung und Nachbereitung mit Agenda und Action Items — Kern-Baustein des Leitprojekts | `M17_DeepAgents_Skill_PMO_Assistent.ipynb`, `M44_DeepAgent_Multi_Skill.ipynb` |
| `dokumentenrecherche/`         | Evidence-Tool-Baustein: strukturierte Dokumentenrecherche in den Projektartefakten des Korpus mit Relevanz-Scoring, Out-of-Corpus-Gate und Berichtssynthese | `M44_DeepAgent_Multi_Skill.ipynb` |
| `compliance/`       | Freigabeprüfung vor dem Versand eines Briefings oder Berichts mit deterministischem Scoring und Eskalationsregeln  | `M43_Agent_Skill_Compliance.ipynb`, `M44_DeepAgent_Multi_Skill.ipynb` |

### Skill-Details

#### `compliance/`
Freigabeprüfung für Briefings, Protokolle und Statusberichte (Datenschutzfreigabe, Empfängerkreis, Datenbasis).

| Datei | Inhalt |
|-------|--------|
| `SKILL.md` | Pflichtschritte, Guardrails, Eskalationsregeln |
| `references/checklist.md` | Prüfkriterien nach Risikoklassen |
| `references/risk_rules.md` | Schwellenwerte und Eskalationsstufen |
| `references/examples.md` | Musterentscheidungen mit Begründung |
| `references/writer-format.md` | Formatvorgaben für die Entscheidungsnotiz |
| `scripts/assess_risk.py` | Deterministisches Scoring-Tool |

Verwendet in: **Agent Skill Compliance** (Single-Skill), **DeepAgent Multi-Skill** (Multi-Skill-Routing)

---

#### `pmo-briefing/`
Meeting-Vorbereitung und Nachbereitung mit festen Abschnitten, Quellenpflicht und Action-Item-Extraktion.

| Datei | Inhalt |
|-------|--------|
| `SKILL.md` | Ablauf, Hard Rules, Ausgabeformat |
| `references/agenda_rules.md` | Pflichtabschnitte und Reihenfolge |
| `references/action_rules.md` | Regeln für Action-Item-Extraktion |
| `references/writer-format.md` | Formatvorgaben für den Writer-Subagenten |
| `references/examples.md` | Beispiel-Briefings (Steuerkreis-Vorbereitung und -Nachbereitung, Quellenkonflikt) |
| `scripts/extract_actions.py` | Tool: Action Items aus Kontext-Dokumenten extrahieren |

Verwendet in: **DeepAgents Skill PMO-Assistent** (vollständiger Skill-Workflow mit Sub-Agent), **DeepAgent Multi-Skill** (Multi-Skill-Routing)

---

#### `dokumentenrecherche/`
Strukturierte Dokumentenrecherche in Projektunterlagen mit Relevanz-Bewertung, Quellen-Synthese und zitierfähigem Bericht.

| Datei | Inhalt |
|-------|--------|
| `SKILL.md` | Recherche-Workflow, Quellen-Regeln, Ausgabeformat |
| `references/examples.md` | Beispielberichte und Musterantworten |
| `references/format_rules.md` | Regeln für Berichtsstruktur und Ausgabeformat |
| `references/search_rules.md` | Regeln für Recherche und Quellenbindung |
| `references/writer-format.md` | Formatvorgaben für den Recherchebericht |
| `scripts/score_relevance.py` | Deterministisches Scoring-Tool für Quellen-Relevanz |

Verwendet in: **DeepAgent Multi-Skill** (Multi-Skill-Routing, Demo 3: gemischte Anfrage)

---

## Struktur eines Skills

```text
06_skill/
  mein-skill/
    SKILL.md           ← Kernablauf, Trigger, Hard Rules, Eskalation
    references/
      regeln.md        ← Fachregeln, Checklisten und Formatvorgaben
      examples.md      ← Beispielfälle und Musterantworten
    scripts/
      mein_tool.py     ← Deterministisches Tool (Scoring, Extraktion, …)
```

---

## Minimal-Template: SKILL.md

```markdown
---
name: mein-skill
description: [Was der Skill tut]. Aktivieren wenn Nutzer sagt: "[Trigger-Phrase 1]", "[Trigger-Phrase 2]".
---

# [Skill-Name]

## Aktivierungsbedingung

[Wann wird dieser Skill aktiv? Typische Trigger-Phrasen.]

## Hard Rules

1. [Pflicht-Regel 1 — imperativ formulieren]
2. [Pflicht-Regel 2]
3. [Keine Annahmen bei fehlenden Informationen — Lücken als „offen" markieren]

## Workflow

[Analyse und Regelanwendung]

Aufgaben:
- [Aufgabe 1]
- [Aufgabe 2]
- Tool: [tool_name] aufrufen

## Ausgabeformat

[Format-Vorlage oder Verweis auf eine Referenzdatei]

## Eskalation

- [Sonderfall 1] → [Verhalten]
- [Sonderfall 2] → [Verhalten]
```

## Checkliste: Neuen Skill anlegen

- [ ] Ordner `06_skill/<name>/` anlegen
- [ ] `SKILL.md` mit YAML-Frontmatter (`name`, `description`)
- [ ] `references/` mit mindestens einer Regeldatei und `examples.md`
- [ ] `scripts/` mit deterministischem Tool, falls benötigt
- [ ] Hard Rules imperativ formuliert (`always`, `never`, `must`)
- [ ] Eskalationsfälle definiert (`no_context`, `conflict`, Mengengrenze)
- [ ] Sprache festgelegt (Deutsch / Englisch)

---

## Weiterführend

- Konzeptdokumentation: [Skills](../docs/03-entwicklung/prompts-werkzeuge/skills.md)     
- Referenzbeispiel: `SKILL.md` in `compliance/` als vollständiges Beispiel     

---

**Stand:** Oktober 2026
