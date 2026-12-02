"""Section — CCSET11: Non-Functional Requirements (edition 2)."""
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
    ("Trainer action", "Read and comment — section title, nothing to type. Announce the part: functional versus "
     "non-functional, a checklist of qualities, how to make a quality measurable (metric, target, measurement), finding the metric and the target, trade-offs, "
     "what the agent forgets, then how GSE-One does it."),
    ("Non-functional requirement", "A requirement about a quality of the system — speed, security, reliability, "
     "ease of use — rather than about a function. Also called a quality requirement. Documents and GSE-One's files "
     "often write it NFR; learners will meet the abbreviation there."),
    ("Example", "Functional: « the user can add an expense ». Non-functional: « an expense that was confirmed is "
     "never lost, even if the browser closes »."),
]


def build():
    with st_zoom(120),st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 3 · morning", tag=t.div)
        # title and « i » on the same line, Trainer action first (as on days 1-2)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, "Non-Functional Requirements", tag=t.div, toc_lvl="1", label="Non-Functional Requirements")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Non-Functional Requirements", entries=_NOTES,
                                 position="left", width="60vw")
        st_write(bs.sub, "Not what the system does, but how well it must do it", tag=t.div)
