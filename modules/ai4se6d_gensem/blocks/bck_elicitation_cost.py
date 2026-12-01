"""Slide — Why requirements matter: the cost of a late fix (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Cost of late fixes styles."""
    heading = s.project.titles.heading
    stat = s.project.titles.stat_hero
    body = Style.create(s.project.titles.body + s.center_txt, "elicitation_cost_body")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "elicitation_cost_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: with an agent, writing code is cheap; "
     "building the wrong thing is still expensive, because the agent builds it fast and well."),
    ("×100", "Boehm and Basili (2001) list ten findings on reducing software defects. The first: finding and fixing "
     "a software problem after delivery is often 100 times more expensive than finding and fixing it during "
     "requirements and design. For small, non-critical systems the ratio is closer to 5 to 1. Remember the order "
     "of magnitude, not the exact number."),
    ("After delivery", "Once the software is in the users' hands: the fix needs a new release, wrong data may "
     "already be stored, users and support must be told."),
    ("During requirements and design", "The phases where you decide what to build and how. A fix there means "
     "changing a sentence or a diagram."),
    ("The agent builds it fast, and well", "Give an agent a wrong requirement and you get clean, tested, working "
     "code that does the wrong thing. The tests pass, because they check the wrong requirement."),
    ("Source", "Boehm, B. and Basili, V. R. (2001). Software Defect Reduction Top 10 List. IEEE Computer 34(1), "
     "item 1."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(86):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Problem: Building the Wrong Thing", tag=t.div, toc_lvl="+1",
                             label="Why requirements matter")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Problem: Building the Wrong Thing", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.stat, "×100", tag=t.div)
            st_write(bs.body, "Finding and fixing a software problem after delivery is often 100 times more "
                     "expensive than during requirements and design \u2014 closer to 5 times for small, "
                     "non-critical systems.", tag=t.div)
            st_write(bs.source, cite("boehm-basili-top10-2001"), tag=t.div)
            st_write(bs.foot, "With an agent, code is cheap. A wrong requirement is still expensive: "
                     "the agent builds it fast, and well.", tag=t.div)
