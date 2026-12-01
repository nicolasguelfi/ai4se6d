"""Slide — Day 6 agenda: finish, deliver, audit, gallery, lessons, closing (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 6 agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "today_finish_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "today_finish_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "today_finish_foot")
bs = BlockStyles

ROWS = [
    ("09:15", "Exercise", "Your last sprints: your trainer's advice first; from 11:00: empty shells, README"),
    ("11:30", "Exercise", "Deliver, tag the demo version; 12:00 code freeze: rehearse your demo"),
    ("12:15", "Exercise", "Audit your project: EU AI Act, licences, secrets, personal data"),
    ("13:45", "Exercise", "Prepare your demo; gallery in two rotations (14:00, 14:45)"),
    ("15:45", "Exercise", "Lessons learned; your Monday-morning plan"),
    ("16:35", "Closing", "Final questionnaire, certificates, resources"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One minute on the shape of the day: this morning the "
     "learners finish and deliver their mini-project, then check it; this afternoon they show it and look back. "
     "The message: today, finishing beats starting."),
    ("Sprint", "A short period of work (about 3 complexity points) opened with /gse-plan and closed with a delivery; "
     "the learners run several since day 5, in Full mode. The last one ends at 11:30 with the final delivery."),
    ("Empty shells", "Parts of the app that look finished but do nothing: a button without action, a function that "
     "only raises NotImplemented, a TODO left by the agent. Coding agents produce them often; the learners hunt "
     "them before the delivery."),
    ("README", "The file README.md at the root of the repository, the first thing GitHub shows. Today it becomes "
     "the project card: what the app does, how to run it, its known limits (slide « README: Your Project Card »)."),
    ("Deliver", "/gse-deliver merges the sprint's reviewed task branches into main, after /gse-review (Full mode, as on "
     "CalcApp)."),
    ("Tag the demo version", "A git tag is a fixed name on one commit, like the restart tags of CalcApp this week. The "
     "learners put the tag demo on the delivered commit, so the afternoon demo runs exactly that version."),
    ("Code freeze", "From 12:00, no more change to the app's code: the learners only rehearse their demo. A late "
     "change is the classic way to break a demo."),
    ("EU AI Act", "The European Union's regulation on artificial intelligence (2024), seen on day 1: risk levels "
     "and transparency. With licences, secrets and personal data, it is the 12:15 project audit."),
    ("Gallery", "Like an art gallery: half of the room stays at their laptop and demonstrates, the other half "
     "walks from project to project; then they swap (14:00 and 14:45)."),
    ("Lessons learned · Monday-morning plan", "Keep / change / drop in groups, then each learner writes one "
     "concrete change to start at work on Monday."),
    ("Closing", "Final questionnaire (15 min), certificates of attendance, what the learners keep after the course."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(68):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 6 — Finish, Show, Look Back", tag=t.div, toc_lvl="1",
                             label="Day 6 agenda")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 6 — Finish, Show, Look Back", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("14% 16% 66%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, sheet), (bs.txt, topic)] for time, sheet, topic in ROWS])
            st_write(bs.foot, "This morning: finish, deliver, audit. This afternoon: show, look back.", tag=t.div)
