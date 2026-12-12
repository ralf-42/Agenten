'''
stand.py — Eigenen Stand des PMO-Assistenten über Google Drive weitergeben

Die Teilnehmenden speichern am Modulende ihre eigene Fassung und laden sie im
Folgemodul in einer frischen Colab-Sitzung (Entscheidung vom 12.12.2026):

- Pflichtpfad: eine Datei `pmo_assistent_stand.json`, am Modulende fortgeschrieben.
- Erweiterungen: lesen diesen Stand, überschreiben ihn nicht und speichern
  Ergänzungen in einer eigenen Datei `pmo_assistent_<thema>.json`.

Gespeichert wird, was die Teilnehmenden selbst festlegen (System-Prompt,
Einstellungen, Eval-Fälle, Bausteine je Modul), kein Code.

Nur Standardbibliothek; Ausgaben per print, damit das Modul auch außerhalb von
Notebooks läuft.

Import im Notebook:
    from google.colab import drive
    drive.mount('/content/drive')
    from genai_lib.pmo_assistent.stand import save_stand, load_stand

    save_stand('Supervisor Pattern', bausteine={'tabellen_worker': 'read_pmo_table'})
    stand = load_stand(erwartet_aus='Supervisor Pattern', vorgaenger='Supervisor Pattern')
'''

import json
import re
from datetime import datetime, timezone
from pathlib import Path

STAND_VERZEICHNIS = Path('/content/drive/MyDrive/Agenten/pmo_assistent')
STAND_DATEI = 'pmo_assistent_stand.json'
SCHEMA_VERSION = 1
INHALTSFELDER = ('system_prompt', 'einstellungen', 'eval_fall_ids', 'bausteine')
MODUL_ID = re.compile(r'\b[Mm]\d{2}\b')


def _pfad(datei: str, verzeichnis) -> Path:
    '''Pfad der Stand-Datei; prüft vorher, ob Google Drive eingebunden ist.'''
    verzeichnis = Path(verzeichnis)
    if verzeichnis.as_posix().startswith('/content/drive') and not Path('/content/drive').is_mount():
        raise RuntimeError(
            "Google Drive ist nicht eingebunden. Zuerst ausführen: "
            "from google.colab import drive; drive.mount('/content/drive')"
        )
    return verzeichnis / datei


def save_stand(notebook_title: str, *, system_prompt: str | None = None, einstellungen: dict | None = None,
               eval_fall_ids: list | None = None, bausteine: dict | None = None,
               datei: str = STAND_DATEI, verzeichnis=STAND_VERZEICHNIS) -> Path:
    '''Schreibt den Stand fort: übernimmt vorhandene Felder und ersetzt nur die übergebenen.

    `bausteine` wird eintragsweise ergänzt, damit Einträge früherer Module erhalten bleiben.
    `notebook_title` ist der Notebook-Titel ohne Modul-ID (z. B. „Supervisor Pattern“).
    '''
    if not notebook_title or not notebook_title.strip():
        raise ValueError('notebook_title fehlt: Titel des Notebooks angeben, z. B. „Supervisor Pattern“.')
    if MODUL_ID.search(notebook_title):
        raise ValueError(f'notebook_title {notebook_title!r} enthält eine Modul-ID; den Titel ohne M## angeben.')
    pfad = _pfad(datei, verzeichnis)
    stand = {}
    if pfad.is_file():
        stand = json.loads(pfad.read_text(encoding='utf-8'))
    neu = {'system_prompt': system_prompt, 'einstellungen': einstellungen, 'eval_fall_ids': eval_fall_ids}
    for feld, wert in neu.items():
        if wert is not None:
            stand[feld] = wert
    if bausteine:
        stand['bausteine'] = {**stand.get('bausteine', {}), **bausteine}
    stand.update({
        'schema_version': SCHEMA_VERSION,
        'erstellt_in': notebook_title.strip(),
        'erstellt_am': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    })
    reihenfolge = ('schema_version', 'erstellt_in', 'erstellt_am') + INHALTSFELDER
    geordnet = {k: stand[k] for k in reihenfolge if k in stand}
    geordnet.update({k: v for k, v in stand.items() if k not in geordnet})
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(json.dumps(geordnet, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'✅ Stand gespeichert: {pfad} (aus „{geordnet["erstellt_in"]}“, {geordnet["erstellt_am"]})')
    return pfad


def load_stand(erwartet_aus=None, *, vorgaenger: str | None = None,
               datei: str = STAND_DATEI, verzeichnis=STAND_VERZEICHNIS) -> dict | None:
    '''Lädt den Stand, zeigt seine Herkunft und warnt bei unerwarteter Herkunft.

    `erwartet_aus`: Notebook-Titel oder Liste von Titeln, aus denen der Stand stammen soll.
    `vorgaenger`: Titel des Vorgängermoduls für den Hinweis, falls die Datei fehlt.
    Fehlt die Datei, gibt die Funktion einen Hinweis aus und liefert None statt einer Ausnahme.
    '''
    pfad = _pfad(datei, verzeichnis)
    if not pfad.is_file():
        wo = f'im Notebook „{vorgaenger}“' if vorgaenger else 'im Vorgängermodul'
        print(f'⚠️ Kein gespeicherter Stand unter {pfad}. Zuerst {wo} die Zelle „Stand speichern“ ausführen.')
        return None
    try:
        stand = json.loads(pfad.read_text(encoding='utf-8'))
    except json.JSONDecodeError as fehler:
        print(f'⚠️ Stand unter {pfad} ist nicht lesbar ({fehler}). Die Zelle „Stand speichern“ erneut ausführen.')
        return None
    herkunft = stand.get('erstellt_in', '[unbekannt]')
    print(f'📂 Stand geladen: aus „{herkunft}“, gespeichert {stand.get("erstellt_am", "[unbekannt]")}')
    if stand.get('schema_version') != SCHEMA_VERSION:
        print(f'⚠️ Schema-Version {stand.get("schema_version")!r} statt {SCHEMA_VERSION}: Felder prüfen.')
    if erwartet_aus:
        erwartet = [erwartet_aus] if isinstance(erwartet_aus, str) else list(erwartet_aus)
        if herkunft not in erwartet:
            print(f'⚠️ Unerwartete Herkunft: erwartet {", ".join(erwartet)}. Stimmt die Reihenfolge der Notebooks?')
    return stand
