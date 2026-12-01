"""Slide — After delivery: the four kinds of maintenance (ISO/IEC/IEEE 14764) (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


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

_TITLE = "Delivered Is Not Finished"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: most of a program's life comes after its first delivery; "
     "naming the kind of change helps to plan it. Ask the room for one example of each kind from their own work."),
    ("Maintenance",
     "Any change made to software after it has been delivered. The standard sorts the changes by their reason, "
     "not by their size."),
    ("Corrective",
     "A user reports a defect and you fix it. Example: the CalcApp total is wrong when an expense is deleted."),
    ("Adaptive",
     "The software did not change, its environment did: a new browser version, an operating-system update, a "
     "library that removes a function. The quiz at the end of the day asks this one."),
    ("Perfective",
     "Make good software better: faster, easier to read, a feature refined after user feedback."),
    ("Preventive",
     "Fix a weakness before it causes a failure: update a library before it stops being supported, add a missing "
     "test, simplify a fragile piece of code."),
    ("ISO/IEC/IEEE 14764",
     "The international standard on software maintenance, published jointly by ISO (International Organization for "
     "Standardization), IEC (International Electrotechnical Commission) and IEEE (Institute of Electrical and "
     "Electronics Engineers). Its 2022 edition also names a fifth kind, additive (adding new functions); the slide "
     "keeps the classic four."),
    ("Written for the next reader",
     "The footer: code is read and changed many more times than it is written, often by someone else, or by you "
     "months later — clear names, small functions and tests pay back at every change."),
    ("Source",
     "ISO/IEC/IEEE 14764:2022, Software Life Cycle Processes — Maintenance."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(124):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Kinds of maintenance")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            row_grid("24% 72%", rows=[[(bs.lbl, name), (bs.txt, what)] for name, what in ROWS])
            st_write(bs.source, cite("iso14764-2022"), tag=t.div)
            st_write(bs.foot, "A program is read and changed far longer than it is written: write it for the next reader.", tag=t.div)
