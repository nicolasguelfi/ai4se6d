"""Slide — Appendix: adapt an existing project to the deployment contract of a course stack, in the sprint the learner
chooses (NG, 2026-12-09: « un projet existant puisse être adapté à la pile pour le déploiement, éventuellement par la
suite »). Kit 979bc2b (ss2-ul-gse): `tutor stack <name> --adapt` copies only the deployment layer and lists what is
not met; `--check` confirms. Commands and prompt come from bck_project_stack_existing (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, per_stack, step, who
from blocks.bck_project_stack_start import STACKS
from blocks.bck_project_stack_existing import _PROMPT, _adapt, _check


class BlockStyles:
    """Adapt styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_adapt_step")
    label = Style.create(s.project.titles.label + s.center_txt, "stack_adapt_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_adapt_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — only the learners whose existing project kept its technology, as a task "
     "of a sprint (/gse-backlog, then /gse-plan), before deploying it with the rest of the appendix."),
    ("Command — tutor stack <name> --adapt", "Copies only the deployment layer of the stack (Dockerfile, "
     ".dockerignore, STACK.md, missing .gitignore lines), never application code, then prints what is not met yet "
     "and the prompt of step 2."),
    ("The contract", "The ARG lines at the top of the Dockerfile: TypeScript PORT, TEST_CMD, BUILD_CMD, BUILD_OUT, "
     "START_CMD, HEALTH_PATH; Python PORT, TEST_CMD, APP_MODULE, HEALTH_PATH. A value changes only there."),
    ("Python package", "Python code that is not in a folder app/: add --set APP_MODULE=<package> to the --adapt "
     "command (the trainer helps)."),
    ("Command — tutor stack <name> --check", "Prints « Deployment contract … met » or the list of unmet items; met = "
     "the requirement of the previous slide is satisfied."),
]


CHECK_TITLE = "Existing Project: Check the Stack"  # step 3, on its own slide (split, NG 2026-12-10)


def render(part: str) -> None:
    """part « make »: steps 1-2 (adapt, prompt); part « check »: step 3 (check until « met »)."""
    title = "Existing Project: Adapt to a Stack" if part == "make" else CHECK_TITLE
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(76):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, title, tag=t.div, toc_lvl="+1",
                             label="Adapt an existing project" if part == "make" else "Check the stack")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {title}", entries=_NOTES, position="left", width="60vw")
        if part == "make":
            with st_zoom(76):  # tuned by measure (bottom <= 1000 px)
                who("a project you already had, to deploy it.")
                before([("You are in opencode, in the project you already had, and an increment is delivered and "
                         "pushed.", "Slide « Your Rhythm: Deliver, Then Push ».")])
                step("1. Ask opencode to add the deployment layer of your project's language:")
                per_stack(STACKS, lambda st_: f'Run "{_adapt(st_[1])}" in this project and show me what it printed.',
                          1, zoom=125)
                step("2. Then type:")
                code(_PROMPT, zoom=115)
                st_space("v", "2vh")
                st_write(bs.foot, f"Step 3: next slide, « {CHECK_TITLE} ».", tag=t.div)
        else:
            with st_zoom(92):  # tuned by measure (bottom <= 1000 px)
                who("a project you already had, to deploy it.")
                before([("You are in opencode, and steps 1 and 2 are done.",
                         "Slide « Existing Project: Adapt to a Stack ».")])
                step("3. Check, until it says « met »:")
                per_stack(STACKS, lambda st_: f'Run "{_check(st_[1])}" and show me the result.', 3, zoom=125)
                st_space("v", "2vh")
                st_write(bs.foot, "Prefer the terminal? The next two slides give the whole manual path.", tag=t.div)


def build():
    render("make")
