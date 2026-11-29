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
- Target: WCAG 2.1 level AA for the expense form
- Measurement: an automated accessibility test
  on the form, run with the other tests"""

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « which line would you turn into a test? » (the Then "
     "line). In the exercise, every requirement of the agent must be checkable like these two; a vague word (fast, "
     "easy) gets a metric and a target."),
    ("Source", "The format of GSE-One's requirements template (gensem plugin/templates/sprint/reqs.md); the examples "
     "of the April edition (p. 135-136), rewritten for the current CalcApp."),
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
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(2, 1fr)", gap="18px") as g:
                with g.cell(), st_zoom(120):
                    st_code(s.none, code=_FR, language="markdown", line_numbers=False)
                with g.cell(), st_zoom(120):
                    st_code(s.none, code=_NFR, language="markdown", line_numbers=False)
            st_space("v", "2vh")
            st_write(bs.foot, "Functions get Given / When / Then; qualities get a metric, a target and a measure.",
                     tag=t.div)
