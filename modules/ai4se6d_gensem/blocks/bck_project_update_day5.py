"""Slide — Day 5, start of the session: update the kit and install the course version of GSE-One in each project
folder, in one block (NG, board d56a, 2026-12-09: « une slide en début de session jour 5 avec la commande en un bloc
pour mettre à jour / installer le kit et celle pour GSE dans chaque dossier de projet »).

`tutor gse` (kit b32f4df, ss2-ul-gse): installs into the current project the GSE-One version pinned by the kit
(GSE_TAG of setup-learner.sh, the single pin), commits only .opencode, AGENTS.md, opencode.json and .gse/registry,
and says « already at … » when nothing changes. No version is written on this slide: a new GSE-One release only
changes the kit's pin. Paths come from bck_project_stack_start (single source)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import KIT, PROJECT

CALCAPP = "~/ai4se/calcapp"
# every project folder that receives the course version of GSE-One, in this order
PROJECTS = [CALCAPP, PROJECT]


class BlockStyles:
    """Day-5 update styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "upd5_step")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "upd5_foot")
bs = BlockStyles

_CMD = "\n".join([f"{KIT}/tutor update"] + [f"cd {p} && {KIT}/tutor gse" for p in PROJECTS])
_OPEN = f"cd {PROJECT} && opencode"
_UPDATE_OPEN = f"cd {CALCAPP} && opencode"  # CalcApp exists for everyone since day 2; the mini-project may not (d56b)
_PROMPT = (f'Run "{KIT}/tutor update". Then run "{KIT}/tutor gse" in each of these folders: '
           + ", ".join(f'"{p}"' for p in PROJECTS) + ". Show me what each command printed.")

_NOTES = [
    ("Trainer action", "Learners do it — first thing of the day, in a terminal, about 3 minutes. Walk around: each "
     "project says « GSE-One already at … » or shows the commit « chore: GSE-One … »."),
    ("Command — tutor update", "Downloads the latest course kit (git pull): sheets, tutor pages, the two course "
     "stacks and the course version of GSE-One (GSE_TAG in setup-learner.sh)."),
    ("Command — tutor gse", "Run at the root of a project. Installs the GSE-One version pinned by the kit for "
     "opencode, refreshes the tutor's reading copy, and commits only the GSE-One files (.opencode, AGENTS.md, "
     "opencode.json, .gse/registry): the learner's own work is not touched. Already at that version: nothing to "
     "do. It refuses a folder that is not the root of a git repository."),
    ("opencode", "opencode reads the GSE-One files when it starts: that is why step 3 ends with /exit; the slide "
     "« Back to Your Project » starts it again after the theory. Opencode first: the prompt makes the agent run the "
     "same commands as the manual variant."),
    ("Both projects", "CalcApp (days 3-4) and the mini-project (days 4-6) get the same version, so the commands "
     "learned on CalcApp behave the same on the mini-project."),
    ("No mini-project folder", "A learner absent on day 4 has no ~/ai4se/miniproject: tutor gse says the folder is "
     "missing, which is expected. Practice 22 (slide « Your Path to the First Sprint », step 0) installs GSE-One "
     "there. opencode is started in CalcApp for that reason: that folder exists for everyone."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Update the Kit and GSE-One", tag=t.div, toc_lvl="+1",
                             label="Update kit and GSE-One")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Update the Kit and GSE-One", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(80):  # tuned by measure (bottom <= 1000 px)
            who("everyone.")
            before([("You are in a terminal; opencode is not open yet.",
                     "In opencode, type /exit: you are back in the terminal.")])
            step("1. Start opencode in CalcApp:")
            code(_UPDATE_OPEN, language="bash")
            step("2. In opencode, type:")
            code(_PROMPT)
            step("3. Each project says « already at … » or shows a commit « chore: GSE-One … »; a folder you do not "
                 "have yet is reported missing (slide « Your Path to the First Sprint » says what to do). Then type "
                 "/exit: opencode reads GSE-One again at its next start.")
            st_space("v", "2vh")
            st_write(bs.foot, "Prefer the terminal? The next slide gives the whole manual path.", tag=t.div)
