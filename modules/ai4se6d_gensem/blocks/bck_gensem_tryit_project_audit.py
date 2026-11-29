"""Slide — practice-session opener for the sheet "project_audit", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "12:15-12:45."),
]


def build():
    try_it("project_audit", notes=_NOTES, mode="on your mini-project", next_line='The recall and the sheet follow.', zoom=125)
