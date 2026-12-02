"""Slide — Agents: Orchestrate and Specify (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('gse-orchestrator', 'gse-orchestrator.md', 'The main identity: runs the lifecycle, the 16 principles, the decision tree behind /gse-go.'),
    ('coach', 'coach.md', 'Watches the collaboration on 8 axes (pedagogy, velocity, engagement…) and gives advice.'),
    ('requirements-analyst', 'requirements-analyst.md', 'Checks that requirements are complete, testable, traceable (reqs, review).'),
    ('architect', 'architect.md', 'Evaluates architecture decisions (design, review).'),
    ('security-auditor', 'security-auditor.md', 'Vulnerabilities and risks (design, review).'),
    ('ux-advocate', 'ux-advocate.md', 'User experience and accessibility (preview, review).'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('In brackets', 'The activities where the agent works, e.g. (design, review).'),
    ('Orchestrator', 'On opencode it is AGENTS.md, read on every request: it is the session itself, not a sub-agent.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Agents: Orchestrate and Specify', tag=t.div, toc_lvl="+1", label='Agents — orchestrate and specify')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Agents: Orchestrate and Specify', entries=_NOTES, position="left", width="60vw")
        with st_zoom(80):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 25% 43%', ['Agent', 'File', 'Role'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 5 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/agents', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/agents')
