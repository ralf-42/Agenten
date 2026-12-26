# pmo_assistent — Bausteine des durchgehenden Fallbeispiels PMO-Assistent
#
# Abhängigkeitsrichtung: pmo_assistent nutzt genai_lib (model_config, utilities),
# genai_lib importiert nie aus pmo_assistent.
#
# Untermodule:
#   from pmo_assistent.data             import load_project_risks, load_project_documents, load_eval_cases
#   from pmo_assistent.demo             import build_demo_scenario, collect_documents
#   from pmo_assistent.ui               import build_pmo_mockup, render_approval_html
#   from pmo_assistent.rag              import build_or_update_pmo_database, open_existing_pmo_database, read_pmo_table_as_markdown
#   from pmo_assistent.korpus_metadaten import build_document_metadata, derive_path_metadata
#   from pmo_assistent.evidence         import check_citations, build_rejection_answer, NO_CORPUS, NO_EVIDENCE
#   from pmo_assistent.schemas          import CitationResult, EvidenceResult, PMOBriefingResult, …
#   from pmo_assistent.state            import PMOCoreState, …, PMOFullState
#   from pmo_assistent.report           import render_briefing, export_approved_briefing
#   from pmo_assistent.tools            import days_until_appointment, format_task, report_risk_status, find_project_source
#
# Bewusst ohne Importe: Jedes Untermodul lädt nur seine eigenen Abhängigkeiten.
# evidence.py, state.py, report.py, tools.py und korpus_metadaten.py kommen ohne
# Zusatzpakete aus; schemas.py benötigt pydantic, data.py requests, rag.py die
# RAG-Pakete (Chroma, OpenAI-Embeddings). Nur ui.py benötigt Gradio.
