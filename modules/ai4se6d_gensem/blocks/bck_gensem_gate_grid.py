"""Slide — The 3-question grid to apply at every Gate (decision P13, edition 2); what to do with it is on the next
slide, bck_gensem_gate_practice (NG via ss2-ul-gse, 2026-12-01: split in two)."""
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
    ("Next slide", "What the learner does with the three questions at a Gate, and what GSE-One does by itself."),
    ("Source", "GSE-One spec P8 (consequence horizons), P16 (user pushback encouragement)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(108):
                st_write(bs.heading, "At Every Gate: 3 Questions", tag=t.div, toc_lvl="+1", label="The Gate grid")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — At Every Gate: 3 Questions", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(130):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            questions = [
                ("Understand", "Do I understand what is proposed?"),
                ("Cost of error", "What do I lose if it is wrong?"),
                ("Alternative", "Would I have chosen differently?"),
            ]
            row_grid("6% 26% 68%",
                     rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, question)]
                           for i, (title, question) in enumerate(questions, 1)])
