"""Slide — Day 6 agenda: last sprints, closure at 15:00, demo and final review, discussion, questionnaire (NG, 2026-12-09)."""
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
    ("1", "Exercise", "Your last sprints, at your own pace: 3 points, deliver, push"),
    ("2", "Exercise", "The last task: empty shells and README"),
    ("3", "Exercise", "Your final demo slides, with opencode in your GSE-One session"),
    ("4", "Exercise", "Deliver, tag the demo version, push: after it, no more change"),
    ("5", "Closure", "Hand in your sessions, in a plain terminal"),
    ("6", "Review", "Your demo and final review: each participant, about 11 minutes"),
    ("7", "Closing", "Open discussion on the training (15 minutes), then the questionnaire (15 minutes)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One minute on the shape of the day: this morning the "
     "learners run their last sprints at their own pace until the closure at 15:00; then they show it and look back. "
     "The message: today, finishing beats starting."),
    ("Sprint", "A short period of work (3 complexity points) opened with /gse-plan and closed with a delivery; "
     "the learners run several since day 5, in Full mode. The last one ends with the final delivery (14:30), before the closure (15:00)."),
    ("Empty shells", "Parts of the app that look finished but do nothing: a button without action, a function that "
     "only raises NotImplemented, a TODO left by the agent. Coding agents produce them often; the learners hunt "
     "them before the delivery."),
    ("README", "The file README.md at the root of the repository, the first thing GitHub shows. Today it becomes "
     "the project card: what the app does, how to run it, its known limits (slide « README: Your Project Card »)."),
    ("Deliver", "/gse-deliver merges the sprint's reviewed task branches into main, after /gse-review (Full mode, as on "
     "CalcApp)."),
    ("Tag the demo version", "A git tag is a fixed name on one commit, like the restart tags of CalcApp this week. The "
     "learners put the tag demo on the delivered commit, so the afternoon demo runs exactly that version."),
    ("Final demo slides", "About 14:00, 30 minutes: opencode in the GSE-One session writes docs/demo/slides.md "
     "(intro, delivered, numbers, GSE-One opinion); the learner writes the opinion and checks the numbers (slides « "
     "Prepare Your Final Demo », « Finish Your Demo Slides »)."),
    ("Hand in the sessions", "14:50, 10 minutes, PRACTICE-26: tutor sessions, in a plain terminal, zips the opencode "
     "sessions with the room's password and sends them to the trainer; it must say « Received ». This is the "
     "closure (15:00)."),
    ("Code freeze", "From the delivery (14:30), no more change to the app's code: the demos start. A late "
     "change is the classic way to break a demo."),
    ("EU AI Act", "The European Union's regulation on artificial intelligence (2024), seen on day 1: risk levels "
     "and transparency. With licences, secrets and personal data, it is one line of the README and one point of "
     "the final review."),
    ("Demo and final review", "From 15:00, in plenary, 8 participants, about 11 minutes each (7 min of slides, about "
     "3 min of live app, 1 min to change screens); ethics and the Monday-morning plan are questions of the open "
     "discussion."),
    ("Closing", "16:30 open discussion on the training (15 min), 16:45 the evaluation questionnaire (15 min), then "
     "certificates and resources."),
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
            row_grid("14% 16% 66%", header=[(bs.hdr, "Order"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, sheet), (bs.txt, topic)] for time, sheet, topic in ROWS])
            st_write(bs.foot, "Finish first; then show and look back.", tag=t.div)
