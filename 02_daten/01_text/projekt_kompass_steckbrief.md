# Projektsteckbrief Kompass

Vereinfachter Auszug aus dem PMO-Korpus für Übungen ohne Dokumentensuche. Maßgeblich sind die Dokumente in `02_daten/01_text/korpus_pmo_assistent/`. Die Spalte „Quelle“ nennt, wo jede Angabe belegt ist.

## Projekt

| Feld | Wert |
|---|---|
| Name | Projekt Kompass |
| Unternehmen | Nordlicht Software GmbH |
| Auftraggeberin | Sabine Holler (Geschäftsführung) |
| Projektleitung | Mara Vogt |
| Zeitraum | März 2026 bis August 2026 |
| Ziel | KI-gestützter Recherche- und Wissensassistent für die Fachabteilungen: Projektunterlagen durchsuchbar machen, Fragen mit Quellenbezug beantworten, Entscheidungsgrundlagen für Meetings liefern |
| Scope des Prototyps | Fachbereiche Vertrieb und Projektmanagement |
| Nicht im Scope | automatische Entscheidungen, eigenständige Freigaben durch den Assistenten, Zugriff auf produktive Kundendaten |
| Budgetrahmen laut Projektauftrag | mittlerer sechsstelliger Bereich, keine exakte Zahl dokumentiert |
| Kostenstatus Q2 2026 | Budget 120.000 €, Ist 36.000 €, Forecast 124.500 €, Abweichung 4.500 € (Status gelb) |

Quellen: `projektauftrag_kompass.pdf` (Stand 03.03.2026), Kostenstatus aus `projektbudget_kostenstatus_q2_2026_stand_2026-05-20.csv` (Zeile GESAMT).

## Beteiligte

| Name | Rolle |
|---|---|
| Mara Vogt | Projektleitung: Gesamtsteuerung, Leitung Steuerkreis |
| Jonas Reiter | IT-Architektur: technische Umsetzung, Tool-Evaluation |
| Elif Kaya | Fachbereich Vertrieb: Anforderungen aus Vertriebssicht |
| Dr. Thomas Brandt | Datenschutz / Compliance: Datenschutzfreigaben, rechtliche Prüfung |
| Sabine Holler | Geschäftsführung / Sponsorin: Budgetfreigabe, Eskalationsinstanz |

Quelle: `stakeholder_rollenliste.pdf` (Stand 03.03.2026).

## Entscheidungen

| ID | Datum | Inhalt | Status | Verantwortlich | Quelle |
|---|---|---|---|---|---|
| D1 | 17.03.2026 | ChromaDB wird für den Prototyp evaluiert | überholt (ersetzt durch D2) | Jonas Reiter | protokoll_steuerkreis_2026-03-17.pdf, entscheidungsprotokoll_gesamt.pdf |
| D2 | 14.04.2026 | Verwaltete Cloud-Vektordatenbank für den produktiven Einsatz; ChromaDB bleibt nur in Test- und Prototypumgebung | aktiv | Jonas Reiter | protokoll_steuerkreis_2026-04-14.pdf, entscheidungsprotokoll_gesamt.pdf |
| D3 | 28.04.2026 | Risiko R2 (Datenschutzfreigabe) als mitigiert eingestuft | aktiv | Dr. Thomas Brandt | protokoll_steuerkreis_2026-04-28.pdf, entscheidungsprotokoll_gesamt.pdf |

Zwischenstand ohne eigene ID: Am 31.03.2026 führt das Protokoll ChromaDB als bevorzugte Lösung für die erste Ausbaustufe, ausdrücklich ohne finale Festlegung (`protokoll_steuerkreis_2026-03-31.pdf`).

## Risiken

