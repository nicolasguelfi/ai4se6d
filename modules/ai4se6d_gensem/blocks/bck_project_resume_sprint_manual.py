"""Slide — manual variant of « Back to Your Project: Next Sprint », the whole path in a terminal (split, NG 2026-12-09:
« deux slides si la compression est trop grande »; opencode first, the terminal as the manual variant, in full)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, manual, who
from blocks.bck_project_resume_sprint import _OPEN_NEW, _OPEN_OWN, _RESUME, _UPDATE
from blocks.bck_project_sprint_rule import _SPRINT


class BlockStyles:
    """Resume manual styles."""
    heading = s.project.titles.heading
bs = BlockStyles

_TITLE = "Next Sprint — Manual Variant"
_NOTES = [
    ("Trainer action", "Learners do it — only those who prefer the terminal to the prompt of the previous slide. "
     "The kit is updated in the terminal before opencode starts, so one terminal is enough."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Next sprint, manual")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {_TITLE}", entries=_NOTES, position="left",
                                     width="50vw")
        with st_zoom(69):  # tuned by measure (bottom <= 1000 px)
            who("everyone, for those who prefer the terminal to the prompt of the previous slide.")
            before([("You are in a terminal; opencode is not open yet.",
                     "In opencode, type /exit: you are back in the terminal.")])
            manual([("say", "1. Update the kit:"),
                    ("code", _UPDATE),
                    ("say", "2. Your mini-project:"),
                    ("code", _OPEN_NEW),
                    ("say", "2. Or a project you already had: go to its folder, then:"),
                    ("code", _OPEN_OWN),
                    ("say", "3. In opencode, one line at a time:"),
                    ("code", f"{_RESUME}\n{_SPRINT}")])
