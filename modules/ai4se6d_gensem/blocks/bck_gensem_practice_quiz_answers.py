"""Slide — Day 4 hands-up quiz: answers (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quiz answer styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "pqa_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "pqa_title")
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — after the hands-up round; one sentence per answer, each linked to the slide of the day where it was taught.'),
    ('1 — Coverage',
     'A test can run a line without checking its result (no assertion, or a weak one): the line counts as covered, '
     'yet a wrong result would pass. Coverage shows what was NOT tested; it does not prove the tests are good. '
     'Slide « Coverage Is Not Quality » (this morning).'),
    ('2 — Red CI',
     'Continuous integration (CI) runs the build and the tests on every push; red = one step failed. Fix it first: '
     'while main or your branch is red, every other push hides new failures behind the old one. Slide « Continuous '
     'Integration » (this morning).'),
    ('3 — Squash or merge commit',
     'A merge commit keeps every commit of the branch plus a merge point; squash replaces them with one commit on the '
     'target branch. Slide « Bringing Work to Main ».'),
    ('4 — Adaptive',
     'The code did not change, its environment did (the browser): adapting to it is adaptive maintenance '
     '(ISO/IEC/IEEE 14764). Slide « Delivered Is Not Finished ».'),
    ('5 — One sentence',
     'If the project cannot be said in one sentence — for whom, which problem — the scope is too big: reduce it '
     'before planning. Slide « Small Enough to Finish ».'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(92):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Quiz — Answers", tag=t.div, toc_lvl="+1", label="Day 4 quiz answers")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Quiz — Answers', entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            rows = [
                ("100 % coverage = good tests?", "Not necessarily: coverage says what ran, not what was checked."),
                ("Red CI after your push?",
                 "Read which step failed, fix it on your branch, push again \u2014 before anything else."),
                ("Squash or merge commit?", "The merge commit; squash keeps one commit per branch."),
                ("New browser breaks the app?", "Adaptive maintenance."),
                ("Mini-project in one sentence?", "One user, one problem \u2014 if it takes more, reduce."),
            ]
            row_grid("6% 32% 62%", rows=[[(bs.num, str(i)), (bs.title, q), (bs.body, a)]
                                         for i, (q, a) in enumerate(rows, 1)])
