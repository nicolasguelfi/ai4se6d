"""Slide — Appendix: adapt an existing project to the deployment contract of a course stack, in the sprint the learner
chooses (NG, 2026-12-09: « un projet existant puisse être adapté à la pile pour le déploiement, éventuellement par la
suite »). Kit 979bc2b (ss2-ul-gse): `tutor stack <name> --adapt` copies only the deployment layer and lists what is
not met; `--check` confirms. Commands and prompt come from bck_project_stack_existing (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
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


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(76):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Existing Project: Adapt to a Stack", tag=t.div, toc_lvl="+1",
                             label="Adapt an existing project")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Existing Project: Adapt to a Stack", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(86):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.step, "1. In a terminal, in your project folder (your project's language):", tag=t.div)
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                for label, name, _folder, _cmd in STACKS:
                    with g.cell():
                        st_write(bs.label, label, tag=t.div)
                        with st_zoom(130):
                            st_code(s.none, code=_adapt(name), language="bash", line_numbers=False)
            st_write(bs.step, "2. In opencode, type:", tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_PROMPT, language="text", line_numbers=False)
            st_write(bs.step, "3. Check, in the terminal:", tag=t.div)
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                for _label, name, _folder, _cmd in STACKS:
                    with g.cell():
                        with st_zoom(130):
                            st_code(s.none, code=_check(name), language="bash", line_numbers=False)
            st_write(bs.foot, "« met »: your project deploys like the others, with the next slides.", tag=t.div)
