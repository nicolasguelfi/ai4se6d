"""Slide — Eliciting with an AI: what helps, what to watch (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Eliciting with AI styles."""
    heading = s.project.titles.heading
    good = Style.create(s.project.titles.label + s.project.colors.success, "elicit_ai_good")
    bad = Style.create(s.project.titles.label + s.project.colors.critical, "elicit_ai_bad")
    body = s.project.titles.body
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: use the AI as a tireless interviewer and "
     "drafter, and keep the decisions and the checking for yourself."),
    ("Asks the questions you forgot", "Ask the agent: « Before writing anything, ask me the questions you need. » "
     "It covers error cases, limits and roles you did not think of."),
    ("Drafts requirements and acceptance criteria fast", "A first version of the requirements (as user stories) "
     "and of their Given / When / Then acceptance criteria in seconds — to be read and corrected, not accepted as is."),
    ("Spots ambiguous words", "Ask it to list the words of a requirement that could be read two ways, as on the "
     "previous slide."),
    ("Invents requirements nobody asked for", "The model fills its answer with plausible needs (a login, an export, "
     "a dashboard) that no stakeholder stated: each one costs time and adds risk."),
    ("Fills gaps with generic answers", "Where your project is specific, it answers with what is common in its "
     "training data."),
    ("Agrees with you too easily", "Language models tend to approve the user's ideas (often called sycophancy). "
     "Ask it explicitly to criticise your requirements."),
    ("Most studies are early-stage", "Cheng et al. (2026) reviewed 238 studies on generative AI for requirements "
     "engineering: over 90% are at an early stage of maturity — tried on examples, rarely proven in real projects."),
    ("Source", "Cheng, H. et al. (2026). Generative AI for Requirements Engineering: A Systematic Literature "
     "Review. Software: Practice and Experience 56(2)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(129):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Eliciting with an AI", tag=t.div, toc_lvl="+1", label="Elicitation with an AI")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Eliciting with an AI", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(420px, 1fr))", gap="32px") as g:
                with g.cell():
                    st_write(bs.good, "It helps", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "Asks the questions you forgot")
                        with l.item(): st_write(bs.body, "Drafts requirements and acceptance criteria")
                        with l.item(): st_write(bs.body, "Spots ambiguous words")
                with g.cell():
                    st_write(bs.bad, "Watch out", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "Invents requirements nobody asked for")
                        with l.item(): st_write(bs.body, "Fills gaps with generic answers")
                        with l.item(): st_write(bs.body, "Agrees with you too easily")
            st_write(bs.source, "Research is young: most studies are early-stage — ",
                     cite("cheng-genai-re2025"), tag=t.div)
