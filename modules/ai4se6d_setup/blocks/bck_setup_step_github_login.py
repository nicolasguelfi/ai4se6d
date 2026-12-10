"""Slide — Installation step 6, second half: gh auth login (split from bck_setup_step_github, NG 2026-12-10)."""
# @guideline: maximize-viewport
from blocks.bck_setup_step_github import render


class BlockStyles:
    """Layout and styles come from bck_setup_step_github."""
bs = BlockStyles


def build():
    render("login")
