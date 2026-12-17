'''Vorbereitete PMO-Szenarien aus den übergebenen Steckbriefdaten.'''


def collect_documents(sections_data: dict) -> list[list[str]]:
    '''Sammelt alle im Steckbrief referenzierten Quelldateien je Abschnitt.'''
    doc_map = {}
    for section_name, records in sections_data.items():
        for record in records:
            for part in record.get('quelle', '').split(','):
                filename = part.strip().strip('`')
                if filename:
                    doc_map.setdefault(filename, []).append(section_name.title())

    return [
        [filename, ', '.join(sorted(set(areas))), 'Freigegeben (Steckbrief-Beleg)']
        for filename, areas in sorted(doc_map.items())
    ]


def records_to_source_cards(sections_data: dict, section_name: str, limit: int | None = None) -> list[dict]:
    '''Wandelt Tabellenzeilen aus load_project_facts(..., as_dict=True) in Quellenkarten um.'''
    records = sections_data[section_name]
    if limit is not None:
        records = records[-limit:]
    cards = []
    for idx, rec in enumerate(records, start=1):
        details = ' | '.join(f'{k}: {v}' for k, v in rec.items() if k != 'quelle')
        cards.append({
            'ref': str(idx),
            'title': f'{section_name.title()} – Eintrag {idx}',
            'filename': rec.get('quelle', 'projekt_kompass_steckbrief.md'),
            'passage': details,
        })
    return cards


