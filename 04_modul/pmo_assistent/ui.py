'''Gradio-Oberfläche für den PMO-Assistenten mit austauschbaren Bereichsfunktionen.'''

import html
import json
from uuid import uuid4

import gradio as gr


CUSTOM_CSS = '''
.gradio-container #pmo-sidebar { background: #0f172a !important; color: #f8fafc !important; border-radius: 12px !important; padding: 14px !important; }
.gradio-container #pmo-sidebar p, .gradio-container #pmo-sidebar div, .gradio-container #pmo-sidebar span, .gradio-container #pmo-sidebar strong { color: #f1f5f9 !important; }
.gradio-container #pmo-sidebar button { text-align: left !important; justify-content: flex-start !important; background: #1e293b !important; color: #f8fafc !important; border: 1px solid #334155 !important; }
.gradio-container #pmo-sidebar button:hover { background: #334155 !important; border-color: #475569 !important; }
.pmo-brand { display: flex; align-items: center; gap: 10px; padding-bottom: 12px; border-bottom: 1px solid #1e293b; margin-bottom: 12px; }
.pmo-brand-mark { width: 32px; height: 32px; border-radius: 8px; background: linear-gradient(135deg,#3b82f6,#06b6d4); color: #ffffff !important; font-weight: 700; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.pmo-brand-name { font-weight: 700; font-size: 15px; color: #ffffff !important; line-height: 1.2; }
.pmo-brand-org { font-size: 11px; color: #cbd5e1 !important; }
.pmo-proj-box { background: rgba(255,255,255,0.06); border: 1px solid #334155; border-radius: 8px; padding: 9px 10px; margin-bottom: 12px; font-size: 12px; color: #f1f5f9 !important; }
.pmo-proj-sub { color: #cbd5e1 !important; font-size: 11px; }
.pmo-nav-label { font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: #94a3b8 !important; margin: 10px 0 4px; font-weight: 600; }
.pmo-user-box { margin-top: 14px; padding-top: 12px; border-top: 1px solid #1e293b; font-size: 12px; color: #e2e8f0 !important; }
.pmo-user-note { color: #94a3b8 !important; font-size: 11px; display: block; margin-top: 8px; }
.pmo-header { display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 10px 14px; background: #ffffff !important; color: #0f172a !important; border: 1px solid #e2e8f0; border-radius: 10px; }
.pmo-header strong { color: #0f172a !important; }
.pmo-muted { color: #475569 !important; font-size: 12px; }
.pmo-user-row { display: flex; justify-content: flex-end; align-items: flex-start; gap: 8px; margin: 8px 0; }
.pmo-user-bubble { background: #2563eb !important; color: #ffffff !important; padding: 10px 14px; border-radius: 14px 14px 4px 14px; max-width: 82%; font-size: 13.5px; }
.pmo-avatar { width: 30px; height: 30px; border-radius: 50%; background: #0d9488 !important; color: #ffffff !important; font-weight: 700; font-size: 11px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.pmo-card-meta { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 8px; }
.pmo-badge { display: inline-block; font-size: 11px; font-weight: 600; padding: 2px 9px; border-radius: 999px; border: 1px solid transparent; }
.pmo-badge-ok { background: #f0fdf4 !important; color: #15803d !important; border-color: #bbf7d0 !important; }
.pmo-badge-warn { background: #fffbeb !important; color: #b45309 !important; border-color: #fde68a !important; }
.pmo-badge-danger { background: #fef2f2 !important; color: #b91c1c !important; border-color: #fecaca !important; }
.pmo-callout { padding: 10px 12px; border-radius: 8px; border: 1px solid #e2e8f0; font-size: 13px; margin-bottom: 10px; color: #0f172a !important; }
.pmo-callout-info { background: #eff6ff !important; border-color: #bfdbfe !important; }
.pmo-callout-warn { background: #fffbeb !important; border-color: #fde68a !important; }
.pmo-callout-danger { background: #fef2f2 !important; border-color: #fecaca !important; }
.gradio-container details.pmo-details { margin: 10px 0; border: 1px solid #e2e8f0; border-radius: 8px; background: #f8fafc; overflow: hidden; }
.gradio-container details.pmo-details > summary { cursor: pointer; padding: 8px 12px; font-weight: 600; font-size: 13px; color: #334155; list-style: none; }
.gradio-container details.pmo-details > summary::-webkit-details-marker { display: none; }
.gradio-container details.pmo-details > summary::before { content: "▸ "; color: #64748b; }
.gradio-container details.pmo-details[open] > summary::before { content: "▾ "; }
.gradio-container details.pmo-details[open] > summary { border-bottom: 1px solid #e2e8f0; background: #f1f5f9; }
.gradio-container details.pmo-details > :not(summary) { padding: 8px 12px; }
.pmo-approval { padding: 12px 14px; border-radius: 8px; border: 1px solid #fde68a; background: #fffbeb !important; color: #0f172a !important; font-size: 12.5px; margin-top: 8px; }
.pmo-approval strong, .pmo-approval div { color: #0f172a !important; }
.pmo-approval-ok { border-color: #bbf7d0 !important; background: #f0fdf4 !important; }
.pmo-approval-danger { border-color: #fecaca !important; background: #fef2f2 !important; }
.pmo-approval-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 6px; }
.pmo-source-card { padding: 10px 12px; border-radius: 8px; border: 1px solid #e2e8f0; background: #f8fafc !important; color: #0f172a !important; margin-bottom: 10px; font-size: 12.5px; }
.pmo-source-card strong { color: #0f172a !important; }
.pmo-source-head { margin-bottom: 6px; }
.pmo-quote { margin: 6px 0; padding: 6px 10px; border-left: 3px solid #2563eb; background: #ffffff !important; color: #1e293b !important; font-size: 12px; }
.pmo-source-meta { font-size: 11px; color: #475569 !important; }
.pmo-source-meta code { color: #0f172a !important; background: #e2e8f0 !important; padding: 1px 4px; border-radius: 4px; }
.pmo-check-card { display: flex; align-items: flex-start; gap: 10px; padding: 9px 10px; border-radius: 8px; border: 1px solid #e2e8f0; background: #f8fafc !important; color: #0f172a !important; margin-bottom: 8px; font-size: 12.5px; }
.pmo-check-card strong { color: #0f172a !important; }
.pmo-tech-box { padding: 10px 12px; border-radius: 8px; border: 1px dashed #93c5fd; background: #eff6ff !important; color: #0f172a !important; margin-bottom: 10px; font-size: 12px; }
.pmo-tech-head { font-weight: 700; color: #1d4ed8 !important; margin-bottom: 6px; }
.pmo-tech-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; margin-bottom: 8px; }
.pmo-tech-step { background: #ffffff !important; color: #0f172a !important; border: 1px solid #dbeafe; border-radius: 6px; padding: 6px 8px; font-size: 11.5px; }
.pmo-tech-json { background: #0f172a !important; color: #e2e8f0 !important; padding: 8px 10px; border-radius: 6px; font-size: 11.5px; overflow-x: auto; margin: 0; }
'''


