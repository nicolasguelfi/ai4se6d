"""Slide — 15 software engineering tasks and what generative AI does to them: new, elevated, transformed (April
p. 12-15, bck_gensem_sdlc_15tasks, on one slide; worded as the trainer's synthesis, NG, j34b « 15taches » and
j34e « tasks15=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Three fates styles."""
    heading = s.project.titles.heading
    col = Style.create(s.project.titles.table_header + s.center_txt, "fates_col")
    sub = Style.create(s.project.titles.caption + s.center_txt, "fates_sub")
    task = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "fates_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "fates_card")
bs = BlockStyles

COLUMNS = [
    ("4 new", "did not exist before", ["Intent specification", "Context engineering", "Agent supervision",
                                       "Knowledge curation"]),
    ("4 elevated", "far more important", ["Code review and validation", "Test strategy", "Version control and branching",
                                          "Requirements elicitation"]),
    ("7 transformed", "same task, new nature", ["Architecture and design", "Code generation, orchestrated",
                                                "Debugging", "Refactoring", "Documentation",
                                                "Dependencies and security", "CI/CD pipelines"]),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One example per column; ask « which new task did you "
     "already do on day 2? » (context engineering: AGENTS.md)."),
    ("Status of this list", "The trainer's synthesis of the literature (state of the art AI-4-SE, section 9.1), "
     "not yet externally validated: say so (j34b « 15taches »)."),
    ("Source", "April edition, p. 12-15 (four slides), condensed here into one."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(98):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "15 Tasks, Three Fates", tag=t.div, toc_lvl="+1",
                             label="15 tasks: new, elevated, transformed")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — 15 Tasks, Three Fates", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(3, 1fr)", gap="18px", cell_styles=bs.card) as g:
                for name, sub, tasks in COLUMNS:
                    with g.cell():
                        st_write(bs.col, name, tag=t.div)
                        st_write(bs.sub, sub, tag=t.div)
                        st_space("v", "1vh")
                        for task in tasks:
                            st_write(bs.task, "· " + task, tag=t.div)
            st_space("v", "2vh")
            st_write(bs.foot, "The trainer's synthesis of the literature — not yet externally validated.", tag=t.div)
