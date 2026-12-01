"""Slide — Acceptance criteria in Given / When / Then form (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Acceptance criteria styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "acceptance_body")
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "acceptance_foot")
bs = BlockStyles

_SCENARIO = (
    "Scenario: monthly total of one category\n"
    "  Given expenses of 12.50 and 7.50 in \"Food\" in March\n"
    "    And an expense of 30.00 in \"Transport\" in March\n"
    "  When I open the March summary\n"
    "  Then the \"Food\" total is 20.00\n"
    "    And the \"Transport\" total is 30.00"
)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the scenario aloud and ask: which test would you "
     "write from it? Learners write criteria in this form this afternoon with /gse-reqs."),
    ("Story first, then criteria", "Agile order, the « three C » of Ron Jeffries (2001): the Card (the user "
     "story: who, what, why — deliberately short), the Conversation with the customer that uncovers the cases (a "
     "normal month, an empty month, a refund), then the Confirmation: the acceptance criteria, one Given / When / "
     "Then scenario per case. The scenario on screen is one case of the budget story of the previous slide."),
    ("Acceptance criteria", "The conditions a story must meet to be accepted by the customer. Each one becomes a "
     "test."),
    ("Given–When–Then", "Acceptance criteria written as scenarios: Given the starting situation, When the action, "
     "Then the expected result. Example:<br>"
     "&nbsp;&nbsp;Scenario: Log in with valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Given Alice has an active account<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;When she logs in with her valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Then she sees her dashboard<br>"
     "Each Then line becomes one assertion of an acceptance test. The format is also called Gherkin (the language "
     "of the Cucumber test tool). GSE-One writes its acceptance criteria this way."),
    ("Scenario", "The name of one example; a story usually has several (normal case, empty month, refund…)."),
    ("And", "Continues the previous line: here, a second starting expense, then a second expected total."),
    ("Acceptance test", "An automated test written from a criterion, checking the result the user sees (here the "
     "two totals), not the internal code."),
    ("When the story is done", "No criterion, no stopping rule: neither you nor the agent can tell whether the work "
     "is finished."),
    ("Source", "Jeffries, R. (2001). Essential XP: Card, Conversation, Confirmation. XP Magazine — the three C. "
     "North, D. (2006). Introducing BDD. Better Software magazine — origin of the Given / When / Then "
     "template. BDD means Behaviour-Driven Development: describing the expected behaviour with examples before "
     "writing the code."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(112):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Acceptance Criteria", tag=t.div, toc_lvl="+1", label="Given / When / Then")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Acceptance Criteria", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.body, "The story of the previous slide, made checkable: one scenario per case, each one a test.",
                     tag=t.div)
            with st_zoom(195):
                st_code(s.none, code=_SCENARIO, language="gherkin", line_numbers=False)
            st_write(bs.source, cite("north-bdd2006"), tag=t.div)
            st_write(bs.foot, "No criterion, no way to know when the story is done — for you or for the agent.", tag=t.div)
