"""Slide — Recall of days 1-2: what you did by hand, and what it cost (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Recall styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "recall_hand_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « which of these costs did you feel yesterday? » "
     "The message: everything on the left worked, but you had to carry it in your head; a method carries it for you."),
    ("Vibe coded FreeSelfApp", "Day 1: you asked the AI for a small app (FreeSelfApp) and accepted what came, "
     "without requirements, tests or review. VibeCoding = coding by feel, trusting the AI."),
    ("A plan of small, testable tasks", "Day 2: before coding CalcApp, you split the work into short tasks, each "
     "with a check that proves it is done (docs/plan.md)."),
    ("Tests first, one branch per task", "Reminder of TDD (test-driven development): write the test, see it fail, "
     "then let the agent write the code. Each task on its own git branch, so a bad task can be dropped."),
    ("Reviewed the diff, triaged, refused", "You read the diff (the lines the agent added or removed), sorted the "
     "problems by importance (triage) and refused changes you did not want."),
    ("Shipped CalcApp v0.1", "Day 2 ended with a first working version of CalcApp: two pages, add an expense "
     "saved in the browser, its tests."),
    ("Re-explaining the project", "The agent forgets between sessions: only what is written in files (AGENTS.md, "
     "the plan) survives."),
    ("No trace of your decisions", "Why you chose one option over another was nowhere written down — a week later "
     "nobody, you included, knows why."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(104):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Days 1-2, by Hand", tag=t.div, toc_lvl="+1", label="Recall of days 1-2")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Days 1-2, by Hand", entries=_NOTES, position="left",
                                     width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(420px, 1fr))", gap="32px") as g:
                with g.cell():
                    st_write(bs.label, "What you did", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "Vibe coded FreeSelfApp")
                        with l.item(): st_write(bs.body, "Wrote a plan of small, testable tasks")
                        with l.item(): st_write(bs.body, "Tests first, one branch per task")
                        with l.item(): st_write(bs.body, "Reviewed the diff, triaged, refused")
                        with l.item(): st_write(bs.body, "Shipped CalcApp v0.1")
                with g.cell():
                    st_write(bs.label, "What it cost", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "Re-explaining the project to the agent")
                        with l.item(): st_write(bs.body, "Keeping the plan up to date yourself")
                        with l.item(): st_write(bs.body, "Remembering every check, every time")
                        with l.item(): st_write(bs.body, "No trace of your decisions")
            st_write(bs.foot, "Today: why a method helps — then a method that runs this loop for you, and shows you each step.", tag=t.div)
