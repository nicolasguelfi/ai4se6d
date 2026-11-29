"""Slide — practice-session opener for the sheet "lessons", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "15:45-16:35."),
]


def build():
    try_it("lessons", notes=_NOTES, mode="in groups, then on your own", next_line='The sheet follows.', zoom=125)
