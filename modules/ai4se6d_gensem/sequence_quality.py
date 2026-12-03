"""Slide sequence — day 4 morning (09:00-12:15): CCSET12 in practice (PRACTICE-16-18), CCSET13 measuring quality (PRACTICE-19).

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_QUALITY = [
    # 09:00 — Agenda, laptops closed (2 min); then the PRACTICE-16-18 session opens: /gse-resume and the quality kit (13 min)
    blocks.bck_gensem_today_practice,
    blocks.bck_gse_principles_title,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_principles_decide,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_principles_checked,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_principles_written,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_principles_budget,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_principles_adapts,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_agents_title,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_agents_specify,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_agents_check,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_title,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_start,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_build,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_finish,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_anytime_state,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    blocks.bck_gse_commands_anytime_more,  # GSE-One guide series, day 4 opening (NG via ss2, 2026-12-02)
    # 09:15 — PRACTICE-16-18 session goes on: recall + commands (10 min), PRACTICE-16-18 (80 min, break, 30 min), debrief (15 min)
    blocks.bck_gse_update_v0936,  # laptops open: GSE-One v0.93.6, learner and trainer actions (NG via ss2, 2026-12-03)
    blocks.bck_gse_update_v0936_install,  # part 2: install on a branch, merge, checks (ss2-ul-gse rehearsal, 2026-12-03)
    blocks.bck_gensem_t2_cmd_pause_resume,  # theory: /gse-pause + /gse-resume
    # PRACTICE-15 — Resume Your Work (NG, planche j34t « decoupe=A », 2026-12-02)
    blocks.bck_practice15_start,
    blocks.bck_gensem_quality_kit,  # /gse-resume, then the Actions tab
    blocks.bck_practice15_end,
    blocks.bck_practice15_remember,  # lessons after the end (NG, j34w)
    blocks.bck_gensem_t6_cmd_tests,  # theory for PRACTICE-16
    # PRACTICE-16 — Your Test Strategy (sheet « testing », steps 1-2)
    blocks.bck_gensem_tryit_testing,
    blocks.bck_gensem_sheet_testing_steps,
    blocks.bck_gensem_sheet_testing_strategy2,  # steps 3-4: discuss, then /gse-tests
    blocks.bck_practice16_end,
    blocks.bck_practice16_remember,  # lessons after the end (NG, j34w)
    # theory for PRACTICE-17: GSE-One in git, commit graphs like day 2 (NG « OK série GSE », 2026-11-27)
    blocks.bck_gensem_t6_cmd_produce,
    blocks.bck_gse_git_changes,
    blocks.bck_gse_git_sprint_open,
    blocks.bck_gse_git_one_task,
    blocks.bck_gse_git_parallel,
    blocks.bck_gse_git_parallel_steps,  # split from the graph slide (NG via WATCH, 2026-12-03)
    # PRACTICE-17 — Produce Your Tasks (sheet « testing », step 3)
    blocks.bck_practice17_start,
    blocks.bck_gensem_sheet_testing_produce,
    blocks.bck_practice17_end,
    blocks.bck_practice17_remember,  # lessons after the end (NG, j34w)
    # Break — then the theory for PRACTICE-18 (S4, /gse:review)
    blocks.bck_gensem_t6_cmd_review,
    blocks.bck_gse_git_review_fix,
    # PRACTICE-18 — Review Your Sprint (sheet « testing », steps 4-5, end = check)
    blocks.bck_practice18_start,
    blocks.bck_gensem_sheet_testing_review,
    blocks.bck_gensem_sheet_testing_check,
    blocks.bck_practice18_remember,  # lessons after the end (NG, j34w)
    # 11:45 — CCSET13 Measuring quality (theory 10 + solution 3 + PRACTICE-19 12 + debrief 5)
    blocks.bck_quality_title,
    blocks.bck_quality_signals,
    blocks.bck_quality_coverage_limits,
    blocks.bck_quality_continuous_integration,
    blocks.bck_quality_green_tests_red_build,  # real case: CI red at build, tests and review green (finding 6)
    blocks.bck_gse_solution_quality,
    blocks.bck_gensem_tryit_quality,  # session opener (NG, j34d « pratique=A »)
    blocks.bck_gensem_sheet_quality_steps,
    blocks.bck_gensem_sheet_quality_steps2,
    blocks.bck_gensem_sheet_quality_steps3,  # three slides: larger text (NG, 2026-12-02)
    blocks.bck_gensem_sheet_quality_check,
    blocks.bck_practice19_remember,  # lessons after the end (NG, j34w)
]
