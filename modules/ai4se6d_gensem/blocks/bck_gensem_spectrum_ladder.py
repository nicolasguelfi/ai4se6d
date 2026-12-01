"""Slide — The ladder from VibeCoding to generative software engineering: where days 1 to 6 sit (April p. 16,
bck_gensem_sdlc_spectrum, rewritten; NG, j34e « spectrum=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Ladder styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ladder_th")
    lvl = Style.create(s.project.titles.table_label + s.center_txt, "ladder_lvl")
    txt = s.project.titles.table_cell
    here = Style.create(s.project.titles.table_cell + s.bold + s.project.colors.accent, "ladder_here")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ladder_foot")
bs = BlockStyles

_COLS = "8% 26% 38% 26%"
ROWS = [
    ("1", "VibeCoding", "No requirements, no tests, no review: accept what comes", "Day 1 — FreeSelfApp"),
    ("2", "Guided VibeCoding", "Informal requirements, manual checks", "Quick internal tools"),
    ("3", "VibeEngineering", "Requirements, tests first, git, review — by hand", "Day 2 — CalcApp v0.1"),
    ("4", "Generative software engineering", "A method: lifecycle, decision Gates, traceability, capitalisation",
     "Days 3-6 — with GSE-One"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « which level was your FreeSelfApp? your CalcApp? » "
     "then announce level 4 for days 3 to 6."),
    ("VibeCoding", "Coding by feel: you describe what you want, accept what the AI produces, and run it. Fast for a "
     "throw-away prototype, fragile for anything that must last (day 1, FreeSelfApp)."),
    ("Guided VibeCoding", "The same, with a few informal requirements and manual checks (« I click and it seems to "
     "work »). Enough for a quick internal tool."),
    ("VibeEngineering", "The engineering practices brought back, by hand: written requirements, tests first (TDD), "
     "git branches, review of every diff (day 2, CalcApp v0.1)."),
    ("Generative software engineering", "Level 4: the practices are organised by a method that the agent follows "
     "and that keeps the records for you."),
    ("Lifecycle", "The ordered activities of the method, from planning to delivery and back: a sprint (a short "
     "iteration) goes through them."),
    ("Decision Gates", "The points where the agent must stop, show the options and their consequences, and wait for "
     "your choice — the risky decisions stay human."),
    ("Traceability", "Every requirement, test, piece of code and decision has an identifier and links to the others: "
     "you can find why a line of code exists."),
    ("Capitalisation", "At the end of each sprint, the lessons learned are written down and reused in the "
     "next one (GSE-One: /gse-compound)."),
    ("Source", "April edition, p. 16 (« The Spectrum »), with the course days added; GSE-One spec P6 (traceability), "
     "P7 (Gates), §3.9 (capitalisation)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(94):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From VibeCoding to a Method", tag=t.div, toc_lvl="+1",
                             label="The ladder of days 1-6")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From VibeCoding to a Method", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, header=[(bs.hdr, h) for h in ("Level", "Name", "What it has", "In this course")],
                     rows=[[(bs.lvl, lvl), (bs.here if lvl == "4" else bs.txt, name), (bs.txt, what),
                            (bs.here if lvl == "4" else bs.txt, where)] for lvl, name, what, where in ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "Days 3 to 6 climb to level 4: same CalcApp, now with a method.", tag=t.div)
