"""Slide — A plan is a contract: a vague plan versus a good one, and what the agent watches during the sprint
(April p. 90-91, 99-100; checked against gse-one-spec.md §3.5, P10 and §14 note on PLAN; NG, j34e « plan=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Plan contract styles."""
    heading = s.project.titles.heading
    dont = Style.create(s.project.titles.table_header + s.center_txt + s.project.colors.critical, "plan_dont")
    do = Style.create(s.project.titles.table_header + s.center_txt + s.project.colors.accent, "plan_do")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "plan_txt")
    watch = Style.create(s.project.titles.body + s.center_txt, "plan_watch")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "plan_card")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. Before planning, /gse-go has already listed what "
     "exists (/gse-collect) and what is missing (/gse-assess). At the plan Gate the learners apply the grid: a task "
     "they cannot check is a vague task."),
    ("Linked to a requirement and a test", "Traceability: each task points to the requirement (REQ-…) it implements "
     "and to the test that checks it, so « done » can be verified, not just declared."),
    ("Their cost in points", "Complexity points: what a task adds in code complexity, agent work and human review "
     "(indicatively 1 point ≈ one focused hour of you + the agent)."),
    ("The rest in the backlog", "The backlog is the list of all tasks; what does not fit this sprint stays in its "
     "pool for a later sprint — nothing is lost."),
    ("The budget", "Each task costs complexity points. When planning, an overloaded sprint gives a Gate (continue, "
     "reduce, defer, discuss); during production the agent warns at 80% and asks at 100%."),
    ("Warning at 80%, Gate at 100%", "At 80% of the budget a soft guardrail: a warning, work goes on. At 100% a Gate: "
     "the agent stops and asks you whether to go over, cut or defer."),
    ("The scope drifts", "Scope = what the sprint promised to deliver. It drifts when tasks are added or grow along "
     "the way; the agent tells you (Inform), it does not block."),
    ("The living plan", "The agent re-reads the plan at every step and tells you (Inform) about budget pressure, "
     "scope drift or a velocity risk (velocity = complexity points actually consumed per sprint, against the estimate); it does not block."),
    ("Command — /gse-plan", "Moves tasks from the backlog pool into the sprint and writes .gse/plan.yaml (order, "
     "budget, sprint branch); called again during the sprint, it adjusts and reorders."),
    ("Source", "GSE-One spec §3.5 (collect, assess, plan), P10 (complexity budget), §14 note on PLAN; April edition "
     "p. 90-91, 99-100."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(115):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "A Plan Is a Contract", tag=t.div, toc_lvl="+1",
                             label="The plan as a contract")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — A Plan Is a Contract", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(2, 1fr)", gap="20px", cell_styles=bs.card) as g:
                with g.cell():
                    st_write(bs.dont, "Vague", tag=t.div)
                    st_space("v", "1vh")
                    st_write(bs.txt, "« Make it work, fix the bugs, add tests »", tag=t.div)
                    st_write(bs.txt, "No files, no order, no way to check: the agent wanders.", tag=t.div)
                with g.cell():
                    st_write(bs.do, "A contract", tag=t.div)
                    st_space("v", "1vh")
                    st_write(bs.txt, "2 or 3 tasks, each linked to a requirement and a test", tag=t.div)
                    st_write(bs.txt, "Their order, their cost in points, the rest in the backlog.", tag=t.div)
            st_space("v", "3vh")
            st_write(bs.watch, "During the sprint the agent watches the budget (warning at 80%, Gate at 100%) "
                     "and tells you when the scope drifts.", tag=t.div)
