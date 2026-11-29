"""Slide — What you will be able to do at the end of days 3 to 6 (from the April objectives, p. 3; NG, j34e « obj=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Objectives styles."""
    heading = s.project.titles.heading
    verb = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "obj36_verb")
    num = Style.create(s.project.titles.table_label + s.center_txt, "obj36_num")
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "obj36_foot")
bs = BlockStyles

OBJECTIVES = [
    ("Explain", "how generative AI moves the work: less writing code, more specifying, orchestrating, validating."),
    ("Compare", "generative software engineering methods, and name what a method must define."),
    ("Drive", "a full sprint with GSE-One: plan, requirements, tests, production, review, delivery."),
    ("Decide", "at every Gate what you accept, change or refuse — and keep a trace of it."),
    ("Deliver", "your own mini-project, deployed, audited (AI Act, licences, secrets) and shown to the others."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One sentence per line; come back to this slide at the "
     "day-6 lessons learned (« which one can you do now? »)."),
    ("Source", "The five learning objectives of the April edition (p. 3), rewritten for edition 2: opencode, "
     "GSE-One, the mini-project."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(90):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What You Will Be Able to Do", tag=t.div, toc_lvl="+1",
                             label="Objectives of days 3-6")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What You Will Be Able to Do", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "3vh")
            row_grid("6% 16% 78%",
                     rows=[[(bs.num, str(i)), (bs.verb, verb), (bs.body, rest)]
                           for i, (verb, rest) in enumerate(OBJECTIVES, 1)])
            st_space("v", "2vh")
            st_write(bs.foot, "By the end of day 6 — we check them together at the lessons learned.", tag=t.div)
