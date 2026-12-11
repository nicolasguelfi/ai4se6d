"""Slide — title of the optional appendix « Compare Two Models » (PRACTICE-27), at the end of the book (NG,
2026-12-09: « toute la practice 24 devrait être en appendix »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Appendix title styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "appx_models_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "appx_models_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment with the learners who want it — optional, during their first sprint, when "
     "/gse-reqs runs: the same instruction on two models, compared with a grid."),
    ("Former place", "Until 2026-12-09 this was PRACTICE-24, on day 5 in the morning, for everyone."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Appendix — Compare Two Models", tag=t.div, toc_lvl="1",
                             label="Appendix: two models")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Appendix — Compare Two Models", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "4vh")
            st_write(bs.body, "Optional: during your first sprint, when you run /gse-reqs.", tag=t.div)
            st_space("v", "2vh")
            st_write(bs.body, "The same instruction on two AI models; you keep the better requirements.", tag=t.div)
