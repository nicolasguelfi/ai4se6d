"""Slide — Exercise sheet "sprint" (steps, second slide), rendered from the single source exercise_sheets.py."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("sprint", part="steps2", zoom=79)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
