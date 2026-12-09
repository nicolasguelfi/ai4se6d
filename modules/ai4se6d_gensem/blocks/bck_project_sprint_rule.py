"""Slide — Days 5-6: the sprint rhythm — sprints of 3 complexity points, each one delivered and pushed; the trainer
reads the pushed projects and leaves advice (NG, 2026-12-09: « faire des petits sprints de trois points de
complexité, suivis d'un push […] laisser des tickets qui seront consultés à la fin de leur sprint suivant »).

GSE-One: complexity.budget_per_sprint (default 10, gse-one/src/templates/config.yaml) — plan.md Step 4 is a hard
guardrail on it; advisor tickets = GitHub issues labelled gse-advisor, read by /gse-plan Step 0.4.
"""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Sprint rhythm styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "sprint_rule_step")
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "sprint_rule_foot")
bs = BlockStyles

_BUDGET = "Set my sprint budget to 3 complexity points in .gse/config.yaml."
_SPRINT = "/gse-plan --strategic"
_DELIVER = "/gse-deliver"
_PUSH = "cd ~/ai4se/miniproject && git push --all origin"

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type now; learners apply it until the day review (day 5) and "
     "until the closure (day 6). The message: everybody goes at their own pace; what is common is the rhythm, "
     "not a step to reach."),
    ("Your advisor work", "After each push, run Claude on the learner's repository and leave advice as GitHub "
     "issues labelled gse-advisor. The learner is already in the next sprint: the advice is read when the "
     "sprint after it opens (/gse-plan shows it first: accept, keep for later, or decline with a reason)."),
    ("Complexity budget", "GSE-One's setting complexity.budget_per_sprint in .gse/config.yaml. The default is 10: "
     "without step 1 the plan sizes sprints at 10 points. At 3, /gse-plan stops at its Gate any plan above 3 "
     "points (hard guardrail): the learner removes or splits a task."),
    ("One point", "GSE-One's rough measure of effort for one task (code added, AI effort, review effort). A 1-point "
     "task gives a short sprint; a sprint of three 1-point tasks often takes one to two hours in Full mode."),
    ("Command — /gse-plan --strategic", "Opens the sprint: first the trainer's advice, then the tasks of the sprint "
     "within the budget. Then the cycle of the previous slides: requirements, tests, production, review."),
    ("Command — /gse-deliver", "Closes the sprint: the reviewed tasks go to main. An unfinished task: « Deliver "
     "partial », the next /gse-plan proposes it again."),
    ("Command — git push --all origin", "Sends every branch to the learner's GitHub repository: the trainer reads "
     "what is on GitHub, not what is on the laptop."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Rhythm: 3 Points, Deliver, Push", tag=t.div, toc_lvl="+1",
                             label="Sprint rhythm")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Rhythm: 3 Points, Deliver, Push", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(88):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.step, "1. Once, at the start of your first sprint, type in opencode:", tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_BUDGET, language="text", line_numbers=False)
            st_write(bs.step, "2. Open each sprint in opencode, then run the cycle:", tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_SPRINT, language="bash", line_numbers=False)
            st_write(bs.step, "3. Close each sprint in opencode:", tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_DELIVER, language="bash", line_numbers=False)
            st_write(bs.step, "4. Push, in a terminal:", tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_PUSH, language="bash", line_numbers=False)
            st_write(bs.step, "5. Open the next sprint (step 2). Go at your own pace.", tag=t.div)
            st_space("v", "1vh")
            st_write(bs.foot, "After each push, your trainer reads your project and can leave advice. "
                     "You see it when you open a later sprint: you accept it, keep it for later, or decline it.",
                     tag=t.div)
            st_write(bs.foot, "Delivered an increment? Deploying it is optional: « Appendix — Deploy Your Project », "
                     "at the end of the book.", tag=t.div)
