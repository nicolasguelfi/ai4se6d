"""Slide — practice-session opener « Try it: … » for the sheet "plan" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Goal — a sprint plan you validated", "The sprint plan is the list of tasks of the next sprint, their order "
     "and their cost in complexity points, written by /gse-plan to .gse/plan.yaml. « Validated » = accepted at the "
     "plan Gate."),
    ("With at least one change of your own", "Split, reorder or remove a task at the Gate, and keep only 2 or 3 "
     "tasks: the sprint is delivered tomorrow afternoon. A Gate always accepted as proposed is not a decision."),
    ("Timing", "14:35-15:25: this opener and the recall 12 min (agile, .gse/, the plan as a contract, /gse-plan), exercise 35 min (14:47), debrief 3 min."),
]


def build():
    try_it("plan", notes=_NOTES, mode="in opencode, on your CalcApp", zoom=125)
