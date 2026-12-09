"""Slide — Day 5, last step of the afternoon session: /gse-pause, then push — before the day review (NG, j34g
« d56=A », 2026-11-29). Opencode first with the manual variant (NG, 2026-12-09); who and step 0 (NG, board d56b)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who
from blocks.bck_project_sprint_rule import _PUSH, _PUSH_PROMPT


class BlockStyles:
    """Save the day styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "save_day_foot")
bs = BlockStyles

_PAUSE = "/gse-pause"

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, just before the day review (about 15:50, after /gse-deliver). "
     "Wait until everyone sees the push succeed, then the day review starts."),
    ("Command — /gse-pause", "Typed in opencode, in the mini-project. Commits the work in progress and GSE-One's "
     "state (plan, requirements, decisions) and saves a checkpoint that /gse-resume reloads tomorrow morning."),
    ("Why /gse-pause first", "It commits GSE-One's state; pushed after, nothing of the day stays on the laptop."),
    ("Command — git push --all origin", "The manual variant of step 2, in a second terminal. Sends every branch "
     "(--all: not only the current one — GSE-One keeps one branch per task) to origin, the learner's own "
     "repository of the mini-project on GitHub (created on day 4)."),
    ("Opencode first", "Step 2 is a prompt: opencode runs the push and shows the result. Either way, check that "
     "the push succeeded."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Save Your Day", tag=t.div, toc_lvl="+1", label="Save the day")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Save Your Day", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(76):  # tuned by measure (bottom <= 1000 px)
            who("everyone, last step before your day review.")
            before([("You are in opencode, in your project, and your sprint is delivered with /gse-deliver "
                     "(« Deliver partial » for an unfinished task).", "Slide « Your Rhythm: Deliver, Then Push », step 1.")])
            step("1. Save GSE-One's state and your work in progress:")
            code(_PAUSE, language="bash")
            step("2. Push:")
            code(_PUSH_PROMPT)
            step("3. Read the result: the push succeeded. Then your day review.")
            manual([("say", "Step 2 in a second terminal (opencode stays open in the first one):"),
                    ("code", _PUSH)], title="Manual variant of step 2 — in a terminal", zoom=85)
