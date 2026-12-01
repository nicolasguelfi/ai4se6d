"""Slide — A functional and a non-functional requirement in GSE-One's form, on CalcApp (April p. 135-136, rewritten in
the format of gensem plugin/templates/sprint/reqs.md: REQ-001.. functional, REQ-101.. non-functional; NG, j34e
« reqs=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Requirement example styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "reqex_foot")
bs = BlockStyles

_FR = """\
### REQ-001 — Edit an existing expense
- Type: functional · Priority: Must
- Actor: the user · Rationale: correct a typing mistake
- Acceptance criteria:
  Given an expense « Lunch, €25.50 » in the list
  When I change its amount to €12.00 and save
  Then the list shows « Lunch, €12.00 » and the total
       decreases by €13.50"""

_NFR = """\
### REQ-101 — Accessible form
- Type: non-functional · Priority: Should
- Metric: every input has a label a screen reader reads
- Target: WCAG 2.1 level AA (the web accessibility
  guidelines) for the expense form
- Measurement: an automated accessibility test
  on the form, run with the other tests"""

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « which line would you turn into a test? » (the Then "
     "line). In the exercise, every requirement of the agent must be checkable like these two; a vague word (fast, "
     "easy) gets a metric and a target."),
    ("REQ-001, REQ-101", "GSE-One's numbering: REQ-001 to REQ-099 for functional requirements (what the app does), "
     "REQ-101 to REQ-199 for non-functional ones (how well it does it). Tasks, tests and design point to these "
     "identifiers."),
    ("Priority: Must, Should", "Must = the version is not acceptable without it; Should = important but the version "
     "can ship without it; the template also has Could (nice to have)."),
    ("Actor, Rationale", "Actor = who uses the function; Rationale = why it is needed. The rationale helps decide "
     "when two requirements conflict."),
    ("Given / When / Then", "The acceptance criterion in three lines: Given the starting situation, When the user "
     "acts, Then the observable result. Each Then line becomes the expected result of an acceptance test."),
    ("Metric, Target, Measurement", "For a quality: what is measured (Metric), the value to reach (Target) and how "
     "it is checked (Measurement) — the trio of this morning's « Make It Measurable »."),
    ("WCAG 2.1 level AA", "The Web Content Accessibility Guidelines of the W3C (the body that standardises the web), "
     "version 2.1. Level A is the minimum, AA the usual target (labels, contrast, keyboard use), AAA the strictest."),
    ("Screen reader", "Software that reads the screen aloud for blind or visually impaired users; it can only name a "
     "field if the field has a label."),
    ("Automated accessibility test", "A test that checks the rendered form against accessibility rules (missing "
     "labels, contrast…) and fails like any other test."),
    ("A requirement and a user story", "This morning: the user story first (who, what, why), then its "
     "acceptance criteria. GSE-One packs both into one numbered requirement: Actor = the « As a », the function = the « I "
     "want », Rationale = the « so that », plus the Given / When / Then acceptance criteria. GSE-One writes the REQ first, "
     "test-driven (/gse-reqs, step 2); in Full mode it then shows each functional REQ as a user story with "
     "its acceptance criteria (« Story: REQ-007 — As a…, I want…, so that… »), for the learner to validate (step 4)."),
    ("Source", "The format of GSE-One's requirements template (gse-one/src/templates/sprint/reqs.md: REQ-001.. "
     "functional, REQ-101.. non-functional, Priority Must / Should / Could, Metric / Target / Measurement); the "
     "examples of the April edition (p. 135-136), rewritten for the current CalcApp; gse-one/src/activities/reqs.md, steps 2 and 4."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(105):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Two Testable Requirements", tag=t.div, toc_lvl="+1",
                             label="A requirement in GSE-One's form")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Two Testable Requirements", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(2, 1fr)", gap="18px") as g:
                with g.cell(), st_zoom(120):
                    st_code(s.none, code=_FR, language="markdown", line_numbers=False)
                with g.cell(), st_zoom(120):
                    st_code(s.none, code=_NFR, language="markdown", line_numbers=False)
            st_space("v", "2vh")
            st_write(bs.foot, "Functions get Given / When / Then; qualities get a metric, a target and a measurement.",
                     tag=t.div)
            st_write(bs.foot, "Actor + Rationale = the story's « As a… so that… »; Given / When / Then = its "
                     "acceptance criteria.", tag=t.div)
