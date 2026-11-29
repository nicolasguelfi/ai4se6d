"""Slide 4/4 of the former multi-slide block bck_gensem_risks — one slide per block, strict separation as on days 1-2 (NG, 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
# @pattern: ptn_card_grid, ptn_transition_gse
# @reuse: bck_gensem_risks_overview (v01) — data points reused
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.config import IS_EDITABLE
from custom.prompts import AI_PREFIX as _PREFIX, AI_SUFFIX_PORTRAIT as _SUFFIX
from shared_widgets import st_hover_tooltip

_page_fill = s.project.containers.page_fill_top
_page_fill_center = s.project.containers.page_fill_center

# Card styles: 2-row (header + description) like task-card pattern
_cell = s.project.containers.cell_primary_bg + s.center_txt
_hdr = Style.create(
    s.project.containers.cell_primary_bg + s.project.containers.cell_pad_sm
    + s.center_txt + Style("background-color: rgba(231,76,60,0.20);", "_risk_hdr_bg"),
    "risk_hdr",
)
_desc = s.project.containers.cell_pad_sm + s.center_txt


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "risk_body")
    accent = Style.create(
        s.Large + s.bold + s.project.colors.accent + s.center_txt, "risk_acc",
    )
    highlight = Style.create(
        s.Large + s.bold + s.project.colors.highlight + s.center_txt, "risk_hl",
    )
    critical = Style.create(
        s.Large + s.bold + s.project.colors.critical, "risk_crit",
    )
    label = Style.create(
        s.Large + s.bold + s.project.colors.critical, "risk_lbl",
    )
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_RISKS = [
    ("\u26a0\ufe0f", "Security", "45% failed security tests",
     "45% of AI-generated code samples failed security tests; generated code inherits training-data weaknesses."),
    ("\U0001f47b", "Hallucinations", "5.2% to 21.7% invented packages",
     "LLMs invent plausible but nonexistent dependencies — supply chain attack vectors."),
    ("\U0001f4c9", "Technical Debt", "Homogenization reduces diversity",
     "AI-generated code converges toward similar patterns, creating uniform fragile codebases."),
    ("\U0001f916", "Automation Bias", "Uncritical acceptance of AI output",
     "Developers trust AI suggestions without verification, especially novices."),
    ("\u2696\ufe0f", "IP & Legal", "Unsettled legal status",
     "Ongoing litigation on training data consent. Who owns AI-generated code?"),
    ("\U0001f9ed", "Ethics", "Bias and skill erosion",
     "AI reproduces training biases. Junior developers may miss foundational learning."),
]

_PROMPT_GAP = (
    f"{_PREFIX} A wide canyon or chasm viewed from above. "
    "On the left cliff: a glowing blue toolbox (representing AI tools). "
    "On the right cliff: a teal blueprint scroll (representing methodology). "
    "The gap between them is dark and deep. "
    "A fragile bridge of amber light is forming across the gap. "
    f"{_SUFFIX}"
)


def build():

    # ── Slide 3: The Methodological Gap ─────────────────────────────
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(
                        bs.heading, "The Methodological Gap",
                        tag=t.div, toc_lvl="+1",
                        )
                with h.cell():
                    st_hover_tooltip(
                        title="The Gap Between Tools and Methods",
                        entries=[
                            ("The situation", "84-85% of developers use or plan to use AI tools (Stack Overflow 2025; JetBrains 2025). But a structured engineering discipline for AI-assisted development barely exists."),
                            ("VibeCoding", "Fast prototyping, but 45% of generated samples fail security tests, no requirements, no review \u2014 a house of cards."),
                            ("VibeEngineering", "Reintroduces RE + TDD + CI/CD, but lacks lifecycle management, risk governance, and knowledge capitalization."),
                            ("The answer", "Methodologies are emerging (GSE-One, AgileGen, SE 3.0\u2026), but the discipline that unifies them is not \u2014 yet. This training contributes to building it."),
                        ],
                        position="left", width="50vw",
                    )

            with st_grid(cols="2fr 3fr", gap="24px") as g:
                with g.cell():
                    with st_block(s.center_txt):
                        st_image(
                            s.none, width="80%",
                            editable=IS_EDITABLE,
                            name="gse_methodological_gap",
                            prompt=_PROMPT_GAP,
                            provider="openai",
                            ai_size="1024x1536",
                        )
                with g.cell():
                    with st_zoom(120):
                        st_space("v", 2)
                        st_write(
                            bs.body,
                            (bs.critical, "VibeCoding"),
                            (bs.body, " — fast but fragile"),
                        )
                        st_space("v", "2vh")
                        st_write(
                            bs.body,
                            (bs.accent, "VibeEngineering"),
                            (bs.body, " \u2014 rigorous but incomplete"),
                        )
                        st_space("v", "2vh")
                        st_write(
                            bs.highlight,
                            "Methodologies are emerging. The discipline that unifies them is not \u2014 yet.",
                        )
