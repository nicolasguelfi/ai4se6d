"""Slide — Day 5 milestone: what the trainer checks in plan and requirements (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Milestone styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "milestone_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "milestone_title")
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "milestone_lesson")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "milestone_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment at 15:15 — then go from learner to learner until 16:30, two minutes each, "
     "with these four checks. Learners keep working until their turn."),
    ("Milestone", "A fixed checkpoint with a yes / no answer: the plan and requirements are validated, or the "
     "learner cuts now."),
    ("About 3 complexity points", "The sum of the task sizes in the sprint plan (GSE-One's unit: code added, AI "
     "effort and review effort, as one number). Short sprints: about 3 points each, the rest waits in the backlog "
     "for the next sprints."),
    ("Each task traces to a requirement", "Every task of the plan names the requirement (REQ-…) it serves; in "
     "Full mode as in Lightweight, GSE-One does not start a task without one (unless overridden at a Gate)."),
    ("Given / When / Then", "The acceptance criteria of a requirement: Given a situation, When the user acts, Then "
     "a visible result. Example: Given an empty list, When I add « milk », Then the list shows 1 item. Each one "
     "becomes a test."),
    ("Measurable non-functional requirement", "A quality, not a function, with a number that can be checked: "
     "« the result appears in under 1 second », « every button is reachable with the keyboard ». « Fast » or "
     "« easy » are not measurable."),
    ("Backlog", "The list of work for later (/gse-backlog). Out-of-scope ideas go there instead of into the sprint."),
    ("If not, cut now", "Remove or split tasks today: cutting at 16:00 costs nothing; at 11:00 tomorrow it costs "
     "the delivery."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(68):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Milestone: Plan and Requirements", tag=t.div, toc_lvl="+1",
                             label="Day 5 milestone")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Milestone: Plan and Requirements", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(92):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.body, "What the trainer checks, in two minutes:", tag=t.div)
            st_space("v", "1vh")
            rows = [
                ("Plan", "The sprint plan holds in about 3 complexity points; each task traces to a requirement"),
                ("Requirements", "2 to 5 requirements, each with Given / When / Then"),
                ("Non-functional", "At least one measurable non-functional requirement"),
                ("Scope", "What is out of scope sits in the backlog"),
            ]
            row_grid("6% 26% 68%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "2vh")
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "Delivered by 11:30 tomorrow? If not, cut now.", tag=t.div)
            st_write(bs.foot, "From 15:15 to 16:30, one by one: keep working until your turn.", tag=t.div)
