"""Shared layout — exercise sheet slides (edition 2, standard sheet P14).

Single source: the sheet data live in exercise_sheets.py; the same data give the slides (this
module) and the syllabus text (scripts/sheets_markdown.py), so slides and syllabus cannot drift.
Design: one row per field, label | content (inspired by the GAI4AS21H practicals).

A sheet takes two slides, each in its own block:
    exercise_sheet("discover", part="steps")   # goal, time, steps
    exercise_sheet("discover", part="check")   # done when, mid-point, if stuck, debrief
"""
import re

from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt

from shared_styles import Styles as s
from exercise_sheets import NOTES, PRACTICE, SHEETS

_CYCLE = Style.create(s.project.titles.caption + s.center_txt, "sheet_cycle")
_END = Style.create(s.project.titles.body + s.bold + s.project.colors.highlight + s.center_txt, "sheet_end")
_HEADING = s.project.titles.heading
_LABEL = Style.create(s.project.titles.table_label, "sheet_label")
_TRAINER = Style.create(s.project.titles.table_label + s.project.colors.highlight, "sheet_trainer_label")
_TEXT = Style.create(s.project.titles.table_cell, "sheet_text")
_CMD = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "sheet_cmd")
_STRONG = Style.create(s.bold + s.project.colors.highlight, "sheet_strong")  # **x**: orange bold (NG, 2026-12-02)
_COLS = "20% 78%"
_LABEL_CELL = Style.create(s.project.containers.table_header_cell, "sheet_label_cell")
_TEXT_CELL = Style.create(
    s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "sheet_text_cell"
)


def _parts(text):
    """Split a sheet string: `x` becomes monospace accent, **x** orange bold (bold in the syllabus), the rest plain."""
    # A Markdown link [label](file.md) is for the syllabus: the slide shows only its label.
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    out = []
    for i, chunk in enumerate(text.split("`")):
        if i % 2:
            if chunk:
                out.append((_CMD, chunk))
            continue
        for j, part in enumerate(chunk.split("**")):
            if part:
                out.append((_STRONG, part) if j % 2 else part)
    return out


def _row(label, content, first=1, label_style=None):
    with st_grid(cols=_COLS, gap="6px") as g:
        with g.cell(), st_block(_LABEL_CELL):
            st_write(label_style or _LABEL, label)
        with g.cell(), st_block(_TEXT_CELL):
            if isinstance(content, list):
                # numbering goes on across a split sheet (steps2): the list counter starts at ``first``
                l_style = _TEXT if first == 1 else _TEXT + Style(f"counter-reset: streamtex-counter {first - 1} !important;",
                                                                  f"sheet_list_from_{first}")
                with st_list(l_style=l_style, li_style=_TEXT, list_type=lt.ordered) as l:
                    for step in content:
                        with l.item():
                            st_write(_TEXT, *_parts(step))
            else:
                st_write(_TEXT, *_parts(content))


def _preconditions(sh):
    """Who the sheet is for, and step 0: the state step 1 assumes, with how to reach it (NG, board d56b, 2026-12-09:
    « tu dois toujours insérer une ZERO lorsque la première étape suppose un état spécifique »)."""
    if sh.get("who"):
        _row("For", sh["who"])
    if sh.get("before"):
        _row("0. Before you start", sh["before"])


def exercise_sheet(key, part="steps", zoom=58, steps=None, practice=None):
    """Render one part of the sheet ``key`` of SHEETS: "steps", "steps2" or "check".

    A dense sheet sets ``"split": n`` in SHEETS: "steps" then shows the goal and steps 1..n, and "steps2"
    the steps n+1.. on a second slide, numbering continued (NG, planche j34c « e18=couper »). The syllabus
    keeps one sheet: sheets_markdown.py ignores ``split``.
    """
    sh = SHEETS[key]
    split = sh.get("split")
    n = practice or PRACTICE[key]
    title = {"steps": sh["title"], "steps2": sh.get("title2", sh["title"] + " (continued)"),
             "further": sh["title"] + " — Going Further"}.get(part, sh["title"] + " — Check")
    label = f"Exercise sheet — {sh['title']}" + {"steps": "", "steps2": " (continued)",
                                                  "further": " (going further)"}.get(part, " (check)")
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            if part == "check":  # the end of the session, clearly visible (NG, j34s « fin=A »)
                with st_zoom(min(100, round(7200 / zoom))):  # the end line stays on one line, whatever the sheet zoom
                    st_write(_END, f"End of PRACTICE-{n:02d} — laptops down, the lessons follow", tag=t.div)
            st_write(_CYCLE, f"PRACTICE-{n:02d} · {sh['cycle']} · {sh['duration']}", tag=t.div)  # no clock time on screen (j34s « heures=A »)
            notes = NOTES.get(key, {}).get(part)
            if notes:  # the clock times stay with the trainer
                notes = [*notes, ("Timetable (trainer only)", sh["time"])]
            if notes:
                # « i » on the title line, Trainer action first (same recipe as days 1-2; NG, planche j34a)
                from shared_widgets import st_hover_tooltip
                with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                    with h.cell():
                        st_write(_HEADING, title, tag=t.div, toc_lvl="+1", label=label)
                    with h.cell():
                        st_hover_tooltip(title=f"Trainer notes — {title}", entries=notes,
                                         position="left", width="50vw")
            else:
                st_write(_HEADING, title, tag=t.div, toc_lvl="+1", label=label)
            if steps:  # a sheet cut across sessions: steps a..b only, numbering kept (j34t « decoupe=A »)
                a, b = steps
                if a == 1:
                    _row("Goal", sh["goal"])
                    _preconditions(sh)
                _row("Steps", sh["steps"][a - 1:b], first=a)
            elif part == "steps":
                _row("Goal", sh["goal"])
                _preconditions(sh)
                _row("Steps", sh["steps"][:split] if split else sh["steps"])
            elif part == "steps2":
                _row("Steps", sh["steps"][split:], first=split + 1)
            elif part == "further":  # « Going further » on its own slide (NG via ss2-ul-stx-ai4se6d-WATCH, 2026-12-03)
                _row("Going further", sh["further"])
            else:  # the check part: how the session ends
                _row("Done when", sh["done_when"])
                if sh.get("midpoint"):
                    _row("Mid-point", sh["midpoint"])
                _row("If stuck", sh["if_stuck"])
                if sh.get("further") and not sh.get("further_slide"):  # the fast learners' extra, from the April advanced level (j34e « levels=A »)
                    _row("Going further", sh["further"])
                _row("Debrief", sh["debrief"])
            trainer = sh.get("trainer", {}).get(part)
            if trainer:  # the trainer's actions, visible on the slide (NG via ss2-ul-gse, 2026-12-03)
                _row("Trainer", trainer, label_style=_TRAINER)
