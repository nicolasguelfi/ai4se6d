"""Slide — practice-session opener for the sheet "gallery_demo", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "13:45 preparation, 14:00 and 14:45 the two rotations."),
]


def build():
    try_it("gallery_demo", notes=_NOTES, mode="half of you present, half visit", next_line='The sheet follows.', zoom=125)
