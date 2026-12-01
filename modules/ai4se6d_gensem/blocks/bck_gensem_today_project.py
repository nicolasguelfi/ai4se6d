"""Slide — Day 5 agenda: deployment (CCSET16), then the mini-project sprint (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 5 agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "today_project_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "today_project_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "today_project_foot")
bs = BlockStyles

ROWS = [
    ("09:05", "Theory", "Deployment: from code to a service"),
    ("09:45", "Exercises", "Short sprints: your trainer's advice, the plan, then the requirements on two models"),
    ("11:00", "Exercises", "The sprint goes on; deployment waves 1 and 2 (CalcApp)"),
    ("13:15", "Exercises", "The sprint goes on; waves 3 and 4"),
    ("15:15", "Milestone", "The trainer validates your plan and requirements; 16:15 deliver your current sprint"),
    ("16:30", "Exercise", "Save the day; then the debrief: the milestone and the deployment"),
]

_NOTES = [
    ("Trainer action", "Read and comment — laptops closed, 5 minutes, nothing to type. The message: one new topic "
     "today (deployment, 20 minutes of theory); the rest of the day is the learner's own mini-project."),
    ("Deployment", "Putting an application on a server so that other people can use it at a web address, day and "
     "night — the opposite of running it on your laptop. The theory comes first; each learner then deploys CalcApp "
     "(the course app of days 3 and 4), not yet their own project."),
    ("Service", "An application that runs for its users without you: on a server, at an address, restarted when it "
     "crashes."),
    ("Sprint", "A short, fixed period of work with a plan at the start and a delivery at the end (Scrum's word, seen "
     "on day 3). Here short sprints on the mini-project framed on day 4 (about 3 points each), each opened "
     "with the trainer's advice and closed with a delivery."),
    ("Requirements on two models", "The same /gse-reqs instruction given to two AI models; learners compare the two "
     "results with a grid and keep the better one (exercise « Compare Two Models »)."),
    ("Deployment waves", "One server and one trainer for the whole room: learners deploy CalcApp 5 at a time, at "
     "11:00, 11:40, 13:15 and 14:00, at the deployment table. The others go on with their sprint."),
    ("Milestone", "A fixed checkpoint: between 15:15 and 16:30 the trainer validates each learner's plan and "
     "requirements, two minutes each (the « Milestone » slide lists what is checked)."),
    ("Save the day", "/gse-pause (GSE-One writes its state and commits it), then git push: nothing of the day stays "
     "only on the laptop."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(70):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 5 — Your Sprint Starts", tag=t.div, toc_lvl="1", label="Day 5 agenda")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 5 — Your Sprint Starts", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("14% 20% 62%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, cycle), (bs.txt, topic)] for time, cycle, topic in ROWS])
            st_write(bs.foot, "One new topic today (deployment); the rest of the time is your project.", tag=t.div)
