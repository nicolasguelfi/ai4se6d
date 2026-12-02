"""Slide sequence — day 4 morning (09:00-12:15): CCSET12 in practice (E14), CCSET13 measuring quality (E15).

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_QUALITY = [
    # 09:00 — Agenda, laptops closed (2 min); then the E14 session opens: /gse-resume and the quality kit (13 min)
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
    # 09:15 — E14 session goes on: recall + commands (10 min), E14 (80 min, break, 30 min), debrief (15 min)
    blocks.bck_gensem_tryit_testing,  # session opener, first slide after the agenda (NG, j34f « openers=A », j34g « j4am=A »)
    blocks.bck_gensem_t2_cmd_pause_resume,  # /gse-resume, inside the session (NG, j34g « j4am=A »)
    blocks.bck_gensem_quality_kit,  # inside the session (NG, j34g « j4am=A »)
    # bck_gensem_command_form removed: the slides now write /gse-… only (NG, j34d « forme=A », 2026-11-29)
    blocks.bck_gensem_t6_cmd_tests,
    blocks.bck_gensem_t6_cmd_produce,
    # GSE-One in git, commit graphs like day 2 (NG « OK série GSE », 2026-11-27): S0-S3 with /gse:produce
    blocks.bck_gse_git_changes,
    blocks.bck_gse_git_sprint_open,
    blocks.bck_gse_git_one_task,
    blocks.bck_gse_git_parallel,
    blocks.bck_gensem_t6_cmd_review,
    blocks.bck_gse_git_review_fix,  # S4 — with /gse:review
    blocks.bck_gensem_sheet_testing_steps,
    blocks.bck_gensem_sheet_testing_check,
    # 11:45 — CCSET13 Measuring quality (theory 10 + solution 3 + E15 12 + debrief 5)
    blocks.bck_quality_title,
    blocks.bck_quality_signals,
    blocks.bck_quality_coverage_limits,
    blocks.bck_quality_continuous_integration,
    blocks.bck_quality_green_tests_red_build,  # real case: CI red at build, tests and review green (finding 6)
    blocks.bck_gse_solution_quality,
    blocks.bck_gensem_tryit_quality,  # session opener (NG, j34d « pratique=A »)
    blocks.bck_gensem_sheet_quality_steps,
    blocks.bck_gensem_sheet_quality_check,
]
