"""Section — CCSET14: Delivery, Maintenance, Capitalisation (edition 2)."""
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

_TITLE = "Delivery, Maintenance, Capitalisation"
_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. From 13:15: about 9 minutes of theory (merge strategies, "
     "release, maintenance, retrospective), how GSE-One does it in git, the capitalisation commands, then the "
     "exercise « Full Cycle and Continuity » at 13:30. The message: a sprint is finished only when it is delivered, "
     "and its lessons are written down."),
    ("Delivery", "Bringing the finished work into main and marking it as a version that others can use: the merge, "
     "a version tag, and notes that say what changed. « Ship it » on the slide."),
    ("Maintenance", "Everything done to the software after its delivery: fixing defects, adapting it to a new "
     "environment, improving it. « Keep it alive » on the slide."),
    ("Capitalisation", "Turning what the team learned during the work into something kept and reused — written "
     "lessons, updated project rules — so that the next cycle starts better. « Learn from it » on the slide."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · afternoon", tag=t.div)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, _TITLE, tag=t.div, toc_lvl="1", label=_TITLE)
            with h.cell():
                st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
        st_write(bs.sub, "Ship it, keep it alive, learn from it", tag=t.div)
