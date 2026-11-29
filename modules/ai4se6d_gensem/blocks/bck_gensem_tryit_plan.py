"""Slide — practice-session opener « Try it: … » for the sheet "plan" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "14:35-15:25: this opener and the recall 12 min (agile, .gse/, the plan as a contract, /gse-plan), exercise 35 min (14:47), debrief 3 min."),
]


def build():
    try_it("plan", notes=_NOTES, mode="in opencode, on your CalcApp", zoom=125)
