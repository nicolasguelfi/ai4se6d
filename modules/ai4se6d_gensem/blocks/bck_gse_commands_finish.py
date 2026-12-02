"""Slide — Sprint Commands: Review and Deliver (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('/gse-review', 'review.md', "Multi-perspective review of the sprint's branch diff, incl. devil's advocate; findings RVW-NNN."),
    ('/gse-fix', 'fix.md', 'Fixes review findings on a fix branch, traced to the findings; a code defect starts with a failing regression test.'),
    ('/gse-deliver', 'deliver.md', 'Merges, tags, writes release notes, cleans branches; closes (freezes) the sprint.'),
    ('/gse-compound', 'compound.md', 'End-of-sprint capitalization on 3 axes: project, methodology, competencies.'),
    ('/gse-integrate', 'integrate.md', 'Routes what compound captured (project rules, upstream issues, learning notes).'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Regression test', 'A test that reproduces the defect and fails before the fix; it then guards against the defect coming back.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Sprint Commands: Review and Deliver', tag=t.div, toc_lvl="+1", label='Sprint commands — review and deliver')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Sprint Commands: Review and Deliver', entries=_NOTES, position="left", width="60vw")
        with st_zoom(82):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('20% 18% 52%', ['Command', 'File', 'What it does'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 4 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities')
