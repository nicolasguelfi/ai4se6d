"""Section — CCSET15: Framing a Project (edition 2)."""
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

_TITLE = "Framing a Project"
_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. From 15:00: about 15 minutes of theory (the challenge, "
     "the scope, the rules, ideas), how GSE-One sizes the method, then two exercises: « Your Project Card » (15:20) "
     "and « Start Your Mini-Project » (15:45). The message: choose a project you can really finish by day 6."),
    ("Framing", "Deciding, before any code, who the project is for, which problem it solves, what is in and what is "
     "out, and when it must be delivered."),
    ("Mini-project", "The learner's own small project, driven with GSE-One from day 4 afternoon to the delivery and "
     "demo of day 6. It is judged on the method followed, not on its size."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · afternoon", tag=t.div)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, _TITLE, tag=t.div, toc_lvl="1", label=_TITLE)
            with h.cell():
                st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
        st_write(bs.sub, "Your mini-project: small enough to finish, real enough to matter", tag=t.div)
