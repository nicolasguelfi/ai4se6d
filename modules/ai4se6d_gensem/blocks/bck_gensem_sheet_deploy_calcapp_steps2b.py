"""Slide — Exercise sheet "deploy_calcapp", steps 7-10 (fallback: CalcApp), rendered from exercise_sheets.py — split
from steps 5-6 when step 6 got the copy of the project's course file into CalcApp (NG, 2026-12-10: « deux slides si
la compression est trop grande »)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("deploy_calcapp", part="steps2", steps=(7, 10), zoom=70)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
