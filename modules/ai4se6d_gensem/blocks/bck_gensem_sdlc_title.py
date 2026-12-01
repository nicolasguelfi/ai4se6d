"""Slide 1 — Module title: GSE-One promo video (small, autoplay, loop)."""
# @guideline: maximize-viewport
from pathlib import Path

from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_page_fill = s.project.containers.page_fill_center

_MODULE_DIR = Path(__file__).resolve().parent.parent
_VIDEO_PATH = str(
    _MODULE_DIR / "static" / "images" / "managed" / "GSE" / "videos"
    / "GSE-One-promo-V02-LONG-64s.mp4"
)


class BlockStyles:
    title = Style.create(
        s.bold + s.Huge + s.center_txt,
        "gse_title_main",
    )
    title_g = Style.create(s.bold + s.Huge + s.gse.g, "gse_title_g")
    title_s = Style.create(s.bold + s.Huge + s.gse.s, "gse_title_s")
    title_e = Style.create(s.bold + s.Huge + s.gse.e, "gse_title_e")
    sub = Style.create(
        Style("font-size: 64pt;", "pt64") + s.center_txt + s.project.colors.muted,
        "gse_title_sub",
    )
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Let the video play (64 s, no sound) while you announce the second half of the part: after "
     "what any method must define, the method chosen for the course. Nothing to type."),
    ("G, S, E", "The three coloured letters give the name: GSE = Generative Software Engineering, the discipline; "
     "GSE-One = the first method the trainer built for it, used from this afternoon."),
    ("Built by AI. Governed by Humans.", "The motto of GSE-One: the agents generate the artefacts (code, tests, "
     "documents), the humans decide at the risky points (the Gates) and validate the results."),
    ("What comes", "The method in four ideas, then who decides what (Auto, Inform, Gate), the 3-question grid for "
     "each Gate; the orientation page comes this afternoon, before the first /gse-go."),
]


def build():
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(bs.title, (bs.title_g, "G"), "enerative ", (bs.title_s, "S"), "oftware ",
                                 (bs.title_e, "E"), "ngineering", tag=t.div, toc_lvl="1")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Generative Software Engineering", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            with st_grid(cols="1fr 2fr 1fr", gap="0px") as g:
                with g.cell():
                    pass
                with g.cell():
                    st_video(_VIDEO_PATH, autoplay=True, loop=True, muted=True)
                with g.cell():
                    pass
            st_space("v", "2vh")
            st_write(
                bs.sub,
                "GSE-One — Built by AI. Governed by Humans.",
            )
            st_space("v", "30vh")
