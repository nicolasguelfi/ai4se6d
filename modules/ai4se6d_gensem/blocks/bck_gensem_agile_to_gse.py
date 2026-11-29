"""Slide — From agile to GSE-One: the same notions, adapted to one person and an agent (April p. 60,
bck_gensem_t2_agile_bridge; checked against gse-one-spec.md §1.2 adaptation table; NG, j34e « agile=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Agile bridge styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "agile_th")
    lbl = s.project.titles.table_label
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "agile_foot")
bs = BlockStyles

_COLS = "24% 34% 40%"
ROWS = [
    ("Sprint", "Time-boxed (2 weeks)", "Bounded by a complexity budget (points), no fixed duration"),
    ("Story points", "Effort estimate", "Complexity points: about one hour of you + the agent per point"),
    ("User story", "As a …, I want …", "REQ-… with Given / When / Then acceptance criteria"),
    ("Definition of done", "A checklist", "Guardrails: no delivery without requirements, tests and review"),
    ("Retrospective", "The team reflects", "/gse-compound: project, method, your skills"),
    ("Scrum master", "A facilitator", "The agent guides the process; you are the product owner"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Most learners know Scrum: use their words. Then /gse-plan "
     "(next slides): a sprint of 2 or 3 tasks, the rest in the backlog."),
    ("Source", "GSE-One spec §1.2 « How GSE-One adapts agile for solo AI-assisted development » (complexity-boxed "
     "sprint, complexity points, test-driven requirements, lifecycle guardrails, /gse:compound, the agent as "
     "facilitator) and §8.1 (1 point ≈ 1 pair-session hour, indicative); April edition p. 60."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From Agile to GSE-One", tag=t.div, toc_lvl="+1",
                             label="From agile to GSE-One")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From Agile to GSE-One", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("Notion", "In Scrum", "In GSE-One"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for notion, scrum, gse in ROWS:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lbl, notion)
                    with g.cell(): st_write(bs.txt, scrum)
                    with g.cell(): st_write(bs.txt, gse)
            st_space("v", "2vh")
            st_write(bs.foot, "Same agile ideas, adapted to one person working with an agent.", tag=t.div)