| ID | Thema | Beschreibung | Einstufung | Status | Verantwortlich | Quelle |
|---|---|---|---|---|---|---|
| R1 | Technische Integration | Technische Integration in bestehende Systeme dauert länger als geplant | mittel | offen (Stand 17.03.2026) | Jonas Reiter | risikoliste_v1.pdf |
| R2 | Datenschutzfreigabe | Datenschutzfreigabe verzögert sich | hoch | offen am 17.03.2026, mitigiert seit 28.04.2026; Freigabe gilt nur für den kuratierten Testkorpus, nicht für produktive Kundendaten | Dr. Thomas Brandt | risikoliste_v1.pdf, protokoll_steuerkreis_2026-04-28.pdf |
| R3 | Akzeptanz im Fachbereich | Fachbereiche nutzen den Assistenten nach Rollout nicht aktiv | mittel | offen (Stand 17.03.2026) | Elif Kaya | risikoliste_v1.pdf |
| R4 | Budgetrahmen | Budgetrahmen reicht nicht für produktiven Betrieb | niedrig | offen (Stand 17.03.2026) | Sabine Holler | risikoliste_v1.pdf |

Mitigiert heißt nicht erledigt: R2 bleibt beobachtet (`protokoll_steuerkreis_2026-04-28.pdf`).

## Offene Punkte und Action Items

| Punkt | Verantwortlich | Frist | Status | Quelle |
|---|---|---|---|---|
| Tool-Vergleich vorbereiten | Jonas Reiter | 17.03.2026 | erledigt | follow_up_tracker.pdf |
| Belastungstest durchführen | Jonas Reiter | 14.04.2026 | erledigt | follow_up_tracker.pdf |
| Datenschutzfreigabe einholen | Dr. Thomas Brandt | 28.04.2026 | erledigt | follow_up_tracker.pdf |
| Anforderungen Fachbereich Vertrieb sammeln | Elif Kaya | 05.05.2026 | erledigt | follow_up_tracker.pdf |
| Rechte- und Rollensteuerung entscheiden | Mara Vogt | vertagt | offen | follow_up_tracker.pdf, protokoll_steuerkreis_2026-05-19.pdf |

Stand des Trackers: 19.05.2026.

## Termine

| Datum | Termin | Quelle |
|---|---|---|
| 03.03.2026 | Kickoff | protokoll_kickoff_2026-03-03.pdf |
| 17.03.2026 | Steuerkreis: Entscheidung D1 | protokoll_steuerkreis_2026-03-17.pdf |
| 31.03.2026 | Steuerkreis: Zwischenstand Prototyp | protokoll_steuerkreis_2026-03-31.pdf |
| 14.04.2026 | Steuerkreis: Entscheidung D2 | protokoll_steuerkreis_2026-04-14.pdf |
| 28.04.2026 | Steuerkreis: R2 mitigiert (D3) | protokoll_steuerkreis_2026-04-28.pdf |
| 05.05.2026 | Fachbereichs-Workshop Vertrieb | protokoll_fachbereich_workshop_2026-05-05.pdf |
| 19.05.2026 | Steuerkreis: Rechte- und Rollensteuerung vertagt | protokoll_steuerkreis_2026-05-19.pdf |
| 31.05.2026 | geplant: Meilenstein MVP | meilensteinplan_phasen_kompass.md |
| 31.07.2026 | geplant: Meilenstein Pilotbetrieb | meilensteinplan_phasen_kompass.md |
| 07.08.2026 | geplant: Rollout-Entscheidung | meilensteinplan_phasen_kompass.md |

## Fundstellen

| Stichwort | Quelldateien |
|---|---|
| r1 | risikoliste_v1.pdf |
| r2 | risikoliste_v1.pdf, protokoll_steuerkreis_2026-04-28.pdf |
| r3 | risikoliste_v1.pdf |
| r4 | risikoliste_v1.pdf |
| d1 | protokoll_steuerkreis_2026-03-17.pdf, entscheidungsprotokoll_gesamt.pdf |
| d2 | protokoll_steuerkreis_2026-04-14.pdf, entscheidungsprotokoll_gesamt.pdf |
| d3 | entscheidungsprotokoll_gesamt.pdf |
| datenschutzfreigabe | risikoliste_v1.pdf, protokoll_steuerkreis_2026-04-28.pdf |
| vektordatenbank | protokoll_steuerkreis_2026-04-14.pdf, entscheidungsprotokoll_gesamt.pdf |
| chromadb | protokoll_steuerkreis_2026-03-17.pdf, protokoll_steuerkreis_2026-04-14.pdf |
| rollen | protokoll_steuerkreis_2026-05-19.pdf, follow_up_tracker.pdf |
