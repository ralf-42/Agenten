#
# utilities.py
#
# Stand: 04.12.2025
#
from IPython.display import display, Markdown, HTML
import requests
import sys
import warnings
import subprocess
import importlib
import json
import re
from typing import Tuple, Any
from pathlib import Path
import fnmatch
import os
from langchain_core.prompts import ChatPromptTemplate
#
# -- Sammlung von Standard-Funktionen für den Kurs
#

def check_environment():
    """
    Gibt die installierte Python-Version aus, listet installierte LangChain- und LangGraph-Bibliotheken auf
    und unterdrückt typische Deprecation-Warnungen im Zusammenhang mit LangChain.

    Diese Funktion ist hilfreich, um schnell die Entwicklungsumgebung für LangChain-Projekte
    zu überprüfen und störende Warnungen im Notebook oder in der Konsole zu vermeiden.

    Ausgabe:
        - Python-Version
        - Liste installierter Pakete, die mit "langchain" beginnen
        - Liste installierter Pakete, die mit "langgraph" beginnen
    """

    # Python-Version anzeigen
    print(f"Python Version: {sys.version}\n")

    # LangChain- und LangGraph-Pakete anzeigen
    print("Installierte LangChain- und LangGraph-Bibliotheken:")
    try:
        result = subprocess.run(["pip", "list"], stdout=subprocess.PIPE, text=True)
        for line in result.stdout.splitlines():
            if line.lower().startswith("langchain") or line.lower().startswith("langgraph"):
                print(line)
    except Exception as e:
        print("Fehler beim Abrufen der Paketliste:", e)

    # Warnungen unterdrücken
    warnings.filterwarnings("ignore")
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    warnings.filterwarnings("ignore", category=UserWarning, module="langsmith.client")
    warnings.simplefilter("ignore", ImportWarning)


def install_packages(packages, upgrade=False):
    """
    Installiert eine Liste von Python-Paketen mit 'uv pip install' in einer Google-Colab-Umgebung,
    wenn sie noch nicht importierbar sind.

    Parameter:
    ----------
    packages : list of str or list of tuple
        Eine Liste von Paketnamen oder Tupeln (install_name, import_name).
        Beispiele:
        - ['numpy', 'pandas']
        - [('markitdown[all]', 'markitdown'), 'langchain_chroma']

    upgrade : bool, optional (default=False)
        Falls True: Pakete werden immer installiert/aktualisiert, unabhängig davon ob
        sie bereits importierbar sind. Nützlich für Versionspins wie 'langchain-core>=1.3.0'.
        Falls False: Pakete werden nur installiert wenn der Import fehlschlägt.

    Funktionsweise:
    ---------------
    - Trennt zwischen Installationsname (für pip) und Importname (für Python).
    - upgrade=False: Versucht Import — bei Erfolg skip, bei Fehler installieren.
    - upgrade=True: Führt immer 'uv pip install --system -q --upgrade' aus.
    - Gibt für jedes Paket eine Erfolgsmeldung oder eine Fehlermeldung aus.

    Voraussetzungen:
    ----------------
    - Die Funktion ist für die Ausführung in Google Colab gedacht.
    - 'uv' muss bereits installiert sein.
    - Die IPython-Umgebung muss aktiv sein (z. B. in Colab-Notebooks).
    """
    import importlib
    import subprocess

    # Zugriff auf das aktuelle IPython-Shell-Objekt

    for package in packages:
        # Bestimme Install- und Import-Namen
        if isinstance(package, tuple):
            install_name, import_name = package
        else:
            # Falls nur ein Name gegeben ist, verwende ihn für beide
            install_name = import_name = package

        if not upgrade:
            try:
                # Versuche, das Modul zu importieren
                importlib.import_module(import_name)
                print(f"✅ {import_name} bereits verfügbar")
                continue
            except ImportError:
                pass

        try:
            aktion = "Aktualisiere" if upgrade else "Installiere"
            print(f"🔄 {aktion} {install_name}...")
            command = ["uv", "pip", "install", "--system", "-q"]
            if upgrade:
                command.append("--upgrade")
            command.append(install_name)
            subprocess.run(command, check=True)

            # Versuche erneut zu importieren nach der Installation
            importlib.import_module(import_name)
            past = "aktualisiert" if upgrade else "installiert"
            print(f"✅ {install_name} erfolgreich {past} und importiert")

        except ImportError as import_error:
            print(f"❌ {install_name} installiert, aber Import von {import_name} fehlgeschlagen: {import_error}")
        except Exception as install_error:
            aktion = "Aktualisierung" if upgrade else "Installation"
            print(f"⚠️ Fehler bei der {aktion} von {install_name}: {install_error}")


def get_ipinfo():
    """
    Ruft Geoinformationen zur aktuellen öffentlichen IP-Adresse von ipinfo.io ab
    und gibt diese direkt in der Konsole aus.

    Die Ausgabe umfasst:
        - Öffentliche IP-Adresse
        - Hostname
        - Stadt
        - Region
        - Land (ISO-Code)
        - Koordinaten
        - Internetanbieter (Organisation)
        - Postleitzahl
        - Zeitzone

    Beispiel:
        >>> get_ipinfo()
        IP-Adresse: 8.8.8.8
        Stadt: Mountain View
        ...
    """
    try:
        response = requests.get("https://ipinfo.io")
        data = response.json()

        print("IP-Adresse:", data.get("ip"))
        print("Hostname:", data.get("hostname"))
        print("Stadt:", data.get("city"))
        print("Region:", data.get("region"))
        print("Land:", data.get("country"))
        print("Koordinaten:", data.get("loc"))
        print("Provider:", data.get("org"))
        print("Postleitzahl:", data.get("postal"))
        print("Zeitzone:", data.get("timezone"))

    except requests.RequestException as e:
        print("Fehler beim Abrufen der IP-Informationen:", e)


