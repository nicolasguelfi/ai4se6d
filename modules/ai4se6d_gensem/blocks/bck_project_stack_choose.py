"""Slide — Day 5, before « Start From Your Stack »: opencode compares the two course stacks against the project card,
the learner decides (NG, board d56a « analyse=prompt », 2026-12-09: the project starts on the right bases).
Paths and the list of stacks come from bck_project_stack_start (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import STACKS, STARTERS
from blocks.bck_project_card_ready import CARD, READY


class BlockStyles:
    """Stack choice styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "stack_choose_step")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stack_choose_foot")
bs = BlockStyles

_GUIDES = " and ".join(f'"{STARTERS}/{folder}/STACK.md"' for _label, _name, folder, _check in STACKS)
_PROMPT = (f'Read "{CARD}", starting with its heading "Technology", and the guides of the course stacks: {_GUIDES}. '
           "Which stack fits my project best, and why? Give me the main reason against the other one too.")

_NOTES = [
    ("Trainer action", "Learners do it — in opencode, about 5 minutes, before installing a stack. Walk around: the "
     "learner decides and can say why; following the agent without a reason is not a decision."),
    ("Your card first", "Only a READY card (slide « Is Your Card Ready? ») is compared: the stack depends on the "
     "data to keep, the kind of screen and the requirements."),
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
            who("a new project. A project you already had: slide « Existing Project: Keep Your Technology ».")
            before([(f"You are in opencode, in your project, and the check of your card said « {READY} ».",
                     "Slide « Is Your Card Ready? ».")])
            step("1. Ask opencode for a comparison of the two course stacks:")
            code(_PROMPT, zoom=120)
            step("2. Read the answer. Decide yourself, and write your choice and its reason in your tracking sheet.")
            st_space("v", "2vh")
            st_write(bs.foot, "Your project then starts from the stack you chose: next slide.", tag=t.div)
