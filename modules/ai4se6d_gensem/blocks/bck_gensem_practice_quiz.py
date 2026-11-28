"""Slide — Day 4 hands-up quiz, with answers on the next slide (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quiz styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "practice_quiz_foot")
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Learners do it — hands up, no machine. Read each question, let a few people answer, then show the answers slide.'),
    ('Before they leave',
     '/gse-pause first (it commits the GSE-One state), then push both repositories (CalcApp and the mini-project): '
     'git push mine --all && git push mine --tags in each.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(133):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Hands-Up Quiz", tag=t.div, toc_lvl="1", label="Day 4 quiz")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Hands-Up Quiz', entries=_NOTES,
                                     position="left", width="50vw")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.ordered) as l:
                with l.item(): st_write(bs.body, "100 % coverage: are the tests good?")
                with l.item(): st_write(bs.body, "The CI is red after your push. What do you do first?")
                with l.item(): st_write(bs.body, "Squash or merge commit: which keeps every step?")
                with l.item(): st_write(bs.body, "A new browser version breaks the app: which kind of maintenance?")
                with l.item(): st_write(bs.body, "Your mini-project in one sentence?")
            st_write(bs.foot, "Before you leave: /gse-pause, then push both repositories.", tag=t.div)
