"""Slide — Eliciting with an AI: what helps, what to watch (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Eliciting with AI styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "elicit_ai_th")
    tick = Style.create(s.project.titles.table_label + s.project.colors.success + s.center_txt, "elicit_ai_tick")
    warn = Style.create(s.project.titles.table_label + s.project.colors.critical + s.center_txt, "elicit_ai_warn")
    what = Style.create(s.project.titles.table_cell + s.bold, "elicit_ai_what")
    cell = s.project.titles.table_cell
    prompt = Style.create(s.project.titles.table_cell + s.italic + s.project.colors.accent, "elicit_ai_prompt")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

HELPS = [
    ("Asks the questions you forgot", "« Before writing anything, ask me the questions you need. »"),
    ("Drafts requirements and acceptance criteria", "Read and correct the draft; never accept it as is."),
    ("Spots ambiguous words", "« List the words of this requirement that could be read two ways. »"),
]
WATCH = [
    ("Invents requirements nobody asked for", "Keep only the requirements a stakeholder stated."),
    ("Fills gaps with generic answers", "Give it what is specific to your project."),
    ("Agrees with you too easily", "« Criticise these requirements: what is missing or wrong? »"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Row by row: what the AI does, then what the learner does "
     "about it (the sentences in quotes can be typed to the agent as they are). The message: use the AI as a "
     "tireless interviewer and drafter, and keep the decisions and the checking for yourself."),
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
        with st_zoom(78):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Eliciting with an AI", tag=t.div, toc_lvl="+1", label="Elicitation with an AI")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Eliciting with an AI", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("6% 44% 46%", header=[(bs.hdr, ""), (bs.hdr, "It helps"), (bs.hdr, "What you do")],
                     rows=[[(bs.tick, "✓"), (bs.what, what), (bs.prompt if do.startswith("«") else bs.cell, do)]
                           for what, do in HELPS])
            st_space("v", "2vh")
            row_grid("6% 44% 46%", header=[(bs.hdr, ""), (bs.hdr, "Watch out"), (bs.hdr, "What you do")],
                     rows=[[(bs.warn, "⚠"), (bs.what, what), (bs.prompt if do.startswith("«") else bs.cell, do)]
                           for what, do in WATCH])
            st_space("v", "1vh")
            st_write(bs.source, "Research is young: most studies are early-stage — ",
                     cite("cheng-genai-re2025"), tag=t.div)
