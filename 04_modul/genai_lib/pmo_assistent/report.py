'''
report.py — Briefing des PMO-Assistenten als Markdown darstellen und exportieren

Übernommen aus der früheren Referenzimplementierung (render_report, export_pmo_result)
und auf PMOBriefingResult umgestellt. Der Export setzt die ausdrückliche menschliche
Freigabe voraus (Abnahmefall des Pflichtpfads): Ohne approval_status 'approved'
wird nichts geschrieben.

Nur Standardbibliothek; das Briefing kommt als dict (PMOBriefingResult.model_dump()).

Import im Notebook:
    from genai_lib.pmo_assistent.report import render_briefing, export_approved_briefing
'''

from datetime import datetime, timezone
from pathlib import Path

EXPORT_VERZEICHNIS = Path('/content/drive/MyDrive/Agenten/pmo_assistent/berichte')

ABSCHNITTE = (
    ('Entscheidungen', 'decisions', (('ID', 'decision_id'), ('Entscheidung', 'statement'), ('Datum', 'date'),
                                     ('Status', 'status'), ('Quelle', 'source'))),
    ('Risiken', 'risks', (('ID', 'risk_id'), ('Risiko', 'statement'), ('Status', 'status'),
                          ('Verantwortlich', 'owner'), ('Quelle', 'source'))),
    ('Aufgaben', 'action_items', (('Aufgabe', 'task'), ('Verantwortlich', 'owner'), ('Fällig', 'due'),
                                  ('Status', 'status'))),
)


def _markdown_value(value) -> str:
    '''Macht einen Wert tabellentauglich; fehlende Werte erscheinen als [offen].'''
    return str(value if value not in (None, '') else '[offen]').replace('|', '\\|').replace('\n', '<br>')


def render_briefing(briefing: dict) -> str:
    '''Stellt alle Felder des Briefings dar; offene Fragen und fehlende Belege bleiben sichtbar.'''
    lines = ['## Briefing', '', briefing.get('summary') or '[offen]']
    for titel, feld, spalten in ABSCHNITTE:
        eintraege = briefing.get(feld) or []
        if eintraege:
            lines += ['', f'### {titel}', '',
                      '| ' + ' | '.join(label for label, _ in spalten) + ' |',
                      '| ' + ' | '.join('---' for _ in spalten) + ' |']
            lines += ['| ' + ' | '.join(_markdown_value(e.get(key)) for _, key in spalten) + ' |' for e in eintraege]
    lines += ['', '### Offene Fragen', '']
    fragen = briefing.get('open_questions') or []
    lines += [f'- {frage}' for frage in fragen] or ['Keine offenen Fragen im Briefing benannt.']
    lines += ['', '### Belege', '']
    belege = briefing.get('citations') or []
    lines += [f"- **{_markdown_value(b.get('source'))}**: „{b.get('quote') or '[offen]'}“" for b in belege] \
        or ['Keine Belege hinterlegt.']
    return '\n'.join(lines)


def export_approved_briefing(briefing: dict, *, approval_status: str, approval_reason: str = '', query: str = '',
                    verzeichnis=EXPORT_VERZEICHNIS) -> Path:
    '''Speichert ein freigegebenes Briefing als Markdown; ohne ausdrückliche Freigabe bricht es ab.'''
    if approval_status != 'approved':
        raise PermissionError(
            f'Export gesperrt: Freigabestatus ist {approval_status!r}. Nur ein ausdrücklich freigegebenes '
            'Briefing (approved) wird exportiert.'
        )
    verzeichnis = Path(verzeichnis)
    if verzeichnis.as_posix().startswith('/content/drive') and not Path('/content/drive').is_mount():
        raise RuntimeError("Google Drive ist nicht eingebunden: from google.colab import drive; drive.mount('/content/drive')")
    zeit = datetime.now(timezone.utc)
    kopf = ['# PMO-Assistent – freigegebenes Briefing', '',
            f'**Freigegeben:** {zeit.isoformat(timespec="seconds")}  ',
            f'**Begründung der Freigabe:** {approval_reason or "[offen]"}']
    if query:
        kopf += ['', '**Anfrage:** ' + query]
    verzeichnis.mkdir(parents=True, exist_ok=True)
    pfad = verzeichnis / f'pmo_briefing_{zeit:%Y%m%d_%H%M%S}.md'
    pfad.write_text('\n'.join(kopf) + '\n\n' + render_briefing(briefing) + '\n', encoding='utf-8')
    print(f'✅ Briefing exportiert: {pfad}')
    return pfad
