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
    ("\u26a0\ufe0f", "Security", "45% of code samples failed",
     "45% of AI-generated code samples failed security tests. Not far from human code: the new risk is volume and trust."),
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
    ("Trainer action", "Read and comment — nothing to type. Three risks with measured figures; the next slide gives "
     "three more. Ask « who checked the packages the agent installed yesterday? »"),
    ("Security tests", "Automatic checks that look for known kinds of vulnerabilities in code, such as SQL injection "
     "or cross-site scripting — most of them from the OWASP Top 10 (OWASP: Open Worldwide Application Security Project, a non-profit "
     "foundation that publishes free security guides), the reference list of the ten most critical web "
     "application security risks."),
    ("45% of code samples failed", "Veracode (2025), a company that sells code-security analysis, tested code "
     "written by more than 100 AI models in Java, Python, C# and JavaScript: 45% of the samples failed its security "
     "tests. Other studies find other rates, depending on language, model and task: at least 62% of 331,000 C "
     "programs written by 9 models contain a vulnerability (Tihanyi et al., 2024); about 40% of GitHub Copilot "
     "programs in an earlier study (Pearce et al., 2022)."),
    ("And code written by people?", "No study measures humans on Veracode's tests: Veracode tested only AI "
     "output. Three kinds of comparison exist, and none shows AI dramatically worse than people:<br>"
     "• Human code in production — Veracode's State of Software Security 2025: 80% of the applications it tested "
     "have at least one security flaw, and just under half one from the OWASP Top 10. Not comparable with 45%: a "
     "whole application (thousands of lines, libraries included) against one small sample.<br>"
     "• Same task, with and without AI — Perry et al. (ACM CCS 2023), 47 participants: those with an AI assistant "
     "wrote insecure solutions more often in 4 of 5 tasks, and more often believed their code was secure. Sandoval "
     "et al. (USENIX Security 2023), 58 students writing C: the AI-assisted group produced critical security bugs at "
     "a rate at most about 10% higher than the group without AI — a small effect.<br>"
     "• AI against the humans' own mistakes — Asare et al. (Empirical Software Engineering 2024): given the code "
     "just before about 150 known vulnerabilities that developers had introduced in C/C++ projects, Copilot reproduced "
     "the same vulnerability in about a third of the cases.<br>"
     "The message: AI code is roughly as fallible as human code; the new risk is volume and trust — more code, "
     "written faster, checked less, by developers who feel safer. Hence security tests and review in the process."),
    ("Repeats the flaws", "The models learned from public code, which contains insecure code too; they reproduce "
     "it unless asked and checked."),
    ("Hallucination", "An answer that sounds right but is invented — here a package name that does not exist."),
    ("LLM", "Reminder of day 1: large language model, the AI that generates text and code (GPT, Claude, Gemini…)."),
    ("Package", "A library published on a public registry (npm for JavaScript, PyPI for Python) that a project "
     "downloads and uses — a dependency."),
    ("5.2% to 21.7% of packages invented", "Spracklen et al. (USENIX Security 2025): 576,000 Python and JavaScript "
     "code samples from 16 models. On average at least 5.2% of the suggested packages did not exist with commercial "
     "models (GPT-3.5, GPT-4), 21.7% with open-source models; 205,474 different invented names."),
    ("Attacker publishes one", "If many models invent the same name, an attacker can register a malicious package "
     "under it: the next developer who installs what the AI suggests runs the attacker's code. This is a supply "
     "chain attack — through the components you depend on, not through your own code."),
    ("GSE-One link", "Principle 15 (agent fallibility: every recommendation carries a confidence level, critical "
     "claims are verified) and principle 16 (a devil's advocate review that checks, among others, that every "
     "library the agent proposes really exists)."),
    ("Source", "Veracode, 2025 GenAI Code Security Report; Spracklen et al., USENIX Security 2025; Tihanyi et al., "
     "Empirical Software Engineering 2024; Pearce et al., 2022; Veracode, State of Software Security 2025; Perry et al., "
     "« Do Users Write More Insecure Code with AI Assistants? », CCS 2023; Sandoval et al., « Lost at C », USENIX "
     "Security 2023; Asare et al., « Is GitHub's Copilot as Bad as Humans at Introducing Vulnerabilities in Code? », "
     "Empirical Software Engineering 2024; GSE-One spec P15-P16."),
]


def build():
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
                    st_hover_tooltip(title="Trainer notes — The Risks Are Real (1/2)", entries=_NOTES,
                                     position="left", width="60vw")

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
