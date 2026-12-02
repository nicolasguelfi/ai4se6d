"""Slide — Functional versus non-functional requirements (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """FR versus NFR styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "nfr_vs_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "nfr_vs_tl")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "nfr_vs_td")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "nfr_vs_foot")
bs = BlockStyles

ROWS = [
    ("Question", "What does it do?", "How well must it do it?"),
    ("CalcApp", "Add an expense", "Saved even if the browser closes"),
    ("CalcApp", "Show the monthly total", "Shown in under 200 ms for 1,000 expenses"),
    ("If not specified", "The function is not built: one feature is absent, and it shows",
     "No quality level is required or checked: every function may be slow, unsafe or unusable, and no test fails"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: a missing function is visible at once; a "
     "missing quality spoils every function, and users rarely state it."),
    ("Functional requirement", "What the system does: an action or a result. Example: « add an expense »."),
    ("Non-functional requirement", "How well the system must do it: speed, reliability, security, ease of use… "
     "Also called a quality requirement; written NFR in many documents and in GSE-One's files."),
    ("CalcApp rows", "The same app seen twice. « Saved even if the browser closes » is a reliability quality; "
     "« in under 200 ms for 1,000 expenses » is a performance quality (200 ms: a fifth of a second)."),
    ("If not specified", "A missing functional requirement removes one function. A missing non-functional "
     "requirement removes a constraint on all of them: any level then satisfies the specification, so a poor "
     "quality violates nothing and no acceptance test catches it. The danger is not that the defect is certain, "
     "but that nothing detects it — and an agent only aims at what can be checked."),
    ("The line is not always sharp", "Glinz (2007) shows that the definitions of « non-functional » disagree. A "
     "quality often turns into functions once made precise: « the data is secure » becomes « the user logs in » "
     "and « only the owner sees the expenses »."),
    ("Source", "Glinz, M. (2007). On Non-Functional Requirements. 15th IEEE International Requirements Engineering "
     "Conference (RE 2007)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(95):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Functional vs Non-Functional", tag=t.div, toc_lvl="+1", label="Functional versus non-functional")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Functional vs Non-Functional", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("20% 38% 38%", header=[(bs.hdr, ""), (bs.hdr, "Functional"), (bs.hdr, "Non-functional (quality)")],
                     rows=[[(bs.lbl, name), (bs.txt, fr), (bs.txt, nfr)] for name, fr, nfr in ROWS])
            st_write(bs.source, "The line is not always sharp — ", cite("glinz-nfr2007"), tag=t.div)
            st_write(bs.foot, "Users rarely state qualities: you have to ask for them.", tag=t.div)