def setup_api_keys(key_names, create_globals=True):
    """
    Setzt angegebene API-Keys aus Google Colab userdata als Umgebungsvariablen
    und optional als globale Variablen.

    Args:
        key_names (list[str]): Liste der Namen der API-Keys (z.B. ["OPENAI_API_KEY", "HF_TOKEN"]).
        create_globals (bool): Wenn True, werden auch globale Variablen erstellt (Standard: True).

    Hinweis:
        Die API-Keys werden direkt in die Umgebungsvariablen geschrieben,
        aber NICHT zurückgegeben, um unbeabsichtigte Sichtbarkeit zu vermeiden.
        Bei create_globals=True werden zusätzlich globale Variablen mit den Key-Namen erstellt.
    """
    from google.colab import userdata
    from os import environ
    import inspect

    # Zugriff auf den globalen Namespace des aufrufenden Moduls
    caller_frame = inspect.currentframe().f_back
    caller_globals = caller_frame.f_globals

    for key in key_names:
        try:
            value = userdata.get(key)
            if value:
                value = value.strip()   # \r\n aus Colab userdata entfernen

                # Umgebungsvariable setzen
                environ[key] = value

                # Optional: Globale Variable im aufrufenden Modul erstellen
                if create_globals:
                    caller_globals[key] = value

                print(f"✓ {key} erfolgreich gesetzt")
            else:
                print(f"⚠ {key} nicht in userdata gefunden")

        except Exception as e:
            print(f"✗ Fehler beim Setzen von {key}: {e}")


def mprint(text=""):
    """
    Gibt den übergebenen Text als Markdown in Jupyter-Notebooks aus.
    Außerhalb eines Jupyter-Kontexts oder bei nicht darstellbarem Inhalt
    wird auf eine normale Textausgabe zurückgefallen.

    Diese Funktion nutzt IPythons `display()` zusammen mit `Markdown()`,
    um formatierte Markdown-Ausgabe in einem Jupyter-Notebook zu ermöglichen.

    Parameter:
    ----------
    text : str, optional
        Der anzuzeigende Markdown-Text. Ohne Argument wird eine Leerzeile
        ausgegeben; andere Werte werden in Text umgewandelt.

    Beispiel:
    ---------
    >>> mprint("# Überschrift\n**fett** und *kursiv*")
    """
    text = "" if text is None else str(text)
    try:
        display(Markdown(text))
    except Exception:
        print(text)


def check(condition, label: str, detail=None) -> bool:
    """Zeigt das Ergebnis einer Prüfung als ✅/❌ an, ohne den Lauf abzubrechen.

    Für Demonstrations- und Selbstprüfzellen, von deren Ergebnis keine spätere
    Zelle abhängt. Wo ein Abbruch gewollt ist (abhängige oder teure
    Folgeschritte, Eingabeprüfung in Funktionen), bleibt `assert`.

    Parameter:
    ----------
    condition : Wahrheitswert der Prüfung
    label : str
        Beschreibung der Erwartung, z. B. "Manipulierter Verweis erkannt"
    detail : optional
        Zusatzinformation, die nur bei einer verletzten Erwartung erscheint

    Rückgabe:
    ---------
    bool : Ergebnis der Prüfung, zum Sammeln für eine Sammelauswertung

    Beispiel:
    ---------
    >>> results = [check(score >= 0.8, "Score mindestens 0.8", detail=score)]
    >>> if not all(results):
    ...     print("Mindestens eine Erwartung ist verletzt.")
    """
    passed = bool(condition)
    suffix = "" if passed or detail is None else f" — {detail}"
    print(("✅ " if passed else "❌ ") + label + suffix)
    return passed


def mermaid(code: str, width=None, height=None):
    """
    Rendert Mermaid-Diagramme clientseitig via Mermaid CDN im Browser.

    Diese Funktion erzeugt HTML mit eingebettetem Mermaid-Code und lädt
    die Mermaid-Bibliothek vom CDN, sodass das Diagramm direkt im Browser
    gerendert wird. Emojis werden korrekt dargestellt.

    Mermaid ist eine JavaScript-basierte Diagramm- und Charting-Tool,
    das aus Text-Definitionen Diagramme generiert (z.B. Flowcharts,
    Sequenzdiagramme, Gantt-Diagramme, etc.).

    Parameter:
    ----------
    code : str
        Mermaid-Code, der das gewünschte Diagramm beschreibt.
    width : int, optional
        Breite des Diagramms in Pixeln (Standard: None = automatische Größe).
    height : int, optional
        Höhe des Diagramms in Pixeln (Standard: None = automatische Größe).

    Beispiel:
    ---------
    >>> mermaid('''
    ... graph TD
    ...     A[Start] --> B[Process]
    ...     B --> C[End]
    ... ''')

    >>> mermaid('''
    ... sequenceDiagram
    ...     User->>Agent: Frage stellen
    ...     Agent->>LLM: Query senden
    ...     LLM-->>Agent: Antwort
    ...     Agent-->>User: Ergebnis
    ... ''', width=800, height=600)

    Hinweise:
    ---------
    - Benötigt eine aktive Internetverbindung zum Mermaid CDN
    - Unterstützt alle Mermaid-Diagrammtypen (graph, sequenceDiagram, gantt, etc.)
    - Emojis werden korrekt dargestellt (Browser-Rendering)
    - Funktioniert in Google Colab und JupyterLab; nicht in VS Code Notebooks
    - Width und Height sind optional für bessere Kontrolle über die Darstellung
    """
    import uuid
    div_id = f"mermaid-{uuid.uuid4().hex[:8]}"

    style_parts = []
    if width is not None:
        style_parts.append(f"width:{width}px")
    if height is not None:
        style_parts.append(f"height:{height}px")
    style = "; ".join(style_parts)

    html = f"""<div id="{div_id}" style="{style}"><pre class="mermaid">{code}</pre></div>
<script type="module">
    // Mermaid einmalig laden und in window._mermaidLib cachen.
    // Bei schnellem "Run All" vermeidet das Race Conditions durch parallele CDN-Requests.
    if (!window._mermaidLib) {{
        const m = await import('https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs');
        m.default.initialize({{ startOnLoad: false }});
        window._mermaidLib = m.default;
    }}
    await window._mermaidLib.run({{ nodes: [document.querySelector('#{div_id} .mermaid')] }});
</script>"""

    try:
        display(HTML(html))
    except Exception as e:
        print(f"Ein unerwarteter Fehler ist aufgetreten: {e}")


