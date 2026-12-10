"""Slide — Day 5, before the first sprint: install the starter of one of the two course stacks into the mini-project
(NG, 2026-12-09: two stacks only, TypeScript or Python with SQLite, deployable with no deployment skill; « c'était ce
que j'ai fait l'année passée et ça a bien fonctionné »).

Commands confirmed by ss2-ul-gse (kit): `tutor stack` lists the stacks found under starters/*/stack.json; `tutor stack
<name>` copies that starter into the current folder, never overwrites a file, never writes into docs/, .gse/,
.opencode/, .git/, AGENTS.md or .env; the app name comes from the folder name. Agent guide: STACK.md at the root.
"""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, per_stack, step, who


class BlockStyles:
    """Stack start styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_start_step")
    label = Style.create(s.project.titles.label + s.center_txt, "stack_start_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_start_foot")
bs = BlockStyles

KIT = "~/ai4se/ai4se-kit"
PROJECT = "~/ai4se/miniproject"
STARTERS = f"{KIT}/starters"
# (label, stack name for `tutor stack`, starter folder, local check) — one entry per course stack; the other
# slides of the stack (choose, existing project) import this list
STACKS = [
    ("TypeScript", "ts", "webapp-ts", "npm install && npm run test:run"),
    ("Python", "py", "webapp-py", "uv sync && uv run pytest"),
]

_SAVE = 'git add . && git commit -m "chore: start from the course stack" && git push origin main'
_PROMPT = ('Read "STACK.md" and follow it for every change. My project is described in "docs/project.md": the '
           "example of the starter is only a model.")

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, before their first sprint, about 10 minutes. Check that "
     "each learner picks the stack written on their card; a card with another technology moves to one of the two "
     "now (NG, 2026-12-09)."),
    ("The two course stacks", "TypeScript: Vite + React pages and a small Node server with its API, SQLite. Python: "
     "FastAPI with its pages and API, SQLite. Each starter already has its tests, its Dockerfile and its data "
     "folder: /gse-deploy uses that Dockerfile as it is."),
    ("Command — tutor stack", "Without a name: lists the stacks of the kit. With a name: copies that starter into "
     "the current folder. It never overwrites a file and never touches docs/, .gse/, .opencode/, AGENTS.md or "
     ".env; it prints what it copied and what it skipped. The app takes the name of the folder."),
    ("Data", "The app keeps its data in a SQLite file in the folder given by DATA_DIR: ./data on the laptop "
     "(ignored by git), /data on the server after `tutor data`."),
    ("Opencode first", "The prompt makes opencode run the same commands as the manual variant; git push asks the "
     "learner's approval (opencode permission « ask »). The manual variant leaves opencode with /exit and starts it "
     "again at the end, so the path stays in one terminal."),
    ("Check that it runs", "TypeScript: npm install, then the tests once (npm run test:run — not npm test, which "
     "starts Vitest in watch mode and never returns). Python: uv sync, then the tests (pytest). Green tests before "
     "the first sprint."),
    ("STACK.md", "The guide of the stack for the agent, at the root of the project: structure, where to add a "
     "table, a route, a page and a test, how to run and deploy. The prompt makes opencode follow it."),
    ("Tool versions", "tutor stack checks the tools the stack needs (TypeScript: Node 22.13 or newer, for its "
     "built-in SQLite; Python: uv) and prints a WARNING with the upgrade command for the learner's system. The "
     "learner runs that command, opens a new terminal, then runs step 2 again."),
    (".gitignore", "tutor stack adds node_modules/, dist/, data/, .venv/ and .env.* to the project's .gitignore, "
     "so « git add . » stages only the project files."),
    ("Database name", "Each app writes its own file in DATA_DIR, named after the app: all the apps of one learner "
     "share the same /data folder on the server."),
]


def _install_prompt(stack) -> str:
    _label, name, _folder, check = stack
    return (f'In "{PROJECT}", run "{KIT}/tutor stack {name}", then "{check}". When every test passes, commit all '
            f'the files with the message "chore: start from the course stack" and push the branch "main". Show me '
            "the result.")


def _manual_lines(stack) -> str:
    _label, name, _folder, check = stack
    return "\n".join([f"cd {PROJECT} && {KIT}/tutor stack {name}", check, _SAVE, "opencode"])


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(74):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Start From Your Stack", tag=t.div, toc_lvl="+1", label="Your stack")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Start From Your Stack", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(74):  # tuned by measure (bottom <= 1000 px)
            who("a new project.")
            before([("You are in opencode, in your project, and you chose your stack.", "Slide « Choose Your Stack ».")])
            step("1. Ask opencode to install the stack you chose, test it, then save it:")
            per_stack(STACKS, _install_prompt, 1, zoom=125)
            step("2. Then type:")
            code(_PROMPT, zoom=125)
            st_space("v", "2vh")
            st_write(bs.foot, "Prefer the terminal? The next slide gives the whole manual path. "
                     "Then: slide « Collect and Assess ».", tag=t.div)
