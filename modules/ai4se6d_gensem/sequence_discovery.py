"""Slide sequence — day 3 afternoon (13:30-17:00): first use of GSE-One, exercises E11-E13 (P1, P3, P5)."""
import blocks

BLOCKS_DISCOVERY = [
    blocks.bck_gensem_afternoon_title,
    # 13:30 — E11 Discover GSE-One: opening 20 min (incl. tutor, starter fix, push), exercise 40 min (13:50), debrief 5 (NG, j34g)
    blocks.bck_gensem_lifecycle_map,  # April lifecycle (NG, j34e « lifecycle=A »)
    blocks.bck_gensem_gse_guide,  # the plugin details are in the kit guide gse-guide.md (NG, 2026-12-02; issue #6)
    blocks.bck_gensem_modes_gps,  # April modes, GPS or map (NG, j34e « lifecycle=A »)
    blocks.bck_gensem_three_ways,  # April GSE-One vs VibeCoding, with day 2 (NG, j34e « vsvibe=A »)
    # PRACTICE-11 — Set Up CalcApp for GSE-One: the six phases (NG, planche j34t « decoupe=A », 2026-12-02)
    blocks.bck_practice11_start,
    blocks.bck_gensem_join_day3,  # Phase 1 — Install Your Toolchain (newcomers)
    blocks.bck_gensem_restart_v01,  # Phase 2 — Start From a Clean CalcApp (newcomers, clean restart)
    blocks.bck_gensem_starter_update,  # Phase 3 — Update Tutor and Starter (everyone)
    blocks.bck_gensem_push_calcapp,  # Phase 4 — Push CalcApp to GitHub (everyone)
    blocks.bck_gensem_install_calcapp,  # Phase 5 — Install GSE-One in CalcApp (everyone)
    blocks.bck_gensem_orientation_page,  # Phase 6 — Open Your Orientation Page (everyone)
    blocks.bck_practice11_end,
    blocks.bck_practice11_remember,  # lessons after the end (NG, j34w)
    # PRACTICE-12 — Discover GSE-One (start, sheet, end = check)
    blocks.bck_gensem_tryit_discover,
    blocks.bck_gensem_sheet_discover_steps,
    blocks.bck_gensem_sheet_discover_steps2,
    blocks.bck_gensem_sheet_discover_check,
    blocks.bck_practice12_remember,  # lessons after the end (NG, j34w)
    # theory for PRACTICE-13, before its start (NG, j34s « ordre=A »: no theory inside a session)
    blocks.bck_gensem_agile_to_gse,  # April agile bridge (NG, j34e « agile=A »)
    blocks.bck_gensem_gse_state,  # .gse/, /gse-status, /gse-backlog (NG, j34e « commands=A »)
    blocks.bck_gensem_plan_contract,  # April plan as a contract (NG, j34e « plan=A »)
    blocks.bck_gensem_t3_cmd_plan,
    # PRACTICE-13 — Plan the Sprint
    blocks.bck_gensem_tryit_plan,
    blocks.bck_gensem_sheet_plan_steps,
    blocks.bck_gensem_sheet_plan_steps2,
    blocks.bck_gensem_sheet_plan_check,
    blocks.bck_gensem_gate_coach,  # lesson after the end: real case, the coach flags rubber-stamping (finding 7)
    blocks.bck_practice13_remember,  # lessons after the end (NG, j34w)
    # Break (15 min) — then the theory for PRACTICE-14
    blocks.bck_gensem_reqs_design_preview,  # April /gse-reqs, /gse-design, /gse-preview (NG, j34e « reqs=A »)
    blocks.bck_gensem_requirement_example,  # April FR/NFR examples, CalcApp (NG, j34e « reqs=A »)
    # PRACTICE-14 — Requirements and Design
    blocks.bck_gensem_tryit_requirements,
    blocks.bck_gensem_sheet_requirements_steps,
    blocks.bck_gensem_sheet_requirements_steps2,
    blocks.bck_gensem_sheet_requirements_check,
    blocks.bck_practice14_remember,  # lessons after the end (NG, j34w)
    # 16:45 — Day close: quiz, laptops closed; the save is the last step of the E13 sheet (NG, j34g « j3pm=A »)
    blocks.bck_gensem_concepts_quiz,
    blocks.bck_gensem_concepts_quiz_answers,
]
