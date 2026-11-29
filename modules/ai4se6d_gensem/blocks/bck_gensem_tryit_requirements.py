"""Slide — practice-session opener « Try it: … » for the sheet "requirements" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "15:40-16:45: this opener and the recall 5 min (/gse-reqs, /gse-design, /gse-preview, an example), exercise 55 min (15:45), debrief 5 min."),
]


def build():
    try_it("requirements", notes=_NOTES, mode="in opencode, on your CalcApp", zoom=125)
