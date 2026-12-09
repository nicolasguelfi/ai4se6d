"""Slide — Day 5 afternoon: sprints at each learner's pace, deployment as an optional appendix, day review (NG, 2026-12-09)."""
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
    ("1", "Your sprints go on, at your own pace: 3 points, deliver, push · deploying: optional appendix"),
    ("2", "Break"),
    ("3", "Your sprints go on"),
    ("4", "Deliver your current sprint, then save your day: /gse-pause, push"),
    ("5", "Your day review: each participant, about 7 minutes"),
]

_NOTES = [
    ("Trainer action", "Read and comment — 1 minute at 13:15, nothing to type. The message: the afternoon is the "
     "learners' sprints, each at their own pace; those who delivered an increment may open the deployment appendix; sprints until 16:00, then the day "
     "review. Times for you only: break 15:00-15:15; at 15:50 ask everyone to deliver, save and push."),
    ("Sprint", "The learner's mini-project in Full mode, in short sprints: plan, requirements, then the rest of "
     "the cycle as on CalcApp; a sprint may deliver only some artefacts."),
    ("Deployment appendix", "Optional, at the end of the book: give the course file to each learner who arrives "
     "there, then help only once they have read /gse-deploy --logs."),
    ("Deliver your current sprint", "Before the day review, everyone runs /gse-deliver: the finished tasks go to main with a version "
     "tag. An unfinished task: « Deliver partial », it comes back in the next sprint tomorrow. Then save and push: "
     "tonight you read the pushed projects (advisor.py) and leave your gse-advisor tickets for tomorrow's first sprint."),
    ("Command — /gse-pause", "Typed in opencode: GSE-One commits its state and saves a checkpoint that /gse-resume "
     "reloads tomorrow morning."),
    ("Push", "git push --all origin: every branch of the mini-project goes to the learner's GitHub repository."),
    ("Day review", "16:00-17:00, each participant about 7 minutes, with the questions of the slide « Your Day "
     "Review »."),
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
            row_grid("16% 80%", header=[(bs.hdr, "Order"), (bs.hdr, "What")],
                     rows=[[(bs.lbl, time), (bs.txt, what)] for time, what in ROWS])