# ============================================================================
# MODEL PROFILE UTILITIES
# ============================================================================

def get_model_profile(model: str, print_profile: bool = True, **kwargs):
    """
    Ruft Model-Profile von models.dev ab und zeigt die wichtigsten Capabilities.

    Diese Funktion initialisiert ein LLM mit init_chat_model() und gibt dessen
    Profile zurück. Das Profile enthält wichtige Informationen über die Fähigkeiten
    des Modells (Structured Output, Function Calling, Vision, etc.), die von
    https://models.dev abgerufen werden.

    Parameter:
    ----------
    model : str
        Model-Name im Format "provider:model" (z.B. "openai:gpt-6-luna")
        oder als separater String (dann muss provider über kwargs übergeben werden)
    print_profile : bool, optional
        Wenn True, werden die wichtigsten Profile-Informationen ausgegeben (Standard: True)
    **kwargs : dict
        Zusätzliche Parameter für init_chat_model() (z.B. max_tokens, top_p, etc.)

    Returns:
    --------
    dict
        Das vollständige Model-Profile mit allen Capabilities

    Beispiel:
    ---------
    >>> from genai_lib.utilities import get_model_profile
    >>>
    >>> # Kurznotation (empfohlen)
    >>> profile = get_model_profile("openai:gpt-6-luna")
    >>>
    >>> # Mit zusätzlichen Parametern
    >>> profile = get_model_profile("anthropic:claude-3-sonnet", max_tokens=1000)
    >>>
    >>> # Ohne Ausgabe (nur Rückgabe)
    >>> profile = get_model_profile("google:gemini-pro", print_profile=False)
    >>>
    >>> # Zugriff auf spezifische Capabilities
    >>> if profile['image_inputs']:
    >>>     print("Modell unterstützt Vision!")

    Hinweise:
    ---------
    - Die Model-Profile werden von models.dev abgerufen
    - Nutzt intern init_chat_model() für konsistente Model-Initialisierung
    - Profile werden automatisch gecacht für schnellere Zugriffe
    - Nicht alle Models haben alle Profile-Attribute (Fallback auf None/False)

    Profile-Attribute (Auswahl):
    ----------------------------
    **Core Capabilities:**
    - structured_output: Native Structured Output API
    - tool_calling: Function Calling Support
    - supports_json_mode: JSON Mode Support
    - reasoning: Extended Thinking/Reasoning Support

    **Multimodal Input:**
    - text_inputs: Text Input (Standard)
    - image_inputs: Bild Input (Vision)
    - audio_inputs: Audio Input Support
    - video_inputs: Video Input Support

    **Multimodal Output:**
    - text_outputs: Text Output (Standard)
    - image_outputs: Bild-Generierung
    - audio_outputs: Audio-Generierung (TTS)
    - video_outputs: Video-Generierung

    **Token Limits:**
    - max_input_tokens: Context Window Größe
    - max_output_tokens: Max. Output-Länge

    **Model Configuration:**
    - temperature: Temperature-Parameter Support
    - knowledge_cutoff: Knowledge Cutoff Date

    **Additional Features:**
    - streaming: Streaming Support
    - async_capable: Async Support
    """
    from langchain.chat_models import init_chat_model

    # Model initialisieren
    try:
        llm = init_chat_model(model, **kwargs)
    except Exception as e:
        print(f"❌ Fehler beim Initialisieren des Modells: {e}")
        return None

    # Profile abrufen
    try:
        profile = llm.profile
    except AttributeError:
        print(f"⚠️  Modell hat kein .profile Attribut (möglicherweise veraltete LangChain-Version)")
        return None

    # Profile ausgeben (wenn gewünscht)
    if print_profile:
        print(f"🔍 Model Profile: {model}")
        print("=" * 60)

        # Core Capabilities
        print("\n📋 Core Capabilities:")
        print(f"  ✓ Structured Output:  {profile.get('structured_output', False)}")
        print(f"  ✓ Function Calling:   {profile.get('tool_calling', False)}")
        print(f"  ✓ JSON Mode:          {profile.get('supports_json_mode', False)}")
        print(f"  ✓ Reasoning:          {profile.get('reasoning', False)}")

        # Multimodal Capabilities (vereinfacht mit Symbolen)
        print("\n🎨 Multimodal Capabilities:")

        # Input Capabilities
        input_symbols = []
        if profile.get('text_inputs', True):  # Text ist Standard
            input_symbols.append('📝 Text')
        if profile.get('image_inputs', False):
            input_symbols.append('🖼️ Image')
        if profile.get('audio_inputs', False):
            input_symbols.append('🎵 Audio')
        if profile.get('video_inputs', False):
            input_symbols.append('🎬 Video')
        print(f"  ✓ Input:  {', '.join(input_symbols) if input_symbols else 'N/A'}")

        # Output Capabilities
        output_symbols = []
        if profile.get('text_outputs', True):  # Text ist Standard
            output_symbols.append('📝 Text')
        if profile.get('image_outputs', False):
            output_symbols.append('🖼️ Image')
        if profile.get('audio_outputs', False):
            output_symbols.append('🎵 Audio')
        if profile.get('video_outputs', False):
            output_symbols.append('🎬 Video')
        print(f"  ✓ Output: {', '.join(output_symbols) if output_symbols else 'N/A'}")

        # Token Limits
        print("\n📊 Token Limits:")
        max_input = profile.get('max_input_tokens')
        max_output = profile.get('max_output_tokens')
        print(f"  ✓ Max Input Tokens:   {max_input if max_input else 'N/A'}")
        print(f"  ✓ Max Output Tokens:  {max_output if max_output else 'N/A'}")

        # Model Configuration
        print("\n⚙️ Model Configuration:")
        temperature_support = profile.get('temperature', 'N/A')
        if temperature_support is True:
            temperature_support = 'Yes'
        elif temperature_support is False:
            temperature_support = 'No'
        print(f"  ✓ Temperature:        {temperature_support}")
        knowledge = profile.get('knowledge_cutoff', 'N/A')
        print(f"  ✓ Knowledge Cutoff:   {knowledge}")

        # Additional Info
        print("\n🔧 Additional Features:")
        print(f"  ✓ Streaming:          {profile.get('streaming', False)}")
        print(f"  ✓ Async:              {profile.get('async_capable', False)}")

        print("=" * 60)
        print(f"📚 Vollständiges Profile: llm.profile (dict mit allen Attributen)")

    return profile


