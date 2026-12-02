"""Section — The Agents of GSE-One (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Section title styles."""
    cycle = Style.create(s.project.titles.subtitle + s.center_txt, "section_cycle")
    title = Style.create(s.project.titles.section_title + s.center_txt, "section_main")
    sub = Style.create(s.project.titles.body + s.center_txt, "section_sub")
bs = BlockStyles

_NOTES = [
    ('Trainer action', 'Read and comment — section title, nothing to type. The agents in the order the learners meet them.'),
    ('Sub-agent', 'A separate session the coding agent starts with its own instructions and a fresh context, without the conversation history; it works on its own and returns a report.'),
    ('Who runs as a sub-agent', "/gse-review: one per perspective, in parallel, read-only, plus the devil's advocate (another model preferred). /gse-tests: the test-strategist. /gse-reqs: the requirements-analyst; /gse-design: the security-auditor; /gse-preview: the ux-advocate. /gse-produce: one generic sub-agent per task, one after the other. /gse-compound: one isolated sub-agent."),
    ('Where it lives', 'Kit syllabus/gse-guide.md § 5; files on GitHub at https://github.com/nicolasguelfi/gensem/tree/v0.93.5/gse-one/src/agents (GSE-One v0.93.5). gse-orchestrator-lite.md (for Codex) is left out: not used in the course.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.5'),
]


def build():
    with st_zoom(110),st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · morning · GSE-One in your guide", tag=t.div)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, 'The Agents of GSE-One', tag=t.div, toc_lvl="1", label='The Agents of GSE-One')
            with h.cell():
                st_hover_tooltip(title='Trainer notes — The Agents of GSE-One', entries=_NOTES, position="left", width="60vw")
        st_write(bs.sub, 'The orchestrator is the session itself; some work runs in a sub-agent, a separate session with a fresh context', tag=t.div)
