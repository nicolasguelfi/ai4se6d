"""Slide — Principles: The Agent Is Checked (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('P15 · Agent Fallibility', 'agent-fallibility.md', 'The agent says how sure it is (Verified / High / Moderate / Low) and never states a guess as a fact.'),
    ('P16 · Adversarial Review', 'adversarial-review.md', "The agent challenges its own work and your choices (devil's advocate); after 3, 5 or 8 proposals you accepted as is in a row (beginner, intermediate, expert), it asks you to challenge one."),
    ('P11 · Guardrails', 'guardrails.md', 'Three levels: Soft advises; Hard blocks until you confirm, with a reason; Emergency stops a dangerous action (force push, a secret in a commit, data loss).'),
    ('P13 · Hooks', 'hooks.md', 'Automatic actions on project events. Three are code that acts without the model (in opencode, § 8): a commit on main and a force push are blocked, a push with open review findings gets a warning. The others (a commit at /gse-pause, checks before delivery) are applied by the agent.'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('Code or instruction', 'Three of the P13 actions are code (the opencode plugin gse-guardrails.ts): they act whatever the agent decides. The other P13 actions and most guardrails are instructions in the skills, applied by the model: strong, but not a lock.'),
    ("Devil's advocate", "A reviewer agent that runs in a fresh context, if possible with another model, and hunts unverified claims in the agent's own work."),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: The Agent Is Checked', tag=t.div, toc_lvl="+1", label='Principles — the agent is checked')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: The Agent Is Checked', entries=_NOTES, position="left", width="60vw")
        with st_zoom(67):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/principles')
