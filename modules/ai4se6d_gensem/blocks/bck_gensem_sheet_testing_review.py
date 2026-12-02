"""Slide — sheet « testing », steps 4-5, in PRACTICE-18 (NG, planche j34t « decoupe=A », 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared component."""
bs = BlockStyles


def build():
    exercise_sheet("testing", part="steps", steps=(9, 11), practice=18, zoom=79)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
