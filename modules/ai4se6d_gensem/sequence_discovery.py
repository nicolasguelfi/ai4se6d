"""Slide sequence — day 3 afternoon (13:30-17:00): first use of GSE-One, exercises E11-E13 (P1, P3, P5)."""
import blocks

BLOCKS_DISCOVERY = [
    blocks.bck_gensem_afternoon_title,
    # 13:30 — E11 Discover GSE-One: opening 20 min (incl. tutor, starter fix, push), exercise 40 min (13:50), debrief 5 (NG, j34g)
    blocks.bck_gensem_lifecycle_map,  # April lifecycle (NG, j34e « lifecycle=A »)
    blocks.bck_gensem_gse_guide,  # the plugin details are in the kit guide gse-guide.md (NG, 2026-12-02; issue #6)
    blocks.bck_gensem_modes_gps,  # April modes, GPS or map (NG, j34e « lifecycle=A »)
    blocks.bck_gensem_three_ways,  # April GSE-One vs VibeCoding, with day 2 (NG, j34e « vsvibe=A »)
    blocks.bck_gensem_tryit_discover,  # session opener (NG, j34d « pratique=A »)
    blocks.bck_gensem_join_day3,  # joining on day 3: toolchain, check, CalcApp v0.1 (NG, 2026-12-02)
    blocks.bck_gensem_restart_v01,  # no v0.1 on main yet? restart from p3-start — moved from the morning welcome (NG, j34g « j3am=A »)
    blocks.bck_gensem_starter_update,  # tutor update + the starter fix — moved from the morning welcome (NG, j34g « j3am=A »)
    blocks.bck_gensem_push_calcapp,  # moved from the morning welcome (NG, j34g « j3am=A »)
    blocks.bck_gensem_install_calcapp,
    blocks.bck_gensem_orientation_page,  # moved from the morning theory: open it before the first /gse-go (NG, 2026-12-01)
    blocks.bck_gensem_sheet_discover_steps,
    blocks.bck_gensem_sheet_discover_check,
    # 14:35 — E12 Plan the sprint: opener + recall 12 min, exercise 35 min (14:47), debrief 3 min
    blocks.bck_gensem_tryit_plan,
    blocks.bck_gensem_agile_to_gse,  # April agile bridge (NG, j34e « agile=A »)
    blocks.bck_gensem_gse_state,  # .gse/, /gse-status, /gse-backlog (NG, j34e « commands=A »)
    blocks.bck_gensem_plan_contract,  # April plan as a contract (NG, j34e « plan=A »)
    blocks.bck_gensem_t3_cmd_plan,
    blocks.bck_gensem_sheet_plan_steps,
    blocks.bck_gensem_sheet_plan_check,
    blocks.bck_gensem_gate_coach,  # debrief: real case, the coach flags rubber-stamping (finding 7)
    # 15:25 — Break (15 min)
    # 15:40 — E13 Requirements and design: opener + recall 5 min, exercise 55 min (15:45), debrief 5 min
    blocks.bck_gensem_tryit_requirements,
    blocks.bck_gensem_reqs_design_preview,  # April /gse-reqs, /gse-design, /gse-preview (NG, j34e « reqs=A »)
    blocks.bck_gensem_requirement_example,  # April FR/NFR examples, CalcApp (NG, j34e « reqs=A »)
    blocks.bck_gensem_sheet_requirements_steps,
    blocks.bck_gensem_sheet_requirements_check,
    # 16:45 — Day close: quiz, laptops closed; the save is the last step of the E13 sheet (NG, j34g « j3pm=A »)
    blocks.bck_gensem_concepts_quiz,
    blocks.bck_gensem_concepts_quiz_answers,
]