# ============================================================================
# LLM RESPONSE PARSING
# ============================================================================

def extract_thinking(response: Any) -> Tuple[str, str]:
    """
    Universeller Parser für verschiedene Thinking-Formate von LLMs.

    Diese Funktion extrahiert den "Thinking"-Teil (Denkprozess) und die eigentliche
    Antwort aus verschiedenen LLM-Response-Formaten. Sie unterstützt mehrere
    Provider und Modelle mit unterschiedlichen Ausgabestrukturen.

    Unterstützte Formate:
        1. Liste von Blöcken (Claude, Gemini): content = [{"type": "thinking", ...}, {"type": "text", ...}]
        2. String mit <think> Tags (Qwen3, DeepSeek R1): "<think>...</think>Antwort"
        3. DeepSeek reasoning_content Feld: response.additional_kwargs["reasoning_content"]

    Parameter:
    ----------
    response : Any
        Ein LLM-Response-Objekt (z.B. AIMessage) mit einem `content` Attribut.
        Optional kann es auch `additional_kwargs` enthalten.

    Returns:
    --------
    Tuple[str, str]
        Ein Tuple bestehend aus:
        - thinking (str): Der extrahierte Denkprozess (leer, wenn nicht vorhanden)
        - answer (str): Die eigentliche Antwort

    Beispiel:
    ---------
    >>> from langchain.chat_models import init_chat_model
    >>> llm = init_chat_model("anthropic:claude-3-5-sonnet", temperature=0)
    >>> response = llm.invoke("Erkläre kurz, was 2+2 ist.")
    >>> thinking, answer = extract_thinking(response)
    >>> print(f"Thinking: {thinking[:100]}...")
    >>> print(f"Answer: {answer}")

    Hinweise:
    ---------
    - Bei Modellen ohne Thinking-Feature wird thinking als leerer String zurückgegeben
    - Die Funktion ist provider-agnostisch und passt sich automatisch an
    - Für Claude muss extended thinking aktiviert sein (Beta-Feature)
    """
    thinking = ""
    answer = ""
    content = response.content

    # Fall 1: Liste von Blöcken (Claude, Gemini)
    if isinstance(content, list):
        for block in content:
            if isinstance(block, dict):
                block_type = block.get("type", "")
                if block_type == "thinking":
                    thinking += block.get("thinking", "")
                elif block_type == "text":
                    answer += block.get("text", "")

    # Fall 2: String mit <think> Tags (Qwen3, DeepSeek R1)
    elif isinstance(content, str):
        think_match = re.search(r"<think>(.*?)</think>", content, re.DOTALL)
        if think_match:
            thinking = think_match.group(1).strip()
            answer = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()
        else:
            answer = content

    # Fall 3: DeepSeek reasoning_content Feld
    if not thinking and hasattr(response, "additional_kwargs"):
        thinking = response.additional_kwargs.get("reasoning_content", "")

    return thinking, answer


# ============================================================================
# LANGSMITH TRACE UTILITIES
# ============================================================================

