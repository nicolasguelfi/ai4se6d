"""Slide — Day 1, day 2, GSE-One: the same questions, three answers (April p. 59, bck_gensem_method_vs_vibecoding,
extended to day 2; NG, j34e « vsvibe=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Three ways styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "ways_th")
    lbl = s.project.titles.table_label
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "ways_txt")
    gse = Style.create(s.project.titles.table_cell + s.center_txt + s.bold + s.project.colors.accent, "ways_gse")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ways_foot")
bs = BlockStyles

_COLS = "19% 27% 27% 27%"
ROWS = [
    ("Requirements", "« Make me an app »", "Your docs/plan.md", "REQ-… with Given / When / Then, validated at a Gate"),
    ("Plan", "None", "Tasks you wrote", "A sprint plan with a complexity budget"),
    ("Tests", "« Does it look right? »", "Tests first, by hand", "Acceptance test seen failing, then the code"),
    ("Git", "Whatever happens", "Your branches, your merges", "A branch or worktree per task, main protected"),
    ("Review", "None", "You read the diff", "Several reviewers + a devil's advocate"),
    ("Decisions, lessons", "Lost", "In your head", "In files: decisions (DEC-), compound.md"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read one row aloud (Tests); the learners already did the "
     "middle column by hand yesterday: GSE-One does not replace their discipline, it makes it the default."),
    ("Source", "April edition p. 59 (GSE-One vs pure VibeCoding), extended with day 2; GSE-One spec §1.2 and §3."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 1, Day 2, GSE-One", tag=t.div, toc_lvl="+1",
                             label="Day 1, day 2, GSE-One")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 1, Day 2, GSE-One", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("", "Day 1 — VibeCoding", "Day 2 — by hand", "Days 3-6 — GSE-One"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for label, d1, d2, gse in ROWS:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lbl, label)
                    with g.cell(): st_write(bs.txt, d1)
                    with g.cell(): st_write(bs.txt, d2)
                    with g.cell(): st_write(bs.gse, gse)
            st_space("v", "2vh")
            st_write(bs.foot, "Yesterday's discipline, now the default — and you still decide at every Gate.",
                     tag=t.div)
