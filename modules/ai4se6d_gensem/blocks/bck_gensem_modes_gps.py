"""Slide — Three modes (Micro, Lightweight, Full), and /gse-go as a GPS versus the commands as a map (April p. 69,
70 and 220; checked against gse-one-spec.md §13.2 mode matrix; NG, j34e « lifecycle=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Modes styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "modes_th")
    lbl = s.project.titles.table_label
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "modes_txt")
    gps = Style.create(s.project.titles.body + s.center_txt, "modes_gps")
    key = Style.create(s.project.titles.body + s.bold + s.project.colors.accent, "modes_key")
bs = BlockStyles

_COLS = "22% 26% 26% 26%"
ROWS = [
    ("For", "A trivial script", "A small project", "A complex project"),
    ("Lifecycle", "produce → deliver", "plan → reqs → produce → deliver", "the whole lifecycle"),
    ("Git", "Direct commits", "One branch per task", "One worktree per task"),
    ("Review, capitalisation", "No", "No (a short integrity pass at delivery)", "Yes"),
    ("In this course", "—", "Your mini-project (days 5-6)", "CalcApp (days 3-4)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. In the first exercise the learners choose Full at the "
     "mode Gate; on day 5 their mini-project runs in Lightweight. /gse-go is the GPS; this week they also use the "
     "commands one by one, to see each phase."),
    ("Source", "GSE-One spec §13.2 (Full / Lightweight / Micro matrix: lifecycle, git strategy, review and compound "
     "only in Full, minimal integrity pass at Lightweight delivery); April edition p. 69, 70, 220."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Three Modes, a GPS and a Map", tag=t.div, toc_lvl="+1",
                             label="Modes, GPS or map")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Three Modes, a GPS and a Map", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("", "Micro", "Lightweight", "Full"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for row in ROWS:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lbl, row[0])
                    for cell in row[1:]:
                        with g.cell(): st_write(bs.txt, cell)
            st_space("v", "3vh")
            st_write(bs.gps, (bs.key, "/gse-go"), " = the GPS: it proposes the next step.   ",
                     (bs.key, "The commands"), " = the map: you choose.", tag=t.div)