def show_trace(project_name: str, limit: int = 5, show_steps: bool = False, days: int = 7,
               steps_for: str | None = None) -> None:
    """
    Zeigt die letzten LangSmith-Runs eines Projekts als formatierte Tabelle.
    Wartet vor der Abfrage auf ausstehende Uploads des lokalen LangChain-Tracers.

    Mit show_steps=True werden die Child-Runs (Tool-Calls, LLM-Calls) des letzten
    Runs aufgelistet — nützlich zur Analyse von Agenten-Verhalten:

    Wichtige Trace-Patterns:
        - Unexpected Tool Calls: Agent ruft Tools auf, die für die Aufgabe nicht
          sinnvoll sind (z.B. grep-Calls bei reinen Wissensfragen)
        - Retry-Loops: Wiederholte Tool-Calls mit gleichen Args nach Fehler
        - Over-Planning: Viele write_todos-Steps, wenig tatsächliche Arbeit
        - Missing Tool Use: Agent antwortet ohne Tools trotz verfügbarer Tools
        - Hohe Child-Run-Anzahl: Deutet auf interne Loops oder Middleware hin

    Parameter:
    ----------
    project_name : str
        Name des LangSmith-Projekts (identisch zu LANGSMITH_PROJECT)
    limit : int, optional
        Anzahl der anzuzeigenden Runs (Standard: 5)
    show_steps : bool, optional
        Wenn True, werden die Child-Runs (Tool-Calls, LLM-Calls) des letzten
        Runs aufgelistet — ideal für Pattern-Analyse (Standard: False)
    days : int, optional
        Zeitfenster in Tagen, in dem nach Runs gesucht wird (Standard: 7).
        Die LangSmith-Abfrage begrenzt sonst auf die letzten 24 Stunden.
    steps_for : str, optional
        Run-Name, dessen Child-Runs die Step-Tabelle zeigt. Ohne Angabe gilt der
        jüngste Run. Nützlich, wenn ein Notebook mehrere Referenzläufe erfasst und
        der interessante Pfad nicht der letzte ist. Der Name muss unter den `limit`
        geladenen Runs vorkommen, sonst erscheint ein Hinweis statt der Tabelle.

    Hinweis:
    --------
    Nutzt ``client.runs.query()`` (langsmith >= 0.10.15). Der alte Aufruf
    ``list_runs()`` (POST /runs/query) wird am 15.02.2027 abgeschaltet.

    Beispiel:
    ---------
    >>> from genai_lib.utilities import show_trace
    >>> show_trace("m50_deepagents_harness", limit=3)
    >>> show_trace("m50_deepagents_harness", show_steps=True)
    """
    try:
        from langsmith import Client
    except ImportError:
        mprint("> ❌ `langsmith` nicht installiert: `pip install langsmith`")
        return

    import asyncio
    from collections import defaultdict
    from concurrent.futures import ThreadPoolExecutor
    from datetime import datetime, timedelta, timezone

    felder = ["ID", "NAME", "RUN_TYPE", "STATUS", "START_TIME", "END_TIME", "TRACE_ID", "PARENT_RUN_IDS"]

    async def abfragen():
        # client.runs.query() ist async und liefert nur die mit selects angeforderten Felder
        client = Client()
        projekt = await client.aread_project(project_name=project_name)
        seit = datetime.now(timezone.utc) - timedelta(days=days)

        async def laden(max_anzahl=None, **filter_args):
            ergebnis = []
            async for run in client.runs.query(
                project_ids=[str(projekt.id)], min_start_time=seit, selects=felder, **filter_args
            ):
                ergebnis.append(run)
                if max_anzahl and len(ergebnis) >= max_anzahl:
                    break
            return ergebnis

        wurzeln = await laden(limit, is_root=True, run_type="CHAIN", page_size=limit)
        # Alle Runs einer Trace in einer Abfrage; direkte Kinder ergeben sich aus parent_run_ids[-1]
        traces = [await laden(trace_id=w.trace_id) for w in wurzeln]
        return wurzeln, traces

    try:
        from langchain_core.tracers.langchain import wait_for_all_tracers
    except ImportError:
        pass  # Die Trace-Anzeige funktioniert auch mit LangSmith allein.
    else:
        try:
            wait_for_all_tracers()
        except Exception as exc:
            mprint(f"> ⚠️ Lokale Trace-Daten konnten nicht vollständig übertragen werden: `{exc}`. "
                   "Die Tabelle zeigt den verfügbaren Stand.")

    try:
        # Eigener Thread, weil Colab/Jupyter bereits einen laufenden Event-Loop hat
        with ThreadPoolExecutor(max_workers=1) as pool:
            runs, traces = pool.submit(lambda: asyncio.run(abfragen())).result()
    except Exception as e:
        mprint(f"> ❌ LangSmith-Verbindung fehlgeschlagen (benötigt `langsmith>=0.10.15`): `{e}`")
        return

    if not runs:
        mprint(f"> Keine Runs gefunden für Projekt `{project_name}` (letzte {days} Tage)")
        return

    def start_zeit(run):
        return run.start_time.timestamp() if run.start_time else 0.0

    def dauer_text(run):
        if run.end_time and run.start_time:
            return f"{(run.end_time - run.start_time).total_seconds():.1f}s"
        return "—"

    def status_text(run):
        return (run.status or "").lower()

    kinder_von = defaultdict(list)
    for trace in traces:
        for run in trace:
            if run.parent_run_ids:
                kinder_von[run.parent_run_ids[-1]].append(run)
    for kinder in kinder_von.values():
        kinder.sort(key=start_zeit)  # chronologisch

    runs.sort(key=start_zeit, reverse=True)

    # Haupttabelle
    zeilen = [
        f"## LangSmith Trace — `{project_name}`", "",
        "| Run | Status | Dauer | Child-Runs |",
        "|-----|--------|-------|------------|",
    ]
    for run in runs:
        status = status_text(run)
        icon = "✅" if status == "success" else ("⏳" if status == "pending" else "❌")
        zeilen.append(
            f"| `{run.name or '—'}` | {icon} {status} | {dauer_text(run)} | {len(kinder_von[run.id])} |"
        )

    mprint("\n".join(zeilen))
    if any(status_text(run) == "pending" for run in runs):
        mprint("> ⏳ Mindestens ein Lauf ist noch nicht abgeschlossen (`pending`). "
               "Diese Zelle später erneut ausführen.")

    # Step-Analyse des letzten Runs
    if show_steps:
        if steps_for:
            passend = [run for run in runs if (run.name or "") == steps_for]
            if not passend:
                mprint(f"> Run `{steps_for}` ist nicht unter den {len(runs)} geladenen Runs: "
                       "`limit` erhöhen oder den Namen prüfen.")
                return
            last_run = passend[0]
        else:
            last_run = runs[0]
        children = kinder_von[last_run.id]

        if not children:
            mprint("> Keine Child-Runs gefunden.")
            return

        step_zeilen = [
            f"\n### Steps — {'Run' if steps_for else 'letzter Run'}: `{last_run.name or '—'}`", "",
            "| # | Typ | Name | Status | Dauer |",
            "|---|-----|------|--------|-------|",
        ]
        for i, child in enumerate(children, 1):
            status = status_text(child)
            icon = "✅" if status == "success" else ("⏳" if status == "pending" else "❌")
            step_zeilen.append(
                f"| {i} | `{(child.run_type or '').lower()}` | `{child.name}` | {icon} | {dauer_text(child)} |"
            )
            # Bei tool-Nodes: eine Ebene tiefer für individuelle Tool-Namen
            if child.name == "tools":
                for tool_run in kinder_von[child.id]:
                    tool_icon = "✅" if status_text(tool_run) == "success" else "❌"
                    step_zeilen.append(
                        f"| ↳ | `{(tool_run.run_type or '').lower()}` | `{tool_run.name}` | {tool_icon} | {dauer_text(tool_run)} |"
                    )

        mprint("\n".join(step_zeilen))



