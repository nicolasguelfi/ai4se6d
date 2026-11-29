"""Slide — practice-session opener for the sheet "sprint", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:35: this opener and the resume 10 min (tutor update, /gse-resume), then the sprint from 09:45."),
]


def build():
    try_it("sprint", notes=_NOTES, mode="in opencode, on your mini-project", next_line='First: back to your project (next slide), then the sheet.', duration="Day 5 and day 6 morning", zoom=125)
