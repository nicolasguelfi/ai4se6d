"""Slide — What coverage does not tell you (Inozemtseva & Holmes) (CCSET13, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Coverage limits styles."""
    heading = s.project.titles.heading
    callout = Style.create(s.project.titles.body + s.center_txt, "coverage_callout")
    body = s.project.titles.body
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_TITLE = "Coverage Is Not Quality"

_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: coverage shows what the tests did NOT run; it cannot show "
     "that what they ran was checked. Learners meet both traps in the exercise « Measure Your CalcApp »."),
    ("Coverage",
     "The share of the code executed while the tests ran, per file: lines, statements, branches (each side of an "
     "if), functions. npm run test:coverage prints it (Vitest with the v8 coverage tool)."),
    ("Assertion",
     "The line of a test that checks a result, e.g. expect(total).toBe(42). A test without assertion runs the code "
     "— so it counts as covered — but fails only if the code crashes."),
    ("100 % that proves nothing",
     "Example: a test calls computeTotal(expenses) and checks nothing. Every line of computeTotal is « covered »; "
     "a wrong total still passes. An agent asked to « raise coverage » can write exactly such tests."),
    ("Files no test loads",
     "The coverage tool only measures the files the tests import (unless it is configured to list all source "
     "files). A file no test touches is then absent from the table, instead of showing 0 % — the overall "
     "percentage looks better than reality."),
    ("Warning, not proof",
     "Low coverage reliably says « this code is not tested ». High coverage says only « this code was run »."),
    ("The mutant trick",
     "Mutation testing: change the code on purpose (turn a + into a −, a < into a <=) — each change is a mutant — "
     "and run the tests. If no test fails, the mutant « survives »: the tests do not check that behaviour. The "
     "mutation score = the share of mutants the tests catch. Tools exist (Stryker for JavaScript), slow but "
     "telling; by hand, try one change and run npm run test:run."),
    ("Source",
     "Inozemtseva and Holmes (ICSE 2014), « Coverage Is Not Strongly Correlated with Test Suite Effectiveness »: "
     "they measured the effectiveness of test suites of real Java projects by the mutants they caught, and found "
     "that coverage is not a good predictor of it."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(119):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Limits of coverage")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left",
                                     width="60vw")
        with st_zoom(110):  # content, tuned by measure (bottom <= 1000 px); the title keeps its own zoom
            with st_block(s.project.containers.callout):
                st_write(bs.callout, "Coverage counts the lines a test executed — not what it checked.", tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "A test with no assertion gives 100 % and proves nothing")
                with l.item(): st_write(bs.body, "A file that no test uses is missing from the table — it does not show 0 % — so the total looks better than it is")
                with l.item(): st_write(bs.body, "Low coverage is a warning; high coverage is not a proof")
                with l.item(): st_write(bs.body, "Better check: break the code — does a test fail? (the mutant trick)")
            st_write(bs.source, cite("inozemtseva-coverage2014"), tag=t.div)
