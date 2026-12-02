"""Slide — Day 1, day 2, GSE-One: the same questions, three answers (April p. 59, bck_gensem_method_vs_vibecoding,
extended to day 2; NG, j34e « vsvibe=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Three ways styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ways_th")
    lbl = s.project.titles.table_label
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "ways_txt")
    gse = Style.create(s.project.titles.table_cell + s.center_txt + s.bold + s.project.colors.accent, "ways_gse")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ways_foot")
bs = BlockStyles


ROWS = [
    ("Requirements", "« Make me an app »", "Your docs/plan.md", "REQ-… with Given / When / Then, validated at a Gate"),
    ("Plan", "None", "Tasks you wrote", "A sprint plan with a complexity budget"),
    ("Tests", "« Does it look right? »", "Tests first, by hand", "Acceptance test seen failing, then the code"),
    ("Git", "Whatever happens", "Your branches, your merges", "A branch or worktree per task, main protected"),
    ("Review", "None", "You read the diff", "Several reviewers + a devil's advocate"),
    ("Decisions, lessons", "Lost", "In your head", "In files: decisions (DEC-), compound.md"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read one row aloud (Tests); the learners already did the "
     "middle column by hand yesterday: GSE-One does not replace their discipline, it makes it the default."),
    ("VibeCoding", "Day 1: asking the agent for an app in a prompt and accepting what comes back, without plan, "
     "tests or review."),
    ("REQ-… with Given / When / Then", "Each requirement gets an identifier (REQ-001, REQ-002…) and acceptance "
     "criteria in three lines: Given a starting situation, When the user does something, Then the expected result. "
     "Example: Given an expense of €25.50, When I change it to €12.00, Then the total decreases by €13.50."),
    ("Gate", "A decision the agent may not take alone: it shows the options and their consequences, then waits for "
     "your answer (this morning's « Who decides? »)."),
    ("Complexity budget", "Each task costs complexity points (about one hour of you + the agent per point); the "
     "sprint has a budget of points, and the agent warns when it is exceeded."),
    ("Acceptance test seen failing", "Test-first as on day 2, at the level of the requirement: the agent turns the "
     "Given / When / Then into an automated test, runs it and shows it failing (the feature does not exist yet), "
     "then writes the code until it passes. The spec calls it ATDD (acceptance-test-driven development)."),
    ("Branch or worktree, main protected", "One branch per task (a worktree = a separate folder for it in Full mode); "
     "the agent never commits the product straight on main, and a hook (an automatic check run by the coding agent) "
     "blocks it if it tries."),
    ("Several reviewers + a devil's advocate", "/gse-review runs independent reviewer sub-agents, each with its own "
     "angle, plus a devil's advocate that hunts invented libraries, unverified claims and missing alternatives in "
     "the agent's own work."),
    ("Decisions (DEC-)", "The decision journal .gse/decisions.md: each Gate or explained decision gets an entry "
     "DEC-001, DEC-002… with the options and why."),
    ("compound.md", "The lessons of the sprint written by /gse-compound in docs/sprints/sprint-NN/compound.md: "
     "patterns, errors, good practices to reuse."),
    ("Source", "April edition p. 59 (GSE-One vs pure VibeCoding), extended with day 2; GSE-One spec §1.2 (agile "
     "adaptation), §3 (commands), §6.3 (acceptance test first), P12 (main protected) and §11 (decision journal)."),
]

_COLS = "17% 24% 22% 37%"

def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 1, Day 2, GSE-One", tag=t.div, toc_lvl="+1",
                             label="Day 1, day 2, GSE-One")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 1, Day 2, GSE-One", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, header=[(bs.hdr, head) for head in ("", "Day 1 — VibeCoding", "Day 2 — by hand", "Days 3-6 — GSE-One")],
                     rows=[[(bs.lbl, label), (bs.txt, d1), (bs.txt, d2), (bs.gse, gse)] for label, d1, d2, gse in ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "Yesterday's discipline, now the default — and you still decide at every Gate.",
                     tag=t.div)
