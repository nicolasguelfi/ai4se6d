"""Slide — practice-session opener for the sheet "sprint", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners reopen opencode on their own mini-project (next slide), not on CalcApp."),
    ("Timing", "Day 6, 09:02: this opener, then the resume and /gse-plan of sprint 2 (13 min); the sprint until "
     "11:30 (break 10:30-10:45); from 11:00 its last task (empty shells and README, sheet « Deliver, Then Freeze »)."),
    ("Sprint", "Sprint 2, opened this morning with /gse-plan: the trainer's advice of last night, the unfinished "
     "tasks of sprint 1, about 4 complexity points (GSE-One's rough measure of effort per task). It ends with the "
     "delivery at 11:30."),
    ("Lightweight mode", "The GSE-One mode for small projects (few dependencies, one component, no database): a "
     "reduced loop plan → requirements → production → delivery, without the separate design and review "
     "activities of the Full mode used on CalcApp. GSE-One proposes it from the project's structure."),
    ("Finish rather than start", "A started task left unfinished is an empty shell in the demo. If a task will not "
     "make it by 11:00, it goes back to the backlog (the list of work not yet planned)."),
    ("Source", "GSE-One spec §13.2 (Lightweight mode); sheet « Your Mini-Project in Two Sprints »."),
]


def build():
    try_it("sprint", notes=_NOTES, mode="in opencode, on your mini-project", next_line='First: back to your project and /gse-plan (next slide), then finish rather than start.', title="Try it: Your Second Sprint", duration="75 min + 45 min", zoom=125)
