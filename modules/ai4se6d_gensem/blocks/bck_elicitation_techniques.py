"""Slide — Elicitation techniques: when to use which (Zowghi & Coulin) (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Elicitation techniques styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "techniques_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "techniques_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Interview", "goals, context, the \"why\"", "people say what they think they do"),
    ("Observation", "the real work, tacit habits", "slow; being watched changes behaviour"),
    ("Workshop", "conflicts between stakeholders", "the loudest voice wins"),
    ("Questionnaire", "many users, simple facts", "no follow-up question"),
    ("Walk-through", "concrete steps, exceptions", "misses the rare cases"),
    ("Prototype", "\"I'll know it when I see it\"", "the mock-up becomes the product"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: no technique is enough alone; choose by "
     "what you need to learn, and combine several."),
    ("Elicitation technique", "A way of getting requirements out of people: asking, watching, meeting, "
     "surveying, walking through examples, showing a mock-up."),
    ("Interview", "One-to-one conversation. Good for goals and the reasons behind them. Limit: people describe "
     "what they believe they do, not always what they really do."),
    ("Observation", "Watching people do their real work. Reveals tacit habits — things people do without thinking "
     "and so never mention. Limit: slow, and people behave differently when watched."),
    ("Workshop", "Several stakeholders in one room, guided by a facilitator, to settle conflicting needs. Limit: "
     "the loudest or most senior voice can take over."),
    ("Questionnaire", "The same written questions sent to many users: good for simple facts at scale. Limit: you "
     "cannot ask « why? » after an answer."),
    ("Walk-through", "Walking step by step through a concrete use of the system, including what goes wrong; "
     "requirements books call it a « scenario ». Limit: rare cases are easy to forget."),
    ("Prototype", "A quick mock-up shown to users, for those who « will know it when they see it ». Limit: the "
     "customer may take the mock-up for nearly finished software, and it ends up shipped."),
    ("Source", "Zowghi, D. and Coulin, C. (2005). Requirements Elicitation: A Survey of Techniques, Approaches, "
     "and Tools. In Engineering and Managing Software Requirements, Springer."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(89):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Elicitation Techniques", tag=t.div, toc_lvl="+1", label="Elicitation techniques")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Elicitation Techniques", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("20% 38% 38%", header=[(bs.hdr, "Technique"), (bs.hdr, "Best for"), (bs.hdr, "Watch out")],
                     rows=[[(bs.lbl, name), (bs.txt, best), (bs.txt, limit)] for name, best, limit in ROWS])
            st_write(bs.source, "Combine several techniques — ", cite("zowghi-coulin-elicitation2005"), tag=t.div)
