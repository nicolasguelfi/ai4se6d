"""Section — The 24 Commands of GSE-One (day 4 opening, GSE-One guide series; NG, 2026-12-02)."""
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
    link = Style.create(s.project.titles.caption + s.center_txt, "section_cmd_link")
bs = BlockStyles

_DOC = "~/ai4se/ai4se-kit/syllabus/gse-commands.md"
_URL = "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-commands.md"

_NOTES = [
    ('Trainer action', 'Read and comment — section title, nothing to type. First the commands in the order of a sprint, then those you can type at any time. Then the exercise cycles of the day start.'),
    ('Command and skill', "In opencode each activity is the command /gse-<name>; typing it loads the skill's instructions into the agent's context."),
    ('Where it lives', 'Kit syllabus/gse-guide.md § 4; files on GitHub at https://github.com/nicolasguelfi/gensem/tree/main/gse-one/src/activities (GSE-One v0.93.7). Each file has the same skeleton: options, prerequisites, a Workflow with numbered steps.'),
    ('Say it, don\'t type it', 'Kit syllabus/gse-commands.md (ss2-ul-gse, kit 39cc45a): for each command, the sentence a learner says to the agent; the orchestrator picks the command and its options (NG, 2026-12-04).'),
    ('Source', 'Kit syllabus/gse-guide.md (commit 0dd4089), checked against GSE-One v0.93.7'),
]


def build():
    with st_zoom(110),st_block(s.project.containers.page_fill_center):
        st_write(bs.cycle, "Day 4 · morning · GSE-One in your guide", tag=t.div)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.title, 'The 24 Commands of GSE-One', tag=t.div, toc_lvl="1", label='The 24 Commands of GSE-One')
            with h.cell():
                st_hover_tooltip(title='Trainer notes — The 24 Commands of GSE-One', entries=_NOTES, position="left", width="60vw")
        st_write(bs.sub, 'Fifteen in the order of a sprint, nine at any time', tag=t.div)
        st_space("v", "4vh")
        st_write(bs.sub, "Say it, don't type it — the sentence for each command:", tag=t.div)
        with st_zoom(130):  # readable in the room
            st_code(s.none, code=_DOC, language="bash", line_numbers=False)
        st_write(bs.link, "Online (click to open it on GitHub):", tag=t.div, link=_URL)
        with st_zoom(110):  # the whole address on one line
            st_code(s.none, code=_URL, language="bash", line_numbers=False)
