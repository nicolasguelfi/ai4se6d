"""Slide — Day 5, last step of the afternoon session: /gse-pause, then push — before the debrief, laptops then
closed (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_ask_opencode, st_hover_tooltip


class BlockStyles:
    """Save the day styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "save_day_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "save_day_foot")
bs = BlockStyles

_SAVE = (
    "/gse-pause                 # in opencode, in your mini-project\n"
    "git push --all origin      # in a terminal, in your mini-project's folder"
)

_ASK = "Run /gse-pause, then push every branch of this project to origin, and show me the result."

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, 16:30, last step of the afternoon session. Wait until "
     "everyone sees the push succeed, then laptops closed for the debrief."),
    ("Command — /gse-pause", "Typed in opencode, in the mini-project. Commits the work in progress and GSE-One's "
     "state (plan, requirements, decisions) and saves a checkpoint that /gse-resume reloads tomorrow morning."),
    ("Why /gse-pause first", "It commits GSE-One's state; pushed after, nothing of the day stays on the laptop."),
    ("Command — git push --all origin", "Typed in a terminal, in the mini-project's folder. Sends every branch "
     "(--all: not only the current one — GSE-One keeps one branch per task) to origin, the learner's own "
     "repository of the mini-project on GitHub (created on day 4)."),
    ("Prompt — « Or ask opencode »", "The same two steps asked in plain English: opencode runs /gse-pause and the "
     "push itself and shows the result. Either way, check that the push succeeded."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Save Your Day", tag=t.div, toc_lvl="+1", label="Save the day")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Save Your Day", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "Last step of the session, before the debrief:", tag=t.div)
            with st_zoom(150):
                st_code(s.none, code=_SAVE, language="bash", line_numbers=False)
            st_ask_opencode(_ASK, zoom=87)
            st_write(bs.foot, "Then laptops closed: the debrief.", tag=t.div)
