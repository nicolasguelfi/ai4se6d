"""Section — CCSET16: Deployment (edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Section title styles."""
    cycle = Style.create(s.project.titles.subtitle + s.center_txt, "section_cycle")
    title = Style.create(s.project.titles.section_title + s.center_txt, "section_main")
    sub = Style.create(s.project.titles.body + s.center_txt, "section_sub")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. 20 minutes of theory follow (six slides), then how "
     "GSE-One deploys and how we deploy in this course. The message: code that only runs on your laptop is not yet "
     "useful to anyone."),
    ("Deployment", "Every step that takes code from a repository to a running service that users reach at a web "
     "address: build, package, run on a server, configure, watch, and undo when it breaks."),
    ("Service", "The application running for its users, without you: on a server, day and night, at an address."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        with st_zoom(160):
            st_write(bs.cycle, "Day 5 · morning", tag=t.div)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.title, "Deployment", tag=t.div, toc_lvl="1", label="Deployment")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Deployment", entries=_NOTES, position="left", width="60vw")
            st_write(bs.sub, "From code to a service", tag=t.div)
