"""Slide — Day 5, last hour: each participant's day review — points to choose from (NG, 2026-12-09: « de 16 heures à
17h chaque participant doit faire un bilan de la journée […] une liste des points que les participants pourraient
aborder »). Replaces the trainer milestone and the day-5 debrief in the sequence."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, who


class BlockStyles:
    """Day review styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    label = s.project.titles.label
    item = s.project.titles.table_cell
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "day_review_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "day_review_foot")
bs = BlockStyles

_PRODUCT = [
    "What works now? Show it in your app.",
    "How many sprints did you deliver, and how many points?",
    "One requirement you finished: which test shows that it works?",
    "What is still open: questions of your card, your backlog?",
    "Your first sprint tomorrow, and what you will remove if time is short.",
]
_AI = [
    "One proposal of GSE-One you accepted, and one you changed or declined: why?",
    "One piece of advice from your trainer: what did you decide?",
    "One mistake of the AI that you found: where, and how did you see it?",
    "What took more time than planned: the AI, a tool, your choice, your computer?",
    "The cost of your day (opencode sidebar: tokens, cost).",
]

_NOTES = [
    ("Trainer action", "Read and comment — at 16:00, laptops open for the demo part only. Each participant speaks "
     "about 7 minutes (8 participants, one hour), at the front, with their screen. Keep the time; ask one "
     "follow-up question each. Note the points to turn into advice (gse-advisor issues) tonight."),
    ("Before 16:00", "Each learner delivers the current sprint (/gse-deliver, « Deliver partial » for an "
     "unfinished task), then /gse-pause and push (slide « Save Your Day »): the review shows what is on GitHub."),
    ("Choose 4 or 5", "Not every question: each learner picks the ones that tell the most about their day. Push "
     "for at least one question of each column."),
    ("Advice", "The gse-advisor issues you left after their pushes; /gse-plan shows them when a sprint opens. A "
     "reasoned refusal is a good answer."),
    ("A mistake of the AI", "Expected: a test that checked nothing, an empty function, a requirement misread, a "
     "file changed outside the task. How it was found matters more than the mistake."),
    ("Deployment", "If the deployment of CalcApp got stuck, it fits « What took more time than planned »: where "
     "did they look first, build log or runtime log?"),
    ("Cost", "The opencode sidebar shows tokens and cost of the session (ctrl+x then b to show it)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(74):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Day Review", tag=t.div, toc_lvl="+1", label="Day review")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Day Review", entries=_NOTES,
                                     position="left", width="60vw")
            who("each participant in turn, in the room, laptop open on the app.")
            before([("Your day is saved and pushed.", "Slide « Save Your Day ».")])
            st_write(bs.body, "About 7 minutes each. Choose 4 or 5 questions:", tag=t.div)
            st_space("v", "1vh")
            with st_grid(cols="repeat(auto-fit, minmax(460px, 1fr))", gap="24px", cell_styles=bs.card) as g:
                for title, items in (("Your project", _PRODUCT), ("You and the AI", _AI)):
                    with g.cell():
                        st_write(bs.label, title, tag=t.div)
                        with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                            for it in items:
                                with l.item():
                                    st_write(bs.item, it)
