'''
evidence.py — Gemeinsame Zitatprüfung für den PMO-Assistenten

Prüft, ob jedes Zitat eines Befunds wörtlich in einer abgerufenen Quelle steht.
Die fachliche Schlussfolgerung bleibt Modellarbeit; geprüft wird nur, ob Quelle
und Zitat belegbar sind. Im Kurs entsteht die Prüfung zuerst ausgeschrieben im
Notebook „RAG-Toolwahl“; Folgemodule importieren sie von hier.

Rückgabe von check_citations():
    {'valid': bool, 'reason': str, 'checked': list[dict]}

    reason                         Bedeutung
    validated                      alle Zitate belegt
    no_hits                        keine Dokumente abgerufen
    model_unsupported              Modell meldet fehlende Evidenz oder liefert selbst einen Ablehnungstext
    missing_finding_or_citations   Befund oder Zitate fehlen
    unknown_source                 Quelle leer, '?' oder nicht unter den abgerufenen Dokumenten
    quote_not_found                Zitat steht nicht wörtlich in der genannten Quelle

    checked enthält die geprüften Belege ({'source', 'quote'}) und ist bei einer
    Ablehnung leer.

Ablehnungstexte (build_rejection_answer):
    no_hits          -> NO_CORPUS   ('Nicht im Korpus.')
    übrige Gründe    -> NO_EVIDENCE ('Keine ausreichend belegte Antwort in den abgerufenen Quellen.')

    NO_EVIDENCE heißt nur, dass die abgerufenen Quellen nicht reichen, nicht,
    dass die Information im Korpus fehlt.

Das Modul benötigt keine Zusatzpakete. result und documents werden über ihre
Attribute gelesen: result braucht supported, finding (alternativ answer) und
citations mit source und quote; jedes Dokument braucht page_content und
metadata['source'].

Import im Notebook:
    from pmo_assistent.evidence import check_citations, build_rejection_answer

    check = check_citations(result, documents)
    finding = result.finding if check['valid'] else build_rejection_answer(check['reason'])
'''

NO_CORPUS = 'Nicht im Korpus.'
NO_EVIDENCE = 'Keine ausreichend belegte Antwort in den abgerufenen Quellen.'

REASONS = (
    'validated',
    'no_hits',
    'model_unsupported',
    'missing_finding_or_citations',
    'unknown_source',
    'quote_not_found',
)

_REJECTION_TEXTS = {NO_CORPUS.casefold(), NO_EVIDENCE.casefold()}


def normalize_whitespace(text) -> str:
    '''Vereinheitlicht Leerraum, damit Zeilenumbrüche den Zitatvergleich nicht stören.'''
    return ' '.join(str(text or '').split())


def source_filename(source) -> str:
    '''Liefert den Dateinamen ohne Pfad aus einem Pfad oder aus metadata['source'] eines Dokuments.'''
    if hasattr(source, 'metadata'):
        source = source.metadata.get('source', '')
    return str(source or '').strip().replace('\\', '/').rsplit('/', 1)[-1]


def build_rejection_answer(reason: str) -> str:
    '''Liefert den Ablehnungstext zu einem Prüfgrund; validated und unbekannte Gründe sind ein Fehler.'''
    if reason == 'no_hits':
        return NO_CORPUS
    if reason in REASONS and reason != 'validated':
        return NO_EVIDENCE
    raise ValueError(f'Kein Ablehnungsgrund: {reason!r}')


def is_rejection_answer(text) -> bool:
    '''Erkennt, ob ein Text einer der beiden Ablehnungstexte ist.'''
    return normalize_whitespace(text).casefold() in _REJECTION_TEXTS


def check_citations(result, documents) -> dict:
    '''Zitatprüfung: gibt einen Befund nur frei, wenn jede Quelle abgerufen wurde und jedes Zitat wörtlich darin steht.'''
    documents = list(documents or [])
    finding = getattr(result, 'finding', None)
    if finding is None:
        finding = getattr(result, 'answer', '')
    citations = list(getattr(result, 'citations', None) or [])

    def rejected(reason: str) -> dict:
        '''Einheitliche Ablehnung ohne geprüfte Belege.'''
        return {'valid': False, 'reason': reason, 'checked': []}

    if not documents:
        return rejected('no_hits')
    if not getattr(result, 'supported', False) or is_rejection_answer(finding):
        return rejected('model_unsupported')
    if not normalize_whitespace(finding) or not citations:
        return rejected('missing_finding_or_citations')

    # Jede Quelle muss abgerufen sein und jedes Zitat wörtlich darin stehen
    checked = []
    for citation in citations:
        source = source_filename(getattr(citation, 'source', ''))
        quote = normalize_whitespace(getattr(citation, 'quote', ''))
        matches = [doc for doc in documents
                   if source not in ('', '?') and source_filename(doc) == source]
        if not matches:
            return rejected('unknown_source')
        if not quote or not any(quote in normalize_whitespace(doc.page_content) for doc in matches):
            return rejected('quote_not_found')
        checked.append({'source': source, 'quote': citation.quote})
    return {'valid': True, 'reason': 'validated', 'checked': checked}
