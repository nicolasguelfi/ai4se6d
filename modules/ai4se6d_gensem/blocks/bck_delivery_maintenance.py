"""Slide — After delivery: the four kinds of maintenance (ISO/IEC/IEEE 14764) (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Maintenance styles."""
    heading = s.project.titles.heading
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "maintenance_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "maintenance_foot")
bs = BlockStyles

ROWS = [
    ("Corrective", "fix a defect found in use"),
    ("Adaptive", "follow a change of environment: a new browser, a new library"),
    ("Perfective", "improve: speed, readability, a better feature"),
    ("Preventive", "fix a weakness before it hurts"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(124):
            st_write(bs.heading, "Delivered Is Not Finished", tag=t.div, toc_lvl="+1", label="Kinds of maintenance")
            row_grid("24% 72%", rows=[[(bs.lbl, name), (bs.txt, what)] for name, what in ROWS])
            st_write(bs.source, cite("iso14764-2022"), tag=t.div)
            st_write(bs.foot, "A program is read and changed far longer than it is written: write it for the next reader.", tag=t.div)
