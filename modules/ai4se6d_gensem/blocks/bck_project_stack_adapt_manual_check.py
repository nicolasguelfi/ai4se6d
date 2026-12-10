"""Slide — step 3 of bck_project_stack_adapt_manual (check until « met »), split from it (NG, 2026-12-10: no over-compressed slide)."""
# @guideline: maximize-viewport
from blocks.bck_project_stack_adapt_manual import render


class BlockStyles:
    """Layout and styles come from bck_project_stack_adapt_manual."""
bs = BlockStyles


def build():
    render("check")
