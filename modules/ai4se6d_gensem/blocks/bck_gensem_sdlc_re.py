"""Slide — Requirements Engineering Transformed (Cheng et al.).

NG, 2026-12-01: each figure says what it measures (share of the 238 reviewed studies); every term is defined in the
trainer notes. 67.3% and « over 90% early-stage » are in the references.bib note of cheng-genai-re2025; the
other percentages were checked on 2026-12-01 in the paper's abstract (arXiv 2409.06741 v3): « analysis (30.0%) and
elicitation (22.1%) … management (6.8%) underexplored »; « reproducibility (66.8%), hallucinations (63.4%), and
interpretability (57.1%) »; « over 90% of studies corresponding to early stage development and only 1.3% reaching
production level integration »; « 238 articles published from 2019 to 2025 »."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """RE slide styles."""
    heading = Style.create(
        s.project.colors.primary + s.bold + s.huge + s.center_txt,
        "gs_re_heading",
    )
    body = s.project.titles.body
    keyword = s.project.titles.keyword
    stat = s.project.titles.stat
    source = s.project.citation + s.large + s.center_txt

bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: research on AI for requirements is "
     "abundant but young, depends on one model family, and struggles with the same three problems."),
    ("Requirements engineering", "Finding out, writing down, checking and keeping up to date what the software must "
     "do — the topic of this morning."),
    ("The 238 studies", "Cheng et al. (2026) reviewed 238 research articles on generative AI for requirements "
     "engineering (a systematic literature review: a search with fixed rules, so that the selection can be "
     "repeated). Every percentage on the slide is a share of these studies."),
    ("GPT", "The family of language models from OpenAI, behind ChatGPT. 67.3% of the studies use one: the research "
     "depends heavily on one vendor."),
    ("Analysis, elicitation, management", "Elicitation: getting the requirements from people. Analysis: checking "
     "them for gaps, conflicts and ambiguity. Management: keeping them up to date and traced as the project changes "
     "— the part a long project needs most, and the least studied."),
    ("Reproducibility", "Running the same study again gives the same results. With language models it is hard: "
     "answers vary from one run to the next, and models are updated or withdrawn."),
    ("Hallucinations", "Content the model invents and states with confidence — in requirements, a need nobody "
     "expressed or a wrong fact about the domain."),
    ("Interpretability", "Being able to explain why the model produced an answer. Without it, a reviewer cannot "
     "tell a sound requirement from a lucky guess."),
    ("Early-stage", "Over 90% of the studies are at an early level of maturity: tried on examples or in the lab, "
     "rarely used in real projects."),
    ("Source", "Cheng, H. et al. (2026). Generative AI for Requirements Engineering: A Systematic Literature Review. "
     "Software: Practice and Experience 56(2), 141-170."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Requirements Engineering Transformed", tag=t.div, toc_lvl="1")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Requirements Engineering Transformed", entries=_NOTES,
                                     position="left", width="60vw")
        st_space("v", "2vh")

        with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
            with l.item():
                st_write(
                    bs.body,
                    "GPT models are used in ",
                    (bs.stat, "67.3%"),
                    " of the 238 studies",
                )
            with l.item():
                st_write(
                    bs.body,
                    "Topics studied: analysis ",
                    (bs.stat, "(30%)"),
                    ", elicitation ",
                    (bs.stat, "(22.1%)"),
                    "; requirements management only ",
                    (bs.keyword, "(6.8%)"),
                )
            with l.item():
                st_write(
                    bs.body,
                    "Main challenges reported: reproducibility ",
                    (bs.stat, "(66.8%)"),
                    ", hallucinations ",
                    (bs.stat, "(63.4%)"),
                    ", interpretability ",
                    (bs.stat, "(57.1%)"),
                )

        st_space("v", "2vh")
        with st_block(s.project.containers.callout):
            st_write(
                bs.body,
                "Maturity gap: ",
                (bs.stat, "over 90%"),
                " of the studies remain early-stage.",
            )

        st_space("v", "2vh")
        st_write(bs.source, "A review of 238 research articles \u2014 ", cite("cheng-genai-re2025"))
