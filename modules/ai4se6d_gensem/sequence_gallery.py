"""Slide sequence — day 6 afternoon (13:45-17:00): gallery demos (PRACTICE-28), lessons learned (PRACTICE-29), closing.

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_GALLERY = [
    # 13:45 — Prepare your demo (PRACTICE-28); the trainer checks the final repositories (open point 11)
    blocks.bck_gallery_how,
    blocks.bck_gensem_tryit_gallery_demo,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_sheet_gallery_demo_steps,
    blocks.bck_gallery_visitor_grid,
    blocks.bck_gensem_sheet_gallery_demo_check,
    # 14:00 — Gallery, rotation 1 · 14:45 — rotation 2 · 15:30 — Break
    # 15:45 — PRACTICE-29 Lessons learned in group (30 min) · 16:15 — Monday-morning plan (20 min)
    blocks.bck_gensem_tryit_lessons,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_sheet_lessons_steps,
    blocks.bck_gensem_sheet_lessons_check,
    blocks.bck_closing_monday_plan,
    # 16:35 — Final questionnaire (15 min) · 16:50 — Certificates, resources (10 min)
    blocks.bck_closing_questionnaire,
    blocks.bck_closing_beyond,  # April « GSE-One everywhere », /gse-learn (NG, j34e « beyond=A »)
    blocks.bck_closing_resources,
    blocks.bck_closing_server_cleanup,  # trainer, after the course (NG via ss2, 2026-12-03)
]
