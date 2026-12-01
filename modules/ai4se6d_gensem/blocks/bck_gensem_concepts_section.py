"""Section — CCSET09 (edition 2): software engineering concepts, defining your GenSEM (edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Section title styles."""
    cycle = Style.create(s.project.titles.subtitle + s.center_txt, "concepts_title_cycle")
    title = Style.create(s.project.titles.section_title + s.center_txt, "concepts_title_main")
    sub = Style.create(s.project.titles.body + s.center_txt, "concepts_title_sub")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Announce the part: why a method, what the research "
     "says, what a GenSEM must define, then the method chosen for the course."),
    ("GenSEM", "Generative software engineering method: a defined way of working with AI agents — activities, order, "
     "what is written down, who decides."),
    ("What comes", "How the work of a developer shifts, what the studies measure (gains, losses, risks), the "
     "methods that exist, then what any GenSEM must define and how GSE-One does it."),
    ("Ask the room", "« Did you follow a method yesterday, or did you improvise? »"),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        # the « i » on the first line, as on the section slides of days 1-2
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.cycle, "Day 3 · morning", tag=t.div)
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Software Engineering Concepts", entries=_NOTES,
                                 position="left", width="60vw")
        st_write(bs.title, "Software Engineering Concepts", tag=t.div, toc_lvl="1", label="SE concepts, your GenSEM")
        st_write(bs.sub, "Why a method, what the research says, what a GenSEM must define", tag=t.div)
