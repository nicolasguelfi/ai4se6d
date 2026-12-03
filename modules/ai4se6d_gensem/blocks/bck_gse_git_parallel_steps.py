"""Slide — GSE-One in git (S3, part 2): the steps of « Tasks Side by Side », split from the graph slide so both stay
readable (NG « ok » via ss2-ul-stx-ai4se6d-WATCH, 2026-12-03 23:40). Steps and notes come from bck_gse_git_parallel."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from git_graph import steps
from shared_widgets import st_hover_tooltip
from blocks.bck_gse_git_parallel import BlockStyles as _Graph, _NOTES, _steps


class BlockStyles(_Graph):
    """Same styles as the graph slide."""
bs = BlockStyles

_TITLE = "GSE-One Git · Tasks Side by Side, Step by Step"


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(66):  # the longer title stays on one line
                st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="50vw")
        st_space("v", "2vh")
        st_write(bs.line, "Each task waits in its own worktree; GSE-One produces them one after the other.",
                 tag=t.div)
        st_space("v", "2vh")
        steps(_steps(bs.keyword), zoom=118)
