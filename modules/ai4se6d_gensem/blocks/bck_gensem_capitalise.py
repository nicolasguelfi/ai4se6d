"""Slide — Capitalise: /gse-compound, /gse-integrate, and /gse-health to see the effect (April p. 178-188;
checked against gse-one-spec.md §3.9 and §7.1; NG, j34e « compound=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Capitalisation styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "capit_th")
    lbl = s.project.titles.table_label
    txt = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.body + s.bold,
                       "capit_cmd")
    body = s.project.titles.body
bs = BlockStyles

_COLS = "24% 38% 36%"
AXES = [
    ("1 · The project", "Patterns, errors to avoid, good practices", "compound.md, then the project rules"),
    ("2 · The method", "What worked or not in GSE-One itself", "A feedback document or an issue (you validate)"),
    ("3 · Your skills", "What you learned during the sprint", "docs/learning/ and your competency map"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. In the exercise the learners write one lesson in the "
     "capitalisation file; /gse-compound finds the lessons, /gse-integrate routes them."),
    ("Command — /gse-health", "A score from 0 to 10 on 8 dimensions (requirements coverage, test pass rate, design "
     "debt, review findings, complexity budget, traceability, git hygiene, AI integrity); any dimension under 7 "
     "raises an alert. In Lightweight mode only 3 dimensions."),
    ("Source", "GSE-One spec §3.9 (capitalisation, 3 axes) and §7.1 (health score); April edition p. 178-188."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(92):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Keep What the Sprint Taught You", tag=t.div, toc_lvl="+1",
                             label="/gse-compound, /gse-integrate, /gse-health")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Keep What the Sprint Taught You", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            st_write(bs.body, (bs.cmd, "/gse-compound"), " collects the lessons on three axes:", tag=t.div)
            st_space("v", "1vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("Axis", "What", "Where it goes"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for axis, what, where in AXES:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lbl, axis)
                    with g.cell(): st_write(bs.txt, what)
                    with g.cell(): st_write(bs.txt, where)
            st_space("v", "2vh")
            st_write(bs.body, (bs.cmd, "/gse-integrate"), " puts them where they act next time.   ",
                     (bs.cmd, "/gse-health"), " shows the effect: 8 dimensions, 0 to 10.", tag=t.div)
