"""Slide — Designing test cases: equivalence classes and boundaries (Myers) (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Test design styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "test_design_body")
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "test_design_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "test_design_tl")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "test_design_td")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Invalid: ≤ 0", "−5 · 0", "error shown"),
    ("Boundary", "0.01", "accepted"),
    ("Valid", "25.50", "accepted, shown as €25.50"),
    ("Invalid: text", "\"abc\"", "error shown"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Before showing the table, ask: which values would you "
     "test? Then compare with the classes."),
    ("Equivalence class", "A group of inputs the program should treat the same way. Testing one value per class is "
     "enough: if 25.50 works, 30.00 will too. Here: negative or zero, valid positive, text."),
    ("Boundary", "The edge between two classes, where bugs gather (« > » written instead of « ≥ »). Here 0 is "
     "refused and 0.01, the smallest positive amount in cents, is accepted."),
    ("Expected", "The result the requirement demands, decided before running the test: an error message, or the "
     "amount accepted and shown as €25.50."),
    ("Why it matters with an agent", "Asked for « some tests », an agent often writes several tests of the same "
     "class. Asking for one test per class plus the boundaries gives fewer, better tests."),
    ("Source", "Myers, G. J., Sandler, C. and Badgett, T. (2011). The Art of Software Testing, 3rd edition. Wiley — "
     "equivalence partitioning and boundary-value analysis."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(113):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Which Cases to Test?", tag=t.div, toc_lvl="+1", label="Test case design")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Which Cases to Test?", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.body, "Requirement: \"the amount of an expense is a positive number\".", tag=t.div)
            row_grid("32% 30% 34%", header=[(bs.hdr, "Class"), (bs.hdr, "Input"), (bs.hdr, "Expected")],
                     rows=[[(bs.lbl, cls), (bs.txt, value), (bs.txt, expected)] for cls, value, expected in ROWS])
            st_write(bs.source, "One test per class, plus the boundaries — ", cite("myers-testing2011"), tag=t.div)
