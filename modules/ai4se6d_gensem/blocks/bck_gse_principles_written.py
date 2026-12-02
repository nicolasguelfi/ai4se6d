"""Slide — Principles: Written and Linked (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('P3 · Artefacts Are Everything', 'artefacts-are-everything.md', 'Everything that matters is a file: code, requirements, design, tests, plans, decisions, lessons.'),
    ('P6 · Traceability', 'traceability.md', 'Each artefact has an ID (REQ-, DES-, TST-, TASK-, RVW-, DEC-…) and links to where it comes from: you can follow a requirement to its tests and its code.'),
    ('P1 · Iterative & Incremental', 'iterative-incremental.md', 'Work goes in sprints; each sprint adds its files to the project (docs/sprints/sprint-NN/).'),
    ('P12 · Version Control', 'version-control.md', 'main is protected; one branch per task (in its own worktree in Full mode); merging is a Gate.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('The IDs', 'REQ- requirement, DES- design decision, TST- test, TASK- task, RVW- review finding, DEC- decision in the journal .gse/decisions.md.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: Written and Linked', tag=t.div, toc_lvl="+1", label='Principles — written and linked')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: Written and Linked', entries=_NOTES, position="left", width="60vw")
        with st_zoom(80):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles')
