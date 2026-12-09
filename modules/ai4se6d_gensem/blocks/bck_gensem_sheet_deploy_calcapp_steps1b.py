"""Slide — Exercise sheet "deploy_calcapp", steps 3-4 (your project), rendered from exercise_sheets.py — split from
the steps slide when the « For » and « 0. Before you start » rows were added (NG, 2026-12-09: « deux slides si la
compression est trop grande »)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("deploy_calcapp", part="steps", steps=(3, 4), zoom=86)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
