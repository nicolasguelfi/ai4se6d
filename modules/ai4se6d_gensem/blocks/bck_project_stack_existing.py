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
from two_ways import before, who
from blocks.bck_project_stack_start import KIT, STACKS
from blocks.bck_project_card_ready import READY


class BlockStyles:
    """Existing project styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_exist_step")
    label = Style.create(s.project.titles.label + s.center_txt, "stack_exist_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_exist_foot")
bs = BlockStyles


def _requirement(name: str, label: str) -> str:
    return (f"The app meets the deployment contract of the {label} course stack: "
            f'"{KIT}/tutor stack {name} --check" says it is met.')


def _adapt(name: str) -> str:
    return f"{KIT}/tutor stack {name} --adapt"


def _check(name: str) -> str:
    return f"{KIT}/tutor stack {name} --check"


# printed by `tutor stack <name> --adapt` too (kit 979bc2b): one prompt for both stacks
_PROMPT = ('Read "STACK.md" and the "Dockerfile". Adapt my project so that this "Dockerfile" builds and runs it; '
           'change a contract value only in the "ARG" lines of the "Dockerfile". Explain each change.')

_NOTES = [
    ("Trainer action", "Learners do it — only the learners who improve a project they already had (the others "
     "installed a stack on the previous slide). About 5 minutes now; the adaptation itself comes in a later sprint."),
    ("Keep your technology", "The project keeps its language and structure; it does not install a starter (tutor "
     "stack refuses a folder that already holds application code)."),
    ("The deployment contract", "The ARG lines at the top of the project's Dockerfile, its single source: TypeScript "
     "PORT, TEST_CMD, BUILD_CMD, BUILD_OUT, START_CMD, HEALTH_PATH; Python PORT, TEST_CMD, APP_MODULE, HEALTH_PATH. "
     "Written now as a non-functional requirement that a command checks, so GSE-One plans and reviews it."),
    ("Later, in any sprint", "When the learner wants to deploy: a task « adapt to the stack contract » in a sprint "
     "(/gse-backlog, then /gse-plan). tutor stack <name> --adapt copies only the deployment layer (Dockerfile, "
     ".dockerignore, STACK.md, missing .gitignore lines), never app code, and lists what is not met; the prompt "
     "makes opencode adapt the project; --check confirms. Then the optional deployment appendix."),
    ("Python package", "Python code that is not in a folder app/: add --set APP_MODULE=<package> to the --adapt "
     "command (the trainer helps)."),
    ("Language", "Node/TypeScript project: the TypeScript contract. Python project: the Python contract. Another "
     "language (Java, PHP…): no course stack fits; the project is shown on the laptop in the demo."),
    ("Tested", "Kit 979bc2b (ss2-ul-gse, 2026-12-09): an Express project and a Flask project adapted, check « met », "
     "image built and answering; deployed healthy on the course server."),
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
        with st_zoom(75):  # tuned by measure (bottom <= 1000 px)
            who("a project you already had before the course. You keep its technology: you do not install a stack.")
            before([(f"You are in opencode, in your project, and the check of your card said « {READY} ».",
                     "Slide « Is Your Card Ready? ».")])
            st_write(bs.step, "1. Note the requirement of your project's language; you add it at your first "
                     "/gse-reqs, in your first sprint:", tag=t.div)
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                for label, name, _folder, _cmd in STACKS:
                    with g.cell():
                        st_write(bs.label, label, tag=t.div)
                        with st_zoom(135):
                            st_code(s.none, code=_requirement(name, label), language="text", line_numbers=False)
            st_space("v", "3vh")
            st_write(bs.step, "2. Next: slide « Collect and Assess ».", tag=t.div)
            st_space("v", "2vh")
            st_write(bs.body, "Later, to deploy it: the slide « Existing Project: Adapt to a Stack », in the "
                     "appendix at the end of the book. Another language (Java, PHP…): you show your project on your "
                     "laptop in your demo.", tag=t.div)
