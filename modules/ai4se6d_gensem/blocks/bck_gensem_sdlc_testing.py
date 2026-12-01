"""Slide — Testing in the GenAI Era (Wang et al.).

NG, 2026-12-01: « 102 studies » says what they study; « Pass@1 » (never introduced) becomes « on the first try » on
screen, defined in the trainer notes, as on bck_gensem_sdlc_evidence. Figures: 102 = wang-llm-testing2025 note;
15% = soen101-2024 abstract (Pass@1 on HumanEval, average over raw GPT-3.5); « not yet reliable » =
alomari-codequality2026 abstract."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Testing slide styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    keyword = s.project.titles.keyword
    stat = s.project.titles.stat
    stat_hero = Style.create(
        s.project.colors.highlight + s.bold + s.Huge + s.center_txt,
        "gs_test_hero",
    )
    hero_label = s.project.titles.body + s.center_txt
    source = s.project.citation + s.large + s.center_txt

bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: language models are widely studied for "
     "testing, but their output still needs checking, and a process around the model makes it better."),
    ("102 studies", "Wang et al. (2024) surveyed 102 research studies that use large language models for software "
     "testing: writing tests, finding bugs, repairing them."),
    ("LLM", "Large language model: the kind of model behind ChatGPT and coding agents (day 1)."),
    ("Refactoring", "Changing the structure of code without changing what it does, to make it easier to read and "
     "change."),
    ("Not yet reliable", "Alomari et al. (2026) reviewed the research on using LLMs to improve code quality; their "
     "abstract concludes that code refactored by LLMs is not reliable: run the tests after every refactoring the "
     "agent proposes."),
    ("FlowGen", "The approach studied in SOEN-101 (Lin et al., ICSE 2025): several GPT-3.5 agents play the roles of "
     "a development process (Waterfall, test-driven development or Scrum) — requirements, design, code, test, "
     "review — instead of one model answering alone."),
    ("GPT-3.5", "A 2022 OpenAI language model, the one behind the first ChatGPT."),
    ("About 15% more problems on the first try", "Measured with Pass@1: the share of problems whose first generated "
     "solution passes all the hidden tests. The problems are HumanEval, a standard set of 164 small Python "
     "programming exercises. The Scrum variant (FlowGenScrum) solved 75.2% of them on the first try, about 15% "
     "better on average than plain GPT-3.5."),
    ("Code smells", "Signs of poorly written code that still works — duplicated code, very long functions, unclear "
     "names. The design and code-review steps reduced them."),
    ("Sources", "Wang, J. et al. (2024). Software Testing With Large Language Models: Survey, Landscape, and Vision. "
     "IEEE TSE 50(4). — Alomari, A. et al. (2026). Using LLMs to Enhance Code Quality: A Systematic Literature "
     "Review. Information and Software Technology 190. — Lin, F., Kim, D. J. and Chen, T.-H. (2025). SOEN-101: "
     "Code Generation by Emulating Software Process Models Using Large Language Model Agents. ICSE 2025."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(90):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Testing in the GenAI Era", tag=t.div, toc_lvl="1")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Testing in the GenAI Era", entries=_NOTES,
                                     position="left", width="60vw")
        st_space("v", "2vh")

        with st_block(s.center_txt):
            st_write(bs.stat_hero, "102", tag=t.div)
            st_write(bs.hero_label, "research studies on language models for software testing, surveyed")
        st_space("v", "2vh")

        with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
            with l.item():
                st_write(
                    bs.body,
                    "Code refactored by an LLM (large language model) is ",
                    (bs.stat, "not yet reliable"),
                    " \u2014 ",
                    cite("alomari-codequality2026"),
                )
            with l.item():
                st_write(
                    bs.body,
                    (bs.keyword, "FlowGen"),
                    ": GPT-3.5 agents that follow a development process solve about ",
                    (bs.stat, "15%"),
                    " more problems on the first try than GPT-3.5 alone; their design and code-review steps also "
                    "cut code smells",
                )

        st_space("v", 2)
        st_write(bs.source, cite("wang-llm-testing2025"))
        st_write(bs.source, cite("soen101-2024"))
