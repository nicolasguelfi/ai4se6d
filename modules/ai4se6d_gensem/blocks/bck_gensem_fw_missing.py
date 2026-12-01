"""Slide — What most generative SE methods leave out, and what GSE-One adds (April p. 215 « What's missing
everywhere », checked against gse-one-spec.md §1.2 « What GSE-One adds beyond standard agile » and « Positioning »;
NG, j34e « fw=annexe » — this slide in session, the method details in annex later)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Missing pieces styles."""
    heading = s.project.titles.heading
    name = Style.create(s.project.titles.table_header + s.center_txt, "missing_name")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "missing_txt")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "missing_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "missing_card")
bs = BlockStyles

CARDS = [
    ("Capitalisation", "Lessons of a sprint feed the next one: /gse-compound, then /gse-integrate."),
    ("AI integrity", "The agent states its confidence and a devil's advocate challenges its own work."),
    ("Adaptive communication", "Explanations follow your profile: level, language, how much you want to decide."),
    ("Portability", "One method on five coding agents: opencode, Claude Code, Cursor, Codex, Gemini."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The four gaps most methods of the panorama leave open; "
     "they are the reasons the course uses GSE-One."),
    ("Capitalisation", "Turning what a sprint taught into rules and notes the next sprint uses, instead of "
     "relearning it. Sprint = a short iteration of work (agile term)."),
    ("Command — /gse-compound", "At the end of a sprint: the agent gathers the lessons on three axes — the project "
     "(patterns, errors, good practices, written to a compound file), the method itself, and what you learned."),
    ("Command — /gse-integrate", "Right after /gse-compound: routes each lesson where it will be used — project "
     "rules and configuration, a proposed issue for the GSE-One maintainers, your learning notes."),
    ("AI integrity", "Protecting you from the agent's own failures: invented facts, flattery, outdated knowledge "
     "(GSE-One principles 15 and 16)."),
    ("States its confidence", "Every recommendation carries a level: Verified (checked by running it), High, "
     "Moderate or Low — and the agent must not present a guess in the tone of a fact."),
    ("Devil's advocate", "During review, a separate pass of the agent attacks its own work: does this library really "
     "exist? what was assumed? what alternative was not shown? Findings are tagged [AI-INTEGRITY]."),
    ("Adaptive communication", "The agent adapts its vocabulary and explanations to your profile (principle 9)."),
    ("Profile", "What GSE-One records about you at the start (/gse-hug): IT expertise, language, preferred length of "
     "answers, how much you want to decide yourself. A beginner gets more explanations and more Gates."),
    ("Portability", "The same method runs in several coding agents: opencode (this course), Claude Code "
     "(Anthropic), Cursor (an AI code editor), Codex CLI (OpenAI) and Gemini CLI (Google); the README marks the "
     "last two as experimental."),
    ("Honesty", "This is the trainer's reading of the panorama, and GSE-One is the trainer's own method: say so."),
    ("Sources", "April edition, p. 215; GSE-One spec §1.2 (what GSE-One adds beyond standard agile; positioning: "
     "governance, adaptivity, integrity), §3.2.1 (profile), §3.9 (capitalisation), P15-P16, and the README (the "
     "five coding agents)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(102):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What Most Methods Leave Out", tag=t.div, toc_lvl="+1",
                             label="What most methods leave out")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What Most Methods Leave Out", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "3vh")
            with st_grid(cols="repeat(2, 1fr)", gap="20px", cell_styles=bs.card) as g:
                for name, text in CARDS:
                    with g.cell():
                        st_write(bs.name, name, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.txt, text, tag=t.div)
            st_space("v", "3vh")
            st_write(bs.foot, "The trainer's reading of the panorama — and GSE-One is the trainer's own method.",
                     tag=t.div)
