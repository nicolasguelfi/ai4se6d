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
    ('Before the quiz', 'The save of both projects (/gse-pause, then push) was the last step of the sheet: check that everyone did it, '
     'then laptops closed for the quiz (NG, j34g).'),
    ('Q1 — 100 % coverage',
     'Code coverage = the share of the code lines that the tests executed. Taught this morning (slide « Coverage Is Not '
     'Quality »).'),
    ('Q2 — The CI is red',
     'CI = continuous integration (this morning): a server builds and tests every push automatically; « red » = a '
     'step of that check failed.'),
    ('Q3 — Squash or merge commit',
     'The merge strategies of this afternoon: squash turns a branch into one commit, a merge commit keeps every '
     'commit of the branch.'),
    ('Q4 — A new browser version',
     'The four kinds of maintenance of this afternoon: corrective, adaptive, perfective, preventive.'),
    ('Q5 — Your mini-project',
     'The framing of this afternoon: one user, one problem, 2-4 requirements.'),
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
