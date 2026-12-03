"""Slide — Exercise sheet "testing" (steps part), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("testing", part="steps", steps=(1, 2), practice=16, zoom=94)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
