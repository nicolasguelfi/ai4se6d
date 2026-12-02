"""Slide — sheet « testing », steps 3-3, in PRACTICE-17 (NG, planche j34t « decoupe=A », 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared component."""
bs = BlockStyles


def build():
    exercise_sheet("testing", part="steps", steps=(3, 4), practice=16, zoom=100)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
