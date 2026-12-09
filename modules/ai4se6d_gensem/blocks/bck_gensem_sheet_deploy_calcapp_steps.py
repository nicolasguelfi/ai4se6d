"""Slide — Exercise sheet "deploy_calcapp" (steps part), rendered from the single source exercise_sheets.py (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("deploy_calcapp", part="steps", steps=(1, 2), zoom=65)  # steps 1-2 (who and step 0 rows, NG 2026-12-09); zoom tuned by measure: bottom <= 1000 px at 1920x1080
