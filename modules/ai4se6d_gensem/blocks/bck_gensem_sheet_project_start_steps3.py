"""Slide — Exercise sheet "project_start" (steps part 2, steps 3-5), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("project_start", part="steps2", steps=(5, 7), zoom=78)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
