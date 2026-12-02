"""Slide — Sprint Commands: Start and Plan (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('/gse-go', 'go.md', 'Single entry point: detects project state and proposes/runs the next activity; adopts an existing project; recommends the mode.'),
    ('/gse-hug', 'hug.md', 'Builds or updates your user profile (expertise, language, involvement…); initialises git and .gse/.'),
    ('/gse-collect', 'collect.md', 'Inventories existing artefacts (this project, other sources).'),
    ('/gse-assess', 'assess.md', 'Gap analysis: what is covered, partial, missing with respect to the goals.'),
    ('/gse-plan', 'plan.md', "Builds or adjusts the sprint plan (.gse/plan.yaml): tasks, budget, sprint branch. When a sprint opens, first shows your advisor's tickets (GitHub issues labelled gse-advisor): you accept, keep or decline each one."),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ("Advisor's tickets", "GitHub issues labelled gse-advisor, opened by a trainer or mentor on the project's repository; /gse-plan shows them when a sprint opens and you decide."),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Sprint Commands: Start and Plan', tag=t.div, toc_lvl="+1", label='Sprint commands — start and plan')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Sprint Commands: Start and Plan', entries=_NOTES, position="left", width="60vw")
        with st_zoom(75):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('20% 18% 52%', ['Command', 'File', 'What it does'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 4 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities')
