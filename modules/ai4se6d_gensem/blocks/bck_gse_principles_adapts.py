"""Slide — Principles: It Adapts to You (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('P9 · Adaptive Communication', 'adaptive-communication.md', 'The agent explains with examples from your domain, at your level (your profile): it translates, it does not simplify.'),
    ('P14 · Knowledge Transfer', 'knowledge-transfer.md', 'The agent gives 2-3 sentence tips during the work and proposes a learning session at natural pauses (/gse-learn); your progress is noted in a competency map.'),
    ('P2 · Agile Terminology', 'agile-terminology.md', 'Shared agile words (sprint, backlog, user story, acceptance criterion…); the project glossary has the final word.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Coach', 'A GSE-One agent that watches the collaboration (8 axes: pedagogy, velocity, engagement…) and gives advice; on day 3 it flagged Gates accepted without discussion.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: It Adapts to You', tag=t.div, toc_lvl="+1", label='Principles — it adapts to you')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: It Adapts to You', entries=_NOTES, position="left", width="60vw")
        with st_zoom(87):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles')
