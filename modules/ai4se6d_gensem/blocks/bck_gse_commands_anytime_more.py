"""Slide — Commands at Any Time: Side Work (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('/gse-task', 'task.md', 'Ad-hoc task outside the normal flow, on its own branch; --spike for a throw-away experiment.'),
    ('/gse-learn', 'learn.md', 'Learning session on a topic (quick, deep, roadmap of competencies).'),
    ('/gse-audit', 'audit.md', 'Checks the project for drift from the method (missing evidence, skipped steps).'),
    ('/gse-deploy', 'deploy.md', 'Deploys the project to a server (Solo / Instructor / Learner roles).'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Spike', 'A short, throw-away experiment (at most 3 complexity points) to answer a question before committing to a design.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Commands at Any Time: Side Work', tag=t.div, toc_lvl="+1", label='Commands at any time — side work')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Commands at Any Time: Side Work', entries=_NOTES, position="left", width="60vw")
        with st_zoom(100):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('20% 18% 52%', ['Command', 'File', 'What it does'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 4 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities')
