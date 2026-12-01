"""Slide — Sources of requirements, where to look besides the stakeholders (CCSET10, edition 2; NG, 2026-12-01:
split from « Who and Where to Ask », fonts +60%)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Sources styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "sources_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "sources_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "sources_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room: for CalcApp, what already exists that "
     "holds requirements? (the user's spreadsheet, bank statements, other budget apps)."),
    ("Sources", "Requirements also hide in what already exists: the spreadsheet a user keeps today, the forms, "
     "the old system's screens and database."),
    ("Support ticket", "A user's request or complaint recorded in a help-desk tool: a list of real problems, in "
     "the users' own words."),
    ("Competing products", "Show what users already expect — and what they complain about."),
    ("Source", "A place where requirements can be found without asking anyone: documents, existing software, "
     "records of the users' problems."),
]


_SOURCES = [
    ("Current process", "The user's spreadsheet, forms"),
    ("Existing systems", "Old screens and database"),
    ("Support tickets", "Real problems, users' words"),
    ("Competing products", "What users expect, and dislike"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):  # the title keeps its size (NG, 2026-12-01: only the content is enlarged)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Where to Look", tag=t.div, toc_lvl="+1", label="Sources of requirements")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Where to Look", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(136):  # content only, tuned by measure (bottom <= 1000 px)
            row_grid("38% 58%", header=[(bs.hdr, "Source"), (bs.hdr, "What you find there")],
                     rows=[[(bs.lbl, where), (bs.txt, what)] for where, what in _SOURCES])
            st_write(bs.foot, "Requirements also hide in what already exists.", tag=t.div)
