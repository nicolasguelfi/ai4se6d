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
from exercise_sheets import PRACTICE, REMEMBER, SHEETS

_HEADING = s.project.titles.heading
_TIMER = Style.create(s.project.titles.stat + s.center_txt, "try_it_timer")
_BODY = Style.create(s.project.titles.body + s.center_txt, "try_it_body")
_LABEL = s.project.titles.label
_FOOT = Style.create(s.project.titles.caption + s.italic + s.center_txt, "try_it_foot")
_END = Style.create(s.project.titles.stat + s.project.colors.highlight + s.center_txt, "practice_end")
_REMEMBER = Style.create(s.project.titles.body, "practice_remember")
_START_FOOT = ("Everything you need was shown before. Laptops open: the practice starts now, "
               "the lessons come after its end.")  # NG, j34s « pied=A »


def try_it(key: str, *, notes, mode: str = "in opencode, on your CalcApp", next_line: str = "",
           zoom: int = 100, title: str = "", duration: str = "", practice: int = 0) -> None:
    """Render the opener of the practice session that uses the sheet ``key`` of SHEETS."""
    from shared_widgets import st_hover_tooltip
    sh = SHEETS[key]
    title = f"PRACTICE-{practice or PRACTICE[key]:02d} · " + (title or f"Try it: {sh['title']}")
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(70):  # title smaller, as the day-2 opener (zoom 80 there, at 100)
                    st_write(_HEADING, title, tag=t.div, toc_lvl="+1", label=title)
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {title}", entries=notes,
                                     position="left", width="50vw")
            st_space("v", "4vh")
            st_write(_TIMER, f"{duration or sh['duration']} — {mode}", tag=t.div)  # an order of magnitude, no clock time
            st_space("v", "3vh")
            st_write(_BODY, (_LABEL, "Goal: "), sh["goal"], tag=t.div)
            st_space("v", "4vh")
            st_write(_FOOT, next_line or _START_FOOT, tag=t.div)


def practice_start(n: int, title: str, goal: str, *, duration: str, mode: str, notes, zoom: int = 125) -> None:
    """Start slide of a practice session without a sheet of its own (NG, j34t « decoupe=A », 2026-12-02)."""
    from shared_widgets import st_hover_tooltip
    head = f"PRACTICE-{n:02d} · Try it: {title}"
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(70):
                    st_write(_HEADING, head, tag=t.div, toc_lvl="+1", label=head)
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {head}", entries=notes, position="left", width="50vw")
            st_space("v", "4vh")
            st_write(_TIMER, f"{duration} — {mode}", tag=t.div)
            st_space("v", "3vh")
            st_write(_BODY, (_LABEL, "Goal: "), goal, tag=t.div)
            st_space("v", "4vh")
            st_write(_FOOT, _START_FOOT, tag=t.div)


def practice_end(n: int, title: str, done_when: str, *, next_line: str, zoom: int = 125) -> None:
    """End slide of a practice session that has no check slide (NG, j34s « fin=A », j34t « decoupe=A »)."""
    head = f"End of PRACTICE-{n:02d} — {title}"
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            with st_zoom(52):  # title on one line
                st_write(_HEADING, head, tag=t.div, toc_lvl="+1", label=head)
            st_space("v", "6vh")
            st_write(_END, "Laptops down", tag=t.div)
            st_space("v", "4vh")
            st_write(_BODY, (_LABEL, "Done when: "), done_when, tag=t.div)
            st_space("v", "4vh")
            st_write(_FOOT, next_line, tag=t.div)


def remember(n: int, *, zoom: int = 110) -> None:
    """« What to remember » slide, right after the end of PRACTICE-n (NG, planche j34w, 2026-12-02)."""
    from streamtex.enums import ListTypes as lt
    title, lines = REMEMBER[n]
    head = f"PRACTICE-{n:02d} — What to Remember"
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(zoom):
            with st_zoom(60):  # title on one line
                st_write(_HEADING, head, tag=t.div, toc_lvl="+1", label=head)
            st_write(_FOOT, title, tag=t.div)
            st_space("v", "5vh")
            with st_list(l_style=_REMEMBER, li_style=_REMEMBER, list_type=lt.unordered) as li:
                for line in lines:
                    with li.item():
                        st_write(_REMEMBER, line)
