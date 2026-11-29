"""Shared layout — a table as a grid with outer margin columns and alternating row fills (NG, 2026-11-29: « slides
à mettre au format grille avec colonne marge extérieure et couleurs alternées », model: the day-1 debrief
bck_setup_debrief_cycles, motif L2).

    row_grid("30% 32% 34%",
             header=[(bs.hdr, "What you wrote"), (bs.hdr, "What checks it"), (bs.hdr, "It shows that…")],
             rows=[[(bs.lbl, spec), (bs.txt, test), (bs.txt, shows)] for spec, test, shows in ROWS])

``cols`` gives the content columns (any widths); they are rescaled to fill the space between two empty outer
columns of ``margin`` (3% by default). A cell is ``(style, text)`` or ``(style, part, part, …)`` where a part is
a string or a ``(style, text)`` tuple (inline mixed styles, as st_write). The header row is optional.
"""
from streamtex import *
from streamtex.enums import Tags as t

from shared_styles import Styles as s

_ROW_BASE = Style.create(s.project.containers.row_cell_left, "row_grid_cell")


def _full_cols(cols: str, margin: str) -> str:
    widths = [float(w.rstrip("%")) for w in cols.split()]
    room = 100 - 2 * float(margin.rstrip("%")) - 0.6 * (len(widths) + 1)  # leave room for the gaps
    total = sum(widths)
    inner = " ".join(f"{w * room / total:.1f}%" for w in widths)
    return f"{margin} {inner} {margin}"


def _cell(content) -> None:
    style, *parts = content
    st_write(style, *parts, tag=t.div)


def row_grid(cols: str, *, rows, header=None, margin: str = "3%", row_gap: str = "1vh") -> None:
    """Render a header row (optional) and the rows, with outer margins and alternating fills."""
    full = _full_cols(cols, margin)
    n = len(cols.split())
    if header:
        hdr_styles = [s.none] + [s.project.containers.table_header_cell] * n + [s.none]
        with st_grid(cols=full, gap="0.5vw", cell_styles=hdr_styles) as g:
            with g.cell():
                pass  # left margin
            for content in header:
                with g.cell():
                    _cell(content)
            with g.cell():
                pass  # right margin
        st_space("v", row_gap)
    cells = s.project.containers.rows(len(rows), full, filled=tuple(range(2, n + 2)), base=_ROW_BASE)
    with st_grid(cols=full, gap=f"{row_gap} 0.5vw", cell_styles=cells) as g:
        for row in rows:
            with g.cell():
                pass  # left margin
            for content in row:
                with g.cell():
                    _cell(content)
            with g.cell():
                pass  # right margin
