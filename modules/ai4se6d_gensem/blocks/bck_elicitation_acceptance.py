"""Slide — Acceptance criteria in Given / When / Then form (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Acceptance criteria styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "acceptance_body")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "acceptance_foot")
bs = BlockStyles

_SCENARIO = (
    "Scenario: monthly total of one category\n"
    "  Given expenses of 12.50 and 7.50 in \"Food\" in March\n"
    "    And an expense of 30.00 in \"Transport\" in March\n"
    "  When I open the March summary\n"
    "  Then the \"Food\" total is 20.00\n"
    "    And the \"Transport\" total is 30.00"
)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the scenario aloud and ask: which test would you "
     "write from it? Learners write criteria in this form in E13 (/gse-reqs)."),
    ("Given / When / Then", "Given = the starting situation, When = the action, Then = the observable result. "
     "Each Then line becomes one assertion of an acceptance test."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(120):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Acceptance Criteria", tag=t.div, toc_lvl="+1", label="Given / When / Then")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Acceptance Criteria", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "Each criterion is an example you could turn into a test.", tag=t.div)
            with st_zoom(195):
                st_code(s.none, code=_SCENARIO, language="gherkin", line_numbers=False)
            st_write(bs.source, cite("north-bdd2006"), tag=t.div)
            st_write(bs.foot, "No criterion, no way to know when the story is done — for you or for the agent.", tag=t.div)
