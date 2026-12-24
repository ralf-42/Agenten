#!/usr/bin/env python3
"""Prüft die versionierten Kursdateien auf Defekte, die Teilnehmende treffen würden.

Läuft bei jedem Push auf GitHub (.github/workflows/kursdateien.yml), ohne Netz, API-Keys und
Zusatzpakete. Gemeldet werden nur echte Defekte, keine Stilregeln:

  - Notebooks: ungültiges JSON, doppelte Zell-IDs, fehlende Metadaten, Syntaxfehler
  - Python-Dateien in 04_modul: Syntaxfehler
  - Versehentliche Kopien wie "Notebook (1).ipynb"
  - Links auf Dateien und Visualisierungen des eigenen Repositorys, die es nicht gibt

    python -X utf8 .github/scripts/check_kursdateien.py [--selftest]

Exitcode 0 = keine Befunde, 1 = Befunde, 2 = Prüfung gescheitert.
Die Datei ist in Agenten, GenAI und ML_Intro identisch (Prüfung: tools/maintenance/check_kopien.py).
"""
import ast
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

COPY_NAME = re.compile(r"( \(\d+\)| - Kopie)\.\w+$")


def file_links(text, repo):
    """Pfade aus Links auf main-Dateien des eigenen Repositorys (GitHub, Colab, raw)."""
    base = rf"(?:github(?:\.com)?/ralf-42/{repo}/(?:blob|raw)|raw\.githubusercontent\.com/ralf-42/{repo})"
    found = re.findall(base + r"/(?:refs/heads/)?main/([^\s\"'<>)\]\\`#?]+)", text)
    # Platzhalter und zusammengesetzte Pfade (f-Strings) sind keine prüfbaren Ziele.
    return {unquote(p) for p in found if re.search(r"\.\w+$", p) and not re.search(r"[{}*…]|XX", p)}


def viz_links(text, repo):
    return set(re.findall(rf"ralf-42\.github\.io/{repo}/visualisierungen/([\w-]+)", text))


def syntax_error(source):
    """Syntaxfehler einer Code-Zelle; Colab-Magics gelten als gültig."""
    if re.search(r"(?m)^\s*%%", source):
        return None
    lines = []
    continued = False
    for line in source.split("\n"):
        help_call = re.match(r"\s*\??[\w.]+\?{1,2}\s*$", line) and "?" in line
        magic = line.lstrip().startswith(("!", "%")) or help_call
        if continued:
            lines.append("")
        else:
            lines.append(line[: len(line) - len(line.lstrip())] + "pass" if magic else line)
        continued = bool(continued or magic) and line.rstrip().endswith("\\")
    source = re.sub(r"(?m)^(\s*\w+\s*=\s*)[!%].*$", r"\1None", "\n".join(lines))
    try:
        compile(source, "<zelle>", "exec", flags=ast.PyCF_ONLY_AST | ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    except SyntaxError as exc:
        return f"Zeile {exc.lineno}: {exc.msg}"
    return None


def check_notebook(text):
    try:
        nb = json.loads(text)
        cells = nb["cells"]
    except (ValueError, KeyError) as exc:
        return [f"kein gültiges Notebook ({exc})"]
    errors = []
    ids = [c["id"] for c in cells if "id" in c]
    if len(ids) != len(set(ids)):
        errors.append("Zell-IDs nicht eindeutig")
    missing = {"kernelspec", "language_info"} - set(nb.get("metadata", {}))
    if missing:
        errors.append(f"Metadaten fehlen: {sorted(missing)}")
    for number, cell in enumerate(cells):
        if cell["cell_type"] == "code":
            error = syntax_error("".join(cell["source"]))
            if error:
                errors.append(f"Zelle {number}: Syntaxfehler ({error})")
    return errors


def check_repo(repo):
    names = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    files = [f for f in names.decode("utf-8").split("\0") if f and os.path.exists(f)]
    if not any(f.endswith(".ipynb") for f in files):
        raise RuntimeError("keine Notebooks gefunden, falsches Verzeichnis?")
    known, findings = set(files), []
    for path in files:
        if COPY_NAME.search(path):
            findings.append((path, "sieht nach einer versehentlichen Kopie aus"))
        if not path.endswith((".ipynb", ".md", ".py", ".html")):
            continue
        with open(path, encoding="utf-8-sig", errors="replace") as handle:
            text = handle.read()
        if path.endswith(".ipynb"):
            findings += [(path, e) for e in check_notebook(text)]
        elif path.startswith("04_modul/") and path.endswith(".py"):
            error = syntax_error(text)
            if error:
                findings.append((path, f"Syntaxfehler ({error})"))
        if path.startswith(".github/"):
            continue
        findings += [(path, f"Link auf fehlende Datei: {t}") for t in sorted(file_links(text, repo)) if t not in known]
        findings += [
            (path, f"Link auf fehlende Visualisierung: {slug}")
            for slug in sorted(viz_links(text, repo))
            if f"docs/visualisierungen/{slug}/index.html" not in known
        ]
    return len(files), findings


def selftest():
    cell = {"cell_type": "code", "id": "a", "source": ["x = 1"]}
    meta = {"kernelspec": {}, "language_info": {}}
    good = {"cells": [cell], "metadata": meta}
    url = "https://colab.research.google.com/github/ralf-42/Demo/blob/main/01_notebook/M01_A.ipynb"
    cases = [
        (check_notebook(json.dumps(good)), []),
        (check_notebook("{"), 1),
        (check_notebook(json.dumps({"cells": [cell, cell], "metadata": meta})), 1),
        (check_notebook(json.dumps({"cells": [cell], "metadata": {}})), 1),
        (syntax_error("!pip install x \\\n  y\nawait f()\nfiles = !ls\n%time z = 1"), None),
        (syntax_error("%%bash\nls -la"), None),
        (syntax_error("x = [\n  a,  # Was geht rein?\n]\nprint?"), None),
        (bool(syntax_error("def f(:")), True),
        (file_links(f"[Colab]({url})", "Demo"), {"01_notebook/M01_A.ipynb"}),
        (file_links(url, "Andere"), set()),
        (file_links("https://raw.githubusercontent.com/ralf-42/Demo/main/02_daten/{name}.csv", "Demo"), set()),
        (viz_links("https://ralf-42.github.io/Demo/visualisierungen/transformer/", "Demo"), {"transformer"}),
        (bool(COPY_NAME.search("01_notebook/M93_Test (1).ipynb")), True),
        (bool(COPY_NAME.search("01_notebook/M93_Test.ipynb")), False),
    ]
    failed = 0
    for number, (got, want) in enumerate(cases, 1):
        ok = len(got) == want if isinstance(want, int) and isinstance(got, list) else got == want
        failed += not ok
        if not ok:
            print(f"Testfall {number}: erhalten {got!r}, erwartet {want!r}")
    print(f"{len(cases)} Testfälle, {failed} fehlgeschlagen")
    return 1 if failed else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    repo = os.environ.get("GITHUB_REPOSITORY", os.path.basename(os.getcwd())).split("/")[-1]
    try:
        count, findings = check_repo(repo)
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Prüfung gescheitert: {exc}")
        return 2
    for path, message in findings:
        print(f"{path}: {message}")
    print(f"\n{repo}: {count} Dateien geprüft, {len(findings)} Befunde")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
