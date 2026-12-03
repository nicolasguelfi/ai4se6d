"""Slide — Day 3 hands-up quiz: answers (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# Grid design (NG, 2026-12-02), same as the quiz slide: two empty 5% margins; one colour per column — blue = the
# number, amber = the question (as on the quiz), green = the answer — header fill stronger, cell fill alternating
# by row, light text in the column's colour.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "num"), ("243, 156, 18", "#F39C12", "#FFE2B0", "q"),
          ("39, 174, 96", "#27AE60", "#BFF0D2", "a")]


def _fill(rgb, hexa, alpha, border, key):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
              "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"quiz3a_fill_{key}")
        + s.container.layouts.vertical_center_layout + s.center_txt, f"quiz3a_fill_{key}_c")


class BlockStyles:
    """Quiz answer styles: a three-colour grid between two 5% margins."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    row_cells = [[s.none] + [_fill(rgb, hexa, a, 2, f"r{i}_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
                 for i, a in enumerate((0.14, 0.26))]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"quiz3a_hfg_{k}"),
                        f"quiz3a_hdr_{k}") for _, _, light, k in _TONES]
    num = Style.create(s.project.titles.table_label + s.center_txt + Style("color: #CFE6FF;", "quiz3a_num_fg"),
                       "quiz3a_num")
    question = Style.create(s.project.titles.table_label + Style("color: #FFE2B0; hyphens: none; text-align: left;",
                                                                 "quiz3a_q_fg"), "quiz3a_question")
    answer = Style.create(s.project.titles.table_cell + Style("color: #BFF0D2; hyphens: none; text-align: left;",
                                                              "quiz3a_a_fg"), "quiz3a_answer")
bs = BlockStyles

_COLS = "5% 7% 31% 52% 5%"
_ANSWERS = [
    ("\"The app is fast\": requirement?", "A wish, until it has a scale, a meter and a goal."),
    ("Which elicitation techniques?", "Interview for goals and the \"why\"; observation for the real work; "
                                      "prototype when the user cannot describe it."),
    ("A demo: verification or validation?", "Validation: is it the right product?"),
    ("Why not from the code?", "A test that copies the code copies its bugs: take it from the requirement."),
    ("Which file says where you are?", ".gse/status.yaml — or simply /gse-status."),
]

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
        with st_zoom(140):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Quiz — Answers", tag=t.div, toc_lvl="+1", label="Day 3 quiz answers")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Quiz — Answers", entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(83):  # content, tuned by measure (bottom <= 1000 px)
            with st_grid(cols=_COLS, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                with g.cell():
                    pass
                for i, head in enumerate(("#", "Question", "Answer")):
                    with g.cell():
                        st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            cells = [c for i in range(len(_ANSWERS)) for c in bs.row_cells[i % 2]]
            with st_grid(cols=_COLS, gap="1.2vh 0.6vw", cell_styles=cells) as g:
                for n, (question, answer) in enumerate(_ANSWERS, 1):
                    with g.cell():
                        pass
                    with g.cell():
                        st_write(bs.num, str(n), tag=t.div)
                    with g.cell():
                        st_write(bs.question, question, tag=t.div)
                    with g.cell():
                        st_write(bs.answer, answer, tag=t.div)
                    with g.cell():
                        pass
