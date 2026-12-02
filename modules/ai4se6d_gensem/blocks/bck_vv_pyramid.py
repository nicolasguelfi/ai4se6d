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


def _card(rgb, hexa, key):
    """A level of the pyramid: a strong fill of its colour, a border, centred content."""
    return Style.create(
        Style(f"background-color: rgba({rgb}, 0.38); border: 4px solid {hexa}; border-radius: 16px; "
              "padding: 1.5vh 0.8vw; box-sizing: border-box;", f"pyramid_card_{key}")
        + s.container.layouts.vertical_center_layout + s.center_txt,
        f"pyramid_card_{key}_c",
    )


def _label(hexa, key):
    """The level name, in a light shade of the level's colour (readable on its fill)."""
    return Style.create(BlockStyles.level + Style(f"color: {hexa};", f"pyramid_lbl_{key}_fg"), f"pyramid_lbl_{key}")


bs = BlockStyles

# One colour per level (NG, 2026-12-02: more visible cells): red = slow and fragile, amber = in between,
# green = fast and cheap.
LEVELS = [
    ("30%", _card("239, 83, 80", "#EF5350", "red"), _label("#FFC4C2", "red"), "End-to-end / UI", "few: slow, fragile, close to the user"),
    ("55%", _card("243, 156, 18", "#F39C12", "amber"), _label("#FFDFA6", "amber"), "Integration / service", "some: parts and storage together"),
    ("80%", _card("39, 174, 96", "#27AE60", "green"), _label("#B6F2CC", "green"), "Unit", "many: fast, precise, cheap"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room what their own test suite looks like: a "
     "pyramid, or an ice-cream cone (many slow end-to-end tests, few unit tests)?"),
    ("Test pyramid", "Mike Cohn's picture of a healthy test suite: many small fast tests at the bottom, fewer and "
     "fewer larger tests going up. The widths on the slide are a drawing, not measured proportions."),
    ("Colours", "Red at the top: slow, fragile, costly tests. Amber in the middle. Green at the bottom: fast, "
     "cheap tests, the ones to have in large numbers."),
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
        with st_zoom(115):  # the title keeps its size
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Test Pyramid", tag=t.div, toc_lvl="+1", label="Test pyramid")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Test Pyramid", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(107):  # content, tuned by measure (bottom <= 1000 px)
            for width, card, label, name, note in LEVELS:
                with st_grid(cols=f"{(100 - int(width[:-1])) // 2}% {width} 1fr", gap="0px") as g:
                    with g.cell(): None
                    with g.cell():
                        with st_block(card):
                            st_write(label, name, tag=t.div)
                            st_write(bs.note, note, tag=t.div)
                    with g.cell(): None
            st_write(bs.source, cite("cohn-succeeding2009"), tag=t.div)
            st_write(bs.foot, "A shape to adapt, not a law: a web front-end needs some end-to-end tests.", tag=t.div)
