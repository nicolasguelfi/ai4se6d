"""Slide — The mini-project sprint in Lightweight mode: PLAN → REQS → PRODUCE → DELIVER, milestones (edition 2).

Spec gensem §13.2 — Lightweight Mode: no TESTS / REVIEW / FIX / COMPOUND activity; a minimal test
strategy is generated at PRODUCE; DELIVER Step 1.6 runs a minimal integrity pass (devil's advocate,
at most 5 findings, HIGH findings gate the merge).
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Lightweight loop styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.table_label + s.center_txt, "lw_loop_step")
    cmd = Style.create(s.project.titles.table_cell + s.text.fonts.font_monospace + s.project.colors.accent + s.center_txt,
                       "lw_loop_cmd")
    body = s.project.titles.body
    label = s.project.titles.label
    inline = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "lw_loop_inline")
bs = BlockStyles

STEPS = [("Plan", "/gse-plan"), ("Requirements", "/gse-reqs"), ("Production", "/gse-produce"), ("Delivery", "/gse-deliver")]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: the same loop as CalcApp on days 3-4, "
     "shorter; the learner drives it alone on the mini-project until day 6, 11:30."),
    ("Lightweight mode", "One of GSE-One's three modes (Micro, Lightweight, Full), chosen on day 4 from the project's "
     "complexity. For a simple project (few dependencies, one component, no database): four activities instead "
     "of the full cycle."),
    ("Command — /gse-plan", "Plans the sprint: tasks sized in complexity points, ordered, written to the sprint "
     "plan; ends with a Gate where the learner changes or accepts the plan."),
    ("Command — /gse-reqs", "Elicits the requirements by asking questions; each requirement gets testable acceptance "
     "criteria (Given / When / Then). No task can be produced without a requirement."),
    ("Command — /gse-produce", "Produces the tasks one by one, each on its own git branch, its acceptance test first."),
    ("Command — /gse-deliver", "Merges the produced tasks into main, tags the version and closes the sprint."),
    ("No tests, review, fix or capitalisation step", "Full mode has /gse-tests, /gse-review, /gse-fix and "
     "/gse-compound (capitalisation: writing down what the sprint taught). Lightweight drops them to save time."),
    ("Minimal integrity check", "Since review is skipped, /gse-deliver runs a short check of the agent's own work "
     "before the merge (its « devil's advocate »): do the libraries and functions used really exist, are the "
     "versions right, are critical claims verified. At most 5 findings."),
    ("HIGH", "The highest severity of a finding (HIGH, MEDIUM, LOW). A HIGH finding blocks the merge until the "
     "learner decides at a Gate: fix it now, or accept the risk (recorded as a decision)."),
    ("Complexity points", "GSE-One's unit of size for a task: code complexity added, AI generation effort and human "
     "review effort, as one number. 8 to 10 points: the size the course sets for this sprint."),
    ("Command — /gse-backlog", "Adds an idea to the backlog, the list of work for later, so that it does not enter "
     "this sprint."),
    ("Gate and the 3-question grid", "A Gate is a decision GSE-One asks the user to take. The grid of day 3: Do I "
     "understand what is proposed? What do I lose if it is wrong? Would I have chosen differently?"),
    ("Milestones", "Fixed checkpoints: day 5, 16:30, plan and requirements validated by the trainer; day 6, 11:30, "
     "the first delivery; 12:00, the freeze (no more changes before the presentations)."),
    ("Source", "GSE-One spec §13.2 Lightweight Mode; /gse-deliver Step 1.6 Minimal Integrity Pass."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(62):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Sprint, in Lightweight Mode", tag=t.div, toc_lvl="+1",
                             label="The Lightweight sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Sprint, in Lightweight Mode", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(4, 1fr)", gap="10px", cell_styles=s.project.containers.table_normal_cell) as g:
                for i, (step, cmd) in enumerate(STEPS):
                    with g.cell():
                        st_write(bs.step, step + ("  →" if i < len(STEPS) - 1 else ""), tag=t.div)
                        st_write(bs.cmd, cmd, tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "No tests, review, fix or capitalisation step: a small test strategy "
                                        "is generated at production, and delivery runs a ", (bs.label, "minimal integrity check"),
                                        " (at most 5 findings; a HIGH-severity one stops the merge until you decide)")
                with l.item(): st_write(bs.body, "8 to 10 complexity points; every extra idea goes to ",
                                        (bs.inline, "/gse-backlog"))
                with l.item(): st_write(bs.body, "The 3-question grid at every Gate; push before each break")
                with l.item(): st_write(bs.body, (bs.label, "Milestones"), ": day 5 16:30 plan and requirements validated · "
                                        "day 6 11:30 first delivery · 12:00 freeze")
