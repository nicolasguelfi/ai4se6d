"""Slide — practice-session opener « Try it: … » for the sheet "testing" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:15: this opener and the recall 10 min (commands, GSE-One in git), exercise 80 min, break, 30 min, debrief 15 min."),
]


def build():
    try_it("testing", notes=_NOTES, mode="in opencode, on your CalcApp", zoom=125)
