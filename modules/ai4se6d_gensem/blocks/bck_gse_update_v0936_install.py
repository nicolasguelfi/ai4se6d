"""Slide — Update GSE-One (v0.93.6), part 2: the install on a branch, merged into main, then the checks (day 4, after
bck_gse_update_v0936). Rehearsed by ss2-ul-gse, 2026-12-03 evening: the reinstall changes 10 tracked files
(.opencode/…, AGENTS.md); a commit on main is blocked by the hook, so the install goes on a branch, the same gesture
as the day-3 install. Styles and the column helper come from part 1."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from blocks.bck_gse_update_v0936 import BlockStyles as _Part1, column


class BlockStyles(_Part1):
    """Same two-colour grid as part 1."""
bs = BlockStyles

_FALLBACK = ("curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/v0.93.6/install.sh | "
             "GSE_PLATFORM=opencode GSE_VERSION=v0.93.6 sh")

_TRAINER = [
    ["Walk around: ", (bs.cmd, "cat .opencode/VERSION"), " prints 0.93.6 and ",
     (bs.cmd, "sh ~/ai4se/ai4se-kit/check-learner.sh"), " shows every line green."],
    ["A learner still red: redo steps 1 to 3 with the rehearsed version in place of the curl line: ",
     (bs.cmd, _FALLBACK)],
    ["A commit refused on main: expected (GSE-One protects main); the learner is on the branch of step 1."],
]
_LEARNER = [
    ["In ", (bs.cmd, "~/ai4se/calcapp"), ", open a branch: ", (bs.cmd, "git switch -c chore/gse-one-0936")],
    ["Install the new GSE-One: ", (bs.cmd, "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/"
     "install.sh | GSE_PLATFORM=opencode sh")],
    ["Commit its files: ", (bs.cmd, 'git add .opencode AGENTS.md && git commit -m "chore: update GSE-One to '
     'v0.93.6"')],
    ["Merge into main: ", (bs.cmd, 'git switch main && git merge --no-ff chore/gse-one-0936 -m "chore: GSE-One '
     'v0.93.6" && git branch -d chore/gse-one-0936')],
    ["Check: ", (bs.cmd, "cat .opencode/VERSION"), " prints 0.93.6; ", (bs.cmd, "sh ~/ai4se/ai4se-kit/check-learner.sh"),
     " — every line green."],
    ["Reopen: ", (bs.cmd, "~/ai4se/ai4se-kit/tutor"), " in a second terminal, then ",
     (bs.cmd, "cd ~/ai4se/calcapp && opencode"), "."],
]

_NOTES = [
    ("Trainer action", "Both do it — the trainer column is the trainer's, the learner column the learners'. Then "
     "/gse-resume (PRACTICE-15)."),
    ("Why a branch", "The install changes 10 files that git tracks (.opencode/… and AGENTS.md, committed on day 3). "
     "GSE-One blocks a commit on main unless it only holds its own bookkeeping, and .opencode is not: the change "
     "goes on a branch, then is merged — the same gesture as the day-3 install."),
    ("What stays", "The project state .gse/ is byte-identical before and after, and the code is untouched "
     "(rehearsal of 2026-12-03, a CalcApp with sprint 1 delivered)."),
    ("Command — git switch -c chore/gse-one-0936", "Creates the branch chore/gse-one-0936 and moves onto it."),
    ("Command — curl -fsSL …/main/install.sh | GSE_PLATFORM=opencode sh", "Downloads the install script of GSE-One "
     "(main = the latest release) and runs it for opencode: it replaces the GSE-One files of the project."),
    ("Command — git add .opencode AGENTS.md && git commit -m …", "Stages the files the install changed and commits "
     "them on the branch."),
    ("Command — git switch main && git merge --no-ff … && git branch -d …", "Goes back to main, merges the branch "
     "with a merge commit (--no-ff keeps the update visible in the history), then deletes the merged branch."),
    ("Command — cat .opencode/VERSION", "Prints the GSE-One version installed in the project: 0.93.6."),
    ("Command — sh ~/ai4se/ai4se-kit/check-learner.sh", "Checks the set-up line by line (opencode, key, kit, "
     "GSE-One v0.93.6 or newer, tutor, git, gh): ✓ green or ✗ red with the fix."),
    ("Command — ~/ai4se/ai4se-kit/tutor", "Opens the tutor window: opencode in read-only mode on the course kit."),
    ("Command — the rehearsed version (trainer)", "The same install, pinned with GSE_VERSION=v0.93.6, the version "
     "rehearsed by the trainers: it goes back to a known state if the latest release misbehaves."),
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
        with st_zoom(66):  # content, tuned by measure (bottom <= 1000 px)
            cols = "5% calc(36% - 0.3vw) calc(54% - 0.3vw) 5%"
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                with g.cell():
                    pass
                for i, head in enumerate(("Trainer", "Learner — one command at a time")):
                    with g.cell():
                        st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.body_cells) as g:
                with g.cell():
                    pass
                column(g, 0, _TRAINER)
                column(g, 1, _LEARNER)
                with g.cell():
                    pass
