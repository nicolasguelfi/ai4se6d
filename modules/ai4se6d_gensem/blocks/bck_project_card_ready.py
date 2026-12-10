"""Slide — Day 5: is the project card ready for the choice of a stack? The card is copied into the project when
missing, then a prompt checks it against a fixed list and answers READY or NOT READY (NG, board d56b, 2026-12-09:
« soit la carte du projet est suffisamment détaillée et on peut choisir la pile, soit elle ne l'est pas, il faut la
terminer »; « carte=test — pas de green du formateur, juste le prompt »).
The headings come from ai4se-kit/syllabus/project-card-template.md (kit 296e63d: « Technology » = one of the two
course stacks, or the technology of a project the learner already had)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import PROJECT


class BlockStyles:
    """Card readiness styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "card_ready_foot")
bs = BlockStyles

CARD = "docs/project.md"
CARD_SOURCE = f"{PROJECT}/{CARD}"  # where the card was written on day 4 (sheet « Your Project Card »)
HEADINGS = ["User", "Problem", "Requirements", "Out of scope", "Open questions", "Technology", "Demo"]
READY, NOT_READY = "READY", "NOT READY"
IMPORT_TITLE = "Your Card in Your Project"  # bck_project_card_import (split, NG 2026-12-09)

_CARD_PROMPT = (f'Check that "{CARD}" exists in this project. If it is missing, copy it from "{CARD_SOURCE}". '
                f'If "git ls-files {CARD}" lists nothing, commit it with the message "docs: add my project card". '
                "Then show me its headings.")
# « ; » after cp -n: cp -n fails when the card is already there (macOS), and the commit must still run when the card
# was never committed on day 4 (NG, 2026-12-10); the commit runs only when something is staged.
_CARD_MANUAL = (f"mkdir -p docs && cp -n {CARD_SOURCE} {CARD}; git add {CARD} && "
                f'{{ git diff --cached --quiet -- {CARD} || git commit -m "docs: add my project card"; }}')
_TEST = (f'Check my project card "{CARD}" against this list, and change nothing: '
         "(1) the first line names the project, and every heading is filled: "
         + ", ".join(f'"{h}"' for h in HEADINGS) + "; "
         "(2) 2 to 4 requirements, each with one concrete example with numbers that a test can check; "
         "(3) no open question changes the choice of the technology (the data to keep, the kind of screen, a "
         'special computation); (4) "Technology" names a technology. '
         f'Answer "{READY}", or "{NOT_READY}:" followed by the list of what is missing.')

_NOTES = [
    ("Trainer action", "Learners do it — about 5 minutes. The prompt decides alone (NG, board d56b): no trainer "
     "« green » here. Walk around and read the NOT READY lists: they say what the learner completes next."),
    ("Step 1 — the list", "Every heading of the course template filled; 2 to 4 requirements with a numeric example; "
     "no open question that changes the stack; a technology named. The stack is chosen only on a READY card."),
    ("NOT READY", "The learner goes to « Finish Your Card », completes the missing points with opencode, then runs "
     "step 1 of this slide again until it says READY."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Is Your Card Ready?", tag=t.div, toc_lvl="+1", label="Is your card ready?")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Is Your Card Ready?", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(94):  # tuned by measure (bottom <= 1000 px)
            who("everyone.")
            before([("You are in opencode, in your project, and « docs/project.md » is in your project.",
                     f"Slide « {IMPORT_TITLE} ».")])
            step("1. Check your card:")
            code(_TEST, zoom=120)
            step(f"2. The answer says « {READY} »: slide « Choose Your Stack » (new project) or « Existing Project » "
                 f"(a project you already had). It says « {NOT_READY} »: slide « Finish Your Card ».")

