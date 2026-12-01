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
    ("\u26a0\ufe0f", "Security", "45% of code samples failed",
     "45% of AI-generated code samples failed security tests: the AI repeats the flaws of the code it learned from."),
    ("\U0001f47b", "Hallucinations", "5.2% to 21.7% of packages invented",
     "LLMs (large language models) suggest packages that do not exist — an attacker can publish one under that name."),
    ("\U0001f4c9", "Technical Debt", "Homogenization reduces diversity",
     "AI-generated code converges toward similar patterns, creating uniform fragile codebases."),
    ("\U0001f916", "Automation Bias", "Uncritical acceptance of AI output",
     "Developers trust AI suggestions without verification, especially novices."),
    ("\u2696\ufe0f", "Intellectual Property", "Unsettled legal status",
     "Lawsuits on training models with code used without consent. Who owns AI-generated code?"),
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


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Left: the tools. Right: the methods. The bridge is still "
     "being built: the next slides show the methods that exist."),
    ("The situation", "84% of developers use or plan to use AI tools (Stack Overflow survey 2025); 85% use AI "
     "(JetBrains State of Developer Ecosystem 2025, 24,534 respondents). But an engineering discipline for working "
     "with AI barely exists."),
    ("VibeCoding — fast but fragile", "Reminder of day 1: accept what the AI produces without requirements, tests or "
     "review. Fast for a prototype, but 45% of AI-generated code samples fail security tests (Veracode, 2025): a "
     "house of cards."),
    ("VibeEngineering — rigorous but incomplete", "Reminder of day 2: requirements, tests first (TDD, test-driven "
     "development), git branches and review of every diff, brought back by hand. Still missing: "
     "a lifecycle that ties the activities together, a way to manage risks and decisions, and the capitalisation of "
     "lessons from one sprint to the next."),
    ("Methodology, discipline", "A methodology (or method) is one defined way of working, such as GSE-One. A "
     "discipline is the body of shared principles and knowledge behind all the methods — as software engineering "
     "is behind Scrum or the V-model."),
    ("Methodologies are emerging", "GSE-One, AgileGen, SE 3.0 and others (next slide). The discipline that unifies "
     "them does not exist yet; this training contributes to building it."),
    ("Source", "Stack Overflow Developer Survey 2025; JetBrains State of Developer Ecosystem 2025; Veracode 2025 "
     "GenAI Code Security Report."),
]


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
                    st_hover_tooltip(title="Trainer notes — The Methodological Gap", entries=_NOTES,
                                     position="left", width="60vw")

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
