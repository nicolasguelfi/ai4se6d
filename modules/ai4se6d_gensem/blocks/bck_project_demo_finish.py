"""Slide — after « Prepare Your Final Demo »: part 4 (the GSE-One opinion, in the learner's words) and the check of
the numbers, as prompts in the GSE-One session; the same steps in a terminal follow on the next slide
(bck_project_demo_numbers). NG, 2026-12-11: « tout doit toujours être proposé en deux modes: commandes terminal,
prompt dans opencode gse »."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_demo_prepare import DEMO_TITLE, SLIDES_FILE

FINISH_TITLE = "Finish Your Demo Slides"
PROMPT_OPINION = (
    f"Help me write part 4 « GSE-One » of {SLIDES_FILE}: ask me one question at a time for 3 strengths and 3 "
    "weaknesses of GSE-One, each with a moment I lived in this project. Write my answers in my own words; change "
    "nothing else in the file."
)
PROMPT_CHECK = (
    f"Check the numbers of part 3 of {SLIDES_FILE}: run again the commands of its « Appendix » slide, show me their "
    "raw output next to the numbers of part 3, and correct part 3 and « Appendix » where they differ. Then commit "
    f"{SLIDES_FILE} with the message « docs: final demo slides »."
)


class BlockStyles:
    """Finish demo styles."""
    heading = s.project.titles.heading
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — about 10 minutes, after the prompt of the previous slide, in the same "
     "opencode session. Walk around: part 4 must be the learner's words (the agent asks, the learner answers); the "
     "numbers must match the raw output. Then « Deliver, Then Freeze »."),
    ("Part 4 by questions", "The agent asks one question at a time and writes the answers as given: the opinion stays "
     "the learner's, the agent only types it. It feeds the analysis of GSE-One after the course."),
    ("Check the numbers", "The agent runs the commands it wrote in « Appendix » again (sizes with git ls-files and wc "
     "-l, the coverage command of the stack) and shows the raw output: a number that differs is corrected, never "
     "estimated."),
    ("Manual variant", "Next slide: the same steps in a terminal, every command written out (sizes, coverage per "
     "stack, commit)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, FINISH_TITLE, tag=t.div, toc_lvl="+1", label="Finish your demo slides")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {FINISH_TITLE}", entries=_NOTES, position="left",
                                     width="60vw")
        with st_zoom(74):  # tuned by measure (bottom <= 1000 px)
            who(f"everyone, after « {DEMO_TITLE} », in the same opencode session.")
            before([(f"opencode wrote {SLIDES_FILE}.", f"Slide « {DEMO_TITLE} ».")])
            step("1. In opencode, write part 4 with your own words:")
            code(PROMPT_OPINION, zoom=120)
            step("2. In opencode, check the numbers and save:")
            code(PROMPT_CHECK, zoom=120)
            step("3. Read the file in the Markdown preview (Ctrl+Shift+V; macOS: Cmd+Shift+V). The same steps in a "
                 "terminal: next slide.")
