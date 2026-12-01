"""Slide — The test pyramid and how to adapt it (Cohn) (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Test pyramid styles."""
    heading = s.project.titles.heading
    level = Style.create(s.project.titles.table_label + s.center_txt, "pyramid_level")
    note = Style.create(s.project.titles.table_cell + s.center_txt, "pyramid_note")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "pyramid_foot")
bs = BlockStyles

LEVELS = [
    ("30%", "End-to-end / UI", "few: slow, fragile, close to the user"),
    ("55%", "Integration / service", "some: parts and storage together"),
    ("80%", "Unit", "many: fast, precise, cheap"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room what their own test suite looks like: a "
     "pyramid, or an ice-cream cone (many slow end-to-end tests, few unit tests)?"),
    ("Test pyramid", "Mike Cohn's picture of a healthy test suite: many small fast tests at the bottom, fewer and "
     "fewer larger tests going up. The widths on the slide are a drawing, not measured proportions."),
    ("Unit", "Tests of one function alone: fast (milliseconds), precise (the failing one names the bug), cheap to "
     "write."),
    ("Integration / service", "Tests of several parts together, for example the code and its storage, or a service "
     "through its interface. Cohn calls this middle layer « service »."),
    ("End-to-end / UI", "Tests that drive the real user interface (UI) from start to finish, as a user would, with a "
     "browser-automation tool. Close to the user's experience, but slow and fragile: a moved button breaks them."),
    ("A shape to adapt", "A web front end with little logic needs relatively more end-to-end tests; a calculation "
     "library needs almost only unit tests."),
    ("Source", "Cohn, M. (2009). Succeeding with Agile: Software Development Using Scrum. Addison-Wesley — the test "
     "automation pyramid."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(115):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Test Pyramid", tag=t.div, toc_lvl="+1", label="Test pyramid")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Test Pyramid", entries=_NOTES,
                                     position="left", width="60vw")
            for width, name, note in LEVELS:
                with st_grid(cols=f"{(100 - int(width[:-1])) // 2}% {width} 1fr", gap="0px") as g:
                    with g.cell(): None
                    with g.cell():
                        with st_block(s.project.containers.table_normal_cell):
                            st_write(bs.level, name, tag=t.div)
                            st_write(bs.note, note, tag=t.div)
                    with g.cell(): None
            st_write(bs.source, cite("cohn-succeeding2009"), tag=t.div)
            st_write(bs.foot, "A shape to adapt, not a law: a web front-end needs some end-to-end tests.", tag=t.div)
