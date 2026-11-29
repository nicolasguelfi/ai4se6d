"""Slide — Logs: build log, runtime log, health check; healthy is not the right version (CCSET16, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Logs styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "deploy_logs_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "deploy_logs_tl")
    txt = s.project.titles.table_cell
    body = s.project.titles.body
    label = s.project.titles.label
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Build log", "while the image is built", "an install, test or compile step that failed — day 4's CI again"),
    ("Runtime log", "while the container runs", "crashes, errors, the requests it received"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(62):
            st_write(bs.heading, "Logs: What Really Happened", tag=t.div, toc_lvl="+1", label="Logs and health")
            row_grid("18% 26% 52%", header=[(bs.hdr, "Log"), (bs.hdr, "Written"), (bs.hdr, "Tells you")],
                     rows=[[(bs.lbl, name), (bs.txt, when), (bs.txt, what)] for name, when, what in ROWS])
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "The app writes to its standard output; the platform collects it")
                with l.item(): st_write(bs.body, "Read for the first error, not the last line")
                with l.item(): st_write(bs.body, (bs.label, "Health check"), ": an address the platform calls "
                                        "to know the container is alive")
                with l.item(): st_write(bs.body, (bs.label, "Healthy ≠ the right version"), ": compare the commit "
                                        "that is live with the one you pushed")
            st_write(bs.source, cite("wiggins-twelvefactor2011"), tag=t.div)
