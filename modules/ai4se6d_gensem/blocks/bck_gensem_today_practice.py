"""Slide — Day 4 agenda: test, measure, deliver, frame your project (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 4 agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "today_practice_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "today_practice_tl")
    txt = s.project.titles.table_cell
bs = BlockStyles

ROWS = [
    ("09:15", "Exercise", "Your test strategy, then tests, production, review"),
    ("11:45", "Theory, exercise", "Measuring quality"),
    ("13:15", "Theory, exercise", "Delivery, maintenance, capitalisation"),
    ("15:00", "Theory, exercises", "Framing a project: your mini-project starts"),
]


_NOTES = [
    ('Trainer action',
     "Read and comment — nothing to type. One minute on the day's plan, then the welcome: tutor update, /gse-resume, the quality kit."),
    ('Start of the day',
     'Learners run ~/ai4se/ai4se-kit/tutor update (and any fix: line it prints), open the tutor window in a second terminal, then cd ~/ai4se/calcapp && opencode and /gse-resume.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(106):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 4 — Close the Loop", tag=t.div, toc_lvl="1", label="Day 4 agenda")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Day 4 — Close the Loop', entries=_NOTES,
                                     position="left", width="50vw")
            row_grid("12% 26% 62%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, cycle), (bs.txt, topic)] for time, cycle, topic in ROWS])
