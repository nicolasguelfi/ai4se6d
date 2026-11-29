"""Slide — Delivering: three merge strategies and their trade-offs (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Merge strategy styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "merge_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "merge_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "merge_foot")
bs = BlockStyles

ROWS = [
    ("Merge commit", "every commit kept, plus a merge point", "full history, but noisy"),
    ("Squash", "the branch becomes one commit", "clean main line, details lost"),
    ("Rebase", "commits replayed on top of main", "linear history, rewritten commits"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(117):
            st_write(bs.heading, "Bringing Work to Main", tag=t.div, toc_lvl="+1", label="Merge strategies")
            row_grid("22% 40% 34%", header=[(bs.hdr, "Strategy"), (bs.hdr, "What happens"), (bs.hdr, "Trade-off")],
                     rows=[[(bs.lbl, name), (bs.txt, what), (bs.txt, trade)] for name, what, trade in ROWS])
            st_write(bs.foot, "No right answer: choose, and say why.", tag=t.div)
