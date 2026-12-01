"""Slide — Day 3 agenda: four concepts this morning, GSE-One this afternoon (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 3 agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "today_concepts_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "today_concepts_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "today_concepts_foot")
    body = s.project.titles.body
bs = BlockStyles

_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type: laptops stay closed this morning. Every manipulation of day 3 (tutor "
     "update, starter fix, push, GSE-One) is grouped in the 13:30 session."),
    ("GenSEM", "Generative software engineering method: a defined way of working with AI agents — which activities, "
     "in which order, what is written down, who decides. The first part of the morning lists what such a method must "
     "define, so each learner can describe their own."),
    ("Requirements elicitation", "Finding out what the users really need, by asking, observing and checking, "
     "before writing any requirement down."),
    ("Non-functional requirements", "Requirements on how well the software works rather than what it does: "
     "speed, security, accessibility, reliability. Example: « the page shows in under 2 seconds »."),
    ("Verification and validation", "Verification: is the software built right (does it match its design)? "
     "Validation: is it the right software (does it do what the user asked)?"),
    ("GSE-One", "Generative Software Engineering One, the method used from this afternoon: a plugin for opencode, "
     "commands typed /gse-…"),
    ("Discover, plan, requirements and design", "The first GSE-One activities of the afternoon on CalcApp: "
     "the agent inventories the project, plans the sprint, writes the requirements, then the design."),
    ("CalcApp", "Reminder: the budget-tracker app built on day 2 (v0.1); it continues today."),
]

ROWS = [
    ("09:05", "Theory", "Software engineering concepts — defining your GenSEM (generative software engineering method)"),
    ("10:20", "Theory", "Requirements elicitation"),
    ("11:15", "Theory", "Non-functional requirements"),
    ("12:00", "Theory", "Verification and validation"),
    ("13:30", "Exercises", "With GSE-One on your CalcApp: discover, plan, requirements and design"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        # title and « i » on the same line (NG, 2026-11-23: same recipes as the intro module)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(75):
                st_write(bs.heading, "Day 3 — From Concepts to Method", tag=t.div, toc_lvl="1", label="Day 3 agenda")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Day 3", entries=_NOTES, position="left", width="60vw")
        with st_zoom(75):
            st_space("v", "2vh")
            row_grid("14% 20% 62%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, cycle), (bs.txt, topic)] for time, cycle, topic in ROWS])
            st_write(bs.foot, "This morning: theory, and how GSE-One solves each problem. "
                     "This afternoon: you use GSE-One for the first time.", tag=t.div)
