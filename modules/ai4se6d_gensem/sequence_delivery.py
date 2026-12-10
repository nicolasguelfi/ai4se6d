"""Slide sequence — day 4 afternoon (13:15-17:00): CCSET14 delivery and capitalisation (PRACTICE-20), CCSET15 framing a project (PRACTICE-21, PRACTICE-22)."""
import blocks

BLOCKS_DELIVERY = [
    # 13:15 — CCSET14 (theory 9 + solution 3 + capitalisation 3, j34f « d4=A »), PRACTICE-20 (60 min), debrief (15 min)
    blocks.bck_delivery_title,
    blocks.bck_delivery_merge_strategies,
    # GSE-One in git, S5-S8 — /gse:deliver and the quick path (NG « OK série GSE », 2026-11-27)
    blocks.bck_gse_git_deliver_tasks,
    blocks.bck_gse_git_deliver_main,
    blocks.bck_gse_git_cleanup,
    blocks.bck_gse_git_quick,
    blocks.bck_delivery_release,
    blocks.bck_delivery_maintenance,
    blocks.bck_delivery_retrospective,
    blocks.bck_gse_solution_delivery,
    blocks.bck_gensem_capitalise,  # April compound, integrate, health (NG, j34e « compound=A »)
    blocks.bck_gensem_tryit_delivery,  # session opener (NG, j34d « pratique=A »)
    blocks.bck_gensem_sheet_delivery_steps,
    blocks.bck_gensem_sheet_delivery_steps2,
    blocks.bck_gensem_sheet_delivery_steps3,  # three slides: larger text (NG, 2026-12-02)
    blocks.bck_gensem_sheet_delivery_further,  # Going further on its own slide (NG via WATCH, 2026-12-03)
    blocks.bck_gensem_sheet_delivery_check,
    blocks.bck_practice20_remember,  # lessons after the end (NG, j34w)
    # 14:45 — Break (15 min)
    # 15:00 — CCSET15 Framing a project (theory 15 + solution 5), PRACTICE-21 (25 min), PRACTICE-22 (45 min)
    blocks.bck_framing_title,
    blocks.bck_framing_challenge,
    blocks.bck_framing_scope,
    blocks.bck_framing_rules,
    blocks.bck_framing_ideas,
    blocks.bck_gse_solution_framing,
    blocks.bck_gensem_tryit_project_card,  # session opener
    blocks.bck_gse_update_v0937,  # update the kit (card template) and GSE-One v0.93.7 in CalcApp (NG via ss2, 2026-12-04)
    blocks.bck_gensem_sheet_project_card_steps,
    blocks.bck_gensem_sheet_project_card_steps2,
    blocks.bck_gensem_sheet_project_card_steps3,  # steps 4-5: rule check, decide (NG via ss2, 2026-12-04)
    blocks.bck_gensem_sheet_project_card_check,
    blocks.bck_practice21_remember,  # lessons after the end (NG, j34w)
    blocks.bck_project_advisor,  # the trainer as advisor, before the repository is created (NG, j34j « explain=A »)
    blocks.bck_gensem_tryit_project_start,  # session opener
    blocks.bck_gensem_sheet_project_start_steps,
    blocks.bck_gensem_sheet_project_start_steps1b,  # step 2 alone: step 1 grew with the existing-project case (NG, 2026-12-10)
    blocks.bck_gensem_sheet_project_start_steps2,  # PRACTICE-22, three slides (NG, j34c « e18=couper », then 2026-12-02)
    blocks.bck_gensem_sheet_project_start_steps3,
    blocks.bck_gensem_sheet_project_start_check,
    blocks.bck_practice22_remember,  # lessons after the end (NG, j34w)
    # 16:30 — Push both repositories, debrief, quiz
    blocks.bck_gensem_practice_quiz,
    blocks.bck_gensem_practice_quiz_answers,
]
