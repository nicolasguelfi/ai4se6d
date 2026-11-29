"""Slides — 6 risks that motivate the need for methodology + methodological gap."""
# @guideline: minimalist-visual + maximize-viewport
# @pattern: ptn_card_grid, ptn_transition_gse
# @reuse: bck_gensem_risks_overview (v01) — data points reused
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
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

    _tt_entries = [
        ("Security", "Veracode (2025): 45% of AI-generated code samples failed security tests. Rates vary widely with language, model and task: about 40% of Copilot programs (Pearce et al., 2022), at least 62% of LLM-written C programs (Tihanyi et al., 2024)."),
        ("Hallucinations", "Spracklen et al. (2025): 5.2% (commercial models) to 21.7% (open-source models) of suggested packages don't exist \u2014 creating supply chain attack vectors."),
        ("Why it matters", "These risks don't disappear with better models. They require structured processes: review, testing, and verification at every step."),
        ("GSE-One link", "Principles P15 (Agent Fallibility) and P16 (Devil's Advocate) directly address these risks."),
    ]

    # ── Slide 1a: Risks 1-3 ────────────────────────────────────────
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(
                        bs.heading, "The Risks Are Real (1/2)",
                        tag=t.div, toc_lvl="+1",
                        )
                with h.cell():
                    st_hover_tooltip(
                        title="6 Risks of AI-Assisted Development",
                        entries=_tt_entries,
                        position="left", width="50vw",
                    )

            with st_zoom(80):
                with st_grid(
                    cols="repeat(auto-fit, minmax(350px, 1fr))",
                    gap="16px", cell_styles=_cell,
                ) as g:
                    for emoji, title, stat, desc in _RISKS[:3]:
                        with g.cell():
                            with st_block(_hdr):
                                st_write(bs.body, (bs.label, f"{emoji} {title}  "), (bs.critical, stat))
                            with st_block(_desc):
                                st_write(bs.body, desc)

                st_space("v", "2vh")
                st_write(
                    bs.source,
                    cite("veracode-genai2025"), " | ",
                    cite("spracklen-packages2025"),
                )
