"""Slide sequence — day 5 morning (09:00-12:15): CCSET16 deployment, then the mini-project sprint (PRACTICE-23, PRACTICE-24, PRACTICE-25).

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
Production tracker: docs/plans/2026-11-20-014-production-days5-6.md.
"""
import blocks

BLOCKS_DEPLOYMENT = [
    # 09:00 — Agenda, laptops closed (5 min) (NG, j34g « d56=A »)
    blocks.bck_gensem_today_project,
    blocks.bck_project_update_day5,
    blocks.bck_project_update_day5_manual,  # its whole terminal path (split, NG 2026-12-09)  # kit + GSE-One (kit pin) in each project, one block (NG, board d56a, 2026-12-09)
    # 09:05 — CCSET16 Deployment (theory 20 min)
    blocks.bck_deploy_title,
    blocks.bck_deploy_code_to_service,
    blocks.bck_deploy_container_image,
    blocks.bck_deploy_container_python,  # the Python stack's Dockerfile (NG, 2026-12-10)
    blocks.bck_deploy_server,
    blocks.bck_deploy_configuration,
    blocks.bck_deploy_logs,
    blocks.bck_deploy_rollback,
    # 09:25 — CCSET16 How GSE-One solves it + course set-up (10 min)
    blocks.bck_gse_solution_deployment,
    # 09:35 — the sprint session opens: opener, resume (10 min)
    # Chapter « Your Mini-Project » (NG, 2026-12-09: « Deployment » stops at the GSE-One solution slide)
    blocks.bck_project_chapter_title,
    # the path from the state of day 4 to the first sprint; every slide has its step 0 (NG, board d56b, 2026-12-09)
    blocks.bck_gensem_tryit_sprint,  # session opener (NG, j34g « d56=A »)
    blocks.bck_project_day5_path,  # information: who, preconditions (step 0)
    blocks.bck_project_day5_path_order,  # information: the slides in order (split, NG 2026-12-09)
    blocks.bck_project_commands_file,  # every command in order, one Markdown file to download (NG, 2026-12-09)
    blocks.bck_project_check_project,  # daily gate: tutor update + tutor check until « All OK. » (NG, 2026-12-10)
    blocks.bck_project_invite_trainer,  # the CalcApp block: label + trainer invited, e-mail (NG, 2026-12-10, P1)
    blocks.bck_gensem_resume_project,  # /gse-resume, Full mode (late learners: Practice 22)
    blocks.bck_project_card_import,  # the card in the project (copied when missing)
    blocks.bck_project_card_ready,  # READY / NOT READY check (d56b « carte=test »)
    blocks.bck_project_card_finish,  # only after NOT READY
    blocks.bck_project_stack_choose,  # READY, new project: compare in opencode, decide (board d56a)
    blocks.bck_project_stack_start,
    blocks.bck_project_stack_start_manual,  # the whole terminal path (opencode first, NG 2026-12-09)
    blocks.bck_project_stack_existing,  # READY, existing project: keeps its technology
    blocks.bck_project_collect_assess,  # LC01 COLLECT > ASSESS before the first plan (d56b « collect=oui »)
    blocks.bck_project_sprint_loop,  # information: how each sprint runs (d56b « info=apres »)
    blocks.bck_project_sprint_rule,  # 3 points, open each sprint; advisor tickets (NG, 2026-12-09)
    blocks.bck_project_sprint_close,  # deliver, push, next sprint (split, NG 2026-12-09)
    # the first sprint (PRACTICE-23); requirements on two models = optional appendix
    blocks.bck_gensem_sheet_sprint_steps,
    blocks.bck_gensem_sheet_sprint_steps2,  # steps 4-7 (split, 2026-12-04)
    blocks.bck_gensem_sheet_sprint_check,
    # 10:45 — Break (15 min)
    # 11:00 — Sprints at each learner's pace (PRACTICE-23); deployment = optional appendix (sequence_appendix.py)
    # 12:15 — Lunch
]
