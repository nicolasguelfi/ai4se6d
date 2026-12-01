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
    ("Trainer action", "Read and comment — nothing to type. Read the acceptance criterion aloud and ask: which test "
     "would you write from it? Learners write acceptance criteria in this form this afternoon with /gse-reqs."),
    ("From user story to acceptance criteria", "The user story of the previous slide states the requirement. "
     "Eliciting with the stakeholder uncovers the situations to check (a normal month, an empty month, a refund); "
     "each one becomes an acceptance criterion in Given / When / Then. The one on screen is the normal month."),
    ("Acceptance criterion", "A checkable condition a requirement must meet to be accepted by the stakeholder. Each "
     "one becomes an acceptance test."),
    ("Given / When / Then", "The format of an acceptance criterion: Given the starting situation, When the action, "
     "Then the expected result. Another one:<br>"
     "&nbsp;&nbsp;Scenario: Log in with valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Given Alice has an active account<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;When she logs in with her valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Then she sees her dashboard<br>"
     "Each Then line becomes one assertion of the acceptance test. The formal language of this format is called "
     "Gherkin (test tools such as Cucumber run it). GSE-One writes its acceptance criteria this way."),
    ("« Scenario: »", "The keyword that opens one acceptance criterion in Gherkin, followed by its name. In this "
     "course the word « scenario » is kept for this keyword only."),
    ("And", "Continues the previous line: here, a second starting expense, then a second expected total."),
    ("Acceptance test", "An automated test written from one acceptance criterion, checking the result the user sees "
     "(here the two totals), not the internal code."),
    ("When the requirement is done", "No acceptance criterion, no stopping rule: neither you nor the agent can tell "
     "whether the work is finished."),
    ("Source", "North, D. (2006). Introducing BDD. Better Software magazine — origin of the Given / When / Then "
     "template. BDD means Behaviour-Driven Development: describing the expected behaviour before writing the code."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(106):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Acceptance Criteria", tag=t.div, toc_lvl="+1", label="Given / When / Then")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Acceptance Criteria", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.body, "The user story of the previous slide, made checkable: each acceptance criterion becomes an "
                     "acceptance test.",
                     tag=t.div)
            with st_zoom(195):
                st_code(s.none, code=_SCENARIO, language="gherkin", line_numbers=False)
            st_write(bs.source, cite("north-bdd2006"), tag=t.div)
            st_write(bs.foot, "No acceptance criterion, no way to know when the requirement is done — "
                     "for you or for the agent.", tag=t.div)
