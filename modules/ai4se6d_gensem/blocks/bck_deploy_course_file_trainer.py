"""Slide — Receive the course file, the trainer's side (split from « Receive the Course File », NG 2026-12-09:
« deux slides si la compression est trop grande »; the slides keep learner AND trainer actions, NG via ss2-ul-gse,
2026-12-03)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *  # noqa: F401,F403 — block convention
from blocks.bck_deploy_course_file import render


class BlockStyles:
    """No style of its own: the layout comes from bck_deploy_course_file.render."""
bs = BlockStyles


def build():
    render("trainer")
