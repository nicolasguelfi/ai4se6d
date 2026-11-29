"""Slide — Test levels mirror the specification levels (V model) (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Test levels styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "vv_levels_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "vv_levels_tl")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "vv_levels_td")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "vv_levels_foot")
bs = BlockStyles

ROWS = [
    ("Requirements", "Acceptance tests", "the user's examples pass"),
    ("Design", "Integration tests", "the parts work together"),
    ("Code", "Unit tests", "each function does what it says"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(118):
            st_write(bs.heading, "Each Level Has Its Tests", tag=t.div, toc_lvl="+1", label="Test levels")
            row_grid("30% 32% 34%", header=[(bs.hdr, "What you wrote"), (bs.hdr, "What checks it"), (bs.hdr, "It shows that…")],
                     rows=[[(bs.lbl, spec), (bs.txt, test), (bs.txt, shows)] for spec, test, shows in ROWS])
            st_write(bs.foot, "Design the test when you write the specification, not after the code.", tag=t.div)