# ============================================================================
# PROMPT TEMPLATE LOADER
# ============================================================================

def _convert_github_tree_to_raw(url):
    """
    Wandelt einen GitHub-Tree- oder Blob-Link in einen Raw-Link um.

    Beispiele:
        Input:
            https://github.com/user/repo/tree/main/path/to/file.py
            https://github.com/user/repo/blob/main/path/to/file.py
        Output:
            https://raw.githubusercontent.com/user/repo/main/path/to/file.py

    Wird intern von load_prompt verwendet, um GitHub-Links
    automatisch in ladbare Raw-Datei-URLs umzuwandeln.
    """
    if "github.com" in url:
        if "/tree/" in url:
            return url.replace("github.com", "raw.githubusercontent.com").replace("/tree/", "/")
        elif "/blob/" in url:
            return url.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
    return url


def _parse_md_prompt(content):
    """
    Parst eine Markdown-Prompt-Datei und extrahiert die Messages.

    Erwartetes Format:
        ---
        name: template_name
        description: Beschreibung
        variables: [var1, var2]
        ---

        ## system

        System-Prompt-Text mit {var1} Platzhaltern...

        ## human

        Human-Prompt-Text mit {var2} Platzhaltern...

    Args:
        content (str): Inhalt der Markdown-Datei

    Returns:
        list[tuple]: Liste von (role, content) Tuples für ChatPromptTemplate
    """
    # Frontmatter entfernen (optional)
    body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', content, count=1, flags=re.DOTALL)

    # Messages anhand von ## Headings splitten
    sections = re.split(r'^##\s+', body, flags=re.MULTILINE)

    messages = []
    for section in sections:
        section = section.strip()
        if not section:
            continue

        # Erste Zeile = Rollenname, Rest = Inhalt
        lines = section.split('\n', 1)
        role = lines[0].strip().lower()

        # Optionales Nummern-Präfix tolerieren: "1 system" → "system", "2 human" → "human"
        role = re.sub(r'^\d+\s+', '', role)

        if role not in ('system', 'human', 'ai', 'assistant'):
            continue

        # 'assistant' → 'ai' für LangChain Kompatibilität
        if role == 'assistant':
            role = 'ai'

        msg_content = lines[1].strip() if len(lines) > 1 else ''
        messages.append((role, msg_content))

    if not messages:
        raise KeyError("Markdown prompt file must contain at least one ## system or ## human section.")

    return messages


def load_prompt(path, mode="T"):
    """
    Lädt ein Markdown-Prompt-Template als ChatPromptTemplate oder String.

    Erwartetes Format: Markdown (.md) mit optionalem YAML-Frontmatter und ## Headings.

    Beispiel:
        ---
        name: text_zusammenfassung
        description: Erstellt prägnante Textzusammenfassungen
        variables: [text]
        ---

        ## system

        Du bist ein Experte für Textzusammenfassungen.

        ## human

        Bitte fasse folgenden Text zusammen: {text}

    Unterstützt:
      - lokale Pfade (z. B. '05_prompt/mXX_sql_prompt.md')
      - GitHub-Tree-Links (automatische Umwandlung in Raw-Link)
      - GitHub-Blob-Links (automatische Umwandlung in Raw-Link)
      - direkte Raw-Links

    Args:
        path (str): Pfad zur .md-Datei (lokal oder URL)
        mode (str): "T" für ChatPromptTemplate (default), "S" für String
                    Bei "S" wird der Inhalt als reinen String zurückgegeben. Ein vorhandenes
                    YAML-Frontmatter wird dabei automatisch entfernt und das Ergebnis bereinigt (strip).

    Returns:
        ChatPromptTemplate (mode="T") oder str (mode="S")

    Raises:
        ValueError: Wenn die Datei keine .md-Datei ist oder mode ungültig
        KeyError: Wenn bei mode="T" keine gültigen Message-Sections vorhanden sind
    """
    if mode not in ("T", "S"):
        raise ValueError(f"mode must be 'T' or 'S', got '{mode}'.")

    if not path.rstrip('/').endswith('.md'):
        raise ValueError("Only .md prompt files are supported.")

    # GitHub-Tree-URL automatisch umwandeln
    url = _convert_github_tree_to_raw(path)

    # Inhalt laden (URL oder lokale Datei)
    if url.startswith("http"):
        response = requests.get(url)
        response.raise_for_status()
        content = response.text
    else:
        with open(url, 'r', encoding='utf-8') as f:
            content = f.read()

    # String-Modus: Inhalt ohne Frontmatter zurückgeben
    if mode == "S":
        return re.sub(r'^---\s*\n.*?\n---\s*\n', '', content, count=1, flags=re.DOTALL).strip()

    # Template-Modus: ChatPromptTemplate erzeugen
    messages = _parse_md_prompt(content)
    return ChatPromptTemplate(messages)


# Abwärtskompatibilität
load_chat_prompt_template = load_prompt


# ============================================================================
# PROJEKTSTECKBRIEF
# ============================================================================

PROJECT_FACTS_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/main/"
    "02_daten/05_sonstiges/projekt_kompass_steckbrief.md"
)


def _split_md_sections(content):
    """Zerlegt Markdown an ##-Überschriften in ein Dict Überschrift → Abschnittstext."""
    sections = {}
    for part in re.split(r"^##\s+", content, flags=re.MULTILINE)[1:]:
        heading = part.split("\n", 1)[0].strip()
        sections[heading] = ("## " + part).rstrip()
    return sections


