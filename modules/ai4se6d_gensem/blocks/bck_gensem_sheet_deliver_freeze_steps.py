"""Slide — Exercise sheet "deliver_freeze" (steps part), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("deliver_freeze", part="steps", zoom=54)  # tuned by measure (bottom <= 1000 px)
