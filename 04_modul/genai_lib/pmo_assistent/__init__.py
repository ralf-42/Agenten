# genai_lib.pmo_assistent — gemeinsame Bausteine des PMO-Assistenten
#
# Untermodule:
#   from genai_lib.pmo_assistent.evidence import validate_evidence, rejection_text, NO_CORPUS, NO_EVIDENCE
#   from genai_lib.pmo_assistent.schemas  import CitationResult, EvidenceResult, PMOBriefingResult, …
#   from genai_lib.pmo_assistent.state    import PMOCoreState, …, PMOFullState
#   from genai_lib.pmo_assistent.stand    import save_stand, load_stand
#   from genai_lib.pmo_assistent.report   import render_briefing, export_briefing
#   from genai_lib.pmo_assistent.tools    import days_until_appointment, format_task, report_risk_status, check_project_document
#
# evidence.py, state.py, stand.py, report.py und tools.py kommen ohne Zusatzpakete aus; schemas.py benötigt pydantic.