def render_header_html(sc: dict, project_info: dict) -> str:
    '''Erzeugt HTML für die Ansicht „Kopfzeile“.'''
    return (
        f"<div class='pmo-header'>"
        f"<div><span class='pmo-muted'>{html.escape(project_info['Name'])} / </span><strong>{html.escape(sc['nav_title'])}</strong></div>"
        f"<span class='pmo-badge pmo-badge-{sc['status_level']}'>{html.escape(sc['status_label'])}</span>"
        f"</div>"
    )


def render_user_bubble_html(query_text: str) -> str:
    '''Erzeugt HTML für die Ansicht „Frage“.'''
    return (
        f"<div class='pmo-user-row'>"
        f"<div class='pmo-user-bubble'>{html.escape(query_text)}</div>"
        f"<div class='pmo-avatar'>MV</div></div>"
    )


def render_callout_html(sc: dict) -> str:
    '''Erzeugt HTML für die Ansicht „Hinweis“.'''
    return (
        f"<div class='pmo-card-meta'><strong>{html.escape(sc['card_title'])}</strong></div>"
        f"<div class='pmo-callout pmo-callout-{sc['callout_type']}'>{html.escape(sc['callout'])}</div>"
    )


def render_tech_html(sc: dict, show_tech: bool) -> str:
    '''Erzeugt HTML für die Ansicht „Technikansicht“.'''
    if not show_tech:
        return ''
    tech = sc['tech']
    heading = 'Demo · fest hinterlegter Beispielablauf' if sc['mode'] == 'demo' else 'Arbeitsschritte des Prototyps'
    steps_html = ''.join(f"<div class='pmo-tech-step'>{html.escape(s)}</div>" for s in tech['steps'])
    payload_str = html.escape(json.dumps(tech['payload'], indent=2, ensure_ascii=False))
    return (
        f"<div class='pmo-tech-box'>"
        f"<div class='pmo-tech-head'>{heading} | Schema: {html.escape(tech['schema'])}</div>"
        f"<div class='pmo-tech-grid'>{steps_html}</div>"
        f"<pre class='pmo-tech-json'>{payload_str}</pre></div>"
    )


