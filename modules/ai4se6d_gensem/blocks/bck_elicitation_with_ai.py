"""Slide — Eliciting with an AI, what helps and what you do (CCSET10, edition 2; NG, 2026-12-01: split in two, fonts
+60%; the traps are on bck_elicitation_ai_watch)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Eliciting with AI styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "elicit_ai_th")
    tick = Style.create(s.project.titles.table_label + s.project.colors.success + s.center_txt, "elicit_ai_tick")
    what = Style.create(s.project.titles.table_cell + s.bold, "elicit_ai_what")
    cell = s.project.titles.table_cell
    prompt = Style.create(s.project.titles.table_cell + s.italic + s.project.colors.accent, "elicit_ai_prompt")
bs = BlockStyles

HELPS = [
    ("Asks the questions you forgot", "« Before writing anything, ask me the questions you need. »"),
    ("Drafts requirements and acceptance criteria", "Read and correct the draft; never accept it as is."),
    ("Spots ambiguous words", "« List the words of this requirement that could be read two ways. »"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Row by row: what the AI does well, then what the "
     "learner does to use it (the sentences in quotes can be typed to the agent as they are). The message: use the "
     "AI as a tireless interviewer and drafter."),
    ("Asks the questions you forgot", "Ask the agent: « Before writing anything, ask me the questions you need. » "
     "It covers error cases, limits and roles you did not think of."),
    ("Drafts requirements and acceptance criteria fast", "A first version of the requirements (as user stories) "
     "and of their Given / When / Then acceptance criteria in seconds — to be read and corrected, not accepted as is."),
    ("Spots ambiguous words", "Ask it to list the words of a requirement that could be read two ways, as on the "
     "previous slide."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(78):  # the title keeps its size (NG, 2026-12-01: only the content is enlarged)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Eliciting with an AI: It Helps", tag=t.div, toc_lvl="+1", label="Elicitation with an AI — it helps")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Eliciting with an AI: It Helps", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(125):  # content only, tuned by measure (bottom <= 1000 px)
            row_grid("6% 44% 46%", header=[(bs.hdr, ""), (bs.hdr, "It helps"), (bs.hdr, "What you do")],
                     rows=[[(bs.tick, "✓"), (bs.what, what), (bs.prompt if do.startswith("«") else bs.cell, do)]
                           for what, do in HELPS])
