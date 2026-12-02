"""Slide — User stories and the INVEST checklist (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """User stories styles."""
    heading = s.project.titles.heading
    story = Style.create(s.project.titles.body + s.italic + s.center_txt, "stories_story")
    letter = Style.create(s.project.titles.stat + s.center_txt, "stories_letter")
    word = Style.create(s.project.titles.table_cell + s.center_txt, "stories_word")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

INVEST = [("I", "Independent"), ("N", "Negotiable"), ("V", "Valuable"),
          ("E", "Estimable"), ("S", "Small"), ("T", "Testable")]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the story aloud, then check it against the six "
     "letters with the room."),
    ("User story", "The agile way to write a functional requirement, from the user's side: « As a [actor], I want "
     "[a function], so that [a reason] ». The « so that » part says why: it lets the team propose a better solution "
     "than the one asked for. A user story is the sentence of the requirement, not a separate artefact."),
    ("INVEST", "A checklist for a good user story, one word per letter. Proposed by Bill Wake (2003)."),
    ("Independent", "Can be built and delivered without waiting for another story."),
    ("Negotiable", "Not a contract: the details are agreed in conversation with the customer."),
    ("Valuable", "Brings something to a user or the customer — not « set up the database » on its own."),
    ("Estimable", "The team understands it well enough to estimate its size."),
    ("Small", "Fits in a few days of work; a bigger story is split."),
    ("Testable", "You can write acceptance tests that say when it is done — from the acceptance criteria of the next "
     "slide."),
    ("Source", "Wake, B. (2003). INVEST in Good Stories, and SMART Tasks. XP123."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(130):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "User Stories", tag=t.div, toc_lvl="+1", label="User stories and INVEST")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — User Stories", entries=_NOTES,
                                     position="left", width="60vw")
            with st_block(s.project.containers.callout):
                st_write(bs.story, "As a person on a budget, I want to see my monthly total by category, "
                         "so that I know where my money goes.", tag=t.div)
            with st_grid(cols="repeat(auto-fit, minmax(180px, 1fr))", gap="8px",
                         cell_styles=s.project.containers.table_normal_cell) as g:
                for letter, word in INVEST:
                    with st_zoom(85),g.cell():
                        st_write(bs.letter, letter, tag=t.div)
                        st_write(bs.word, word, tag=t.div)
            st_write(bs.source, cite("wake-invest2003"), tag=t.div)
