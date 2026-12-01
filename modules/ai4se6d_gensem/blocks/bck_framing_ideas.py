"""Slide — Need inspiration? Five project ideas (CCSET15, edition 2; adapted from the edition-1 day-5 deck)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Ideas styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ideas_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "ideas_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ideas_foot")
bs = BlockStyles

ROWS = [
    ("Shift planner", "scheduling for a small team, flags conflicts"),
    ("Recipe keeper", "personal recipes, ingredient search, shopping list"),
    ("Inventory tracker", "stock of a small business, low-stock alerts"),
    ("Study buddy", "flashcards with spaced repetition"),
    ("Incident logger", "support incidents with severity and resolution time"),
]

_TITLE = "Need Inspiration?"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. Only for learners without a subject; a project from their own work is "
     "better. Whatever the idea, reduce it to one user and one problem (previous slides)."),
    ("Shift planner",
     "« Flags conflicts » = warns when the same person is planned twice at the same time, or a shift has nobody."),
    ("Inventory tracker",
     "Stock = the quantity of each item a shop holds; a low-stock alert warns when it falls under a chosen level."),
    ("Spaced repetition",
     "A study method: a flashcard you answer correctly comes back after a longer and longer delay (1 day, 3 days, "
     "a week…); one you miss comes back soon."),
    ("Severity · resolution time",
     "Severity = how bad an incident is (e.g. low, medium, critical). Resolution time = how long from the report of "
     "the incident until it is solved."),
    ("Size",
     "Each idea fits the rules if it stays one app with 2-4 requirements: e.g. the recipe keeper without accounts, "
     "photos or sharing."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(116):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Project ideas")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            row_grid("30% 66%", header=[(bs.hdr, "Idea"), (bs.hdr, "In one line")],
                     rows=[[(bs.lbl, name), (bs.txt, line)] for name, line in ROWS])
            st_write(bs.foot, "Sparks, not assignments: pick one, adapt one, or ignore them all.", tag=t.div)
