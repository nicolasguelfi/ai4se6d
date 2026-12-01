"""Slide — The 3-question grid of the gallery visitors (exercise E24, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Visitor grid styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "visitor_grid_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "visitor_grid_title")
    rule = Style.create(s.project.titles.body_accent + s.center_txt, "visitor_grid_rule")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "visitor_grid_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Visitors keep this grid open during their rotation and "
     "write one line per project. The message: kind and precise, as they would like to be reviewed."),
    ("Question 1 — the problem", "The visitor uses the app, not only watches it: does it do what the README's first "
     "sentence promises?"),
    ("Question 2 — requirement and test", "A requirement is one thing the app must do, written by /gse-reqs with "
     "Given / When / Then criteria (e.g. Given an empty list, When I add « milk », Then the list shows « milk »). "
     "The presenter shows that requirement in reqs.md and the automated test that checks it, then runs it. It is "
     "the traceability of the course: requirement → test → code."),
    ("Question 3 — limit or risk", "Something that does not work, could fail or could harm (a secret, personal "
     "data, an AI output nobody checks). Compare with the README's « Known limits »: did the author say it first?"),
    ("Kind and precise", "Every project, the learner's own included, is visited with this same grid: review as "
     "you want to be reviewed. Same idea as the 3-question grid of every GSE-One Gate (do I understand? what do I "
     "lose if it is wrong? would I have chosen differently?): a short fixed grid makes a review precise and fair."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Visitors: 3 Questions", tag=t.div, toc_lvl="+1",
                             label="Visitor grid")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Visitors: 3 Questions", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(112):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            rows = [
                ("Solves it", "Does it solve the problem announced? Try it yourself."),
                ("Requirement + test", "Can they show one requirement and the test that checks it?"),
                ("Limit", "Which limit or risk would you point out?"),
            ]
            row_grid("6% 26% 68%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "2vh")
            st_write(bs.rule, "One line of notes per project you visit.", tag=t.div)
            st_write(bs.foot, "Kind and precise: the same grid will be used on your project.", tag=t.div)