def render_sources_html(sc: dict) -> str:
    '''Erzeugt HTML für die Ansicht „Quellenkarten“.'''
    cards = []
    for src in sc['sources']:
        cards.append(
            f"<div class='pmo-source-card'>"
            f"<div class='pmo-source-head'><strong>[{html.escape(src['ref'])}] {html.escape(src['title'])}</strong></div>"
            f"<blockquote class='pmo-quote'>{html.escape(src['passage'])}</blockquote>"
            f"<div class='pmo-source-meta'>Quelle: <code>{html.escape(src['filename'])}</code></div></div>"
        )
    return ''.join(cards)


def render_checks_html(sc: dict) -> str:
    '''Erzeugt HTML für die Ansicht „Prüfergebnisse“.'''
    items = []
    for chk in sc['checks']:
        tag, cls = ('OK', 'ok') if chk['ok'] else ('WARTET', 'warn')
        items.append(
            f"<div class='pmo-check-card'><span class='pmo-badge pmo-badge-{cls}'>{tag}</span>"
            f"<div><strong>{html.escape(chk['title'])}</strong><div class='pmo-muted'>{html.escape(chk['desc'])}</div></div></div>"
        )
    return ''.join(items)


def render_approval_html(sc: dict, decision: str) -> str:
    '''Erzeugt HTML für die Ansicht „Freigabeanzeige“.'''
    if not sc.get('requires_approval', True):
        return ''
    if sc['mode'] == 'prototype':
        return f"<div class='pmo-approval'>{html.escape(sc['approval_desc'])}</div>"
    if decision == 'approved':
        cls, badge, text = 'ok', 'Freigegeben – Mara Vogt', 'Die Demo zeigt die simulierte Freigabe.'
    elif decision == 'rejected':
        cls, badge, text = 'danger', 'Gestoppt', 'Aktion gestoppt. Es wurden keine Änderungen vorgenommen.'
    else:
        cls, badge, text = 'warn', 'Freigabe offen', sc['approval_desc']
    return (
        f"<div class='pmo-approval pmo-approval-{cls}'>"
        f"<div class='pmo-approval-head'><strong>{html.escape(sc['approval_title'])}</strong>"
        f"<span class='pmo-badge pmo-badge-{cls}'>{badge}</span></div>"
        f"<div>{html.escape(text)}</div></div>"
    )


