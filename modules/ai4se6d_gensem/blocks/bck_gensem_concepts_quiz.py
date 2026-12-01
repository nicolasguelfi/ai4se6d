"""Slide — Day 3 hands-up quiz (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quiz styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "concepts_quiz_foot")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Learners do it — hands up, no machine. Read each question, count the hands for each answer, "
     "then show the answers slide."),
    ("Before the quiz", "The save (/gse-pause, then push) was the last step of the sheet: check that everyone did it, "
     "then laptops closed for the quiz (NG, j34g)."),
    ("Q1 — requirement or wish", "Tests the non-functional requirements course: « fast » has no number, so nobody "
     "can check it. Expected: a wish (answer on the next slide)."),
    ("Q2 — elicitation techniques", "Elicitation = finding out what the users really need. Techniques of this "
     "morning: interview, observation, workshop, questionnaire, walk-through, prototype; each fits a situation."),
    ("Q3 — verification or validation", "Verification = « are we building the product right? » (it matches its "
     "specification); validation = « are we building the right product? » (it serves the user). A demo to the user "
     "is validation."),
    ("Q4 — the expected result", "The test oracle: what tells a test the correct answer. If the expected value is "
     "copied from what the code returns, the test confirms the bug; it must come from the requirement."),
    ("Q5 — GSE-One file", "Links back to this afternoon's first exercise: the files under .gse/ (profile, config, "
     "status, backlog, plan, decisions)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(126):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Hands-Up Quiz", tag=t.div, toc_lvl="1", label="Day 3 quiz")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Hands-Up Quiz", entries=_NOTES,
                                     position="left", width="50vw")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.ordered) as l:
                with l.item(): st_write(bs.body, "\"The app is fast.\" Requirement or wish?")
                with l.item(): st_write(bs.body, "Name two elicitation techniques, and when to use each.")
                with l.item(): st_write(bs.body, "Verification or validation: a demo to the user?")
                with l.item(): st_write(bs.body, "Why should the expected result not come from the code?")
                with l.item(): st_write(bs.body, "Which GSE-One file says where your project is?")
