"""Slide — practice-session opener for the sheet "model_comparison", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:45-10:45, together with the plan of the sprint."),
]


def build():
    try_it("model_comparison", notes=_NOTES, mode="two models, the same instruction", next_line='The sheet follows.', duration="60 min, with the plan", zoom=125)
