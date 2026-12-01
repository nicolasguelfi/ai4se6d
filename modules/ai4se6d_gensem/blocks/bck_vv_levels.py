"""Slide — Test levels mirror the specification levels (V model) (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Test levels styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "vv_levels_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "vv_levels_tl")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "vv_levels_td")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "vv_levels_foot")
bs = BlockStyles

ROWS = [
    ("Requirements", "Acceptance tests", "the user's examples pass"),
    ("Design", "Integration tests", "the parts work together"),
    ("Code", "Unit tests", "each function does what it says"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the table from bottom to top, then insist on the "
     "footer: each specification already contains its test."),
    ("Test level", "Tests grouped by the size of what they check, from one function to the whole product."),
    ("Requirements → acceptance tests", "Written from the acceptance criteria; they show that the user's examples "
     "pass (validation)."),
    ("Design → integration tests", "Written from the design: the parts and the contracts between them; they show "
     "that the parts work together."),
    ("Code → unit tests", "Written for each function; they show that it does what its name and documentation say."),
    ("V model", "The classic picture behind this table: specifications go down the left branch of a V (requirements, "
     "design, code), tests come up the right branch, each level facing its specification."),
    ("Design the test with the specification", "Writing the test at the same time as the requirement reveals vague "
     "requirements early — the same idea as test-first on day 2 (red, then green)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(118):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Each Level Has Its Tests", tag=t.div, toc_lvl="+1", label="Test levels")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Each Level Has Its Tests", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("30% 32% 34%", header=[(bs.hdr, "What you wrote"), (bs.hdr, "What checks it"), (bs.hdr, "It shows that…")],
                     rows=[[(bs.lbl, spec), (bs.txt, test), (bs.txt, shows)] for spec, test, shows in ROWS])
            st_write(bs.foot, "Design the test when you write the specification, not after the code.", tag=t.div)
