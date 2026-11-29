"""Slide — Ambiguity: words that hide decisions (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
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


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(123):
            st_write(bs.heading, "Ambiguity Hides Decisions", tag=t.div, toc_lvl="+1", label="Ambiguity")
            row_grid("26% 70%", header=[(bs.hdr, "The word"), (bs.hdr, "The decision it hides")],
                     rows=[[(bs.word, word), (bs.txt, decision)] for word, decision in ROWS])
            st_write(bs.foot, "If you do not decide, the agent decides — silently.", tag=t.div)
