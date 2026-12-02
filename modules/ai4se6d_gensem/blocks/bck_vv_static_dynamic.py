"""Slide — Static and dynamic verification: review, analysis, tests (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Static and dynamic styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "static_dynamic_th")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "static_dynamic_td")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "static_dynamic_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: reading and running catch different "
     "problems; use both."),
    ("Static", "Checking without running the code: people or tools read the requirements, the design or the code."),
    ("Dynamic", "Checking by running the code and comparing what happens with what is expected."),
    ("Review of the requirements and the design", "Reading them, alone or together, before any code: the cheapest "
     "moment to find a mistake (the ×100 slide)."),
    ("Code review (day 2)", "Reminder: reading the diff before accepting it, line by line."),
    ("Lint, type checks (day 4)", "A linter is a tool that reads the code and flags suspicious patterns (unused "
     "variable, risky construction) — for example ruff for Python, ESLint for JavaScript. A type checker verifies "
     "that values are used with the right types (a text is not added to a number) — for example mypy, or the "
     "TypeScript compiler. Both come back on day 4."),
    ("Unit, integration, end-to-end tests", "The three test levels of the pyramid."),
    ("Performance measures", "Running the code to measure a quality, such as the 0.2 s goal of the summary."),
    ("Demo to the user", "Running the product in front of the user: the validation side."),
    ("Review finds…, tests find…", "A reader spots a missing case nobody wrote a test for; a test catches the "
     "off-by-one error every reader missed."),
]


# The two columns side by side, one check per cell (NG, 2026-12-02: the two columns in a grid, title -40%)
_ROWS = [
    ("Review of the requirements and the design", "Unit, integration, end-to-end tests"),
    ("Code review (day 2)", "Performance measures"),
    ("Lint, type checks (day 4)", "Demo to the user"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(73):  # the title: 40% smaller than before (zoom 122)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Without and With Running the Code", tag=t.div, toc_lvl="+1",
                             label="Static and dynamic verification")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Without and With Running the Code", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(130):  # content, tuned by measure (bottom <= 1000 px)
            row_grid("50% 50%", header=[(bs.hdr, "Static — read it"), (bs.hdr, "Dynamic — run it")],
                     rows=[[(bs.txt, static), (bs.txt, dynamic)] for static, dynamic in _ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "Review finds what tests cannot run into; tests find what readers miss.", tag=t.div)
