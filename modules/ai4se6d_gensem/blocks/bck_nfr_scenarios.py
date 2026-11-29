"""Slide — Quality attribute scenarios: six parts (Bass, Clements, Kazman) (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Quality scenario styles."""
    heading = s.project.titles.heading
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "scenario_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "scenario_foot")
bs = BlockStyles

ROWS = [
    ("Source", "a user"),
    ("Stimulus", "closes the browser in the middle of adding an expense"),
    ("Artefact", "the stored list of expenses"),
    ("Environment", "normal use, no network"),
    ("Response", "on reopening, every confirmed expense is there"),
    ("Measure", "0 confirmed expense lost over 100 trials"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(118):
            st_write(bs.heading, "A Quality Scenario", tag=t.div, toc_lvl="+1", label="Quality attribute scenario")
            row_grid("22% 74%", rows=[[(bs.lbl, name), (bs.txt, value)] for name, value in ROWS])
            st_write(bs.source, cite("bass-sap2021"), tag=t.div)
            st_write(bs.foot, "Qualities shape the architecture: decide them before the design.", tag=t.div)
