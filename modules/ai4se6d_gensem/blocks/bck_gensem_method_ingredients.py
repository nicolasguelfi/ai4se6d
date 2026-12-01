"""Slide — What a generative software engineering method (GenSEM) must define (CCSET09, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Method ingredients styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ingredients_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "ingredients_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ingredients_foot")
bs = BlockStyles

ROWS = [
    ("Lifecycle", "the activities and their order: from the idea to delivery, then learning"),
    ("Artefacts", "what is written down: requirements, plan, design, tests, decisions"),
    ("Roles", "what the human decides, what the agent may do alone"),
    ("Decision rules", "which decisions need a human, with which information"),
    ("Quality gates", "the checks before moving on: tests, review, evidence"),
    ("Learning", "how lessons of one cycle improve the next"),
]


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask each learner to name, for their own way of working "
     "yesterday, one ingredient they had and one they lacked. The next slides show how GSE-One fills each row."),
    ("GenSEM", "Generative software engineering method: a defined way of working with AI agents. Yours can be a "
     "page of rules; it must be written down."),
    ("Lifecycle", "The activities and their order, for each iteration: plan, specify, design, test, produce, "
     "review, deliver, learn. In GSE-One one cycle is a sprint (a short iteration of work)."),
    ("Artefacts", "Everything the project writes down and keeps: requirements, plan, design, tests, decisions, "
     "code. What is not written, the agent forgets."),
    ("Roles", "Who does what: the human decides what matters and validates, the agent produces; GSE-One adds "
     "specialist agent roles (architect, reviewer, test strategist…)."),
    ("Decision rules", "Which decisions the agent may take alone and which need you, with which information "
     "(options, consequences). GSE-One: Auto, Inform, Gate — a few slides further."),
    ("Quality gates", "The checks that must pass before moving on: tests green, review done, evidence recorded. "
     "Not to be confused with GSE-One's decision Gates."),
    ("Learning", "How the lessons of one cycle improve the next — what GSE-One calls capitalisation "
     "(/gse-compound)."),
    ("Your own GenSEM can be small", "A solo project can live with a short checklist; what it cannot do is keep the "
     "method only in your head, because the agent cannot read it there."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(99):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What a GenSEM Must Define", tag=t.div, toc_lvl="+1",
                             label="Ingredients of a GenSEM")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What a GenSEM Must Define", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("26% 70%", header=[(bs.hdr, "Ingredient"), (bs.hdr, "The question it answers")],
                     rows=[[(bs.lbl, name), (bs.txt, question)] for name, question in ROWS])
            st_write(bs.foot, "Your own GenSEM can be small. It cannot be implicit.", tag=t.div)
