"""Slide — Day 6: open discussion on the training, 15 minutes, before the questionnaire (NG, 2026-12-09: « ensuite
discussion générale pendant un quart d'heure sur la formation »).
Changed by NG on 2026-12-11: the ethics and Monday-morning points of the final review become two questions here."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Closing discussion styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "closing_discussion_foot")
bs = BlockStyles

_QUESTIONS = [
    "What helped you most this week?",
    "What was too fast, or too slow?",
    "What would you remove, and what would you add?",
    "GSE-One: what would you change in it?",
    "Ethics and rules in your project: AI in your app? Personal data, licences, secrets?",
    "Monday morning: the first thing you will do differently at work?",
    "Who in your company should follow this training?",
]

_NOTES = [
    ("Trainer action", "Read and comment — 15 minutes, laptops closed, after the last final review. Ask the "
     "questions one by one, two or three answers each, from different participants. Write the answers down: they "
     "feed the next edition, like the issues labelled ai4se-ed2."),
    ("Then", "The evaluation questionnaire, 15 minutes (next slide)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Open Discussion: The Training", tag=t.div, toc_lvl="+1",
                             label="Open discussion")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Open Discussion: The Training", entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(99):  # tuned by measure (bottom <= 1000 px)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                for q in _QUESTIONS:
                    with l.item():
                        st_write(bs.body, q)
            st_space("v", "2vh")
            st_write(bs.foot, "Laptops closed. Then the questionnaire.", tag=t.div)
