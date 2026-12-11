"""Slide sequence — day 6 morning and early afternoon (09:00-15:00): the last sprints at each learner's pace, the
last task (empty shells, README), the final demo slides, deliver, tag demo, push (PRACTICE-25), then the closure at
15:00: hand in the sessions (PRACTICE-26, NG 2026-12-11).
Changed by NG on 2026-12-09: the project audit (PRACTICE-27) leaves the sequence; it becomes one line of the README
and one point of the final review.

Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html (validated by NG, 2026-11-10).
"""
import blocks

BLOCKS_FINISH = [
    # 09:00 — Agenda, laptops closed (2 min); the session opens: opener, resume (13 min) (NG, j34g « d56=A »)
    blocks.bck_gensem_today_finish,
    blocks.bck_gensem_tryit_sprint_finish,  # session opener (NG, j34g « d56=A »)
    blocks.bck_project_check_project,  # daily gate, day 6: tutor update + tutor check (NG, 2026-12-10)
    blocks.bck_project_resume_sprint,  # /gse-resume, next sprint (NG, j34g « d56=A »)
    # 09:15 — Sprints of 3 points + push (PRACTICE-23), advisor tickets first; break 10:30; lunch 12:45-13:45
    blocks.bck_project_finish_line,
    # about 14:00 — the last task of the last sprint: empty shells, README project card (PRACTICE-25, step 1)
    blocks.bck_project_readme_card,
    # then the final demo slides with opencode, in the GSE-One session (NG, 2026-12-11)
    blocks.bck_project_demo_prepare,
    blocks.bck_project_demo_finish,  # part 4 and the check of the numbers, in opencode
    blocks.bck_project_demo_numbers,  # the same in an editor and a terminal (manual variant)
    # 14:30-14:50 — PRACTICE-25 Deliver, tag demo, push; then the freeze
    blocks.bck_gensem_tryit_deliver_freeze,  # session opener (NG, j34g « d56=A »)
    blocks.bck_gensem_sheet_deliver_freeze_steps,
    blocks.bck_gensem_sheet_deliver_freeze_check,
    # 14:50-15:00 — PRACTICE-26 Hand in your sessions (tutor sessions) = the closure at 15:00 (NG, 2026-12-11)
    blocks.bck_gensem_tryit_hand_in_sessions,
    blocks.bck_gensem_sheet_hand_in_sessions_steps,
    blocks.bck_gensem_sheet_hand_in_sessions_check,
]
