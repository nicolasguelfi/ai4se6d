"""Slide — Day 5 afternoon: sprint, deployment waves 3-4, milestone validation on the fly (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Afternoon agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "project_pm_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "project_pm_tl")
    txt = s.project.titles.table_cell
bs = BlockStyles

ROWS = [
    ("13:15", "Sprint · deployment waves 3 (13:15) and 4 (14:00)"),
    ("15:00", "Break"),
    ("15:15", "Sprints · the milestone, one by one; 16:15 deliver your current sprint"),
    ("16:30", "Save the day: /gse-pause, push"),
    ("16:40", "Debrief, laptops closed: the milestone, the deployment"),
]

_NOTES = [
    ("Trainer action", "Read and comment — 1 minute at 13:15, nothing to type. The message: the afternoon is the "
     "learners' sprint; waves 3 and 4 deploy CalcApp; from 15:15 each learner shows the plan and requirements, "
     "one by one, while the others keep working."),
    ("Sprint", "The learner's mini-project in Full mode, in short sprints: plan, requirements, then the rest of "
     "the cycle as on CalcApp; a sprint may deliver only some artefacts."),
    ("Deployment waves 3 and 4", "The last two groups of 5 learners at the deployment table (sheet « Deploy "
     "CalcApp »). After wave 4, every learner has had a turn."),
    ("Validates plans and requirements", "The day-5 milestone, two minutes per learner (checklist on the next "
     "slide). A learner not validated cuts the plan before going on."),
    ("16:15 deliver your current sprint", "Everyone runs /gse-deliver: the finished tasks go to main with a version "
     "tag. An unfinished task: « Deliver partial », it comes back in the next sprint tomorrow. Then save and push: "
     "tonight you read the pushed projects (advisor.py) and leave your gse-advisor tickets for tomorrow's first sprint."),
    ("Command — /gse-pause", "Typed in opencode: GSE-One commits its state and saves a checkpoint that /gse-resume "
     "reloads tomorrow morning."),
    ("Push", "git push --all origin: every branch of the mini-project goes to the learner's GitHub repository."),
    ("Debrief, laptops closed", "A discussion on the milestone and the deployment (questions on the "
     "« Day 5 Debrief » slide)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(70):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 5 Afternoon", tag=t.div, toc_lvl="1", label="Day 5 afternoon")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 5 Afternoon", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("16% 80%", header=[(bs.hdr, "Time"), (bs.hdr, "What")],
                     rows=[[(bs.lbl, time), (bs.txt, what)] for time, what in ROWS])