def _parse_md_table(text):
    """Liest die erste Markdown-Tabelle eines Abschnitts als Liste von Dicts."""
    rows = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            rows.append(line.strip())
        elif rows:
            break
    if len(rows) < 3:
        return []

    def cells(line):
        """Zerlegt eine Tabellenzeile in bereinigte Zellen."""
        return [cell.strip() for cell in line.strip("|").split("|")]

    header = [name.lower().replace(" ", "_") for name in cells(rows[0])]
    return [dict(zip(header, cells(line))) for line in rows[2:]]


def load_project_facts(section=None, as_dict=False, path=None):
    """
    Lädt den Projektsteckbrief Kompass aus dem GitHub-Repository.

    Der Steckbrief ist ein vereinfachter Auszug aus dem PMO-Korpus für Module ohne
    Dokumentensuche. Er liegt außerhalb des RAG-Korpus unter
    02_daten/05_sonstiges/projekt_kompass_steckbrief.md.

    Args:
        section (str, optional): Abschnitt, z. B. "entscheidungen", "risiken",
            "offene punkte", "termine", "fundstellen". Groß- und Kleinschreibung
            egal; der Anfang der Überschrift genügt. Ohne Angabe: ganzer Steckbrief.
        as_dict (bool): Tabelle des Abschnitts als Daten statt als Text.
            Zweispaltige Tabellen (Projekt, Beteiligte, Fundstellen) ergeben ein
            Dict erste Spalte → zweite Spalte, alle anderen eine Liste von Dicts
            mit kleingeschriebenen Spaltennamen (z. B. "id", "status", "quelle").
        path (str, optional): Lokaler Pfad statt GitHub, z. B. für Tests.

    Returns:
        str, dict oder list[dict]

    Raises:
        ValueError: Abschnitt nicht eindeutig gefunden oder as_dict ohne section

    Beispiel:
        >>> kontext = load_project_facts()
        >>> fundstellen = load_project_facts("fundstellen", as_dict=True)
        >>> risks = {r["id"]: r["thema"] for r in load_project_facts("risiken", as_dict=True)}
    """
    if path is None:
        response = requests.get(PROJECT_FACTS_URL, timeout=30)
        response.raise_for_status()
        content = response.text
    else:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

    if section is None:
        if as_dict:
            raise ValueError("as_dict=True braucht einen Abschnitt (section).")
        return content.strip()

    sections = _split_md_sections(content)
    key = section.strip().lower()
    matches = [heading for heading in sections if heading.lower().startswith(key)]
    if len(matches) != 1:
        raise ValueError(
            f"Abschnitt {section!r} nicht eindeutig gefunden. Verfügbar: {', '.join(sections)}"
        )
    text = sections[matches[0]]
    if not as_dict:
        return text

    records = _parse_md_table(text)
    if records and len(records[0]) == 2:
        first, second = list(records[0])
        return {record[first]: record[second] for record in records}
    return records


# ============================================================================
# GEMEINSAMES EVAL-SET
# ============================================================================

EVAL_CASES_URL = (
    "https://raw.githubusercontent.com/ralf-42/Agenten/main/"
    "02_daten/05_sonstiges/eval_pmo.json"
)


def load_eval_cases(ids=None, path=None):
    """
    Lädt Testfälle aus dem gemeinsamen Eval-Set eval_pmo.json im GitHub-Repository.

    Jeder Fall enthält id, set (main/edge), typ, frage, erwartete_antwort_kurz,
    erwartete_quellen, erwartete_begriffe und ablehnung_erwartet; optional
    verbotene_quellen, beispielantwort und erwartetes_urteil. Ein Eintrag in
    erwartete_quellen oder erwartete_begriffe ist ein Wert oder eine Liste
    gleichwertiger Alternativen.

    Args:
        ids (list[str], optional): Fall-IDs in der gewünschten Reihenfolge.
            Ohne Angabe: alle Fälle.
        path (str, optional): Lokaler Pfad statt GitHub, z. B. für Tests.

    Returns:
        list[dict]: die ausgewählten Fälle

    Raises:
        ValueError: Eine angefragte ID fehlt im Eval-Set.

    Beispiel:
        >>> test_cases = load_eval_cases(['q46', 'q47', 'e24'])
    """
    if path is None:
        response = requests.get(EVAL_CASES_URL, timeout=30)
        response.raise_for_status()
        cases = response.json()
    else:
        with open(path, "r", encoding="utf-8") as f:
            cases = json.load(f)

    if ids is None:
        return cases
    by_id = {case["id"]: case for case in cases}
    missing = [case_id for case_id in ids if case_id not in by_id]
    if missing:
        raise ValueError(f"Fall-IDs nicht im Eval-Set: {', '.join(missing)}")
    return [by_id[case_id] for case_id in ids]


# ============================================================================
# GITHUB REPOSITORY UTILITIES
# ============================================================================

