"""Slide — Day 5 agenda: deployment (CCSET16), then the mini-project sprint (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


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
    ("09:45", "Exercises", "Your sprint: the plan, then the requirements on two models"),
    ("11:00", "Exercises", "The sprint goes on; deployment waves 1 and 2 (CalcApp)"),
    ("13:15", "Exercises", "The sprint goes on; waves 3 and 4"),
    ("15:15", "Milestone", "The trainer validates your plan and requirements, one by one"),
    ("16:30", "Exercise", "Save the day; then the debrief: the milestone and the deployment"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(70):
            st_write(bs.heading, "Day 5 — Your Sprint Starts", tag=t.div, toc_lvl="1", label="Day 5 agenda")
            row_grid("14% 20% 62%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, cycle), (bs.txt, topic)] for time, cycle, topic in ROWS])
            st_write(bs.foot, "One new topic today (deployment); the rest of the time is your project.", tag=t.div)
