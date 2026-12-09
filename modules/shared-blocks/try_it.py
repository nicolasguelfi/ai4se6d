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
_START_FOOT = ("Everything you need was shown before. Laptops open: the practice starts now, "
               "the lessons come after its end.")  # NG, j34s « pied=A »


def try_it(key: str, *, notes, mode: str = "in opencode, on your CalcApp", next_line: str = "",
           zoom: int = 100, title: str = "", duration: str = "", practice: int = 0, goal: str = "") -> None:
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
            st_write(_BODY, (_LABEL, "Goal: "), goal or sh["goal"], tag=t.div)  # goal: the opener of one part only
            if sh.get("who"):  # who the practice is for (NG, board d56b, 2026-12-09)
                st_space("v", "2vh")
                st_write(_BODY, (_LABEL, "For: "), sh["who"], tag=t.div)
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


def practice_end(n: int, title: str, done_when: str, *, next_line: str, zoom: int = 125, extra=None) -> None:
    """End slide of a practice session that has no check slide (NG, j34s « fin=A », j34t « decoupe=A »).
    extra: optional callable rendered after « Done when » (e.g. a document to read, NG 2026-12-04)."""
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
            if extra:
                extra()
                st_space("v", "4vh")
            st_write(_FOOT, next_line, tag=t.div)



# « What to remember » grid (NG, 2026-12-02): two empty 5% margins, one colour per column — blue = the number,
# amber = the lesson — header fill stronger, cell fill alternating by row, light text in the column's colour.
_R_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "blue"), ("243, 156, 18", "#F39C12", "#FFE2B0", "amber")]


def _r_fill(rgb, hexa, alpha, border, key, align):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
              "padding: 1.2vh 1vw; box-sizing: border-box; hyphens: none;", f"remember_fill_{key}")
        + s.container.layouts.vertical_center_layout + align, f"remember_fill_{key}_c")


_R_LEFT = Style("text-align: left;", "remember_left")
_R_HDR = [s.none] + [_r_fill(rgb, hexa, 0.45, 3, f"h_{k}", s.center_txt) for rgb, hexa, _, k in _R_TONES] + [s.none]
_R_ROWS = [[s.none] + [_r_fill(rgb, hexa, a, 2, f"r{i}_{k}", s.center_txt if k == "blue" else _R_LEFT)
                       for rgb, hexa, _, k in _R_TONES] + [s.none] for i, a in enumerate((0.14, 0.26))]
_R_HDR_TXT = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"remember_hfg_{k}"),
                           f"remember_hdr_{k}") for _, _, light, k in _R_TONES]
_R_NUM = Style.create(s.project.titles.stat + Style("color: #CFE6FF;", "remember_num_fg") + s.center_txt, "remember_num")
_R_TXT = Style.create(s.project.titles.body + Style("color: #FFE2B0; hyphens: none;", "remember_txt_fg"), "remember_txt")


def remember(n: int, *, zoom: int = 110) -> None:
    """« What to remember » slide, right after the end of PRACTICE-n (NG, planche j34w; grid design, 2026-12-02)."""
    title, lines = REMEMBER[n]
    head = f"PRACTICE-{n:02d} — What to Remember"
    full = "5% 12% 78% 5%"
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(60):  # title on one line, its own zoom
            st_write(_HEADING, head, tag=t.div, toc_lvl="+1", label=head)
        with st_zoom(zoom):  # content, tuned by measure (bottom <= 1000 px)
            with st_grid(cols=full, gap="0.6vw", cell_styles=_R_HDR) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(_R_HDR_TXT[0], "#", tag=t.div)
                with g.cell():
                    st_write(_R_HDR_TXT[1], f"From « {title} »", tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            cells = [style for i in range(len(lines)) for style in _R_ROWS[i % 2]]
            with st_grid(cols=full, gap="1.6vh 0.6vw", cell_styles=cells) as g:
                for i, line in enumerate(lines, 1):
                    with g.cell():
                        pass
                    with g.cell():
                        st_write(_R_NUM, str(i), tag=t.div)
                    with g.cell():
                        st_write(_R_TXT, line, tag=t.div)
                    with g.cell():
                        pass