def copy_from_github(
    source: str,
    target: str,
    mask: str = "*",
    token: str = None,
    recursive: bool = True,
    branch: str = None,
    dry_run: bool = False,
) -> list:
    """
    Kopiert Dateien aus einem GitHub-Repository (oder Unterverzeichnis) in ein lokales Verzeichnis.

    Parameter:
    ----------
    source : str
        GitHub-Pfad im Format "owner/repo" oder "owner/repo/pfad/unterordner".
        Alternativ: vollständige GitHub-URL (https://github.com/owner/repo/...).
    target : str
        Lokales Zielverzeichnis. Wird bei Bedarf erstellt.
    mask : str
        Dateimaske (Glob-Muster), z. B. "*.ipynb", "*.py", "data_*.csv".
        Default: "*" (alle Dateien).
    token : str | None
        Persönlicher GitHub-Token (optional). Erhöht das Rate-Limit und ermöglicht
        Zugriff auf private Repositories.
        Alternativ: Umgebungsvariable GITHUB_TOKEN setzen.
    recursive : bool
        True  → Unterordner rekursiv einschließen (Default).
        False → nur die oberste Ebene des source-Pfades.
    branch : str | None
        Branch-Name (z. B. "main", "master"). Wird automatisch ermittelt, wenn None.
    dry_run : bool
        True → zeigt nur an, was kopiert würde, ohne Dateien zu schreiben.

    Returns:
    --------
    list[str]
        Liste der kopierten (oder bei dry_run: gefundenen) Dateipfade.

    Beispiel:
    ---------
    >>> from genai_lib.utilities import copy_from_github
    >>>
    >>> # Alle Notebooks aus dem Root eines Repos
    >>> copy_from_github("ralf-42/Agenten", "./lokal", mask="*.ipynb")
    >>>
    >>> # Nur ein Unterverzeichnis, alle Dateien
    >>> copy_from_github("ralf-42/Agenten/04_modul", "./module")
    >>>
    >>> # Vorschau ohne Dateien zu kopieren
    >>> copy_from_github("ralf-42/Agenten", "./ziel", dry_run=True)
    """
    # Token aus Umgebungsvariable, falls nicht übergeben
    if token is None:
        token = os.environ.get("GITHUB_TOKEN")

    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    owner, repo, repo_path = _gh_parse_source(source)

    if branch is None:
        branch = _gh_get_default_branch(owner, repo, headers)

    target_path = Path(target)
    copied = []

    _gh_process_directory(
        owner=owner,
        repo=repo,
        repo_path=repo_path,
        branch=branch,
        headers=headers,
        target_root=target_path,
        repo_root=repo_path,
        mask=mask,
        recursive=recursive,
        dry_run=dry_run,
        copied=copied,
    )

    print(f"\n{'[DRY RUN] ' if dry_run else ''}Ergebnis: {len(copied)} Datei(en) "
          f"{'gefunden' if dry_run else 'kopiert'} → {target}")
    return copied


def _gh_parse_source(source: str):
    """Zerlegt einen GitHub-Source-Pfad in (owner, repo, pfad)."""
    if source.startswith("https://github.com/"):
        source = source.replace("https://github.com/", "")
    if source.startswith("github.com/"):
        source = source.replace("github.com/", "")
    source = source.rstrip("/")
    parts = source.split("/")
    if len(parts) < 2:
        raise ValueError(
            f"Ungültiger source-Pfad: '{source}'. Erwartet: 'owner/repo' oder 'owner/repo/pfad'"
        )
    return parts[0], parts[1], "/".join(parts[2:])


def _gh_get_default_branch(owner: str, repo: str, headers: dict) -> str:
    """Ermittelt den Standard-Branch des Repositories über die GitHub API."""
    r = requests.get(
        f"https://api.github.com/repos/{owner}/{repo}",
        headers=headers,
        timeout=15,
    )
    r.raise_for_status()
    return r.json().get("default_branch", "main")


def _gh_process_directory(
    owner, repo, repo_path, branch, headers,
    target_root, repo_root, mask, recursive, dry_run, copied,
):
    """Liest ein Verzeichnis über die GitHub Contents API und verarbeitet Einträge."""
    r = requests.get(
        f"https://api.github.com/repos/{owner}/{repo}/contents/{repo_path}",
        headers=headers,
        params={"ref": branch},
        timeout=15,
    )
    if r.status_code == 404:
        raise FileNotFoundError(
            f"Pfad '{repo_path}' im Repository '{owner}/{repo}' (Branch: {branch}) nicht gefunden."
        )
    r.raise_for_status()
    entries = r.json()
    if not isinstance(entries, list):
        raise ValueError(f"Erwartet ein Verzeichnis, aber '{repo_path}' ist eine Datei.")

    for entry in entries:
        if entry["type"] == "file":
            if fnmatch.fnmatch(entry["name"], mask):
                _gh_download_file(entry, repo_root, target_root, dry_run, copied)
        elif entry["type"] == "dir" and recursive:
            _gh_process_directory(
                owner=owner, repo=repo, repo_path=entry["path"],
                branch=branch, headers=headers,
                target_root=target_root, repo_root=repo_root,
                mask=mask, recursive=recursive,
                dry_run=dry_run, copied=copied,
            )


def _gh_download_file(entry, repo_root, target_root, dry_run, copied):
    """Lädt eine einzelne Datei aus GitHub herunter und speichert sie lokal."""
    full_path = entry["path"]
    rel_path = full_path[len(repo_root):].lstrip("/") if repo_root else full_path
    local_path = Path(target_root) / rel_path

    label = "[DRY RUN] Gefunden" if dry_run else "Kopiere"
    print(f"  {label}: {full_path} → {local_path}")

    if not dry_run:
        local_path.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(entry["download_url"], timeout=30)
        r.raise_for_status()
        local_path.write_bytes(r.content)

    copied.append(str(local_path))


# ============================================================================
# BEISPIEL-VERWENDUNG
# ============================================================================

if __name__ == "__main__":
    # API-Keys setzen (mit globalen Variablen)
    # setup_api_keys([
    #     "OPENAI_API_KEY",
    #     "HF_TOKEN",
    #     "ANTHROPIC_API_KEY"
    # ])

    # Jetzt können die Keys sowohl als Umgebungsvariable als auch als globale Variable verwendet werden:
    # print(OPENAI_API_KEY)  # Globale Variable
    # print(os.environ["OPENAI_API_KEY"])  # Umgebungsvariable

    # Ohne globale Variablen (nur Umgebungsvariablen):
    # setup_api_keys(["ANOTHER_KEY"], create_globals=False)

    print("✅ utilities.py geladen")
