"""Slide — Day 5, first slide of the mini-project path: reopen the project in opencode, /gse-resume, and check that
GSE-One is in Full mode (NG, board d56b, 2026-12-09: step 0 with its preconditions; « retard=etape0 »: a learner who
did not finish Practice 22 is sent back to it). The kit update is on the slide « Update the Kit and GSE-One »."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import KIT, PROJECT
from blocks.bck_project_day5_path import CARD_PRACTICE, START_PRACTICE, UPDATE_SLIDE


class BlockStyles:
    """Resume styles."""
    heading = s.project.titles.heading
    label = Style.create(s.project.titles.label + s.center_txt, "resume_project_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "resume_project_foot")
bs = BlockStyles

_OPEN_NEW = f"cd {PROJECT} && opencode"
_OPEN_OWN = f'{KIT}/tutor add "$PWD" && opencode'
_RESUME = "/gse-resume"

_NOTES = [
    ("Trainer action", "Learners do it — about 5 minutes. Walk around: everyone should see their own mini-project "
     "in Full mode, not CalcApp. A learner without Full mode goes back to Practice 22, steps 1 to 3 (day 4 slides), "
     "then comes back here."),
    ("Command — cd ~/ai4se/miniproject && opencode", "Goes into the folder of the mini-project (created in "
     "Practice 21) and starts the coding agent there: it reads this project's AGENTS.md and .gse/ folder."),
    ("Command — tutor add \"$PWD\" && opencode", "For a project the learner already had, outside ~/ai4se: after "
     "going into its folder, adds this folder ($PWD = the current folder) to the list the tutor window may read, "
     "then starts opencode. Once is enough; running it again does no harm."),
    ("Command — /gse-resume", "Typed in opencode. Reloads the checkpoint saved by /gse-pause on day 4, checks the "
     "branches and worktrees, and says where the work stopped and what comes next. It changes nothing in the code."),
    ("Full mode", "The complete GSE-One cycle chosen on day 4 (Practice 22), as on CalcApp: collect, assess, plan, "
     "requirements, design if needed, tests, production, review, fix if needed, delivery, capitalisation."),
    ("Source", "GSE-One spec §3.1 (/gse:resume, /gse:pause); ai4se-kit tutor (add)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Back to Your Project", tag=t.div, toc_lvl="+1",
                             label="Back to your project")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Back to Your Project", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(75):  # tuned by measure (bottom <= 1000 px)
            who("everyone.")
            before([
                ("The kit and GSE-One are updated, and you are in a terminal.", UPDATE_SLIDE + "."),
                ("Your project card « docs/project.md » exists.", CARD_PRACTICE + "."),
            ])
            step("1. In the terminal, open your project in opencode — the box of your project:")
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                with g.cell():
                    st_write(bs.label, "Your mini-project of day 4", tag=t.div)
                    code(_OPEN_NEW, zoom=115, language="bash")
                with g.cell():
                    st_write(bs.label, "A project you already had: go to its folder, then", tag=t.div)
                    code(_OPEN_OWN, zoom=115, language="bash")
            step("2. In opencode, type:")
            code(_RESUME, language="bash")
            step("3. Read the answer: it must say « Full mode ».")
            st_write(bs.foot, f"It does not say « Full mode »? {START_PRACTICE}, then come back here. "
                     "It says « Full mode »: next slide, « Invite Your Trainer ».", tag=t.div)
