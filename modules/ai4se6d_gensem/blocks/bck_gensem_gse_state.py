"""Slide — Where GSE-One keeps its state (.gse/), and the two commands to read it: /gse-status, /gse-backlog
(April p. 76, 79, 82; checked against gse-one-spec.md §12.1 project layout and §3.4; NG, j34e « commands=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """GSE state styles."""
    heading = s.project.titles.heading
    file = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.table_cell,
                        "gsestate_file")
    txt = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.primary + s.project.titles.body + s.bold,
                       "gsestate_cmd")
    body = s.project.titles.body
bs = BlockStyles

_COLS = "34% 64%"
FILES = [
    (".gse/profile.yaml", "Your profile: level, language, how much you want to decide"),
    (".gse/config.yaml", "The project settings: mode, git strategy, tests"),
    (".gse/status.yaml", "Where the project is: phase, health, budget"),
    (".gse/backlog.yaml", "Every task (TASK-…): in the pool or in the sprint"),
    (".gse/plan.yaml", "The living plan of the current sprint"),
    (".gse/decisions.md", "The decision journal (DEC-…)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. In the exercise the learners open profile.yaml and "
     "status.yaml, run /gse-status, and move the tasks that do not fit to the backlog. The message: the agent forgets "
     "between sessions, the files do not — and you can read and correct them."),
    (".gse/", "The folder where GSE-One keeps the project state, created by the first /gse-go (or /gse-hug). It is "
     "committed with the project, so the state survives a closed session or a new machine. YAML = a plain text "
     "format of « key: value » lines; .md = Markdown."),
    ("File — .gse/profile.yaml", "Written by the profile interview: IT level, language of the chat and of the "
     "documents, verbosity, how much you want to decide (more or fewer Gates), learning goals."),
    ("File — .gse/config.yaml", "The project settings: the mode (Micro, Lightweight, Full), the git strategy (branch "
     "per task, worktrees…), the test strategy, the guardrails, the complexity budget."),
    ("File — .gse/status.yaml", "The current state: sprint number, current phase, health score, budget used, last "
     "activity, and the counters of the coach (next slides)."),
    ("File — .gse/backlog.yaml", "Every work item, TASK-001, TASK-002…, with its status and its branch: in the pool "
     "(not planned) or in the sprint."),
    ("File — .gse/plan.yaml", "Written by /gse-plan: the tasks of the current sprint, their order, their budget and "
     "the sprint branch. « Living »: the agent updates it at every step."),
    ("File — .gse/decisions.md", "The decision journal: each decision that was explained or asked (Inform or Gate) "
     "gets an entry DEC-001, DEC-002… with the options, the choice and why."),
    ("Command — /gse-status", "Shows the sprint, the phase, the artefacts, the health and the git state; it never "
     "changes anything."),
    ("Command — /gse-backlog", "Shows the backlog: the pool (ideas not planned) and the current sprint; /gse-backlog "
     "add followed by a description adds an item to the pool. It syncs with GitHub issues when enabled."),
    ("Source", "GSE-One spec §12.1 (project layout), §3.4 (backlog), §11 (decision journal), §3.2.1 (profile "
     "dimensions); gse-one/src/templates (config.yaml, status.yaml); April edition p. 76, 79, 82."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "GSE-One's Memory Is in Files", tag=t.div, toc_lvl="+1",
                             label=".gse/, /gse-status, /gse-backlog")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — GSE-One's Memory Is in Files", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, rows=[[(bs.file, name), (bs.txt, what)] for name, what in FILES])
            st_space("v", "3vh")
            st_write(bs.body, (bs.cmd, "/gse-status"), " where am I? (it changes nothing)   ·   ",
                     (bs.cmd, "/gse-backlog"), " what is planned, what waits", tag=t.div)
