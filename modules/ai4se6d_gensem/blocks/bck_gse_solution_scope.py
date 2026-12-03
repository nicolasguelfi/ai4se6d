"""Slide — GSE-One Is Agile: Where It Fits (day 3, 10:06, right after the first presentation of GSE-One; NG « ok »
via ss2-ul-gse-WATCH, 2026-12-03 21:50). The contractual scope only; agile notions are on bck_gensem_agile_to_gse."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# Grid design (NG, 2026-12-02): two empty 5% margins; blue = what GSE-One is, green = what it gives, amber = what a
# traditional contract also needs; header fill stronger, light text in the column's colour.
_BLUE = ("122, 184, 245", "#7AB8F5", "#CFE6FF", "bl")
_TONES = [("39, 174, 96", "#27AE60", "#BFF0D2", "gr"), ("243, 156, 18", "#F39C12", "#FFE2B0", "am")]


def _fill(rgb, hexa, alpha, border, key, center=True):
    base = Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
                 "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"gscope_fill_{key}")
    return Style.create(base + s.container.layouts.vertical_center_layout + (s.center_txt if center else s.none),
                        f"gscope_fill_{key}_c")


class BlockStyles:
    """Scope styles: a blue statement, a two-colour grid, a blue foot, between two 5% margins."""
    heading = s.project.titles.heading
    band_cells = [s.none, _fill(*_BLUE[:2], 0.30, 3, "band"), s.none]
    band = Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {_BLUE[2]}; hyphens: none;",
                        "gscope_band_fg"), "gscope_band")
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    body_cells = [s.none] + [_fill(rgb, hexa, 0.16, 2, f"b_{k}", center=False) for rgb, hexa, _, k in _TONES] \
        + [s.none]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"gscope_hfg_{k}"),
                        f"gscope_hdr_{k}") for _, _, light, k in _TONES]
    txt = [Style.create(s.project.titles.table_cell + Style(f"color: {light}; hyphens: none;", f"gscope_tfg_{k}"),
                        f"gscope_txt_{k}") for _, _, light, k in _TONES]
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "gscope_cmd_fg"), "gscope_cmd")
bs = BlockStyles

_GIVES = [
    ["The intent of the project: ", (bs.cmd, "docs/intent.md")],
    ["Requirements written sprint by sprint (", (bs.cmd, "REQ-"), ")"],
    ["Acceptance criteria for each sprint (Given / When / Then)"],
    ["The decisions and the lessons of each sprint"],
]
_CONTRACT = [
    ["A frozen requirements specification"],
    ["A development plan"],
    ["A global acceptance test plan"],
    ["Dated milestones"],
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One minute, right after the method slide: GSE-One is "
     "agile; ask who works under a fixed-price or tender contract, and say what stays outside GSE-One for them."),
    ("One sprint at a time", "GSE-One plans one sprint at a time, agile-style: it does not plan a sequence of "
     "sprints; the next sprint is chosen from the backlog at /gse-plan --strategic (gse-one-spec.md l.546)."),
    ("Bounded by complexity", "A sprint is complexity-boxed: a budget of points, no fixed duration (gse-one-spec.md "
     "l.364). The indicative « 1 point ≈ 1 pair-session hour » is not a deadline (l.776)."),
    ("The four contract documents", "Requirements specification: in GSE-One it becomes docs/intent.md, then REQ- "
     "written sprint by sprint — no frozen set. Development plan: none. Acceptance test plan: only the Given / When "
     "/ Then criteria of each sprint, no global acceptance. Milestones: no date field."),
    ("Kept elsewhere", "Under a traditional contract, these documents and the dates are kept by the project or the "
     "client, outside GSE-One; GSE-One runs inside that frame, sprint by sprint."),
    ("Not the agile slide", "The agile notions (backlog, sprint, velocity) adapted to one person are on « From Agile "
     "to GSE-One », this afternoon; this slide is about the contractual scope only."),
    ("Source", "gse-one-spec.md l.364, l.546, l.776 (gensem HEAD 088e01a, read 2026-12-03); gensem issue #15 "
     "(https://github.com/nicolasguelfi/gensem/issues/15)."),
]


def _column(g, i, items):
    with g.cell():
        with st_list(l_style=bs.txt[i], li_style=bs.txt[i], list_type=lt.unordered) as lst:
            for item in items:
                with lst.item():
                    st_write(bs.txt[i], *item)


def _band(text):
    with st_grid(cols="5% 90% 5%", cell_styles=bs.band_cells) as g:
        with g.cell():
            pass
        with g.cell():
            st_write(bs.band, text, tag=t.div)
        with g.cell():
            pass


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "GSE-One Is Agile: Where It Fits", tag=t.div, toc_lvl="+1",
                             label="GSE-One is agile: where it fits")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — GSE-One Is Agile: Where It Fits", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(88):  # content, tuned by measure (bottom <= 1000 px)
            _band("GSE-One is an agile method for one developer assisted by an AI: it plans one sprint at a time, "
                  "each sprint bounded by complexity, not by a date.")
            st_space("v", "1.5vh")
            cols = "5% calc(45% - 0.3vw) calc(45% - 0.3vw) 5%"
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                with g.cell():
                    pass
                for i, head in enumerate(("What GSE-One gives", "What a traditional contract also needs — "
                                                                  "kept elsewhere")):
                    with g.cell():
                        st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.body_cells) as g:
                with g.cell():
                    pass
                _column(g, 0, _GIVES)
                _column(g, 1, _CONTRACT)
                with g.cell():
                    pass
            st_space("v", "1.5vh")
            _band("Under a traditional contract, GSE-One works only inside a contractual frame kept elsewhere.")
