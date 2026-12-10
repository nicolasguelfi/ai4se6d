"""Slide — Day 5: the slides of the mini-project path, in order, with who each one is for (split from « Your Path to
the First Sprint », NG 2026-12-09: « tu dois décider de mettre sur deux slides si la compression est trop grande »).
Information only: nothing to type on this slide."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import info
from blocks.bck_project_day5_path import ORDER_TITLE, PATH


class BlockStyles:
    """Path order styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    slide = Style.create(s.bold + s.project.colors.primary, "day5_order_slide")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "day5_order_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read it with the room — nothing to type. Each learner follows the slides in this order; "
     "« Finish Your Card » only after NOT READY; « Choose Your Stack » for a new project, « Existing Project » for a "
     "project the learner already had."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, ORDER_TITLE, tag=t.div, toc_lvl="+1", label="Path, slides in order")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {ORDER_TITLE}", entries=_NOTES, position="left",
                                     width="50vw")
        with st_zoom(80):  # tuned by measure (bottom <= 1000 px)
            info("read it now; nothing to type on this slide. Each slide of the path starts with its step 0.")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.ordered) as l:
                for title, what in PATH:
                    with l.item():
                        st_write(bs.body, (bs.slide, f"« {title} »"), f" — {what}")
