"""Slide — Exercise sheet "delivery" (steps, second slide), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("delivery", part="steps2", steps=(6, 7), zoom=90)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
