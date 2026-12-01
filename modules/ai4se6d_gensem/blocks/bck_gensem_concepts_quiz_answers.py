"""Slide — Day 3 hands-up quiz: answers (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quiz answer styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "quiz3_ans_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "quiz3_ans_title")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — one line per answer; link each one to this morning's course "
     "(non-functional requirements, elicitation, verification and validation twice, then the afternoon's first "
     "exercise)."),
    ("1 — a scale, a meter and a goal", "Tom Gilb's way of making a quality measurable: the scale says what is "
     "measured (seconds from a click on « Summary » to the totals shown), the meter how it is measured (an automated "
     "test with 1,000 stored expenses), the goal the value to reach (under 0.2 s) — this morning's example."),
    ("2 — interview, observation, prototype", "Interview: people tell their goals and why. Observation: you see the "
     "real work, including habits nobody mentions. Prototype: for the user who « will know it when they see it ». "
     "Combine several techniques."),
    ("3 — validation", "Validation checks that the product serves the user's real need (the right product); "
     "verification checks that it matches its specification (the product right). A demo to the user is validation."),
    ("4 — from the requirement", "The expected result (the test oracle) must come from the requirement or the "
     "acceptance criterion. A test whose expected value was copied from the code's output passes on the bug."),
    ("5 — .gse/status.yaml or /gse-status", "status.yaml holds the sprint, the phase, the health and the budget; "
     "/gse-status displays it without changing anything."),
    ("Source", "Gilb, Competitive Engineering (2005) for scale and meter; Zowghi and Coulin (2005) for elicitation "
     "techniques; GSE-One spec §12.1 (.gse/status.yaml) and §3.1 (/gse-status)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(140):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Quiz — Answers", tag=t.div, toc_lvl="+1", label="Day 3 quiz answers")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Quiz — Answers", entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(80):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            answers = [
                ("\"The app is fast\": requirement?", "A wish, until it has a scale, a meter and a goal."),
                ("Which elicitation techniques?", "Interview for goals and the \"why\"; observation for the real work; "
                                                  "prototype when the user cannot describe it."),
                ("A demo: verification or validation?", "Validation: is it the right product?"),
                ("Why not from the code?", "A test that copies the code copies its bugs: take it from the requirement."),
                ("Which file says where you are?", ".gse/status.yaml — or simply /gse-status."),
            ]
            row_grid("6% 30% 64%",
                     rows=[[(bs.num, str(i)), (bs.title, question), (bs.body, answer)]
                           for i, (question, answer) in enumerate(answers, 1)])
