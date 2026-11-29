"""Slide — practice-session opener « Try it: … » for the sheet "discover" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "13:30-14:35: opening slides 10 min (cycle, modes, day 1-2-GSE-One, this opener, install), exercise 50 min (13:40), debrief 5 min."),
]


def build():
    try_it("discover", notes=_NOTES, mode="in opencode, on your CalcApp", next_line='Then: install GSE-One in your CalcApp (next slide), then the sheet.', zoom=125)
