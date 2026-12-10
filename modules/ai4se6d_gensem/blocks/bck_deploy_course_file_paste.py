"""Slide — Paste the course file: steps 4-6 of the learner's side (nano .env, DEPLOY_USER=v07 — not learner07 —, the
check), split from « Receive the Course File » (NG, 2026-12-10: day-5 incidents relayed by the advisor session)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *  # noqa: F401,F403 — block convention
from blocks.bck_deploy_course_file import render


class BlockStyles:
    """No style of its own: the layout comes from bck_deploy_course_file.render."""
bs = BlockStyles


def build():
    render("paste")
