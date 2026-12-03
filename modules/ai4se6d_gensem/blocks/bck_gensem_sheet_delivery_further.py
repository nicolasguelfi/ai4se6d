"""Slide — Exercise sheet "delivery" (Going further), rendered from the single source exercise_sheets.py: two options
for fast learners, on their own slide so the check slide stays readable (NG « ok » via ss2-ul-stx-ai4se6d-WATCH,
2026-12-03 23:16)."""
# @guideline: minimalist-visual + maximize-viewport
from exercise_sheet import exercise_sheet


class BlockStyles:
    """Layout and styles come from the shared exercise_sheet component."""
bs = BlockStyles


def build():
    exercise_sheet("delivery", part="further", zoom=90)  # zoom tuned by measure: bottom <= 1000 px at 1920x1080
