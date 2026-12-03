"""Slide — Agents: Test, Review and Deliver (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('test-strategist', 'test-strategist.md', 'Test coverage, strategy and evidence quality (tests, review).'),
    ('code-reviewer', 'code-reviewer.md', 'Code quality, security, maintainability (review).'),
    ('devil-advocate', 'devil-advocate.md', "Challenges the agent's own work: hallucinations, unverified claims (review, deliver)."),
    ('guardrail-enforcer', 'guardrail-enforcer.md', 'Reference rules for guardrails (Soft / Hard / Emergency); applied by the hooks (code) and by the « Step 0 » checks written in each skill (applied by the model); not spawned.'),
    ('deploy-operator', 'deploy-operator.md', 'Safe, step-by-step deployment (deploy).'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Findings', 'Each reviewer writes RVW-NNN entries with its perspective and a severity; CRITICAL only by escalation, when a claim marked Verified turns out false (P15).'),
    ('Step 0 checks', 'The checks written at the start of each skill (for example: is the sprint frozen?). The model applies them; the hooks are code and act without it.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.6'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Agents: Test, Review and Deliver', tag=t.div, toc_lvl="+1", label='Agents — test, review and deliver')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Agents: Test, Review and Deliver', entries=_NOTES, position="left", width="60vw")
        with st_zoom(82):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 25% 43%', ['Agent', 'File', 'Role'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Reviewer agents write findings RVW-NNN with a severity HIGH / MEDIUM / LOW. Guide § 5.', tag=t.div)
