"""Slide — Day 6, after the closure: each participant's demo and final review, in plenary (NG, 2026-12-09: « une
obligation de clôture à 15h, suivie d'une démonstration et d'un bilan final »; QCM: plenary, 8 participants; the
project audit and the lessons learned / Monday plan become points of this review; the gallery is dropped).
Changed by NG on 2026-12-11: 7 minutes of slides prepared with opencode (bck_project_demo_prepare: intro, delivered,
numbers, GSE-One opinion), then about 3 minutes of live app; the review points leave the slide, ethics and Monday go
to the open discussion (QCM 5A)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, who
from blocks.bck_project_demo_prepare import PARTS


class BlockStyles:
    """Final review styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    label = s.project.titles.label
    item = s.project.titles.table_cell
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "final_review_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "final_review_foot")
bs = BlockStyles

_DEMO = [(dur, name, desc) for dur, name, desc in PARTS] + [
    ("3 min", "Your app", "live, from the demo version"),
]

_NOTES = [
    ("Trainer action", "Read and comment — right after the closure. 8 participants in plenary, about 11 minutes "
     "each: 7 minutes of slides, 3 minutes of live app, 1 minute to change screens. Keep the time visible; one "
     "question from the room per participant."),
    ("The slides", "Prepared before the closure with opencode in the GSE-One session (slide « Prepare Your Final "
     "Demo »): 1 min intro (domain, user, goals), 2 min delivered (features, qualities, artefacts), 2 min numbers "
     "(lines of code, tests, docs; test coverage), 2 min opinion on GSE-One (3 strengths, 3 weaknesses)."),
    ("Demo version", "The tag demo, put at the closure on the delivered commit (sheet « Deliver, Then Freeze »): "
     "the learner runs that version, live address or laptop. docs/demo/slides.md is in it."),
    ("Numbers", "Each number has its command and output in the « Appendix » slide; ask for it when a number looks "
     "too round."),
    ("GSE-One opinion", "Write the strengths and weaknesses down: with the collected sessions, they feed the "
     "analysis of GSE-One after the course."),
    ("Ethics and Monday", "No longer points of each review (NG, 2026-12-11): they are two questions of the open "
     "discussion that follows."),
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
            who("each participant in turn: about 11 minutes, 7 minutes of slides, then about 3 minutes of your app.")
            before([("Your slides are in docs/demo/slides.md, and your demo version is delivered, tagged « demo » and "
                     "pushed.", "Slide « Prepare Your Final Demo », then sheet « Deliver, Then Freeze ».")])
            st_space("v", "1vh")
            with st_block(bs.card):
                st_write(bs.label, "Your demo, in this order", tag=t.div)
                with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.ordered) as l:
                    for dur, name, desc in _DEMO:
                        with l.item():
                            st_write(bs.item, (bs.label, f"{dur} — {name}"), f": {desc}")
            st_space("v", "1vh")
            st_write(bs.foot, "Your app breaks during the demo? Your slides already show your requirements and your "
                     "tests.", tag=t.div)
