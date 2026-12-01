"""Section — CCSET12: Verification and Validation (edition 2)."""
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
    ("Trainer action", "Read and comment — section title, nothing to type. Announce the part: two different "
     "questions, test levels, the test pyramid, choosing test cases, static and dynamic checks, who decides what "
     "is correct, then how GSE-One does it."),
    ("Verification and validation", "Two checks with different references. Verification: does the product match "
     "its specification and design (« building the product right »)? Validation: does it meet the user's real need "
     "(« building the right product »)? Often abbreviated V&V in the literature."),
    ("Link with the morning", "Requirements say what to build; verification and validation check that it was "
     "built, and that it was the right thing to build."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 3 · morning", tag=t.div)
        # title and « i » on the same line, Trainer action first (as on days 1-2)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, "Verification and Validation", tag=t.div, toc_lvl="1", label="Verification and Validation")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Verification and Validation", entries=_NOTES,
                                 position="left", width="60vw")
        st_write(bs.sub, "Building the product right, and building the right product", tag=t.div)
