"""Slide — Four quality signals you can check (CCSET13, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quality signals styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "signals_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "signals_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "signals_foot")
bs = BlockStyles

ROWS = [
    ("Lint", "rule breaks, suspicious code — without running it", "npm run lint"),
    ("Tests", "the behaviour you specified still holds", "npm run test:run"),
    ("Coverage", "which lines the tests executed", "npm run test:coverage"),
    ("Build", "the app compiles and packages", "npm run build"),
]


_NOTES = [
    ('Trainer action',
     'Read and comment — nothing to type now. Learners run these four commands in PRACTICE-19 at 11:58 and write the numbers in the tracking sheet.'),
    ('The message',
     'A signal is a check a tool runs and anyone can re-run: its answer does not depend on who asks. The agent\'s '
     '« all done » is not one. Each signal sees a different thing, so you need all four.'),
    ('Lint',
     'Static analysis: a tool reads the code without running it and flags rule breaks and suspicious code — an '
     'unused variable, a forgotten await, a == instead of ===. It finds no wrong result, only risky writing.'),
    ('Tests',
     'Reminder of day 2: code that runs the app\'s code with chosen inputs and checks the result. Green = every '
     'check passed.'),
    ('Coverage',
     'The share of the code the tests executed: lines, statements, branches (each side of an if), functions, as '
     'a percentage per file. It says what ran, not what was checked (next slide).'),
    ('Build',
     'Turning the source into the app that is shipped. For CalcApp: the type check of the whole project, then the '
     'packaging for the browser. It fails on a type error even when every test passes.'),
    ('Type check',
     'TypeScript checks that each value is used according to its declared type (a number where a number is '
     'expected, a module that exists…). Done by tsc, not by the tests.'),
    ('Command — npm run lint',
     'Runs eslint . : rule breaks and suspicious code, found without running the app.'),
    ('Command — npm run test:run',
     'Runs vitest run once: every test, then exits (no watch mode).'),
    ('Command — npm run test:coverage',
     'Runs the tests and measures which lines they executed; files no test loads may be missing from the table.'),
    ('Command — npm run build',
     'Runs tsc -b (type check of the whole project, tests included) then vite build (the packaged app).'),
    ('eslint, vitest, tsc, vite',
     'The tools behind the npm scripts of package.json: eslint = the linter; vitest = the test runner; tsc = the '
     'TypeScript compiler (-b: build every sub-project of tsconfig.json); vite = the bundler that packages the app '
     'into dist/.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(112):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Signals, Not Opinions", tag=t.div, toc_lvl="+1", label="Quality signals")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Signals, Not Opinions', entries=_NOTES,
                                     position="left", width="50vw")
            row_grid("18% 50% 28%", header=[(bs.hdr, "Signal"), (bs.hdr, "It tells you"), (bs.hdr, "CalcApp")],
                     rows=[[(bs.lbl, name), (bs.txt, tells), (bs.txt, (s.text.fonts.font_monospace, cmd))] for name, tells, cmd in ROWS])
            st_write(bs.foot, "\"All done, tests pass\" from the agent is a claim. A green signal is a fact.", tag=t.div)
