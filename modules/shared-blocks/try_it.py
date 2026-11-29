"""Shared layout — the opener of a practice session, days 3 and 4 (NG, planches j34d « pratique=A » et
j34f « openers=A », 2026-11-29).

Same model as the day-2 opener « Try it: Git on CalcApp » (bck_git_exercise): the title « Try it: <sheet> »,
the duration and the mode, then the goal. The title, duration and goal come from exercise_sheets.py, so the
opener, the sheet and the syllabus cannot drift. The recall slides of the session (commands) and the sheet
follow the opener; the debrief closes it.

    try_it("plan", notes=_NOTES, zoom=110)
"""
from streamtex import *
from streamtex.enums import Tags as t

from shared_styles import Styles as s
from exercise_sheets import SHEETS

_HEADING = s.project.titles.heading
_TIMER = Style.create(s.project.titles.stat + s.center_txt, "try_it_timer")
_BODY = Style.create(s.project.titles.body + s.center_txt, "try_it_body")
_LABEL = s.project.titles.label
_FOOT = Style.create(s.project.titles.caption + s.italic + s.center_txt, "try_it_foot")


def _duration(time: str) -> str:
    """« 14:47 · 35 min » → « 35 min »; « 09:25 · 80 min + 11:00 · 30 min » → « 80 min + 30 min »."""
    parts = [p.split("·", 1)[1].strip() for p in time.split("+")]
    return " + ".join(parts)


def try_it(key: str, *, notes, mode: str = "in opencode, on your CalcApp", next_line: str = "",
           zoom: int = 100, title: str = "", duration: str = "") -> None:
    """Render the opener of the practice session that uses the sheet ``key`` of SHEETS."""
    from shared_widgets import st_hover_tooltip
    sh = SHEETS[key]
    title = title or f"Try it: {sh['title']}"
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(70):  # title smaller, as the day-2 opener (zoom 80 there, at 100)
                    st_write(_HEADING, title, tag=t.div, toc_lvl="+1", label=title)
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {title}", entries=notes,
                                     position="left", width="50vw")
            st_space("v", "4vh")
            st_write(_TIMER, f"{duration or _duration(sh['time'])} — {mode}", tag=t.div)
            st_space("v", "3vh")
            st_write(_BODY, (_LABEL, "Goal: "), sh["goal"], tag=t.div)
            st_space("v", "4vh")
            st_write(_FOOT, next_line or "First the commands you need, then the sheet.", tag=t.div)
