"""Slide — /gse-pause + /gse-resume: session continuity (checked against gse-one/src/activities/pause.md, resume.md
and templates/checkpoint.yaml, v0.93.5; NG, 2026-12-01: terms explained, notes complete)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_cell = s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_acc = s.project.containers.cell_accent_bg + s.project.containers.cell_pad_md + s.center_txt


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t2cpr_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t2cpr_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t2cpr_acc")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, at 09:00. In ~/ai4se/calcapp they start opencode and type "
     "/gse-resume (they ran /gse-pause yesterday evening, last step of « Requirements and Design »). They use both "
     "again this afternoon in « Full Cycle and Continuity », last step: pause, close opencode, reopen it, resume."),
    ("Command — /gse-pause", "Ends a session cleanly: commits the work in progress, saves a checkpoint and marks the "
     "project as paused. Option --note \"text\" attaches a sentence for the next session (« I stopped in the "
     "middle of the filter task »)."),
    ("Commit the work in progress", "WIP = work in progress, not finished. /gse-pause commits it on each task's "
     "branch with a message gse(pause): checkpoint — task title. If a commit is refused (for example on main), it "
     "asks you instead: a rescue branch, or leave the changes uncommitted with a warning."),
    ("Checkpoint", "A small file .gse/checkpoints/checkpoint-date-time.yaml: the phase and the sprint, the last "
     "command and task, the health score, the status of each sprint task, the current branch and its last commit, "
     "and the list of task folders (worktrees)."),
    ("Worktree", "Reminder of day 3: a second folder of the same repository, one per task (.worktrees/…), so each "
     "task is worked on its own branch while main stays stable. The « map » = which folder holds which branch and "
     "task."),
    ("Command — /gse-resume", "Starts the next session: reads the last checkpoint, checks each task folder and "
     "branch, tells you where you stopped, and proposes the next command; you confirm."),
    ("Check task folders", "For each worktree: OK (unchanged), CHANGED (new commits since the pause), DIRTY "
     "(uncommitted changes), MISSING (folder gone — it proposes to recreate it from the branch)."),
    ("Show what comes next", "/gse-resume reads .gse/plan.yaml, the living sprint plan (day 3): the active "
     "command, what is pending, how many are done, and any alert (budget, scope). That is how it proposes the next "
     "command, for example « Continue producing TASK-003 » or « Ready for review »."),
    ("Why it matters", "The agent forgets everything when the session closes; the files do not. Pause and resume "
     "turn a closed laptop into a 30-second restart instead of a re-explanation."),
    ("Source", "gse-one/src/activities/pause.md and resume.md; templates/checkpoint.yaml (GSE-One v0.93.7)."),
]


def build():
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(121):
                    st_write(bs.heading, "/gse-pause + /gse-resume", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — /gse-pause + /gse-resume", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(121):
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                with g.cell():
                    with st_block(_cell_acc):
                        st_write(bs.keyword + s.center_txt, "/gse-pause")
                        st_space("v", "2vh")
                        st_write(bs.body, "\u2705 Commit unfinished work")
                        st_write(bs.body, "\U0001f4be Save a checkpoint")
                        st_write(bs.body, "\U0001f5c2\ufe0f Note the task folders")
                        st_write(bs.body, "\U0001f4cb Note the sprint and tasks")
                with g.cell():
                    with st_block(_cell):
                        st_write(bs.keyword + s.center_txt, "/gse-resume")
                        st_space("v", "2vh")
                        st_write(bs.body, "\U0001f504 Read the checkpoint")
                        st_write(bs.body, "\U0001f50d Check task folders")
                        st_write(bs.body, "\U0001f4dd Say where you stopped")
                        st_write(bs.body, "\U0001f5fa\ufe0f Show what comes next")
                        st_write(bs.body, "\U0001f449 Propose the next step")
