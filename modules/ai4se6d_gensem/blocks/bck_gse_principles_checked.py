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
    ('P11 · Guardrails', 'guardrails.md', 'Three levels: Soft advises; Hard blocks until you choose « Override — proceed anyway » with a one-sentence reason (recorded as a DEC-); Emergency refuses a dangerous action, with no override (force push, a secret in a commit, destroying data or a server).'),
    ('P13 · Hooks', 'hooks.md', 'Automatic actions on project events, of two kinds. Built into the coding agent as code, the model cannot skip them (e.g. a commit on main is blocked, a push with open review findings gets a warning). Applied by the GSE-One agent from its instructions (e.g. a commit at /gse-pause, a health check before delivery).'),
]

_NOTES = [
    ('Trainer action', 'Read and comment — nothing to type. One minute per slide: read the « What you see » column aloud, ask who already met it on day 3. Learners keep the guide open (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md) for the exercises of the day.'),
    ('P13 — the exhaustive list', 'hooks.md, GSE-One v0.93.6: 4 actions are code, 7 are instructions applied by the model.'),
    ('P13 code — 4 actions', 'In the opencode plugin .opencode/plugins/gse-guardrails.ts; they act whatever the model decides.'),
    ('Code 1 · Protect main', 'Before a git commit on main: blocked, except a record-only commit (only GSE-One bookkeeping: .gse/, docs/sprints/…), the first commit, or protection switched off in .gse/config.yaml.'),
    ('Code 2 · Block force-push', 'Before git push -f / --force / --force-with-lease: blocked, no override.'),
    ('Code 3 · Review findings on push', "After a git push: a warning if review findings are still open (the push has already happened; the real block is /gse-deliver's pre-flight)."),
    ('Code 4 · Dashboard regeneration', 'After an edit of a GSE-One state file: docs/dashboard.html is rebuilt.'),
    ('P13 instructions — 7 actions', 'Applied by the model from its instructions: strong, but not a lock.'),
    ('Instruction 1 · Commit at pause', '/gse-pause (except --no-commit).'),
    ('Instruction 2 · Document header check', 'When a document is saved.'),
    ('Instruction 3 · Project health check', 'Before /gse-deliver, during /gse-review.'),
    ('Instruction 4 · Sprint start and end', 'Templates prepared, previous sprint archived.'),
    ('Instruction 5 · Dependency tracking', 'A new library during /gse-produce: complexity cost logged.'),
    ('Instruction 6 · Risk escalation', 'A risky condition: the agent stops and asks a formal question (Gate).'),
    ('Instruction 7 · Process discipline', 'At each phase change, the next lifecycle step is the default.'),
    ('Emergency — no override', 'The agent never performs the action; a user who still wants it runs it themselves, outside the agent. A dedicated command (/gse-deploy --destroy, --training-reap) keeps its own Gate and typed confirmation. Force push = -f, --force or --force-with-lease (guardrails.md, v0.93.6).'),
    ("Devil's advocate", "A reviewer agent that runs in a fresh context, if possible with another model, and hunts unverified claims in the agent's own work."),
    ('Source', 'Kit syllabus/gse-guide.md (commit 80716ca), checked against GSE-One v0.93.6'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the other slides of the series
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, 'Principles: The Agent Is Checked', tag=t.div, toc_lvl="+1", label='Principles — the agent is checked')
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Principles: The Agent Is Checked', entries=_NOTES, position="left", width="75vw")
        with st_zoom(63):  # content, tuned by measure (bottom <= 1000 px)
            catalog_grid('22% 23% 45%', ['Principle', 'File', 'What you see'], ROWS)
            st_space("v", "1vh")
            st_write(bs.foot, 'Guide § 6 · all files: https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/principles', tag=t.div,
                     link='https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/principles')
