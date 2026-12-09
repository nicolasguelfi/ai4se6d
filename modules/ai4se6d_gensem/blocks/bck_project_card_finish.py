"""Slide — Day 5, only after a NOT READY card: finish the project card with opencode as sparring partner, carry the
changes into GSE-One's intent, then check the card again (NG, board d56b, 2026-12-09: « si les personnes n'ont pas
fini de définir leur projet ou la carte […] il faut la terminer »)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who
from blocks.bck_project_card_ready import CARD, NOT_READY, READY


class BlockStyles:
    """Finish card styles."""
    heading = s.project.titles.heading
bs = BlockStyles

INTENT = "docs/intent.md"  # written by /gse-go from the card on day 4 (Practice 22)
_COMMIT = "docs: finish my project card"

_SPARRING = (f'Help me finish my project card "{CARD}". Take the missing points of your last check one by one: ask '
             "me questions, challenge the scope, propose smaller options. Write my answers in "
             f'"{CARD}" after each point. Write no code.')
_INTENT = (f'Update "{INTENT}" from "{CARD}" so that GSE-One works on my finished card. Show me what changed, then '
           f'commit both files with the message "{_COMMIT}".')
_MANUAL = f'git add {CARD} {INTENT} && git commit -m "{_COMMIT}"'

_NOTES = [
    ("Trainer action", "Learners do it — only those whose card check said NOT READY. About 10 to 20 minutes. Walk "
     "around: the scope must stay small (a demo of about 6 minutes, sprints of 3 points)."),
    ("Step 1 — sparring", "The same role as on day 4 (Practice 21): opencode asks « why? », proposes smaller "
     "variants, and writes only the card."),
    ("Step 2 — the intent", "On day 4, /gse-go wrote docs/intent.md from the card. After the card changes, the "
     "intent must follow, otherwise GSE-One plans the old project."),
    ("Step 3", "Back to « Is Your Card Ready? », step 1, until READY."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Finish Your Card", tag=t.div, toc_lvl="+1", label="Finish your card")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Finish Your Card", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(73):  # tuned by measure (bottom <= 1000 px)
            who(f"only if your card check said « {NOT_READY} ».")
            before([(f"You are in opencode, in your project, and the check of your card said « {NOT_READY} ».",
                     "Slide « Is Your Card Ready? ».")])
            step("1. Complete your card with opencode:")
            code(_SPARRING, zoom=120)
            step("2. When every missing point is written, type:")
            code(_INTENT, zoom=120)
            step(f"3. Check your card again: slide « Is Your Card Ready? », step 1, until it says « {READY} ».")
            manual([("say", "The commit of step 2 in a second terminal, in your project's folder:"),
                    ("code", _MANUAL)], title="Manual variant of the commit — in a terminal", zoom=78)
