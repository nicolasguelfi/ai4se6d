"""Slide — The 3-question grid to apply at every Gate (decision P13, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Gate grid styles."""
    heading = s.project.titles.heading
    num = Style.create(s.project.titles.table_label + s.center_txt, "gate_grid_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "gate_grid_title")
    body = s.project.titles.body
    rule = Style.create(s.project.titles.body_accent + s.center_txt, "gate_grid_rule")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "gate_grid_foot")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room to learn the three questions by heart: "
     "this afternoon each learner applies them at every Gate and notes the result."),
    ("Gate", "Reminder of the previous slide: a high-risk decision where the agent shows the options with their "
     "consequences and waits for your choice."),
    ("Do I understand what is proposed?", "If you cannot explain the option in your own words, choose Discuss and "
     "ask the agent to explain before deciding."),
    ("What do I lose if it is wrong?", "Look at the consequences the agent shows (now, in 3 months, in 1 year): the "
     "higher the cost of a mistake, the more you must check."),
    ("Would I have chosen differently?", "Compare with what you would have done without the agent; a difference is "
     "worth a question, not an automatic yes."),
    ("At least one change or one refusal per activity", "The course rule for the practice sessions: in each GSE-One "
     "activity, change or refuse at least one proposal of the agent, so you stay the one who decides."),
    ("Tracking sheet", "Your record of the practice sessions, copied into your project as docs/tracking.md: for each "
     "Gate, what was proposed, what you decided and why."),
    ("« Looks good » is not a review", "Approving without reading teaches the agent nothing and protects you from "
     "nothing — the automation bias seen in the risks."),
    ("The coach and Discuss", "Each Gate offers the agent's recommended option, the alternatives and Discuss. "
     "GSE-One counts how many times in a row you accept the recommended option; after 3 for a beginner (5 "
     "intermediate, 8 expert) its coach invites you to challenge the next one."),
    ("Source", "GSE-One spec P16 (user pushback encouragement, consecutive_acceptances counter), P8 (consequence "
     "horizons), §1.6 (coach role)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(108):
                st_write(bs.heading, "At Every Gate: 3 Questions", tag=t.div, toc_lvl="+1", label="The Gate grid")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — At Every Gate: 3 Questions", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(112):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            questions = [
                ("Understand", "Do I understand what is proposed?"),
                ("Cost of error", "What do I lose if it is wrong?"),
                ("Alternative", "Would I have chosen differently?"),
            ]
            row_grid("6% 26% 68%",
                     rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, question)]
                           for i, (title, question) in enumerate(questions, 1)])
            st_space("v", "2vh")
            st_write(bs.rule, "At least one change or one refusal per activity — written in the tracking sheet.", tag=t.div)
            st_write(bs.foot, "\"Looks good\" is not a review. A Gate you always accept is not a Gate.", tag=t.div)
            st_write(bs.foot, "GSE-One's coach notices it too: after a run of recommended options accepted as is, "
                     "it asks you to pick Discuss once.", tag=t.div)
