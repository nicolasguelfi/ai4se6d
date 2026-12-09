"""Slide — manual variant of « Existing Project: Adapt to a Stack », the whole path with a second terminal (NG,
2026-12-09: opencode first, the terminal as the manual variant, given in full). Commands from bck_project_stack_existing."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, manual, who
from blocks.bck_project_stack_start import STACKS
from blocks.bck_project_stack_existing import _PROMPT, _adapt, _check


class BlockStyles:
    """Layout and styles come from two_ways."""
    heading = s.project.titles.heading
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — only those who prefer the terminal to the prompts of the previous slide. "
     "opencode stays open in the first terminal; the commands run in a second one."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(70):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Adapt to a Stack — Manual Variant", tag=t.div,
                             toc_lvl="+1", label="Adapt an existing project, manual")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Adapt to a Stack — Manual Variant",
                                     entries=_NOTES, position="left", width="50vw")
        with st_zoom(68):  # tuned by measure (bottom <= 1000 px)
            who("a project you already had, to deploy it, for those who prefer the terminal.")
            before([("You are in opencode, in the project you already had, and an increment is delivered and pushed.",
                     "Slide « Your Rhythm: Deliver, Then Push ».")])
            manual([
                ("say", "1. Open a second terminal (opencode stays open in the first one), go to your project "
                        "folder, then run the line of your project's language:"),
                ("stacks", (STACKS, lambda st_: _adapt(st_[1]))),
                ("say", "2. In opencode, type:"),
                ("code", _PROMPT),
                ("say", "3. In the second terminal, run it again until it says « met »:"),
                ("stacks", (STACKS, lambda st_: _check(st_[1]))),
            ])
