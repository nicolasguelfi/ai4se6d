"""Slide — Principles: Plan Within a Budget (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.gse_catalog import catalog_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Guide series styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "gse_cat_foot")
bs = BlockStyles

ROWS = [
    ('P5 · Planning at Every Level', 'planning-at-every-level.md', 'The agent plans before it acts: the project as an ordered backlog (goals in docs/intent.md), then one sprint at a time, then each task. It does not plan a sequence of sprints.'),
    ('P10 · Complexity Budget', 'complexity-budget.md', 'Each sprint has a budget of complexity points (1 point ≈ one hour of work with the agent); what does not fit goes to the backlog.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Backlog', 'The list of all work items (TASK-) in .gse/backlog.yaml: the pool waiting, and the ones of the current sprint. /gse-backlog shows it.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.6'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: Plan Within a Budget', tag=t.div, toc_lvl="+1", label='Principles — plan within a budget')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: Plan Within a Budget', entries=_NOTES, position="left", width="60vw")
        with st_zoom(95):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/principles')
