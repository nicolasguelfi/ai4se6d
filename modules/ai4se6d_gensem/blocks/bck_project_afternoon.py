"""Slide — Day 5 afternoon: sprint, deployment waves 3-4, milestone validation on the fly (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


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
    ("15:15", "Sprint · the trainer validates plans and requirements, one by one"),
    ("16:30", "Save the day: /gse-pause, push"),
    ("16:40", "Debrief, laptops closed: the milestone, the deployment"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(70):
            st_write(bs.heading, "Day 5 Afternoon", tag=t.div, toc_lvl="1", label="Day 5 afternoon")
            row_grid("16% 80%", header=[(bs.hdr, "Time"), (bs.hdr, "What")],
                     rows=[[(bs.lbl, time), (bs.txt, what)] for time, what in ROWS])
