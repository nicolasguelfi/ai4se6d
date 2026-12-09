"""Slide sequence — day 5 morning (09:00-12:15): CCSET16 deployment, then the mini-project sprint (PRACTICE-23, PRACTICE-24, PRACTICE-25).

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
Production tracker: docs/plans/2026-11-20-014-production-days5-6.md.
"""
import blocks

BLOCKS_DEPLOYMENT = [
    # 09:00 — Agenda, laptops closed (5 min) (NG, j34g « d56=A »)
    blocks.bck_gensem_today_project,
    blocks.bck_project_update_day5,  # kit + GSE-One (kit pin) in each project, one block (NG, board d56a, 2026-12-09)
    # 09:05 — CCSET16 Deployment (theory 20 min)
    blocks.bck_deploy_title,
    blocks.bck_deploy_code_to_service,
    blocks.bck_deploy_container_image,
    blocks.bck_deploy_server,
    blocks.bck_deploy_configuration,
    blocks.bck_deploy_logs,
    blocks.bck_deploy_rollback,
    # 09:25 — CCSET16 How GSE-One solves it + course set-up (10 min)
    blocks.bck_gse_solution_deployment,
    # 09:35 — the sprint session opens: opener, resume (10 min)
    blocks.bck_project_sprint_loop,
    blocks.bck_project_sprint_rule,  # 3 points, deliver, push; advisor tickets (NG, 2026-12-09)
    blocks.bck_gensem_tryit_sprint,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_resume_project,  # moved from 09:00 into the session (NG, j34g « d56=A »)
    # 09:45 — the stack: compare in opencode, install, tests green (15 min) (NG, board d56a, 2026-12-09)
    blocks.bck_project_stack_choose,
    blocks.bck_project_stack_start,
    blocks.bck_project_stack_start_manual,  # the whole terminal path (opencode first, NG 2026-12-09)
    blocks.bck_project_stack_existing,  # existing projects keep their technology
    blocks.bck_project_commands_file,  # every command in order, one Markdown file to download (NG, 2026-12-09)
    # 09:45 — the plan, then the requirements on two models (PRACTICE-24) (60 min)
    blocks.bck_gensem_sheet_sprint_steps,
    blocks.bck_gensem_sheet_sprint_steps2,  # steps 4-7 (split, 2026-12-04)
    blocks.bck_gensem_sheet_sprint_check,
    blocks.bck_gensem_tryit_model_comparison,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_sheet_model_comparison_steps,
    blocks.bck_project_model_grid,
    blocks.bck_gensem_sheet_model_comparison_check,
    # 10:45 — Break (15 min)
    # 11:00 — Sprints at each learner's pace (PRACTICE-23); deployment = optional appendix (sequence_appendix.py)
    # 12:15 — Lunch
]
