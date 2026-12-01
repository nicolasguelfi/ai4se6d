"""Slide — Real case: green tests, green review, red build (CCSET13, edition 2).

Source: reference rehearsal of days 1-4 (2026-11-10), exercise E15. The GitHub CI failed at the
build step (tsc type error in a test file) while `npm run test:run` and the 7-reviewer
`/gse-review` were green — Vitest runs the tests without type-checking.
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Green tests / red build styles."""
    heading = s.project.titles.heading
    caption = Style.create(s.project.titles.caption + s.center_txt, "redbuild_caption")
    check = Style.create(s.project.titles.table_label + s.center_txt, "redbuild_check")
    green = Style.create(s.project.titles.table_cell + s.project.colors.success + s.bold + s.center_txt,
                         "redbuild_green")
    red = Style.create(s.project.titles.table_cell + s.project.colors.critical + s.bold + s.center_txt,
                       "redbuild_red")
    cell = Style.create(s.project.titles.table_cell + s.center_txt, "redbuild_cell")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "redbuild_cmd")
    body = s.project.titles.body
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "redbuild_lesson")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "redbuild_foot")
bs = BlockStyles

# (check, what it looked at, result, ok?)
ROWS = [
    ("Tests", "npm run test:run — runs the tests, skips type-checking", "green", True),
    ("Review", "/gse-review — 7 reviewers read the code", "passed", True),
    ("CI build", "tsc -b — compiles everything, test files included", "red", False),
]


_NOTES = [
    ('Trainer action',
     'Read and comment — a real case from our rehearsal, nothing to type. Ask the room which check would have caught it before the push: npm run build.'),
    ('The message',
     'Tests, review and build each look at something different; none replaces the others. The agent said « done » '
     'after green tests and a passed review — the CI build proved it wrong.'),
    ('Real case',
     'Reference rehearsal of days 1-4 (2026-11-10), this very exercise, run with the course model on CalcApp: the '
     'GitHub CI run failed at its build step.'),
    ('Command — npm run test:run',
     'vitest run: runs every test once. Vitest strips the TypeScript types to execute the code faster, so a type '
     'error in a test file does not stop the tests.'),
    ('Command — /gse-review, 7 reviewers',
     'The GSE-One review of that rehearsal: 7 reviewer sub-agents, each with its own angle (code quality, security, '
     'requirements, design, tests…), read the code — and none of them saw the type error.'),
    ('Command — tsc -b',
     'The first half of npm run build: the TypeScript compiler checks the types of every file, test files included. Vitest runs tests without this check.'),
    ('Type-checking',
     'TypeScript checks that each value, function and module is used according to its declared type. A type '
     'error does not always crash at run time, which is why the tests can stay green.'),
    ('The type error',
     'tests/policy/lint.test.ts imports node:child_process, the built-in Node.js module that runs a command. tsc '
     'reported « cannot find module »: it could not find the type declarations of that module for this file. The '
     'test ran — the build did not compile.'),
    ('99 % of statements',
     'Statement coverage measured that evening: 99 % of the statements of the code were executed by the tests. '
     'High coverage, red build: coverage says nothing about types.'),
    ('RVW-033',
     'A review finding of GSE-One (RVW- = review finding, then its number). The type error was recorded as '
     'RVW-033 and fixed later by GSE-One.'),
    ('Before you say « done »',
     'Run npm run build yourself — or ask the agent to — before pushing: it is the CI\'s check, on your machine.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(102):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Green Tests, Red Build", tag=t.div, toc_lvl="+1",
                             label="Real case — green tests, red build")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Green Tests, Red Build', entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.caption, "Real case — our rehearsal of this exercise, with the course model", tag=t.div)
            row_grid("16% 64% 16%", rows=[[(bs.check, check), (bs.cell, (bs.cmd, what.split(" — ", 1)[0]), " — " + what.split(" — ", 1)[1]), (bs.green if ok else bs.red, result)] for check, what, result, ok in ROWS])
            st_write(bs.body, "The type error: ", (bs.cmd, "tests/policy/lint.test.ts"), " cannot find module ",
                     (bs.cmd, "node:child_process"), ". Coverage that evening: 99 % of statements.", tag=t.div)
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "Each check sees a different thing. Green tests ≠ green build.", tag=t.div)
            st_write(bs.foot, "The CI caught what the review missed (GSE-One fixed it later as RVW-033). "
                     "Before you say \"done\": npm run build.", tag=t.div)
