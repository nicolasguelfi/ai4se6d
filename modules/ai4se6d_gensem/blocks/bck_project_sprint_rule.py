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
from two_ways import code, manual, step, where
from blocks.bck_project_stack_start import PROJECT


class BlockStyles:
    """Sprint rhythm styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "sprint_rule_step")
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "sprint_rule_foot")
bs = BlockStyles

_BUDGET = 'Set my sprint budget to 3 complexity points in ".gse/config.yaml".'
_SPRINT = "/gse-plan --strategic"
_DELIVER = "/gse-deliver"
_PUSH_PROMPT = 'Push every branch of this project to "origin" and show me the result.'
_PUSH = f"cd {PROJECT} && git push --all origin"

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
        with st_zoom(70):  # tuned by measure (bottom <= 1000 px)
            where("Everything happens in opencode, in your project.")
            step("1. Once, before your first sprint, type:")
            code(_BUDGET)
            step("2. Open each sprint, then run the cycle:")
            code(_SPRINT, language="bash")
            step("3. Close each sprint:")
            code(_DELIVER, language="bash")
            step("4. Push, then open the next sprint (step 2), at your own pace:")
            code(_PUSH_PROMPT)
            manual([("say", "Step 4 in a second terminal (opencode stays open in the first one):"),
                    ("code", _PUSH)], title="Manual variant of step 4 — in a terminal", zoom=80)
            st_space("v", "1vh")
            st_write(bs.foot, "After each push, your trainer reads your project and can leave advice. "
                     "You see it when you open a later sprint: you accept it, keep it for later, or decline it.",
                     tag=t.div)
            st_write(bs.foot, "Delivered an increment? Deploying it is optional: « Appendix — Deploy Your Project », "
                     "at the end of the book.", tag=t.div)
