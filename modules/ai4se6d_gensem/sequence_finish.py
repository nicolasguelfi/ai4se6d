"""Slide sequence — day 6 morning (09:00-12:45): finish the sprint (README = its last task, from 11:00),
deliver, tag demo and freeze (PRACTICE-26), audit (PRACTICE-27).

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_FINISH = [
    # 09:00 — Agenda, laptops closed (2 min); the session opens: opener, resume (13 min) (NG, j34g « d56=A »)
    blocks.bck_gensem_today_finish,
    blocks.bck_gensem_tryit_sprint_finish,  # session opener (NG, j34g « d56=A »)
    blocks.bck_project_resume_sprint,  # tutor update, /gse-resume (NG, j34g « d56=A »)
    # 09:15 — Short sprints (PRACTICE-23): /gse-plan --strategic with the advisor tickets, then the sprints (75 min, break 10:30, 45 min)
    blocks.bck_project_finish_line,
    # 11:00 — the last task of the sprint: empty shells, README project card (PRACTICE-26, step 1)
    blocks.bck_project_readme_card,
    # 11:30 — PRACTICE-26 Deliver, tag demo (11:30), then freeze = demo rehearsal (12:00) (45 min)
    blocks.bck_gensem_tryit_deliver_freeze,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_sheet_deliver_freeze_steps,
    blocks.bck_gensem_sheet_deliver_freeze_check,
    # 12:15 — PRACTICE-27 Audit your project: cycle CCSET03 applied (30 min)
    blocks.bck_gensem_tryit_project_audit,  # session opener (NG, j34g « d56=A »)
    blocks.bck_ethics_recall,
    blocks.bck_gensem_sheet_project_audit_steps,
    blocks.bck_ethics_readme_section,
    blocks.bck_gensem_sheet_project_audit_check,
    # 12:45 — Lunch
]
