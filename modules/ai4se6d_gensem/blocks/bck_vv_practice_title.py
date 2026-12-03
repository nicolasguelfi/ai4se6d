"""Section — CCSET12 in practice: GSE-One Proposes, You Decide (edition 2; NG via WATCH, 2026-12-03: learners react)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Section title styles."""
    cycle = Style.create(s.project.titles.subtitle + s.center_txt, "section_cycle")
    title = Style.create(s.project.titles.section_title + s.center_txt, "section_main")
    sub = Style.create(s.project.titles.body + s.center_txt, "section_sub")
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     "Read and comment — section title, nothing to type. Recall yesterday's verification and validation course in one sentence (verification vs validation), then announce PRACTICE-16-18: GSE-One proposes the test strategy, you question it and decide."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · morning · in practice", tag=t.div)
        # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, "GSE-One Proposes, You Decide", tag=t.div, toc_lvl="1", label="In practice — GSE-One Proposes, You Decide")
            with h.cell():
                st_hover_tooltip(title='Trainer notes — GSE-One Proposes, You Decide', entries=_NOTES,
                                 position="left", width="50vw")
        st_write(bs.sub, "Exercise: test strategy, production, review", tag=t.div)
