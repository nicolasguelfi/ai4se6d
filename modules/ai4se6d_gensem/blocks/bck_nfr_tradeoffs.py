"""Slide — Qualities conflict: trade-offs to decide explicitly (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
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
    ("Security↔ usability", "one more login step protects the data, and annoys the user"),
    ("Performance ↔ maintainability", "a clever cache is fast, and hard to change"),
    ("Flexibility ↔ simplicity", "\"any currency\" today costs a week; \"euros only\" costs nothing"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room for one trade-off from their own work."),
    ("Trade-off", "Improving one quality makes another worse: you cannot maximise them all, you choose."),
    ("Security ↔ usability", "A second login step (a code sent to the phone) protects the data and slows the user "
     "down every time."),
    ("Performance ↔ maintainability", "A cache keeps ready-made results to answer faster, but it must be kept up "
     "to date: one more thing to understand before any change."),
    ("Flexibility ↔ simplicity", "Supporting any currency means exchange rates, rounding rules and formats; « euros "
     "only » means none of that."),
    ("Write it down, with its reason", "A decision record: the options, the choice, why, and its consequences. "
     "GSE-One writes one per design decision: /gse-design writes it in design.md (DES-…), and the Gate where you "
     "chose goes to the decision journal (DEC-…)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(117):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Qualities Conflict", tag=t.div, toc_lvl="+1", label="Quality trade-offs")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Qualities Conflict", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("50% 48%", header=[(bs.hdr, "Tension"), (bs.hdr, "Example")],
                     rows=[[(bs.lbl, tension), (bs.txt, example)] for tension, example in ROWS])
            st_write(bs.foot, "A trade-off is a decision: write it down, with its reason.", tag=t.div)
