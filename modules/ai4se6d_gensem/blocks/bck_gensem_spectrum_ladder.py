"""Slide — The ladder from VibeCoding to generative software engineering: where days 1 to 6 sit (April p. 16,
bck_gensem_sdlc_spectrum, rewritten; NG, j34e « spectrum=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Ladder styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ladder_th")
    lvl = Style.create(s.project.titles.table_label + s.center_txt, "ladder_lvl")
    txt = s.project.titles.table_cell
    here = Style.create(s.project.titles.table_cell + s.bold + s.project.colors.accent, "ladder_here")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ladder_foot")
bs = BlockStyles

_COLS = "8% 26% 38% 26%"
ROWS = [
    ("1", "VibeCoding", "No requirements, no tests, no review: accept what comes", "Day 1 — FreeSelfApp"),
    ("2", "Guided VibeCoding", "Informal requirements, manual checks", "Quick internal tools"),
    ("3", "VibeEngineering", "Requirements, tests first, git, review — by hand", "Day 2 — CalcApp v0.1"),
    ("4", "Generative software engineering", "A method: lifecycle, Gates, traceability, capitalisation",
     "Days 3-6 — with GSE-One"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « which level was your FreeSelfApp? your CalcApp? » "
     "then announce level 4 for days 3 to 6."),
    ("Source", "April edition, p. 16 (« The Spectrum »), with the course days added."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(94):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From VibeCoding to a Method", tag=t.div, toc_lvl="+1",
                             label="The ladder of days 1-6")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From VibeCoding to a Method", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("Level", "Name", "What it has", "In this course"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for lvl, name, what, where in ROWS:
                last = lvl == "4"
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lvl, lvl)
                    with g.cell(): st_write(bs.here if last else bs.txt, name)
                    with g.cell(): st_write(bs.txt, what)
                    with g.cell(): st_write(bs.here if last else bs.txt, where)
            st_space("v", "2vh")
            st_write(bs.foot, "Days 3 to 6 climb to level 4: same CalcApp, now with a method.", tag=t.div)
