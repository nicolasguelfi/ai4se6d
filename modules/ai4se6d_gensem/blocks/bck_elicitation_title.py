"""Section — CCSET10: Requirements Elicitation (edition 2)."""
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
    ("Trainer action", "Read and comment — section title, nothing to type. Announce the part: why requirements "
     "matter, what a good requirement is, who to ask, the techniques, user stories, acceptance criteria, ambiguous "
     "words, eliciting with an AI, then how GSE-One does it."),
    ("Requirement", "A statement of what the software must do, or how well it must do it, agreed with the people "
     "who need it. Example: « The user can export the month's expenses to a spreadsheet. »"),
    ("Elicitation", "Drawing the requirements out of the people and documents that hold them. Requirements are "
     "rarely handed over ready-made: you ask, observe, propose examples and check that you understood."),
    ("The message", "With a coding agent, the bottleneck moves from writing code to knowing what to build."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 3 · morning", tag=t.div)
        # title and « i » on the same line, Trainer action first (as on days 1-2)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, "Requirements Elicitation", tag=t.div, toc_lvl="1", label="Requirements Elicitation")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Requirements Elicitation", entries=_NOTES,
                                 position="left", width="60vw")
        st_write(bs.sub, "Finding out what the user really needs — before anyone writes code", tag=t.div)
