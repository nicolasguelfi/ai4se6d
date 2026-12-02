"""Slide — Sprint Commands: Specify and Build (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('/gse-reqs', 'reqs.md', 'Elicits and writes functional and non-functional requirements with acceptance criteria.'),
    ('/gse-design', 'design.md', 'Architecture, components, interfaces, shared state; decisions logged.'),
    ('/gse-preview', 'preview.md', 'Shows what will be built before building it (description or scaffold).'),
    ('/gse-tests', 'tests.md', 'Test strategy, test environment, tests, test campaigns and evidence.'),
    ('/gse-produce', 'produce.md', 'Implements a task on its own branch (in its own worktree in Full mode); for a code task with Given / When / Then criteria, the acceptance test comes first (run red, committed), then the code; then it runs the tests.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('/gse-produce by mode', 'Full (git.strategy worktree): a feature branch in its own worktree; Lightweight (branch-only): a feature branch, no worktree; Micro (none): no branch. The acceptance test comes first when testing.strategy resolves to ATDD: a code task that traces a REQ with Given / When / Then criteria, never in Micro (produce.md Step 3.1 — Acceptance Test First).'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Sprint Commands: Specify and Build', tag=t.div, toc_lvl="+1", label='Sprint commands — specify and build')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Sprint Commands: Specify and Build', entries=_NOTES, position="left", width="60vw")
        with st_zoom(72):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('20% 18% 52%', ['Command', 'File', 'What it does'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 4 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/activities')
