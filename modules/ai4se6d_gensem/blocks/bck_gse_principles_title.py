"""Section — The 16 Principles of GSE-One (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    ('Trainer action', "Read and comment — section title, nothing to type. Announce the series that opens day 4: the 16 principles, then the agents, then the commands, straight from the kit's guide (§ 6, § 5, § 4). The day then goes on with the exercise cycles."),
    ('Why now', "On day 3 learners used GSE-One; now they can name what they saw: the Gates, the agent's confidence, the guardrails, the budget. The rest of day 4 applies them."),
    ('Reminder — agile, not a contract', "GSE-One is an agile method for one developer assisted by an AI; under a traditional contract it works only inside a contractual frame kept elsewhere (day 3 slide « GSE-One Is Agile: Where It Fits »)."),
    ('Where it lives', 'Kit syllabus/gse-guide.md § 6; files on GitHub at https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/principles (GSE-One v0.93.7). The spec (§ 2 — Core Principles) gives the full text, with longer titles.'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.7'),
]


def build():
    with st_zoom(110),st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · morning · GSE-One in your guide", tag=t.div)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, 'The 16 Principles of GSE-One', tag=t.div, toc_lvl="1", label='The 16 Principles of GSE-One')
            with h.cell():
                st_hover_tooltip(title='Trainer notes — The 16 Principles of GSE-One', entries=_NOTES, position="left", width="60vw")
        st_write(bs.sub, 'The rules the agent follows, grouped by what they change for you', tag=t.div)
