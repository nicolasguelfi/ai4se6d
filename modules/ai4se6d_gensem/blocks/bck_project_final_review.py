"""Slide — Day 6, after the closure: each participant's demo and final review, in plenary (NG, 2026-12-09: « une
obligation de clôture à 15h, suivie d'une démonstration et d'un bilan final »; QCM: plenary, 8 participants; the
project audit and the lessons learned / Monday plan become points of this review; the gallery is dropped)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, who


class BlockStyles:
    """Final review styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    label = s.project.titles.label
    item = s.project.titles.table_cell
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "final_review_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "final_review_foot")
bs = BlockStyles

_DEMO = [
    "The problem: who is the user, what is the problem?",
    "Your app, live, from the demo version.",
    "One GSE-One moment: a Gate you changed, a finding, a refusal.",
]
_REVIEW = [
    "Your card and your result: what you delivered, what went to the backlog.",
    "Your sprints: points planned and points delivered.",
    "Your best moment and your worst moment with the AI.",
    "Quality: your tests, what the review found, the empty parts you found.",
    "Ethics and rules: AI in your app? Personal data, licences, secrets?",
    "Your way of working: what you keep, change and drop.",
    "Monday morning: the first thing you will do differently at work.",
    "If the project went on: your next 3 tasks.",
]

_NOTES = [
    ("Trainer action", "Read and comment — right after the closure. 8 participants in plenary, about 11 minutes "
     "each: 6 minutes of demo, 4 minutes of review, 1 minute to change screens. Keep the time visible; one "
     "question from the room per participant."),
    ("Demo version", "The tag demo, put at the closure on the delivered commit (sheet « Deliver, Then Freeze »): "
     "the learner runs that version, live address or laptop."),
    ("GSE-One moment", "A decision the learner took at a Gate (accept, change, discuss), a review finding they "
     "fixed or accepted, an advice they declined — with the reason."),
    ("Choose", "In the review part each learner picks 4 or 5 points; push for the ethics point and the Monday "
     "point, which replace the project audit and the lessons learned."),
    ("Ethics and rules", "The questions of the project audit: AI Act risk level and transparency, the licence of "
     "the dependencies, no secret in the git history, the fewest personal data. « Not sure, because… » is a "
     "valid answer."),
    ("Keep / change / drop", "One habit of this week to keep (a plan before code, tests first, a branch per task, "
     "the Gate grid, a README with its limits), one to change, one to drop."),
    ("Monday morning", "One concrete action, small enough to start on Monday, and how they will know it worked."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(68):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Demo and Final Review", tag=t.div, toc_lvl="+1",
                             label="Demo and final review")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Demo and Final Review", entries=_NOTES,
                                     position="left", width="60vw")
            who("each participant in turn: about 11 minutes, a demo of about 6 minutes, then a review of about 4 "
                "minutes.")
            before([("Your demo version is delivered, tagged « demo » and pushed.",
                     "Sheet « Deliver, Then Freeze », then come back here.")])
            st_space("v", "1vh")
            with st_grid(cols="40% 60%", gap="24px", cell_styles=bs.card) as g:
                with g.cell():
                    st_write(bs.label, "Your demo, in this order", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.ordered) as l:
                        for it in _DEMO:
                            with l.item():
                                st_write(bs.item, it)
                with g.cell():
                    st_write(bs.label, "Your review: choose 4 or 5 points", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                        for it in _REVIEW:
                            with l.item():
                                st_write(bs.item, it)
            st_space("v", "1vh")
            st_write(bs.foot, "Your app breaks during the demo? Show your requirements and your tests instead.",
                     tag=t.div)
