"""Section — Your Mini-Project, day 5 (NG, 2026-12-09: « Deployment » stops at the GSE-One solution slide; the
sprint rhythm, the stack and the first sprint form their own chapter, up to the check of the sprint sheet)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Section title styles (the same as bck_deploy_title)."""
    cycle = Style.create(s.project.titles.subtitle + s.center_txt, "section_cycle")
    title = Style.create(s.project.titles.section_title + s.center_txt, "section_main")
    sub = Style.create(s.project.titles.body + s.center_txt, "section_sub")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. From now on the learners work on their own project, at "
     "their own pace: the rhythm, the stack, the first sprint."),
    ("What follows", "The Full sprint and its rhythm (3 points, deliver, push), back to the project, the card in the "
     "project, the choice and the installation of a stack (or an existing project), the commands file, then the "
     "sheet « Your Mini-Project in Short Sprints » (PRACTICE-23)."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        with st_zoom(160):
            st_write(bs.cycle, "Day 5", tag=t.div)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.title, "Your Mini-Project", tag=t.div, toc_lvl="1", label="Mini-project")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Mini-Project", entries=_NOTES, position="left",
                                    width="50vw")
            st_write(bs.sub, "Your project, your stack, your pace", tag=t.div)
