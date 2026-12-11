"""Slide — Exercise sheet "hand_in_sessions" (steps part), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("hand_in_sessions", part="steps", zoom=56)  # tuned by measure (bottom <= 1000 px)
