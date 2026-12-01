"""Slide — Eliciting with an AI, the traps and what you do (CCSET10, edition 2; NG, 2026-12-01: split from
bck_elicitation_with_ai, fonts +60%)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Eliciting with AI, watch out styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "elicit_aiw_th")
    warn = Style.create(s.project.titles.table_label + s.project.colors.critical + s.center_txt, "elicit_aiw_warn")
    what = Style.create(s.project.titles.table_cell + s.bold, "elicit_aiw_what")
    cell = s.project.titles.table_cell
    prompt = Style.create(s.project.titles.table_cell + s.italic + s.project.colors.accent, "elicit_aiw_prompt")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

WATCH = [
    ("Invents requirements nobody asked for", "Keep only the requirements a stakeholder stated."),
    ("Fills gaps with generic answers", "Give it what is specific to your project."),
    ("Agrees with you too easily", "« Criticise these requirements: what is missing or wrong? »"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Row by row: the AI's trap, then what the learner does "
     "against it (the sentence in quotes can be typed to the agent as it is). The message: keep the decisions and "
     "the checking for yourself."),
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
        with st_zoom(78):  # the title keeps its size (NG, 2026-12-01: only the content is enlarged)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Eliciting with an AI: Watch Out", tag=t.div, toc_lvl="+1", label="Elicitation with an AI — watch out")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Eliciting with an AI: Watch Out", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(125):  # content only, tuned by measure (bottom <= 1000 px)
            row_grid("6% 44% 46%", header=[(bs.hdr, ""), (bs.hdr, "Watch out"), (bs.hdr, "What you do")],
                     rows=[[(bs.warn, "⚠"), (bs.what, what), (bs.prompt if do.startswith("«") else bs.cell, do)]
                           for what, do in WATCH])
            st_space("v", "1vh")
            st_write(bs.source, "Research is young: most studies are early-stage — ",
                     cite("cheng-genai-re2025"), tag=t.div)
