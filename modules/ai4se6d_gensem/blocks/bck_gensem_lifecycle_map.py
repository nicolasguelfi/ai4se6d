"""Slide — The GSE-One lifecycle and its commands, phase by phase (April p. 65, 67, 71, 78; checked against
gse-one-spec.md §3.10 « Commands by Lifecycle Phase »; NG, j34e « lifecycle=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Lifecycle map styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "lcmap_th")
    phase = Style.create(s.project.titles.table_label, "lcmap_phase")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.table_cell
                       + Style("white-space: nowrap;", "lcmap_nowrap"), "lcmap_cmd")  # a command never splits
    sep = s.project.titles.table_cell
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.body_accent + s.center_txt, "lcmap_foot")
bs = BlockStyles

_COLS = "26% 40% 32%"
ROWS = [
    ("Onboarding", "/gse-hug", "Your profile; the project is set up"),
    ("Discovery and planning", "/gse-collect · /gse-assess · /gse-plan", "What exists, what is missing, the sprint"),
    ("Development", "/gse-reqs · /gse-design · /gse-preview · /gse-tests · /gse-produce", "Specify, design, test, build"),
    ("Quality and delivery", "/gse-review · /gse-fix · /gse-deliver", "Check, fix, ship"),
    ("Capitalisation", "/gse-compound · /gse-integrate", "Learn from the sprint"),
    ("Any time", "/gse-status · /gse-health · /gse-backlog · /gse-pause · /gse-resume …", "Where am I, and the rest"),
]


def _commands(cmds: str):
    """A row_grid cell: the commands joined by « · », each one unbroken."""
    parts = []
    for i, c in enumerate(cmds.split(" · ")):
        parts += ([" · "] if i else []) + [(BlockStyles.cmd, c)]
    return (BlockStyles.sep, *parts)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Point at the row of each exercise: discover (onboarding, "
     "discovery), plan, requirements and design today; tests, production, review, delivery and capitalisation tomorrow. "
     "The message: one sprint goes through every row, and /gse-go chains them for you."),
    ("Sprint", "One turn of the cycle: a few tasks, planned, specified, built, checked and delivered. In GSE-One a "
     "sprint is bounded by a budget of complexity points, not by a number of weeks (next slides)."),
    ("Phase", "A group of commands used together. The spec numbers them LC00 (onboarding), LC01 (discovery and "
     "planning), LC02 (development, quality and delivery) and LC03 (capitalisation); the codes are not needed on "
     "screen."),
    ("Command — /gse-hug", "The onboarding interview: your profile (level, language, how much you want to decide), "
     "written to .gse/profile.yaml. It also checks that the folder is a git repository and creates .gse/."),
    ("Command — /gse-collect", "Inventories what already exists in the project (code, docs, tests) and, on request, "
     "in other sources; open GitHub issues can be imported into the backlog."),
    ("Command — /gse-assess", "Compares what exists with the project goals: the gaps and the risks."),
    ("Command — /gse-plan", "Moves tasks from the backlog into the sprint and writes the living plan, "
     ".gse/plan.yaml (order, complexity budget, sprint branch)."),
    ("Command — /gse-reqs", "The requirements: first a conversation in plain words, then functional and "
     "non-functional requirements (REQ-…) with testable acceptance criteria."),
    ("Command — /gse-design", "Shows you the decisions that structure the sprint — components, data, interfaces, "
     "technologies — and you choose at a Gate; each one is written in design.md (DES-…), the Gate in the decision "
     "journal (DEC-…)."),
    ("Command — /gse-preview", "Shows what will be built before building it: a written description (screens, API "
     "examples, a diagram) or a minimal runnable skeleton of the app."),
    ("Command — /gse-tests", "The test strategy, the tests themselves, their execution and the evidence (test "
     "reports)."),
    ("Command — /gse-produce", "Builds a task: creates its branch and its worktree (a separate folder for that "
     "branch), writes the acceptance test first when the strategy asks for it, then the code, and runs the tests."),
    ("Command — /gse-review", "Reviews the sprint's changes from several angles (independent reviewer sub-agents), "
     "including a devil's advocate that challenges the agent's own work."),
    ("Command — /gse-fix", "Fixes the review findings on a fix branch, each fix traced to its finding."),
    ("Command — /gse-deliver", "Merges the reviewed branches into main, tags the release, writes the release notes "
     "and removes the merged branches and worktrees."),
    ("Command — /gse-compound", "Capitalises the sprint's lessons on three axes: the project (compound.md), the "
     "method itself, and your skills."),
    ("Command — /gse-integrate", "Routes those lessons where they belong: project rules, a feedback issue to the "
     "GSE-One authors, your learning notes."),
    ("Command — /gse-status", "Where am I: sprint, phase, artefacts, health, branches. It changes nothing."),
    ("Command — /gse-health", "The project health score from 0 to 10, on 8 dimensions (requirements covered by tests, "
     "tests passing, review findings, budget, git hygiene…)."),
    ("Command — /gse-backlog", "The list of all tasks: the pool (not planned yet) and the current sprint."),
    ("Command — /gse-pause · /gse-resume", "Pause commits the unsaved work and writes a checkpoint; resume reloads it "
     "and tells you where you stopped. « … » = a few more cross-cutting commands (/gse-task, /gse-learn, "
     "/gse-audit, /gse-deploy)."),
    ("Command — /gse-go", "The orchestrator: it reads the project state, proposes the next group of commands and "
     "chains them, with a Gate between them."),
    ("Source", "GSE-One spec §3.1-§3.9 (commands) and §3.10 (commands by lifecycle phase, LC00 to LC03 and the "
     "cross-cutting commands); April edition p. 65, 67, 71. The plan is cross-cutting too: the agent keeps it up to "
     "date in every phase."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(68):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "One Sprint, Phase by Phase", tag=t.div, toc_lvl="+1",
                             label="The GSE-One lifecycle")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — One Sprint, Phase by Phase", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, header=[(bs.hdr, h) for h in ("Phase", "Commands", "What for")],
                     rows=[[(bs.phase, phase), _commands(cmds), (bs.txt, what)] for phase, cmds, what in ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "You do not need to remember it: /gse-go finds where you are and proposes the next step.",
                     tag=t.div)
