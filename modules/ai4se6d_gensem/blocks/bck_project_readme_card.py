"""Slide — The README project card, written in the last task of the sprint, from 11:00 (PRACTICE-25, edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, who


class BlockStyles:
    """README card styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "readme_card_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "readme_card_foot")
bs = BlockStyles

_CARD = (
    "# <Project name>\n"
    "<One sentence: who it is for, which problem it solves.>\n"
    "\n"
    "## Run it\n"
    "<the commands to install and start it>\n"
    "\n"
    "## Live\n"
    "<the address, if you deployed it (appendix); otherwise: shown on my laptop>\n"
    "\n"
    "## Known limits\n"
    "- <what does not work yet; each empty shell you kept>\n"
    "\n"
    "## Ethics and compliance\n"
    "<AI in the app? Personal data, licences, secrets: one line each>"
)

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type now; learners write this card in the last task of their "
     "last sprint, before the closure, through GSE-One like any other task (on its task branch). After the closure "
     "the trainer opens each README on GitHub."),
    ("README", "README.md, the Markdown file at the root of the repository that GitHub shows on the project's "
     "page. Markdown: plain text where # makes a title and ## a section title, - a bullet."),
    ("Angle brackets", "Each part between angle brackets is an instruction to replace with the learner's own text, "
     "brackets included: e.g. the first line becomes « # BudgetBuddy »."),
    ("Run it", "The exact commands a visitor types to install and start the app, copied from a terminal where they "
     "worked (e.g. npm install, then npm run dev)."),
    ("Live", "The address where the app runs on the Internet, when the learner deployed it (optional appendix); "
     "otherwise the README says the app is shown on the laptop."),
    ("Known limits", "What does not work yet, including every empty shell kept (a part that looks done but does "
     "nothing). Said by the author, a limit is honesty; found by a visitor, it is a bug."),
    ("Ethics and compliance", "One line per question of the project audit (AI Act, licences, secrets, personal data); the learner "
     "comes back to it in the final review. « Not sure, because… » is a valid line."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "README: Your Project Card", tag=t.div, toc_lvl="+1",
                             label="README project card")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — README: Your Project Card", entries=_NOTES,
                                     position="left", width="60vw")
            who("everyone: the last task of your last sprint, before the closure. What a visitor reads first.")
            before([("Your last sprint is open in opencode.", "Slide « Back to Your Project: Next Sprint ».")])
            with st_zoom(120):
                st_code(s.none, code=_CARD, language="markdown", line_numbers=False)
            st_write(bs.foot, "Saying your limits yourself is part of the delivery.", tag=t.div)
