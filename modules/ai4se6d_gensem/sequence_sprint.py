"""Slide sequence — day 5 afternoon (13:15-17:00): sprint, waves 3-4, milestone, debrief.

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_SPRINT = [
    # 13:15 — Sprint (PRACTICE-23); deployment waves 3 (13:15) and 4 (14:00) (PRACTICE-25)
    blocks.bck_project_afternoon,
    # 15:00 — Break (15 min)
    # 15:15 — Sprints; the trainer validates plans and requirements, one by one (milestone)
    blocks.bck_project_milestone,
    # 16:15 — Deliver the current sprint (/gse-deliver, « Deliver partial » for an unfinished task) (NG, j34j « during=A »)
    # 16:30 — Save the day (/gse-pause, push), last step of the session (NG, j34g « d56=A »)
    blocks.bck_project_save_day,
    # 16:40 — Debrief, laptops closed
    blocks.bck_project_day_debrief,
]
