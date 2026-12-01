"""Slide — Ambiguity: words that hide decisions (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Ambiguity styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ambiguity_th")
    word = Style.create(s.project.titles.table_label + s.center_txt, "ambiguity_word")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ambiguity_foot")
bs = BlockStyles

ROWS = [
    ("\"monthly\"", "calendar month, or the last 30 days?"),
    ("\"category\"", "a fixed list, or free text the user types?"),
    ("\"amount\"", "which currency? negative for refunds? how many decimals?"),
    ("\"delete\"", "gone for ever, or recoverable?"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. For each word, ask two or three people what they "
     "understood before showing the right column: the answers differ, and that is the point."),
    ("Ambiguity", "A word or sentence with more than one reasonable reading. Each reading leads to different code."),
    ("« monthly »", "The March total: from 1 to 31 March, or the 30 days before today? Both are reasonable; the "
     "totals differ."),
    ("« category »", "A fixed list (Food, Transport…) gives clean totals; free text gives « food », « Food » and "
     "« groceries » as three categories."),
    ("« amount »", "Which currency, can it be negative (a refund: money paid back), how many decimals (2 for the "
     "euro, 0 for the Japanese yen)?"),
    ("« delete »", "Removed for ever, or hidden and recoverable (often called a soft delete)? Wrong choice: lost "
     "data, or data kept that the law says to erase."),
    ("If you do not decide, the agent decides", "Faced with an ambiguous word, the agent picks one reading without "
     "telling you. You discover it in the code, or when a user complains."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(114):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Ambiguity Hides Decisions", tag=t.div, toc_lvl="+1", label="Ambiguity")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Ambiguity Hides Decisions", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("26% 70%", header=[(bs.hdr, "The word"), (bs.hdr, "The decision it hides")],
                     rows=[[(bs.word, word), (bs.txt, decision)] for word, decision in ROWS])
            st_write(bs.foot, "If you do not decide, the agent decides — silently.", tag=t.div)
