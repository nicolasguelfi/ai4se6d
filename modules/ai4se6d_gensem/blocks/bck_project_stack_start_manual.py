"""Slide — manual variant of « Start From Your Stack », the whole path in a terminal (NG, 2026-12-09: opencode
first, the terminal as the manual variant, given in full). Commands come from bck_project_stack_start."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, manual, who
from blocks.bck_project_stack_start import STACKS, _PROMPT, _manual_lines


class BlockStyles:
    """Layout and styles come from two_ways."""
    heading = s.project.titles.heading
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — only those who prefer the terminal to the prompt of the previous slide. "
     "The path leaves opencode with /exit and starts it again at the end, so it stays in one terminal."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(74):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Start From Your Stack — Manual Variant", tag=t.div, toc_lvl="+1",
                             label="Your stack, manual")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Start From Your Stack — Manual Variant",
                                     entries=_NOTES, position="left", width="50vw")
        with st_zoom(65):  # tuned by measure (bottom <= 1000 px)
            who("a new project, for those who prefer the terminal to the prompts of the previous slide.")
            before([("You are in opencode, in your project, and you chose your stack.", "Slide « Choose Your Stack ».")])
            manual([
                ("say", "1. In opencode, type /exit: you are back in the terminal."),
                ("say", "2. Run the block of the stack you chose; its last line starts opencode again:"),
                ("stacks", (2, STACKS, _manual_lines)),
                ("say", "3. In opencode, type:"),
                ("code", _PROMPT),
                ("say", "4. Then: slide « Collect and Assess »."),
            ])
