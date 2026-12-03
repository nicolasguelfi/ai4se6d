"""Slide — Delivering: three merge strategies and their trade-offs (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Merge strategy styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "merge_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "merge_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "merge_foot")
bs = BlockStyles

ROWS = [
    ("Every commit kept", "all the steps of the work stay, plus one point where it joined", "full history, but noisy"),
    ("One step per task", "the whole branch becomes one step on main", "clean main line, details lost"),
    ("A straight line", "the steps are redone on top of the latest main", "simple history, but the steps are rewritten"),
]

_TITLE = "Bringing Work to Main"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: there are three honest ways to bring a finished branch into "
     "main; each one trades history detail against readability. In the exercise the learners choose one at the "
     "GSE-One Gate and must say why."),
    ("Git names, for the trainer",
     "Every commit kept = merge commit (git merge --no-ff); one step per task = squash; a straight line = rebase. "
     "The GSE-One Gate prints the git names: tell the learners which is which."),
    ("main",
     "Reminder of day 2: main is the branch that holds the stable, delivered version of the project. Work is done on "
     "other branches, then brought into main."),
    ("Merge commit",
     "git merge --no-ff: every commit of the branch is kept, and git adds one extra commit — the merge commit, the "
     "« merge point » — with two parents (the end of main and the end of the branch). Plus: the full story stays, and "
     "one revert undoes the whole branch. Minus: many small commits (« fix typo », « wip ») make the history noisy."),
    ("Squash",
     "git merge --squash, then git commit: all the changes of the branch become ONE new commit on main. Plus: one "
     "readable line per feature on the main line. Minus: the intermediate steps are not on main (they stay only on "
     "the branch, and are lost when it is deleted)."),
    ("Rebase",
     "git rebase main on the branch, then a fast-forward of main: the branch's commits are replayed one by one on "
     "top of the latest main, as if the work had started there. Plus: a straight, linear history without merge "
     "commits. Minus: the commits are rewritten (new identifiers), so never rebase a branch that someone else "
     "already uses."),
    ("Fast-forward",
     "When main has not moved since the branch started, git can simply move the main label to the end of the "
     "branch: no new commit at all. --no-ff (« no fast-forward ») forces a merge commit anyway."),
    ("History",
     "The list of commits that git log shows. A readable history helps the next person understand why the code is "
     "as it is, and find which change introduced a bug."),
    ("In GSE-One",
     "/gse-deliver proposes squash for each task into the sprint branch (setting merge_strategy_default: squash) and "
     "a merge commit (--no-ff) for the sprint into main; the learner may choose another option at the Gate. The next "
     "slides show it on CalcApp."),
    ("No right answer",
     "Teams choose by taste and tooling; what matters is to choose on purpose and to stay consistent within a "
     "project."),
    ("Source",
     "Git documentation (git merge, git rebase); gse-one/src/activities/deliver.md, Steps 2 and 3; "
     "templates/config.yaml."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(117):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Merge strategies")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            row_grid("22% 40% 34%", header=[(bs.hdr, "Option"), (bs.hdr, "What happens"), (bs.hdr, "Trade-off")],
                     rows=[[(bs.lbl, name), (bs.txt, what), (bs.txt, trade)] for name, what, trade in ROWS])
            st_write(bs.foot, "No right answer: choose, and say why.", tag=t.div)
