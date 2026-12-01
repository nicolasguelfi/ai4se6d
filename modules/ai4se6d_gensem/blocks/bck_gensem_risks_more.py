"""Slide 2/4 of the former multi-slide block bck_gensem_risks — one slide per block, strict separation as on days 1-2 (NG, 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
# @pattern: ptn_card_grid, ptn_transition_gse
# @reuse: bck_gensem_risks_overview (v01) — data points reused
from streamtex import *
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
     "45% of AI-generated code samples failed security tests: the AI repeats the flaws of the code it learned from."),
    ("\U0001f47b", "Hallucinations", "5.2% to 21.7% of packages invented",
     "LLMs (large language models) suggest packages that do not exist — an attacker can publish one under that name."),
    ("\U0001f4c9", "Technical Debt", "Homogenization reduces diversity",
     "AI-generated code converges toward similar patterns, creating uniform fragile codebases."),
    ("\U0001f916", "Automation Bias", "Uncritical acceptance of AI output",
     "Developers trust AI suggestions without verification, especially novices."),
    ("\u2696\ufe0f", "Intellectual Property", "Unsettled law: check what the agent copies",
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
    ("Trainer action", "Read and comment — nothing to type. Three risks that figures capture less well than the "
     "first three, but that a team feels after a few months."),
    ("Technical debt", "The future cost of shortcuts taken today: code that works but is hard to change, so every "
     "later change costs more — like interest on a loan."),
    ("Homogenization", "AI tools tend to produce the same patterns for everyone; when one of these patterns is "
     "flawed, the flaw is everywhere at once. The trainer's synthesis — no figure on the slide."),
    ("Automation bias", "The tendency to trust what an automated system proposes and to stop checking it — known "
     "from aviation and medicine long before AI code. Novices are more exposed, because they cannot yet tell a "
     "plausible answer from a correct one."),
    ("Intellectual property", "Who owns a creation and may copy it: copyright, licences. Three questions: may a "
     "model be trained on other people's code without their consent? Can AI-generated code be protected? Who is "
     "liable if the agent copies licensed code? State of play on 1 December 2026 below — the law moves fast; ask your "
     "legal department before relying on an answer."),
    ("1 · Training on others' work", "United States: no appeal court has yet decided for generative AI. Two trial "
     "judges (June 2025) found training on lawfully acquired books to be fair use (Kadrey v. Meta, Bartz v. "
     "Anthropic), but not keeping pirated copies: Anthropic settled for $1.5 billion with the authors. The Third "
     "Circuit (Thomson Reuters v. Ross, 29 September 2026) refused fair use for a non-generative legal-search tool "
     "that competed with its source, and left generative AI open. The New York Times and other cases against OpenAI "
     "await a fair-use ruling.<br>"
     "Europe: training falls under the text and data mining exception, unless the rights holder opted out. But a "
     "Munich court (GEMA v. OpenAI, 11 November 2025, under appeal) held that a model which memorises song lyrics "
     "and outputs them infringes. In England (Getty Images v. Stability AI, 4 November 2025, appeal heard in November "
     "2026) the model was found not to store the images, so it is not an infringing copy."),
    ("2 · Who owns AI-generated code", "United States: only a human can be an author; the Supreme Court refused to "
     "hear Thaler v. Perlmutter (2 March 2026), so a work made by AI alone is not protected. Code you shape yourself "
     "(choices, edits, structure) can be; prompts alone are not enough (US Copyright Office, January 2025). In the "
     "EU, protection also requires a human's own intellectual creation."),
    ("3 · AI code that copies licensed code", "The first case against a coding assistant, Doe v. GitHub (Copilot), "
     "is mostly lost for the developers: the Ninth Circuit (16 September 2026) held that Copilot generates new code "
     "rather than copying with the licence notice removed. Two claims for breach of the open-source licences are "
     "still pending. In practice: if the agent outputs a long block identical to known code, its licence applies "
     "— keep the dependency check and the review."),
    ("EU AI Act", "Since 2 August 2025, providers of general-purpose models must have a copyright policy that "
     "respects opt-outs and publish a summary of their training data (voluntary Code of Practice, July 2025); the "
     "Commission can fine them from 2 August 2026. These duties fall on the model providers, not on you as a user."),
    ("Training biases", "A model reproduces the preferences and blind spots of the data it learned from — for "
     "example the most common libraries, or assumptions about users."),
    ("Skill erosion", "If juniors let the agent write everything, they may never learn the foundations they need to "
     "judge its output — the reason why this course makes you check, refuse and decide."),
    ("GSE-One link", "Gates keep the risky decisions human, the review hunts AI errors, and the coach notices when "
     "you accept everything without discussion (principles 7, 15, 16)."),
    ("Source — legal watch of 1 December 2026", "Doe v. GitHub, 9th Cir. No. 24-7700 (16 Sept. 2026); Thomson "
     "Reuters v. Ross, 3rd Cir. (29 Sept. 2026); Bartz v. Anthropic and Kadrey v. Meta, N.D. Cal. (June 2025) and the "
     "Anthropic settlement; Thaler v. Perlmutter, cert. denied (2 March 2026); US Copyright Office, Copyright and AI, "
     "Part 2 (January 2025); GEMA v. OpenAI, LG München I, 42 O 14139/24 (11 Nov. 2025); Getty Images v. Stability "
     "AI, High Court (4 Nov. 2025); EU AI Act art. 53 and the GPAI Code of Practice. Summaries from law-firm notes "
     "(Fenwick, Haynes Boone, Ballard Spahr, Norton Rose Fulbright, Osborne Clarke), not the full judgments."),
]


def build():

    # ── Slide 1b: Risks 4-6 ────────────────────────────────────────
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(
                        bs.heading, "The Risks Are Real (2/2)",
                        tag=t.div, toc_lvl="+1",
                        )
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Risks Are Real (2/2)", entries=_NOTES,
                                     position="left", width="60vw")

            with st_zoom(80):
                with st_grid(
                    cols="repeat(auto-fit, minmax(350px, 1fr))",
                    gap="16px", cell_styles=_cell,
                ) as g:
                    for emoji, title, stat, desc in _RISKS[3:]:
                        with g.cell():
                            with st_block(_hdr):
                                st_write(bs.body, (bs.label, f"{emoji} {title}  "), (bs.critical, stat))
                            with st_block(_desc):
                                st_write(bs.body, desc)
