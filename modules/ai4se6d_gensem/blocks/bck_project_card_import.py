"""Slide — Day 5: the project card in the project — copied from the day-4 folder when missing (a project the learner
already had), committed (split from « Is Your Card Ready? », NG 2026-12-09: « tu dois décider de mettre sur deux
slides si la compression est trop grande »)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who
from blocks.bck_project_card_ready import IMPORT_TITLE, _CARD_MANUAL, _CARD_PROMPT


class BlockStyles:
    """Card import styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "card_import_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — about 2 minutes. The card was written on day 4 in "
     "~/ai4se/miniproject/docs/project.md: in the mini-project it is already there and nothing changes."),
    ("A project you already had", "Its folder does not hold the card: the prompt copies it (cp -n in the manual "
     "variant never overwrites) and commits it, so the check, the stack choice and /gse-reqs can read it."),
    ("Card never committed", "On day 4 no step committed docs/project.md (/gse-go commits only .gitignore and "
     "docs/intent.md): the prompt commits it when « git ls-files » does not list it, so it reaches GitHub and the "
     "trainer reads it. The manual variant commits only when something changed: running it twice does no harm."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, IMPORT_TITLE, tag=t.div, toc_lvl="+1", label="Your card in your project")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {IMPORT_TITLE}", entries=_NOTES, position="left",
                                     width="55vw")
        with st_zoom(91):  # tuned by measure (bottom <= 1000 px)
            who("everyone.")
            before([("You are in opencode, in your project, and /gse-resume says « Full mode ».",
                     "Slide « Back to Your Project ».")])
            step("1. Make sure your project card is in your project:")
            code(_CARD_PROMPT, zoom=120)
            step("2. Read the headings it shows. Next: slide « Is Your Card Ready? ».")
            manual([("say", "Step 1 in a second terminal, in your project's folder (opencode stays open):"),
                    ("code", _CARD_MANUAL)], title="Manual variant of step 1 — in a terminal", zoom=85)
