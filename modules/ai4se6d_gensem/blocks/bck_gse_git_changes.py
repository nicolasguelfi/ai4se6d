"""Slide — GSE-One in git (S0): what changes from day 2 (NG « OK série GSE », 2026-11-27).

Opens the GSE-One git series (S1-S8 are commit graphs): one row per habit of day 2 and what GSE-One does instead,
checked against gse-one/src/activities/{plan,produce,review,fix,deliver}.md and templates/config.yaml.
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 2 → GSE-One table styles."""
    heading = s.project.titles.heading
    th = s.project.titles.table_header
    td = s.project.titles.table_cell
    tl = s.project.titles.table_label
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "gsegit_cmd")
bs = BlockStyles

_TITLE = "Day 2 → GSE-One Git"
_TABLE_ZOOM = 66

# (topic, day 2, GSE-One)
_ROWS = [
    ("Main line", ("mywork, then main at the end of the day.",),
     ("The sprint branch ", (bs.cmd, "gse/sprint-01/integration"), "; main only at delivery.")),
    ("Where a task lives", ("A branch in your one folder: save your work before you change branch.",),
     ("A branch and its worktree — the task's own folder: ", (bs.cmd, ".worktrees/sprint-01-feat-edit-expense"), ".")),
    ("Test first", ("Unit test (red), code (green), maybe a refactor commit.",),
     ("The acceptance test of the REQ (red), then the code with its unit tests (green).",)),
    ("When tasks are merged", ("Right after each task.",),
     ("Only at /gse-deliver, after review and fix.",)),
    ("How they are merged", ("main simply moves forward to your work.",),
     ("Each task becomes one step of the sprint; the whole sprint becomes one delivery on main.",)),
    ("Safety net", ("None: you undo by hand.",),
     ("A backup mark (", (bs.cmd, "gse-backup/…"), ") before each merge or deletion, kept 30 days; a version number.")),
    ("Who types git", ("You.",), ("The agent. You decide at each Gate.",)),
]

_NOTES = [
    ("Git, for the trainer", 'Day 2: commit or git stash, then git switch; tasks merged by fast-forward (git only moves the name). GSE-One: squash proposed (one commit per task) into the sprint branch, git merge --no-ff into main; gse-backup/… are git tags.'),
    ("Trainer action",
     "Read and comment — nothing to type. Start from what they did on day 2; the next slides draw each row."),
    ("The message",
     "The habits of day 2 stay — one branch per task, the test before the code, review before keeping — but GSE-One "
     "runs them, adds a sprint branch between the tasks and main, one folder per task, and backup tags."),
    ("Row by row",
     "Main line: the sprint branch is created by /gse-plan. Where a task lives: git.strategy: worktree (default). "
     "Test first: testing.strategy: auto = atdd for code tasks with Given / When / Then acceptance criteria. When merged: /gse-deliver. How: "
     "merge_strategy_default: squash, then merge --no-ff into main. Safety net: backup_before_destructive: true, "
     "backup_retention_days: 30, tag_on_deliver: true. Who types: every merge is a Gate."),
    ("All in .gse/config.yaml",
     "git.strategy (worktree | branch-only | none), git.merge_strategy_default (squash | merge | rebase), "
     "git.tag_on_deliver, git.cleanup_on_deliver, git.backup_retention_days, testing.strategy (auto | atdd | "
     "test-after). Change them with /gse-hug --update."),
    ("mywork (day 2)",
     "Reminder: on day 2 each learner worked on a branch called mywork and merged it into main at the end of the "
     "day. GSE-One replaces it with one sprint branch per sprint."),
    ("Sprint branch",
     "gse/sprint-01/integration: the branch where the finished tasks of sprint 01 are collected before main. main "
     "receives the whole sprint once, at delivery."),
    ("Folder .worktrees/…",
     "A worktree: a second working folder of the same repository, checked out on another branch. Each task gets "
     "one, so several tasks can be open at once without git switch (slides One Task and Tasks Side by Side)."),
    ("stash (day 2)",
     "Reminder: git stash puts uncommitted changes aside so that git switch can change branch; git stash pop "
     "brings them back. Not needed when each task has its own folder."),
    ("Red, green, refactor (day 2)",
     "Reminder of TDD (test-driven development): write a test that fails (red), the code that makes it pass "
     "(green), then improve the code without changing its behaviour (refactor)."),
    ("Acceptance test of the REQ",
     "REQ-001… = a requirement written on day 3 by /gse-reqs, with Given / When / Then acceptance criteria. Its "
     "acceptance test checks one acceptance criterion as the user sees it (« given an expense, when I change its amount, then the list shows "
     "the new amount »), where a unit test checks one function. GSE-One writes it first: ATDD, acceptance-test-"
     "driven development."),
    ("Fast-forward (day 2)",
     "Reminder: when the target branch has not moved since the task branch left it, git simply moves the target's "
     "name to the last commit of the task: no merge commit."),
    ("Squash",
     "git merge --squash: all the commits of a task become ONE commit on the sprint branch, so the sprint history "
     "shows one line per task. Proposed by default (merge_strategy_default: squash), confirmed at a Gate."),
    ("merge --no-ff",
     "--no-ff = no fast-forward: git always creates a merge commit, even when a fast-forward was possible. Into "
     "main, it keeps the sprint visible as one block that can be found and undone."),
    ("gse-backup/… tag",
     "Before each merge or branch deletion the agent tags the commit it may lose, e.g. "
     "gse-backup/sprint-01-pre-main-merge. git reset --hard on that tag undoes the operation. Kept 30 days "
     "(backup_retention_days)."),
    ("Version tag",
     "At delivery the agent tags main with the new version, e.g. v0.2 (tag_on_deliver: true): the delivered "
     "state can always be found again."),
    ("Gate",
     "A decision GSE-One never takes alone: it stops, shows the options and their consequences, and waits for "
     "your choice (merge strategy, deleting a branch…). The other decisions are Auto or Inform."),
    ("The next slides",
     "Opening the sprint (/gse-plan), One task (/gse-produce), Tasks in parallel (worktrees, spike), Review and fix, "
     "Tasks into the sprint, Sprint into main, Cleanup and undo (/gse-deliver), The quick path (/gse-task --quick)."),
    ("Source",
     "gse-one/src/activities/plan.md Step 6, produce.md Steps 2 and 3.1, review.md Step 1, fix.md Steps 2-4, "
     "deliver.md Steps 0-8, task.md (--quick, --spike); templates/config.yaml."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        # title and « i » on the same line, title smaller (NG, 2026-11-23: same recipes as the intro module)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(80):
                st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="50vw")
        st_space("v", "1.5vh")

        # Header row, then one row per habit, alternating fills — motif L2 + fonds f1 (NG, 2026-11-23)
        cols = "2% 20% 34% 42% 2%"
        base = s.project.containers.row_cell_left
        hc = s.project.containers.table_header_cell
        head = [base, hc, hc, hc, base]
        cells = head + s.project.containers.rows(len(_ROWS), cols, filled=(2, 3, 4))
        with st_zoom(_TABLE_ZOOM), st_grid(cols=cols, gap="1vh 0.5vw", cell_styles=cells) as g:
            for h in ("", "", "Day 2", "GSE-One", ""):
                with g.cell():
                    if h:
                        st_write(bs.th, h)
            for topic, day2, gse in _ROWS:
                with g.cell():
                    pass  # left margin
                with g.cell():
                    st_write(bs.tl, topic)
                with g.cell():
                    st_write(bs.td, *day2)
                with g.cell():
                    st_write(bs.td, *gse)
                with g.cell():
                    pass  # right margin
