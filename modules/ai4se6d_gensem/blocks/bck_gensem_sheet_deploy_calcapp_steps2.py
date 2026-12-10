"""Slide — Exercise sheet "deploy_calcapp" (steps, second slide: your own project), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("deploy_calcapp", part="steps2", steps=(5, 6), zoom=70)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
