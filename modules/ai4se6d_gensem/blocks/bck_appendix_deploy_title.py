"""Slide — title of the optional deployment appendix, at the very end of the book (NG, board d56a « annexe=fin »,
2026-12-09: « une option pour les participants qui auront réussi à aller jusqu'au bout »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Appendix title styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "appx_deploy_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "appx_deploy_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment with each learner who arrives here — they have delivered an increment of "
     "their project. Give them the course file (two slides further), then let them follow the sheet."),
    ("Content", "How we deploy in this course · Receive the course file · Deploy your project (stack Dockerfile as it "
     "is) · Fallback: deploy CalcApp. The theory (CCSET16) was given on day 5 in the morning."),
    ("Existing project", "A project that kept its own technology first adapts to a stack contract (slide « Existing "
     "Project: Keep Your Technology »), then deploys here."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Appendix — Deploy Your Project", tag=t.div, toc_lvl="1",
                             label="Appendix: deploy")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Appendix — Deploy Your Project", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "4vh")
            st_write(bs.body, "Optional: for when you have delivered an increment of your project.", tag=t.div)
            st_space("v", "2vh")
            st_write(bs.body, "Your app online, at its own HTTPS address, with its data kept on the server.",
                     tag=t.div)
            st_space("v", "4vh")
            st_write(bs.foot, "Ask your trainer for the course file first.", tag=t.div)
