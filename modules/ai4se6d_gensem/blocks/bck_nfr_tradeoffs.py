"""Slide — Qualities conflict: trade-offs to decide explicitly (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Trade-off styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "tradeoffs_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "tradeoffs_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "tradeoffs_foot")
bs = BlockStyles

ROWS = [
    ("Security ↔ usability", "one more login step protects the data, and annoys the user"),
    ("Performance ↔ maintainability", "a clever cache is fast, and hard to change"),
    ("Flexibility ↔ simplicity", "\"any currency\" today costs a week; \"euros only\" costs nothing"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(117):
            st_write(bs.heading, "Qualities Conflict", tag=t.div, toc_lvl="+1", label="Quality trade-offs")
            row_grid("36% 60%", header=[(bs.hdr, "Tension"), (bs.hdr, "Example")],
                     rows=[[(bs.lbl, tension), (bs.txt, example)] for tension, example in ROWS])
            st_write(bs.foot, "A trade-off is a decision: write it down, with its reason.", tag=t.div)
