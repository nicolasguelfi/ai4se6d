"""Slide sequence — day 5 afternoon (13:15-17:00): sprints at each learner's pace, last deployment waves, day review.

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10), changed by NG on
2026-12-09: no milestone; sprints of 3 points + push until 16:00, then each participant's day review (8 participants).
"""
import blocks

BLOCKS_SPRINT = [
    # 13:15 — Sprints (PRACTICE-23) at each learner's pace; the last deployment waves (PRACTICE-25)
    blocks.bck_project_afternoon,
    # 15:00 — Break (15 min) · 15:15 — Sprints go on
    # 15:50 — Deliver the current sprint (/gse-deliver, « Deliver partial »), then /gse-pause and push
    blocks.bck_project_save_day,
    # 16:00 — Day review, each participant about 7 minutes (NG, 2026-12-09)
    blocks.bck_project_day_review,
]
