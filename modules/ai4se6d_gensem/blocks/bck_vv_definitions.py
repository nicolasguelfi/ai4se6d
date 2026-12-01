"""Slide — Verification versus validation (Boehm) (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """V&V definition styles."""
    heading = s.project.titles.heading
    name = Style.create(s.project.titles.subtitle + s.center_txt, "vv_def_name")
    quote = Style.create(s.project.titles.body + s.italic + s.center_txt, "vv_def_quote")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "vv_def_txt")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "vv_def_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the two questions aloud; then read the footer and "
     "ask: is a well-tested useless feature a success?"),
    ("Verification", "« Am I building the product right? » Checks the product against its specification and design. "
     "Means: unit and integration tests, review."),
    ("Validation", "« Am I building the right product? » Checks the product against the user's real need. Means: "
     "acceptance tests written with the user, demos."),
    ("Unit and integration tests", "Reminder from day 2: a unit test checks one function alone; an integration test "
     "checks that several parts work together (code and database, front end and server)."),
    ("Review", "People (or an agent) read the requirements, the design or the code to find problems, without running "
     "anything."),
    ("Acceptance tests, demos", "Acceptance tests come from the user's acceptance criteria (Given / When / Then); a demo "
     "shows the running product to the user, who says whether it is what they need."),
    ("90% coverage", "Coverage: the share of the code that the tests execute. 90% says the code was exercised, not "
     "that anyone needed it."),
    ("In GSE-One", "Verification tests trace to the design decisions, validation tests to the requirements (REQ- "
     "identifiers)."),
    ("Source", "Boehm, B. W. (1984). Verifying and Validating Software Requirements and Design Specifications. IEEE "
     "Software 1(1)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(124):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Two Different Questions", tag=t.div, toc_lvl="+1", label="Verification versus validation")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Two Different Questions", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(420px, 1fr))", gap="24px",
                         cell_styles=s.project.containers.table_normal_cell) as g:
                with g.cell():
                    st_write(bs.name, "Verification", tag=t.div)
                    st_write(bs.quote, "\"Am I building the product right?\"", tag=t.div)
                    st_write(bs.txt, "against the design: unit and integration tests, review", tag=t.div)
                with g.cell():
                    st_write(bs.name, "Validation", tag=t.div)
                    st_write(bs.quote, "\"Am I building the right product?\"", tag=t.div)
                    st_write(bs.txt, "against the user's need: acceptance tests, demos", tag=t.div)
            st_write(bs.source, cite("boehm-vv1984"), tag=t.div)
            st_write(bs.foot, "90% coverage of a feature nobody needs: verified, not validated.", tag=t.div)