def build_pmo_mockup(*, project_info, backend, approval_handler, documents_view, is_demo) -> gr.Blocks:
    '''Baut die Oberfläche auf und fragt bei jeder Eingabe den aktuellen Modus ab.'''
    document_headers = ['Quelldatei', 'Referenziert in', 'Status']
    docs_label = 'Projektdokumente'
    if is_demo('documents'):
        rows, document_headers, _ = documents_view()
        docs_label = f'Projektdokumente ({len(rows)})'

    def build_view_outputs(
        user_query: str,
        request_type_hint: str | None,
        show_tech: bool,
        decisions: dict,
        thread_id: str,
    ):
        '''Erstellt die Anzeigen und Bedienelemente für die aktuelle Anfrage.'''
        result = backend(user_query, request_type_hint, thread_id)
        req_type = result['request_type']
        decision = decisions.get(req_type, 'pending')
        needs_approval = result.get('requires_approval', True)
        return (
            result,
            render_header_html(result, project_info),
            render_user_bubble_html(result['query']),
            render_tech_html(result, show_tech),
            render_callout_html(result),
            result['answer_md'],
            render_approval_html(result, decision),
            gr.update(visible=needs_approval),
            gr.update(value=result['approve_label'], interactive=result['mode'] == 'demo'),
            gr.update(value=result['reject_label'], interactive=result['mode'] == 'demo'),
            render_sources_html(result),
            render_checks_html(result),
            gr.update(visible=True),
            gr.update(visible=False),
        )


    def show_documents():
        '''Zeigt die Dokumentliste des eingestellten Modus.'''
        try:
            rows, headers, label = documents_view()
            status = f'{label} · {len(rows)} Dokumente'
            level = 'ok'
            button = f'Projektdokumente ({len(rows)})'
        except Exception as exc:
            rows, headers = [], document_headers
            status = f'Dateiliste nicht verfügbar ({type(exc).__name__}). Projektdokumente erneut öffnen.'
            level = 'warn'
            button = 'Projektdokumente'
        header = (
            f"<div class='pmo-header'>"
            f"<div><span class='pmo-muted'>{html.escape(project_info['Name'])} / </span><strong>Projektdokumente</strong></div>"
            f"<span class='pmo-badge pmo-badge-{level}'>{html.escape(status)}</span></div>"
        )
        return (header, gr.update(visible=False), gr.update(visible=True),
                gr.update(value=rows, headers=headers), '', '',
                gr.update(value=button))


    with gr.Blocks(title='PMO-Assistent – Nordlicht Software GmbH') as demo:
        gr.HTML(f'<style>{CUSTOM_CSS}</style>')
        last_result_state = gr.State({})
        decisions_state = gr.State({})
        thread_id_state = gr.State(lambda: str(uuid4()))

        with gr.Row():
            with gr.Column(scale=2, min_width=230, elem_id='pmo-sidebar'):
                gr.HTML(
                    "<div class='pmo-brand'>"
                    "<div class='pmo-brand-mark'>K</div>"
                    f"<div><div class='pmo-brand-name'>PMO-Assistent</div>"
                    f"<div class='pmo-brand-org'>{html.escape(project_info['Unternehmen'])}</div></div></div>"
                    f"<div class='pmo-proj-box'><strong>{html.escape(project_info['Name'])}</strong> | Status: Gelb<br>"
                    f"<span class='pmo-proj-sub'>{html.escape(project_info['Zeitraum'])}</span></div>"
                    "<div class='pmo-nav-label'>Arbeitsbereich</div>"
                )
                nav_briefing = gr.Button('Meeting-Briefing', variant='secondary')
                nav_status = gr.Button('Statusreporting', variant='secondary')
                nav_minutes = gr.Button('Protokollerstellung', variant='secondary')
                nav_tasks = gr.Button('Offene Aufgaben', variant='secondary')
                nav_risks = gr.Button('Risiken & Budget', variant='secondary')
                nav_docs = gr.Button(docs_label, variant='secondary')

                gr.HTML("<div class='pmo-nav-label'>Letzte Prüfungen</div>")
                nav_conflict = gr.Button('Vektordatenbank: D1 vs. D2', variant='secondary')
                nav_ooc = gr.Button('Betriebskosten nach Rollout', variant='secondary')

                gr.HTML(
                    f"<div class='pmo-user-box'><strong>{html.escape(project_info['Projektleitung'])}</strong><br>Projektleitung"
                    "<span class='pmo-user-note'>Transfer-Werkbank: Backend über run_pmo_backend() austauschbar.</span></div>"
                )

            with gr.Column(scale=5, min_width=460):
                header_html = gr.HTML()
                with gr.Row():
                    sources_toggle = gr.Checkbox(label='Quellen & Prüfung einblenden', value=False)
                    tech_toggle = gr.Checkbox(label='Technik-Ansicht (Ablauf & Schema)', value=False)

                with gr.Column(visible=True) as assistant_group:
                    user_bubble = gr.HTML()
                    tech_box = gr.HTML()
                    callout_html = gr.HTML()
                    answer_md = gr.Markdown()
                    approval_html = gr.HTML()
                    with gr.Row(visible=True) as approval_row:
                        btn_approve = gr.Button('Briefing freigeben', variant='primary')
                        btn_reject = gr.Button('Überarbeiten', variant='stop')
                        btn_reset = gr.Button('Zurücksetzen', variant='secondary')

                    with gr.Row():
                        query_input = gr.Textbox(
                            placeholder='Frage zu Projekt Kompass stellen (z. B. Statusbericht, Protokoll, Aufgaben, Risiken, ChromaDB)...',
                            show_label=False,
                            scale=5,
                        )
                        btn_send = gr.Button('Senden', variant='primary', scale=1)

                with gr.Column(visible=False) as docs_group:
                    document_table = gr.Dataframe(value=[], headers=document_headers, interactive=False, wrap=True)

            with gr.Column(scale=3, min_width=300, visible=False) as inspector_col:
                with gr.Tabs():
                    with gr.Tab('Quellen'):
                        sources_html = gr.HTML()
                    with gr.Tab('Prüfung & Schutz'):
                        checks_html = gr.HTML()

        view_outputs = [
            last_result_state, header_html, user_bubble, tech_box, callout_html,
            answer_md, approval_html, approval_row, btn_approve, btn_reject,
            sources_html, checks_html, assistant_group, docs_group,
        ]
        nav_inputs = [tech_toggle, decisions_state, thread_id_state]

        nav_briefing.click(lambda t, d, tid: build_view_outputs('', 'meeting_preparation', t, d, tid), nav_inputs, view_outputs)
        nav_status.click(lambda t, d, tid: build_view_outputs('', 'status_report', t, d, tid), nav_inputs, view_outputs)
        nav_minutes.click(lambda t, d, tid: build_view_outputs('', 'meeting_follow_up', t, d, tid), nav_inputs, view_outputs)
        nav_tasks.click(lambda t, d, tid: build_view_outputs('', 'action_tracking', t, d, tid), nav_inputs, view_outputs)
        nav_risks.click(lambda t, d, tid: build_view_outputs('', 'risk_lookup', t, d, tid), nav_inputs, view_outputs)
        nav_conflict.click(lambda t, d, tid: build_view_outputs('', 'decision_lookup', t, d, tid), nav_inputs, view_outputs)
        nav_ooc.click(lambda t, d, tid: build_view_outputs('', 'out_of_corpus', t, d, tid), nav_inputs, view_outputs)
        nav_docs.click(show_documents, None, [header_html, assistant_group, docs_group, document_table, sources_html, checks_html, nav_docs])

        def on_submit(q, current, t, d, tid):
            '''Sendet Freitext an den aktiven Prototyp oder die Demo-Zuordnung.'''
            area = current.get('area')
            hint = area if area and not is_demo(area) else None
            return (*build_view_outputs(q, hint, t, d, tid), '')

        btn_send.click(on_submit, [query_input, last_result_state, tech_toggle, decisions_state, thread_id_state], [*view_outputs, query_input])
        query_input.submit(on_submit, [query_input, last_result_state, tech_toggle, decisions_state, thread_id_state], [*view_outputs, query_input])
        sources_toggle.change(lambda visible: gr.update(visible=visible), [sources_toggle], inspector_col)
        tech_toggle.change(lambda res, t: render_tech_html(res, t) if res else '', [last_result_state, tech_toggle], tech_box)
        # Für die Fortsetzung des Agenten die Ereignisbindungen für Freigabe und Ablehnung ersetzen.
        # Den neuen Laufzustand an last_result_state übergeben und Antwort, Belege und Freigabeanzeige aktualisieren.
        btn_approve.click(lambda res, d: approval_handler(res, 'approved', d), [last_result_state, decisions_state], [decisions_state, approval_html])
        btn_reject.click(lambda res, d: approval_handler(res, 'rejected', d), [last_result_state, decisions_state], [decisions_state, approval_html])
        btn_reset.click(lambda res, d: approval_handler(res, 'pending', d), [last_result_state, decisions_state], [decisions_state, approval_html])
        demo.load(lambda t, d, tid: build_view_outputs('', 'meeting_preparation', t, d, tid), nav_inputs, view_outputs)

    return demo
