"""Slide — From need to test, the five words used everywhere in the course, and the other names the learner will meet
(NG, 2026-12-01, board j34k: one minimal vocabulary, a correspondence table at the start of the requirements part;
chain = Stakeholder → Need → Requirement → Acceptance criterion → Acceptance test, as in GSE-One reqs.md)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Our words styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "our_words_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "our_words_tl")
    cell = s.project.titles.table_cell
    other = Style.create(s.project.titles.table_cell + s.italic, "our_words_other")
    foot = Style.create(s.project.titles.body + s.center_txt, "our_words_foot")
bs = BlockStyles

ROWS = [
    ("Stakeholder", "A person who needs the software or is affected by it",
     "user, client, sponsor"),
    ("Need", "What a stakeholder wants to achieve, in their own words",
     "Conversation (agile)"),
    ("Requirement", "What the software must do (functional) or how well (non-functional), agreed and numbered "
     "REQ-…", "user story: its sentence, if functional · Card"),
    ("Acceptance criterion", "A checkable condition of a requirement: Given / When / Then, or Metric / Target / "
     "Measurement", "scenario, example, Gherkin · Confirmation · Scale / Goal / Meter"),
    ("Acceptance test", "The test that checks one acceptance criterion", "executable specification"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Go down the five rows: each step has one word, used on "
     "every slide, every sheet and in GSE-One. The right column is only there to recognise other vocabularies in "
     "books, tools and job offers."),
    ("Why one word per step", "A scientific method needs one name per concept. If « scenario », « example » and "
     "« acceptance criterion » mean the same thing on different slides, the learner cannot tell whether they are one "
     "concept or three."),
    ("Elicitation", "The activity that goes from the stakeholder to the requirements: asking, observing, proposing "
     "examples, checking you understood. It is the « Conversation » of the agile « three C »."),
    ("User story", "« As a [actor], I want [a function], so that [a reason] »: the agile way to write the sentence of "
     "a functional requirement. In GSE-One the requirement keeps it in three fields, Actor, the function and "
     "Rationale. A user story is not a separate artefact; a non-functional requirement is not written as a story."),
    ("Given / When / Then", "The format of an acceptance criterion of a functional requirement: Given a starting "
     "state, When an action happens, Then this result is observed. Its formal language is called Gherkin (tools such "
     "as Cucumber or behave run it); inside it, each criterion starts with the keyword « Scenario: »."),
    ("Metric / Target / Measurement", "The format of an acceptance criterion of a non-functional requirement, as in "
     "GSE-One's quality model: what is measured, the value to reach, how it is measured. Tom Gilb calls the same "
     "trio Scale / Goal / Meter; Len Bass's « quality attribute scenario » is a way to find it."),
    ("The « three C »", "Ron Jeffries, 2001: a user story is a Card (the written sentence), a Conversation (the "
     "talk that makes it precise) and a Confirmation (the acceptance criteria)."),
    ("Words kept for one meaning", "In this course « card » is only the project card, « scenario » only the keyword "
     "inside a Given / When / Then block, « criteria » only acceptance criteria."),
    ("Source", "ISO/IEC/IEEE 29148:2018 (stakeholder, requirement); GSE-One spec, reqs.md steps 2 and 4 (REQ-…, "
     "Actor, Rationale, acceptance criteria in Given / When / Then; Metric / Target / Measurement); Jeffries 2001 "
     "(Card, Conversation, Confirmation); Gilb 2005 (Scale, Goal, Meter); Bass et al., Software Architecture in "
     "Practice (quality attribute scenario)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From Need to Test: Our Words", tag=t.div, toc_lvl="+1",
                             label="From need to test: our words")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From Need to Test: Our Words", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("22% 44% 34%",
                     header=[(bs.hdr, "Our word"), (bs.hdr, "What it is"), (bs.hdr, "Also called elsewhere")],
                     rows=[[(bs.lbl, word), (bs.cell, what), (bs.other, other)] for word, what, other in ROWS])
            st_space("v", "1vh")
            st_write(bs.foot, "One word per step, on every slide, every sheet and in GSE-One.", tag=t.div)
