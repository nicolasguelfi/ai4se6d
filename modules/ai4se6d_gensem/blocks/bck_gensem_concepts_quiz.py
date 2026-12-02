"""Slide — Day 3 hands-up quiz (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# Grid design (NG, 2026-12-02): two empty 5% margins; one colour per column — blue = the number, violet = the
# topic, amber = the question — header fill stronger, cell fill alternating by row, light text in the column's colour.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "num"), ("155, 89, 182", "#9B59B6", "#E8D2F5", "topic"),
          ("243, 156, 18", "#F39C12", "#FFE2B0", "q")]


def _fill(rgb, hexa, alpha, border, key):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
              "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"quiz_fill_{key}")
        + s.container.layouts.vertical_center_layout + s.center_txt, f"quiz_fill_{key}_c")


class BlockStyles:
    """Quiz styles: a three-colour grid between two 5% margins."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    row_cells = [[s.none] + [_fill(rgb, hexa, a, 2, f"r{i}_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
                 for i, a in enumerate((0.14, 0.26))]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"quiz_hfg_{k}"),
                        f"quiz_hdr_{k}") for _, _, light, k in _TONES]
    num = Style.create(s.project.titles.table_label + s.center_txt + Style("color: #CFE6FF;", "quiz_num_fg"),
                       "quiz_num")
    topic = Style.create(s.project.titles.table_label + s.center_txt + Style("color: #E8D2F5; hyphens: none;",
                                                                             "quiz_topic_fg"), "quiz_topic")
    question = Style.create(s.project.titles.table_cell + Style("color: #FFE2B0; hyphens: none; text-align: left;",
                                                                "quiz_q_fg"), "quiz_question")
bs = BlockStyles

_COLS = "5% 7% 22% 61% 5%"
_QUESTIONS = [
    ("Requirements", "\"The app is fast.\" Requirement or wish?"),
    ("Elicitation", "Name two elicitation techniques, and when to use each."),
    ("Verification and validation", "Verification or validation: a demo to the user?"),
    ("Testing", "Why should the expected result not come from the code?"),
    ("GSE-One", "Which GSE-One file says where your project is?"),
]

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
        with st_zoom(126):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Hands-Up Quiz", tag=t.div, toc_lvl="1", label="Day 3 quiz")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Hands-Up Quiz", entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(100):  # content, tuned by measure (bottom <= 1000 px)
            with st_grid(cols=_COLS, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                with g.cell():
                    pass
                for i, head in enumerate(("#", "Topic", "Question")):
                    with g.cell():
                        st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            cells = [c for i in range(len(_QUESTIONS)) for c in bs.row_cells[i % 2]]
            with st_grid(cols=_COLS, gap="1.2vh 0.6vw", cell_styles=cells) as g:
                for n, (topic, question) in enumerate(_QUESTIONS, 1):
                    with g.cell():
                        pass
                    with g.cell():
                        st_write(bs.num, str(n), tag=t.div)
                    with g.cell():
                        st_write(bs.topic, topic, tag=t.div)
                    with g.cell():
                        st_write(bs.question, question, tag=t.div)
                    with g.cell():
                        pass
