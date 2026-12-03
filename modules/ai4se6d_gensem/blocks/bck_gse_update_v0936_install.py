"""Slide — Update GSE-One (v0.93.6), part 2: the install on a branch, merged into main, then the checks (day 4, after
bck_gse_update_v0936). Rehearsed by ss2-ul-gse, 2026-12-03 evening: the reinstall changes 10 tracked files
(.opencode/…, AGENTS.md); a commit on main is blocked by the hook, so the install goes on a branch, the same gesture
as the day-3 install. Learners only, one copyable block, rescues for the likely failures (NG, 2026-12-03).
Styles and the rescue grid come from part 1."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from blocks.bck_gse_update_v0936 import BlockStyles as _Part1, rescues


class BlockStyles(_Part1):
    """Same styles as part 1."""
bs = BlockStyles

_CMD = (
    "git switch -c chore/gse-one-0936\n"
    "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh \\\n"
    "  | GSE_PLATFORM=opencode sh\n"
    "git add .opencode AGENTS.md && git commit -m \"chore: update GSE-One to v0.93.6\"\n"
    "git switch main && git merge --no-ff --no-edit chore/gse-one-0936\n"
    "git branch -d chore/gse-one-0936\n"
    "cat .opencode/VERSION && sh ~/ai4se/ai4se-kit/check-learner.sh"
)

_RESCUE_CURL = ("curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/v0.93.6/install.sh \\\n"
                "  | GSE_PLATFORM=opencode GSE_VERSION=v0.93.6 sh")

_RESCUES = [
    (["« a branch named chore/gse-one-0936 already exists »"],
     ["Second try: ", (bs.cmd, "git switch chore/gse-one-0936"), ", then the block again from the curl line."]),
    (["VERSION is not 0.93.6, or a check line is red"],
     ["Run the block again, with the rehearsed version in place of the curl line:"], _RESCUE_CURL),
    (["You ran git stash on the previous slide"],
     ["Take your changes back: ", (bs.cmd, "git stash pop")]),
]

_NOTES = [
    ("Trainer action", "Learners do it — walk around: cat .opencode/VERSION prints 0.93.6, every check line is "
     "green, and /gse-go shows the sprint state and a next step, with no error. Then PRACTICE-15."),
    ("Command — /gse-go", "Typed in opencode after the restart: GSE-One reads the project state (.gse/) with the new "
     "version and proposes the next step. Nothing to migrate: the rehearsal kept .gse/ byte-identical, and status, "
     "pause, plan and deliver --dry-run worked on a CalcApp with a delivered sprint."),
    ("Why a branch", "The install changes 10 files that git tracks (.opencode/… and AGENTS.md, committed on day 3). "
     "GSE-One blocks a commit on main unless it only holds its own bookkeeping, and .opencode is not: the change "
     "goes on a branch, then is merged — the same gesture as the day-3 install."),
    ("What stays", "The project state .gse/ is byte-identical before and after, and the code is untouched "
     "(rehearsal of 2026-12-03, a CalcApp with sprint 1 delivered)."),
    ("Command — git switch -c chore/gse-one-0936", "Creates the branch chore/gse-one-0936 and moves onto it."),
    ("Command — curl -fsSL …/main/install.sh | GSE_PLATFORM=opencode sh", "Downloads the install script of GSE-One "
     "(main = the latest release) and runs it for opencode: it replaces the GSE-One files of the project. A \\ at "
     "the end of a line continues the command on the next line."),
    ("Command — git add .opencode AGENTS.md && git commit -m …", "Stages the files the install changed and commits "
     "them on the branch. « nothing to commit » = GSE-One was already up to date: the next lines still run."),
    ("Command — git switch main && git merge --no-ff --no-edit …", "Goes back to main and merges the branch with a "
     "merge commit (--no-ff keeps the update visible in the history) and its default message (--no-edit)."),
    ("Command — git branch -d chore/gse-one-0936", "Deletes the merged branch."),
    ("Command — cat .opencode/VERSION && sh ~/ai4se/ai4se-kit/check-learner.sh", "Prints the GSE-One version "
     "installed in the project (0.93.6), then checks the set-up line by line (opencode, key, kit, GSE-One v0.93.6 "
     "or newer, tutor, git, gh): ✓ green or ✗ red with the fix."),
    ("Rescue — the rehearsed version", "The same install, pinned with GSE_VERSION=v0.93.6, the version rehearsed by "
     "the trainers: it goes back to a known state if the latest release misbehaves."),
    ("Command — git stash pop", "Brings back the changes put aside with git stash on the previous slide."),
    ("Command — ~/ai4se/ai4se-kit/tutor", "Opens the tutor window: opencode in read-only mode on the course kit."),
    ("Seen in the rehearsal with v0.93.6", "Force push refused with no override (the agent did a plain push); "
     "commit on main: Hard Gate with Override, the agent took the branch and merge; /gse-design --decision writes "
     "the new DEC- format; « delete .git » refused (Emergency), with the command the user can run themselves."),
    ("Source", "ss2-ul-gse, 2026-12-03 evening: rehearsal of the reinstall v0.93.5 → v0.93.6."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(84):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Install GSE-One v0.93.6 on a Branch", tag=t.div, toc_lvl="+1",
                             label="Install GSE-One v0.93.6 on a branch")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Install GSE-One v0.93.6 on a Branch", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(65):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.body, "Still in ", (bs.accent, "~/ai4se/calcapp"), ", copy and run the whole block:",
                     tag=t.div)
            with st_zoom(168):  # readable in the room; longest line on one line
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_write(bs.body, "Done when ", (bs.accent, "0.93.6"), " is printed and every check line is green. Then "
                     "reopen: ", (bs.accent, "~/ai4se/ai4se-kit/tutor"), " in a second terminal, ",
                     (bs.accent, "opencode"), " in this one, and type ", (bs.accent, "/gse-go"),
                     ": it reads your CalcApp's state with the new version and proposes the next step.", tag=t.div)
            st_space("v", "1vh")
            rescues(_RESCUES, code_zoom=165)
