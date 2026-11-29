"""Slide — practice-session opener « Try it: … » for the sheet "quality" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "11:45: theory 10, GSE-One 3, this opener inside the exercise, exercise 12 min (11:58), debrief 5."),
]


def build():
    try_it("quality", notes=_NOTES, mode="in opencode, on your CalcApp", next_line='The sheet follows.', zoom=125)
