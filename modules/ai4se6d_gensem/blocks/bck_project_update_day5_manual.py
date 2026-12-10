"""Slide — manual variant of « Update the Kit and GSE-One », the whole path in a terminal (split from that slide,
NG 2026-12-09: « tu dois décider de mettre sur deux slides si la compression est trop grande »)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, manual, who
from blocks.bck_project_update_day5 import _CMD


class BlockStyles:
    """Update manual styles."""
    heading = s.project.titles.heading
bs = BlockStyles

_TITLE = "Update the Kit and GSE-One — Manual Variant"
_NOTES = [
    ("Trainer action", "Learners do it — only those who prefer the terminal to the prompt of the previous slide. "
     "The same commands as the prompt: tutor update, then tutor gse in CalcApp."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(74):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Update kit and GSE-One, manual")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {_TITLE}", entries=_NOTES, position="left",
                                     width="50vw")
        with st_zoom(71):  # tuned by measure (bottom <= 1000 px)
            who("everyone, for those who prefer the terminal to the prompt of the previous slide.")
            before([("You are in a terminal; opencode is not open yet.",
                     "In opencode, type /exit: you are back in the terminal.")])
            manual([("say", "1. Run this block, one line at a time:"),
                    ("code", _CMD),
                    ("say", "2. CalcApp says « already at … » or shows a commit « chore: GSE-One … ». Your own project "
                            "is checked and updated on « Check Your Project ». Then go on with the theory.")])
