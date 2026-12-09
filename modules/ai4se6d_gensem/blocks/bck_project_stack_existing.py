"""Slide — Day 5, for a learner who improves a project they already had: keep its technology, write the deployment
contract as a requirement now, adapt the project later, in any sprint (NG, 2026-12-09: « un projet existant puisse
être adapté à la pile pour le déploiement, éventuellement par la suite et pas dès le début »; board d56a
« existant=slide »). The adapt prompt is the stop-gap until the kit's `tutor stack --adapt / --check` exists.
Paths and the list of stacks come from bck_project_stack_start (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from blocks.bck_project_stack_start import STACKS, STARTERS


class BlockStyles:
    """Existing project styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_exist_step")
    label = Style.create(s.project.titles.label + s.center_txt, "stack_exist_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_exist_foot")
bs = BlockStyles


def _requirement(folder: str) -> str:
    return (f"The app meets the deployment contract of {STARTERS}/{folder}/STACK.md: "
            "the same install, test, build and start commands, port and DATA_DIR as its Dockerfile.")


def _adapt(folder: str) -> str:
    return (f"Read {STARTERS}/{folder}/STACK.md and its Dockerfile. Adapt my project so that this Dockerfile "
            "builds and runs it: same commands, port and DATA_DIR. Explain each change.")


_NOTES = [
    ("Trainer action", "Learners do it — only the learners who improve a project they already had (the others "
     "installed a stack on the previous slide). About 5 minutes now; the adaptation itself comes in a later sprint."),
    ("Keep your technology", "The project keeps its language and structure; it does not install a starter (tutor "
     "stack refuses a folder that already holds application code)."),
    ("The deployment contract", "What the stack's Dockerfile expects: the install, test, build and start commands, "
     "the port read from PORT, the data under DATA_DIR, and the page / answering 200. Written now as a "
     "non-functional requirement, so GSE-One plans and reviews it like any other."),
    ("Later, in any sprint", "When the learner wants to deploy: a task « adapt to the stack contract » in a sprint "
     "(/gse-backlog, then /gse-plan), produced with the prompt of step 2, then the optional deployment appendix."),
    ("Language", "Node/TypeScript project: the TypeScript contract. Python project: the Python contract. Another "
     "language (Java, PHP…): no course stack fits; the project is shown on the laptop in the demo."),
    ("Coming in the kit", "tutor stack <name> --adapt (copies only the deployment layer) and tutor stack --check "
     "(lists what is missing) will replace the prompt of step 2 (ss2-ul-gse, after 2026-12-10)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Existing Project: Keep Your Technology", tag=t.div, toc_lvl="+1",
                             label="Existing project")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Existing Project: Keep Your Technology",
                                     entries=_NOTES, position="left", width="60vw")
        with st_zoom(82):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.body, "For a project you already had before the course: you do not install a stack.",
                     tag=t.div)
            st_space("v", "1vh")
            st_write(bs.step, "1. Now, at your first /gse-reqs, add this requirement (your project's language):",
                     tag=t.div)
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                for label, _name, folder, _check in STACKS:
                    with g.cell():
                        st_write(bs.label, label, tag=t.div)
                        with st_zoom(120):
                            st_code(s.none, code=_requirement(folder), language="text", line_numbers=False)
            st_write(bs.step, "2. Later, in the sprint you choose, adapt your project with this prompt in opencode:",
                     tag=t.div)
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                for label, _name, folder, _check in STACKS:
                    with g.cell():
                        st_write(bs.label, label, tag=t.div)
                        with st_zoom(120):
                            st_code(s.none, code=_adapt(folder), language="text", line_numbers=False)
            st_write(bs.foot, "Another language? You show your project on your laptop in your demo.", tag=t.div)
