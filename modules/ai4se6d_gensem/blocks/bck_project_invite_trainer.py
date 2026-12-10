"""Slide — Day 5, after « Back to Your Project »: create the label gse-advisor in the mini-project's GitHub repository
and invite the trainer as a collaborator, so that the trainer's advice reaches /gse-plan (NG, 2026-12-10: no slide
asked it for the mini-project; only CalcApp's repository had it, on « Push Your CalcApp », day 3).
On a public repository anyone can open an issue, but only a collaborator can put a label on it (GitHub)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who


class BlockStyles:
    """Invite trainer styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "invite_trainer_foot")
bs = BlockStyles

TRAINER = "nicolasguelfi"  # the trainer's GitHub account (as on « Push Your CalcApp », day 3)
LABEL = "gse-advisor"
_LABEL_CMD = f"gh label create {LABEL} --color 5319E7 --force"
_INVITE_PROMPT = (f'Let my trainer advise me on GitHub. In the GitHub repository of this project, run "{_LABEL_CMD}", '
                  f'then invite "{TRAINER}" as a collaborator with "gh api -X PUT '
                  f'repos/OWNER/NAME/collaborators/{TRAINER}" (OWNER/NAME = this repository). '
                  "Show me what each command printed.")
_INVITE_MANUAL = ("r=$(gh repo view --json nameWithOwner -q .nameWithOwner)\n"
                  f"{_LABEL_CMD}\n"
                  f'gh api -X PUT "repos/$r/collaborators/{TRAINER}"')

_NOTES = [
    ("Trainer action", "Learners do it — once per project, about 2 minutes. Then accept each invitation (GitHub "
     "e-mail, or github.com/notifications): until it is accepted, your issues cannot carry the label."),
    ("Why", "/gse-plan shows only the open issues labelled gse-advisor. On a public repository anyone can open an "
     "issue, but only a collaborator can put a label on it: the label must exist and the trainer must be a "
     "collaborator. Day 3 did it for CalcApp, not for the mini-project."),
    ("Command — gh label create gse-advisor --color 5319E7 --force", "Creates the label in the repository of the "
     "current folder; --force: no error when it already exists."),
    ("Command — gh api -X PUT \"repos/$r/collaborators/nicolasguelfi\"", "Asks GitHub to invite the trainer's account "
     "as a collaborator. $r = owner/name of this repository (first line of the manual variant). Running it again "
     "sends the invitation again: no harm."),
    ("« Repository owner cannot be a collaborator »", "The project belongs to the trainer's account: nothing to do."),
    ("Source", "GSE-One spec §12.3 (external advisor tickets); gse-one/src/activities/plan.md Step 0.4."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Invite Your Trainer", tag=t.div, toc_lvl="+1", label="Invite your trainer")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Invite Your Trainer", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(78):  # tuned by measure (bottom <= 1000 px)
            who("everyone, once per project.")
            before([("You are in opencode, in your project, and « /gse-resume » said « Full mode ».",
                     "Slide « Back to Your Project ».")])
            step("1. Let your trainer advise you on GitHub — type:")
            code(_INVITE_PROMPT, zoom=135)
            step("2. Read the answer: the label « gse-advisor » exists and the invitation is sent.")
            manual([("say", "Step 1 in a second terminal, in your project's folder:"), ("code", _INVITE_MANUAL)],
                   title="Manual variant of step 1 — in a terminal", zoom=95)
            st_write(bs.foot, "Then: next slide.", tag=t.div)
