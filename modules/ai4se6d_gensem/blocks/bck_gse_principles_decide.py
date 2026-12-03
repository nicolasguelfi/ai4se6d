"""Slide — Principles: You Decide (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('P4 · Human-in-the-Loop', 'human-in-the-loop.md', 'For every important decision the agent stops and asks you; small ones it makes alone.'),
    ('P7 · Risk Classification', 'risk-classification.md', 'Each decision is sorted by risk: Auto (the agent decides and logs it), Inform (it decides and tells you in one line), Gate (it stops, you choose). Your profile moves the threshold.'),
    ('P8 · Consequence Visibility', 'consequence-visibility.md', 'At a Gate, each option shows its consequences now, in 3 months and in 1 year. The chosen option\'s consequences are recorded in the decision journal.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Gate', 'A decision point where the agent stops and you choose between options it presents, with their consequences (P8). Your choice and its consequences are recorded in the decision journal (.gse/decisions.md). Auto and Inform decisions do not stop the work.'),
    ('Your profile moves the threshold', 'The profile built by /gse-hug (expertise, involvement) decides which decisions are Gates for you: a beginner sees more Gates.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: You Decide', tag=t.div, toc_lvl="+1", label='Principles — you decide')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: You Decide', entries=_NOTES, position="left", width="60vw")
        with st_zoom(89):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles')
