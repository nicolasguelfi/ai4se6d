"""Slide — practice-session opener for the sheet "deliver_freeze", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "11:30-12:15."),
]


def build():
    try_it("deliver_freeze", notes=_NOTES, mode="in opencode, on your mini-project", next_line='The sheet follows.', zoom=125)
