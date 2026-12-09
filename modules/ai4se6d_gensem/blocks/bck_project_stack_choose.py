"""Slide — Day 5, before « Start From Your Stack »: opencode compares the two course stacks against the project card,
the learner decides (NG, board d56a « analyse=prompt », 2026-12-09: the project starts on the right bases).
Paths and the list of stacks come from bck_project_stack_start (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import code, manual, step, where
from blocks.bck_project_stack_start import PROJECT, STACKS, STARTERS


class BlockStyles:
    """Stack choice styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_choose_step")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_choose_foot")
bs = BlockStyles

_GUIDES = " and ".join(f'"{STARTERS}/{folder}/STACK.md"' for _label, _name, folder, _check in STACKS)
_PROMPT = (f'Read "docs/project.md" and the guides of the course stacks: {_GUIDES}. '
           "Which stack fits my project best, and why? Give me the main reason against the other one too.")

CARD = "docs/project.md"
CARD_SOURCE = f"{PROJECT}/{CARD}"  # where the card was written on day 4 (sheet « Your Project Card »)
_CARD_PROMPT = (f'Check that "{CARD}" exists in this project. If it is missing, copy it from "{CARD_SOURCE}". '
                f'Commit it with the message "docs: add my project card" if it is new, then show me its headings.')
_CARD_MANUAL = (f"mkdir -p docs && cp -n {CARD_SOURCE} {CARD} && git add {CARD} && "
                'git commit -m "docs: add my project card"')

_NOTES = [
    ("Trainer action", "Learners do it — in opencode, about 5 minutes, before installing a stack. Walk around: the "
     "learner decides and can say why; following the agent without a reason is not a decision."),
    ("Your card first", "The card was written on day 4 in ~/ai4se/miniproject/docs/project.md. A learner who works "
     "in an existing project's folder does not have it there: step 1 copies it (cp -n never overwrites a card that "
     "is already there) and commits it, so the comparison, /gse-reqs and the sprints can read it."),
    ("Why compare", "The card was written on day 4 before the two stacks existed: its « Technology » line may be a "
     "guess. The comparison uses the card (user, problem, requirements) and the two guides of the stacks."),
    ("STACK.md", "The guide of each stack, in the kit: structure, data, tests, how to run and deploy. The same file "
     "is copied into the project when the stack is installed (next slide)."),
    ("Existing project", "A learner who improves a project they already had does not install a stack: see the slide "
     "« Existing Project: Keep Your Technology »."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Choose Your Stack", tag=t.div, toc_lvl="+1", label="Choose your stack")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Choose Your Stack", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(86):  # tuned by measure (bottom <= 1000 px)
            where("You are in opencode, in your project (slide « Back to Your Project »).")
            step("1. Make sure your project card is in your project:")
            code(_CARD_PROMPT, zoom=120)
            step("2. Ask opencode for a comparison of the two course stacks:")
            code(_PROMPT, zoom=120)
            step("3. Read the answer. Decide yourself, and write your choice and its reason in your tracking sheet.")
            manual([("say", "Step 1 in a second terminal, in your project's folder (opencode stays open):"),
                    ("code", _CARD_MANUAL)], title="Manual variant of step 1 — in a terminal", zoom=78)
            st_write(bs.foot, "Your project then starts from the stack you chose: next slide.", tag=t.div)
