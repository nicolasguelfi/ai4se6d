"""Slide — Capitalising: the retrospective (Derby & Larsen) (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Retrospective styles."""
    heading = s.project.titles.heading
    question = Style.create(s.project.titles.body + s.bold, "retro_question")
    body = Style.create(s.project.titles.body + s.center_txt, "retro_body")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_TITLE = "Learn Before the Next Cycle"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: three questions at the end of each cycle, and the answers "
     "written down, otherwise the same problems come back. GSE-One does this with /gse-compound (next slides)."),
    ("Retrospective",
     "A short meeting of the team at the end of an iteration (a sprint) to look back at HOW it worked — the way of "
     "working, not the product — and decide what to change. Agile teams hold one after every sprint."),
    ("Keep it · change it",
     "Name what went well so that it is done again on purpose, and what hurt (a slow review, unclear requirements, "
     "a broken build) so that it is not accepted as normal."),
    ("One action, with an owner",
     "A single concrete change for the next cycle, with one person responsible for it. A list of ten wishes without "
     "an owner changes nothing."),
    ("Next cycle",
     "The next iteration of work — here, the next sprint."),
    ("Written down",
     "The retrospective is only useful if its result is recorded where the team will see it next time: in GSE-One, "
     "the capitalisation file of the sprint (compound.md)."),
    ("Source",
     "Derby and Larsen, Agile Retrospectives: Making Good Teams Great (Pragmatic Bookshelf, 2006)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(121):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Retrospective")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            with st_block(s.project.containers.callout):
                with st_list(l_style=bs.question, li_style=bs.question, list_type=lt.ordered) as l:
                    with l.item(): st_write(bs.question, "What went well — keep it")
                    with l.item(): st_write(bs.question, "What hurt — change it")
                    with l.item(): st_write(bs.question, "One action for the next cycle, with an owner")
            st_write(bs.body, "A lesson that is not written down is lost at the next session.", tag=t.div)
            st_write(bs.source, cite("derby-larsen-retro2006"), tag=t.div)
