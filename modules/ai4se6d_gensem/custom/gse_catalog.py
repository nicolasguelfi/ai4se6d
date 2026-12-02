"""Catalogue grid of the GSE-One guide series (day 4 opening: principles, agents, commands from the kit's
syllabus/gse-guide.md § 6, § 5, § 4; NG, 2026-12-02).

One look for the 12 grid slides of the series: two empty 5% outer margins, one colour per column (header fill,
cell fill alternating by row, text colour): blue = the name, green = the file, amber = the description.
Each block keeps its own zoom and column widths.

    catalog_grid("22% 24% 44%", ["Principle", "File", "What you see"],
                 [("P4 · Human-in-the-Loop", "human-in-the-loop.md", "For every important decision…"), …])
"""
from streamtex import Style, st_grid, st_space, st_write
from streamtex.enums import Tags as t

from custom.styles import Styles as s

# (rgb, border hex, light text hex, key) per column: name, file, description
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "blue"),
          ("39, 174, 96", "#27AE60", "#BFF0D2", "green"),
          ("243, 156, 18", "#F39C12", "#FFE2B0", "amber")]


def _fill(rgb, hexa, alpha, border, key, align):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 12px; "
              "padding: 0.7vh 0.8vw; box-sizing: border-box; hyphens: none;", f"gse_cat_fill_{key}")
        + s.container.layouts.vertical_center_layout + align,
        f"gse_cat_fill_{key}_c",
    )


_LEFT = Style("text-align: left;", "gse_cat_left")
_HDR = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}", s.center_txt) for rgb, hexa, _, k in _TONES] + [s.none]
_ROWS = [[s.none] + [_fill(rgb, hexa, alpha, 2, f"r{i}_{k}", s.center_txt if k != "amber" else _LEFT)
                     for rgb, hexa, _, k in _TONES] + [s.none]
         for i, alpha in enumerate((0.14, 0.24))]
_HDR_TXT = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"gse_cat_hfg_{k}"),
                         f"gse_cat_hdr_{k}") for _, _, light, k in _TONES]
NAME = Style.create(s.project.titles.table_label + Style("color: #CFE6FF; hyphens: none;", "gse_cat_name_fg") + s.center_txt,
                    "gse_cat_name")
FILE = Style.create(s.project.titles.table_cell
                    + Style("color: #BFF0D2;", "gse_cat_file_fg") + s.center_txt,
                    "gse_cat_file")
DESC = Style.create(s.project.titles.table_cell + Style("hyphens: none;", "gse_cat_nohyph"), "gse_cat_desc")


def catalog_grid(cols: str, headers, rows) -> None:
    """Header row + one row per element (name, file, description), between two 5% margins."""
    full = f"5% {cols} 5%"
    with st_grid(cols=full, gap="0.6vw", cell_styles=_HDR) as g:
        with g.cell():
            pass  # left margin
        for title, style in zip(headers, _HDR_TXT):
            with g.cell():
                st_write(style, title, tag=t.div)
        with g.cell():
            pass  # right margin
    st_space("v", "1vh")
    cells = [style for i in range(len(rows)) for style in _ROWS[i % 2]]
    with st_grid(cols=full, gap="1.2vh 0.6vw", cell_styles=cells) as g:
        for name, file, desc in rows:
            with g.cell():
                pass
            with g.cell():
                st_write(NAME, name, tag=t.div)
            with g.cell():
                st_write(FILE, file, tag=t.div)
            with g.cell():
                st_write(DESC, desc, tag=t.div)
            with g.cell():
                pass