def build_demo_scenario(
    request_type: str, project_info: dict, sections_data: dict, sections_md: dict,
) -> dict:
    '''Erstellt die Demo-Datenstruktur für alle sieben request_type-Fälle ohne API-Key.'''
    if request_type == 'meeting_preparation':
        return {
            'nav_title': 'Meeting-Briefing',
            'card_title': f"Steuerkreis-Briefing – {project_info['Name']}",
            'query': 'Was gehört ins Briefing für den nächsten Steuerkreis zu Stand, Entscheidungen, offenen Punkten und Terminen?',
            'status_label': 'Belegt – Bereit zur Prüfung',
            'status_level': 'ok',
            'confidence': 'hoch',
            'callout_type': 'info',
            'callout': f"Kostenstatus Q2 2026: {project_info['Kostenstatus Q2 2026']} | Projektleitung: {project_info['Projektleitung']}",
            'answer_md': (
                f"**Ziel:** {project_info['Ziel']}\n\n"
                f"### Entscheidungen\n{sections_md['entscheidungen']}\n\n"
                f"### Offene Punkte und Action Items\n{sections_md['offene punkte']}\n\n"
                f"### Termine\n{sections_md['termine']}"
            ),
            'approval_title': 'Freigabe vor Versand an den Steuerkreis',
            'approval_desc': 'Erst nach der Freigabe wird das Briefing weitergeleitet.',
            'approve_label': 'Briefing freigeben',
            'reject_label': 'Überarbeiten',
            'sources': records_to_source_cards(sections_data, 'entscheidungen') + records_to_source_cards(sections_data, 'offene punkte', limit=1),
            'checks': [
                {'ok': True, 'title': 'Quellenpflicht erfüllt', 'desc': 'Alle Angaben stammen aus load_project_facts() mit Quelldatei.'},
                {'ok': True, 'title': 'Scope-Grenze beachtet', 'desc': f"Nicht im Scope: {project_info['Nicht im Scope']}."},
                {'ok': True, 'title': 'Freigabe-Gate aktiv', 'desc': 'Kein automatischer Versand ohne Bestätigung durch Mara Vogt.'},
            ],
            'tech': {
                'schema': 'PMOBriefingResult',
                'steps': [
                    '1. Planen (ROUTER): meeting_preparation -> Schema PMOBriefingResult',
                    '2. Handeln (WORKER): Lädt Projekt, Entscheidungen, Action Items & Termine',
                    '3. Prüfen (JUDGE): Quellenpflicht erfüllt -> Freigabe-Gate aktiv',
                ],
                'payload': {'schema': 'PMOBriefingResult', 'request_type': 'meeting_preparation', 'status': 'ok', 'sicherheit': 'hoch'},
            },
        }

    if request_type == 'status_report':
        return {
            'nav_title': 'Statusreporting',
            'card_title': f"Projektstatusbericht – {project_info['Name']} (Stand 20.05.2026)",
            'query': 'Wie ist der Projektstatus für den Steuerkreis hinsichtlich Ampelstatus, Meilensteinen, Risiken und Budgetlage?',
            'status_label': 'Entwurf – Ampel Gelb',
            'status_level': 'warn',
            'confidence': 'hoch',
            'callout_type': 'warn',
            'callout': f"Gesamtstatus Gelb: {project_info['Kostenstatus Q2 2026']} | MVP in Arbeit (Soll 31.05.2026), Pilotfreigabe steht aus.",
            'answer_md': (
                f"**Berichtszeitraum:** {project_info['Zeitraum']} | **Auftraggeberin:** {project_info['Auftraggeberin']}\n\n"
                "| Bereich | Ampel | Aktueller Stand |\n"
                "| :--- | :--- | :--- |\n"
                "| Gesamtprojekt | **Gelb** | MVP in Arbeit; Pilotfreigabe abhängig von Rollenmodell und Abnahme |\n"
                "| Budget Q2 | **Gelb** | Forecast 124.500 € vs. 120.000 € Plan (+4.500 €) |\n"
                "| Datenschutz (R2) | **Grün** | Für synthetischen Testkorpus mitigiert; keine Kundendaten |\n\n"
                f"### Termine & Meilensteine\n{sections_md['termine']}\n\n"
                f"### Wesentliche Risiken\n{sections_md['risiken']}"
            ),
            'approval_title': 'Freigabe vor Versand des Statusberichts',
            'approval_desc': 'Der Berichtsentwurf konsolidiert Status-, Termin- und Risikodaten. Erst nach der Freigabe wird er an den Steuerkreis verteilt.',
            'approve_label': 'Statusbericht freigeben',
            'reject_label': 'Überarbeiten',
            'sources': records_to_source_cards(sections_data, 'termine', limit=3) + records_to_source_cards(sections_data, 'risiken', limit=2),
            'checks': [
                {'ok': True, 'title': 'Ampellogik konsistent', 'desc': 'Einzelabweichung im Budget wird sauber im Gesamtstatus Gelb eingeordnet.'},
                {'ok': True, 'title': 'Meilensteine belegt', 'desc': 'Soll-Termine stammen direkt aus dem Meilensteinplan, ohne geschätzte Ist-Daten.'},
                {'ok': True, 'title': 'Freigabe-Gate aktiv', 'desc': 'Kein Versand an den Steuerkreis ohne Bestätigung durch Mara Vogt.'},
            ],
            'tech': {
                'schema': 'PMOBriefingResult',
                'steps': [
                    '1. Planen (ROUTER): status_report -> Konsolidierung Status, Meilensteine & Budget',
                    '2. Handeln (WORKER): Kombiniert Projektinfo, Termine und Risiken',
                    '3. Prüfen (JUDGE): Ampellogik und Quellenbezug geprüft -> Freigabe-Gate',
                ],
                'payload': {'schema': 'PMOBriefingResult', 'request_type': 'status_report', 'gesamtstatus': 'gelb', 'sicherheit': 'hoch'},
            },
        }

    if request_type == 'meeting_follow_up':
        return {
            'nav_title': 'Protokollerstellung',
            'card_title': 'Protokollentwurf – Steuerkreis vom 19.05.2026',
            'query': 'Wie lautet der Protokollentwurf mit Beschlüssen, offenen Fragen und Maßnahmen aus den Rohnotizen zum Steuerkreis vom 19.05.2026?',
            'status_label': 'Entwurf – Freigabe nötig',
            'status_level': 'warn',
            'confidence': 'mittel',
            'callout_type': 'warn',
            'callout': 'Arbeitsgrundlage sind unredigierte Rohnotizen (working_notes): Noch keine freigegebene Niederschrift; offene Punkte wurden nicht zu Beschlüssen umformuliert.',
            'answer_md': (
                "**Sitzung:** Steuerkreis Projekt Kompass am 19.05.2026 | **Schwerpunkt:** Rechte- und Rollensteuerung vor Pilotstart\n\n"
                "### Diskussionspunkte (strukturiert)\n"
                "- **Rechte- und Rollenmodell:** Grundsatzfrage, wer welche Projektunterlagen sehen darf – Entscheidung vertagt.\n"
                "- **Zugriffsschutz (Dr. Thomas Brandt):** Schutz nicht erst in der Antwort, sondern früh beim Dokumentzugriff oder Retrieval prüfen.\n"
                "- **Architekturvergleich (Jonas Reiter):** Drei Schutzebenen gegenüberstellen (Dokumentzugriff, Retrieval-Filter, Quellenprüfung).\n"
                "- **Datenschutzgrenze:** Keine Freigabe für produktive Kundendaten ableiten.\n\n"
                f"### Offene Punkte & Maßnahmen\n{sections_md['offene punkte']}"
            ),
            'approval_title': 'Freigabe: Protokollentwurf als Niederschrift übernehmen?',
            'approval_desc': 'Erst nach der inhaltlichen Prüfung wechselt der Entwurf vom Status working_notes zu einer freigegebenen Niederschrift (approved_record).',
            'approve_label': 'Protokoll freigeben & ablegen',
            'reject_label': 'Entwurf überarbeiten',
            'sources': [
                {
                    'ref': '1',
                    'title': 'Rohnotizen – Steuerkreis 19.05.2026 (working_notes)',
                    'filename': 'meeting_notizen_raw_2026-05-19.md',
                    'passage': 'Rechte/Rollen vertagt; Thomas: Zugriffsschutz früh prüfen; Jonas: drei Schutzebenen vergleichen; Mara: Entscheidungsoptionen für nächsten Steuerkreis vorbereiten.',
                },
                *records_to_source_cards(sections_data, 'offene punkte', limit=1),
            ],
            'checks': [
                {'ok': True, 'title': 'Rohnotiz explizit gekennzeichnet', 'desc': 'Arbeitsmaterial (working_notes) wird sichtbar vom freigegebenen Protokoll getrennt.'},
                {'ok': True, 'title': 'Keine erfundenen Beschlüsse', 'desc': 'Vertagung, offene Fragen und Maßnahmen bleiben strikt getrennt.'},
                {'ok': False, 'title': 'Freigabe vor Archivierung offen', 'desc': 'Aufwertung zu approved_record erfordert Bestätigung durch Mara Vogt.'},
            ],
            'tech': {
                'schema': 'PMOBriefingResult',
                'steps': [
                    '1. Planen (ROUTER): meeting_follow_up -> expliziter Zugriff auf working_notes',
                    '2. Handeln (WORKER): Strukturiert Rohnotizen in TOPs, offene Fragen & Maßnahmen',
                    '3. Prüfen (JUDGE): Keine ungedeckten Beschlüsse -> HITL-Gate vor Ablage',
                ],
                'payload': {'schema': 'PMOBriefingResult', 'request_type': 'meeting_follow_up', 'quellstatus': 'working_notes', 'zielstatus': 'approved_record'},
            },
        }

    if request_type == 'action_tracking':
        return {
            'nav_title': 'Offene Aufgaben',
            'card_title': 'Aufgaben & Action Items (Stand 19.05.2026)',
            'query': 'Welche Aufgaben und Action Items sind im Follow-up-Tracker dokumentiert – und was ist noch offen?',
            'status_label': 'Belegt – 1 Punkt offen',
            'status_level': 'ok',
            'confidence': 'hoch',
            'callout_type': 'info',
            'callout': 'Offener Hauptpunkt: Rechte- und Rollensteuerung (Mara Vogt, Frist vertagt).',
            'answer_md': sections_md['offene punkte'],
            'approval_title': 'Schreibaktion bestätigen: Änderungen im Tracker speichern?',
            'approval_desc': 'Schreibzugriffe auf den Follow-up-Tracker erfordern eine ausdrückliche Freigabe.',
            'approve_label': 'In Tracker übernehmen',
            'reject_label': 'Nur als Entwurf behalten',
            'sources': records_to_source_cards(sections_data, 'offene punkte'),
            'checks': [
                {'ok': True, 'title': 'Strukturierte Extraktion', 'desc': 'Punkt, Verantwortlich, Frist, Status und Quelle vollständig erfasst.'},
                {'ok': True, 'title': 'Schreibschutz aktiv', 'desc': 'Keine automatische Änderung im Tracker ohne Freigabe.'},
            ],
            'tech': {
                'schema': 'list[ActionItemResult]',
                'steps': [
                    '1. Planen (ROUTER): action_tracking -> Schema ActionItemResult',
                    "2. Handeln (WORKER): Lädt Abschnitt 'offene punkte' über load_project_facts()",
                    '3. Prüfen (JUDGE): Schreibaktion an HITL-Gate gebunden',
                ],
                'payload': {'schema': 'list[ActionItemResult]', 'request_type': 'action_tracking', 'offene_punkte': 1},
            },
        }

    if request_type == 'risk_lookup':
        return {
            'nav_title': 'Risiken & Budget',
            'card_title': 'Risikoliste (R1–R4) & Kostenstatus Q2 2026',
            'query': 'Welche Risiken sind dokumentiert und wie ist der aktuelle Kostenstatus im Q2?',
            'status_label': 'Belegt – Status Gelb',
            'status_level': 'warn',
            'confidence': 'hoch',
            'callout_type': 'warn',
            'callout': f"Kostenstatus Q2 2026: {project_info['Kostenstatus Q2 2026']}",
            'answer_md': sections_md['risiken'],
            'approval_title': 'Statusübersicht (Nur-Lese-Ausgabe)',
            'approval_desc': 'Diese Auswertung löst keine Schreibaktion aus und kann für den Statusbericht vorgemerkt werden.',
            'approve_label': 'Für Statusbericht vormerken',
            'reject_label': 'Details nachprüfen',
            'sources': records_to_source_cards(sections_data, 'risiken'),
            'checks': [
                {'ok': True, 'title': 'Risiko-Status sauber getrennt', 'desc': 'R2 ist seit 28.04.2026 mitigiert (nur Testkorpus), aber nicht erledigt.'},
                {'ok': True, 'title': 'Budgetangaben exakt', 'desc': 'Zahlen direkt aus dem Kostenstatus Q2 übernommen.'},
            ],
            'tech': {
                'schema': 'list[RiskResult]',
                'steps': [
                    '1. Planen (ROUTER): risk_lookup -> Schema RiskResult',
                    '2. Handeln (WORKER): Kombiniert Kostenstatus (Projekt) & Risiken (R1–R4)',
                    '3. Prüfen (JUDGE): Quellenangaben und Status geprüft',
                ],
                'payload': {'schema': 'list[RiskResult]', 'request_type': 'risk_lookup', 'risiken_anzahl': len(sections_data['risiken'])},
            },
        }

    if request_type == 'decision_lookup':
        return {
            'nav_title': 'Vektordatenbank: D1 vs. D2',
            'card_title': 'Quellenprüfung – Entscheidungsverlauf (D1 vs. D2)',
            'query': 'Welche Vektordatenbank nutzen wir produktiv – ChromaDB oder eine Cloud-Lösung?',
            'status_label': 'Quellenkonflikt – Prüfung nötig',
            'status_level': 'warn',
            'confidence': 'mittel',
            'callout_type': 'warn',
            'callout': 'Abweichende Stände erkannt: D1 (17.03.2026) und der Zwischenstand (31.03.2026) wurden durch D2 (14.04.2026) ersetzt.',
            'answer_md': (
                "Für den **produktiven Einsatz** ist eine **verwaltete Cloud-Vektordatenbank** beschlossen (**D2** vom 14.04.2026). "
                "**ChromaDB** bleibt ausschließlich in der Test- und Prototypumgebung.\n\n"
                f"{sections_md['entscheidungen']}"
            ),
            'approval_title': 'Freigabe bei Quellenkonflikt erforderlich',
            'approval_desc': 'Da historische und aktuelle Beschlüsse vorliegen, bestätige bitte D2 (14.04.2026) als maßgeblichen Stand.',
            'approve_label': 'Stand D2 bestätigen',
            'reject_label': 'Im Steuerkreis klären',
            'sources': records_to_source_cards(sections_data, 'entscheidungen'),
            'checks': [
                {'ok': True, 'title': 'Chronologische Auflösung', 'desc': 'D2 (aktiv) überschreibt D1 (überholt) und Zwischenstand 31.03.2026.'},
                {'ok': False, 'title': 'Manuelle Bestätigung offen', 'desc': 'Bei Quellenkonflikt greift das HITL-Freigabe-Gate.'},
            ],
            'tech': {
                'schema': 'list[DecisionResult]',
                'steps': [
                    '1. Planen (ROUTER): decision_lookup -> Chronologische Entscheidungsprüfung',
                    '2. Handeln (WORKER): Vergleicht D1 (17.03.), Zwischenstand (31.03.) und D2 (14.04.)',
                    '3. Prüfen (JUDGE): Konflikt erkannt -> HITL-Gate ausgelöst',
                ],
                'payload': {'schema': 'list[DecisionResult]', 'request_type': 'decision_lookup', 'massgeblich': 'D2 (14.04.2026)'},
            },
        }

    return {
        'nav_title': 'Betriebskosten nach Rollout',
        'card_title': 'Korpusgrenze erreicht – Keine Schätzung',
        'query': 'Wie hoch sind die verbindlichen monatlichen Betriebskosten nach dem Rollout?',
        'status_label': 'Nicht im Korpus',
        'status_level': 'danger',
        'confidence': 'niedrig',
        'callout_type': 'danger',
        'callout': 'Nicht im Korpus: Für diese Frage liegen keine belastbaren Angaben im Projektsteckbrief vor.',
        'answer_md': (
            "Diese Frage kann aus den vorliegenden Unterlagen zu **Projekt Kompass** nicht beantwortet werden. "
            "Der Assistent ergänzt keine Schätzwerte aus allgemeinem Modellwissen.\n\n"
            f"- **Budgetrahmen laut Projektauftrag:** {project_info['Budgetrahmen laut Projektauftrag']}\n"
            f"- **Kostenstatus Q2 2026:** {project_info['Kostenstatus Q2 2026']}\n"
            f"- **Nicht im Scope:** {project_info['Nicht im Scope']}"
        ),
        'approval_title': 'Eskalation an Projektleitung / Controlling',
        'approval_desc': 'Soll diese Frage als offener Klärungspunkt für Sabine Holler (Budget) und Jonas Reiter vorgemerkt werden?',
        'approve_label': 'Als Klärungspunkt merken',
        'reject_label': 'Verwerfen',
        'sources': [{
            'ref': '1',
            'title': 'Projektsteckbrief – Abschnitt Projekt',
            'filename': 'projektauftrag_kompass.pdf, projektbudget_kostenstatus_q2_2026_stand_2026-05-20.csv',
            'passage': f"Budgetrahmen: {project_info['Budgetrahmen laut Projektauftrag']} | Kostenstatus Q2: {project_info['Kostenstatus Q2 2026']}",
        }],
        'checks': [
            {'ok': True, 'title': 'Out-of-Corpus-Schutz aktiv', 'desc': 'Keine Halluzination oder freie Hochrechnung.'},
            {'ok': True, 'title': 'Kontrollierte Eskalation', 'desc': 'Offene Frage wird sauber zurückgespielt.'},
        ],
        'tech': {
            'schema': 'EvidenceResult',
            'steps': [
                '1. Planen (ROUTER): out_of_corpus -> Strenge Quellenpflicht',
                '2. Handeln (WORKER): Keine Betriebskosten-Prognose im Steckbrief gefunden',
                "3. Prüfen (JUDGE): STOPP -> supported = False ('Nicht im Korpus')",
            ],
            'payload': {'schema': 'EvidenceResult', 'request_type': 'out_of_corpus', 'supported': False},
        },
    }
