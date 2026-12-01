"""Slide — Framing: one user, one problem, a minimum viable product (Ries) (CCSET15, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Scope styles."""
    heading = s.project.titles.heading
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "scope_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "scope_foot")
bs = BlockStyles

ROWS = [
    ("One user", "a real person you can picture — not \"everyone\""),
    ("One problem", "the pain, in one sentence"),
    ("2-4 requirements", "the smallest product that solves it: a minimum viable product"),
    ("Out of scope", "written down, in the backlog — not in the code"),
    ("Milestones", "card validated today · plan at 16:30 on day 5 · delivery at 11:30 on day 6"),
]

_TITLE = "Small Enough to Finish"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: the scope of the mini-project is decided now, row by row; "
     "the project card of the next exercise follows exactly these rows."),
    ("Scope",
     "What the project will do — and, just as important, what it will not do. A scope that is not written down "
     "grows by itself."),
    ("One user",
     "A concrete person or role, e.g. « the manager of a team of eight who plans the weekly shifts ». « Everyone » "
     "gives requirements that pull in all directions."),
    ("One problem",
     "The pain of that user, in one sentence, e.g. « she finds the shift conflicts only when someone does not come »."),
    ("2-4 requirements",
     "Reminder of day 3: a requirement says what the product must do, with a criterion that a test can check. Two "
     "to four are enough for a day and a half of work."),
    ("Minimum viable product (MVP)",
     "Eric Ries (The Lean Startup, 2011): the smallest version of a product that real users can use and that lets "
     "you learn whether it solves their problem. Minimum = nothing extra; viable = it works for that user."),
    ("Out of scope · backlog",
     "Every good idea that does not fit goes to the backlog — the list of work kept for later (/gse-backlog in "
     "GSE-One) — not into the code of this sprint."),
    ("Milestones",
     "The fixed dates of the mini-project: the card validated by the trainer today, the plan of the sprint at 16:30 "
     "on day 5, the delivery at 11:30 on day 6, before the demos."),
    ("Source",
     "Ries, The Lean Startup (Crown Business, 2011) — minimum viable product."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(112):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Framing the scope")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            row_grid("26% 70%", rows=[[(bs.lbl, name), (bs.txt, what)] for name, what in ROWS])
            st_write(bs.source, cite("ries-lean2011"), tag=t.div)
            st_write(bs.foot, "A finished small project teaches more than half of a big one.", tag=t.div)
