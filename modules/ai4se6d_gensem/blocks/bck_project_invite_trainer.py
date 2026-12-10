"""Slide — Day 5, right after « Check Your Project »: invite the trainer to the mini-project's GitHub repository, with
the same block as « Push Your CalcApp » (day 3): label gse-advisor, then the trainer as collaborator; the trainer
receives an e-mail (NG, 2026-12-10: « il doit y avoir une commande et une instruction simple, précise […] nous
l'avons déjà fait pour CalcApp »; « uniquement l'approche P1 dans les slides »). Written out in this slide, no shared
layout helper (NG: « tu aurais juste dû appliquer le template manuellement dans chaque slide »)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from blocks.bck_project_check_project import CHECK, CHECK_TITLE

INVITE_TITLE = "Invite Your Trainer"
TRAINER = "nicolasguelfi"
INVITE = ("# in your project's folder (step 2 of « Check Your Project »)\n"
          "r=$(gh repo view --json nameWithOwner -q .nameWithOwner)\n"
          "gh label create gse-advisor --color 5319E7 --force\n"
          "# invites the trainer\n"  # own line: macOS zsh passes an end-of-line comment on to the command
          f'gh api -X PUT "repos/$r/collaborators/{TRAINER}"')


class BlockStyles:
    """Invite trainer styles."""
    heading = s.project.titles.heading
    who = Style.create(s.project.titles.body + s.project.colors.accent, "invite_trainer_who")
    who_label = Style.create(s.bold, "invite_trainer_who_label")
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "invite_trainer_step")
    body = s.project.titles.body
    not_yet = Style.create(s.bold + s.italic + s.project.colors.highlight, "invite_trainer_not_yet")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "invite_trainer_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — once, on day 5, about 1 minute. You receive one e-mail per learner: accept "
     "each invitation (the e-mail, or github.com/notifications). Until you accept, your issues cannot carry the "
     "label gse-advisor."),
    ("Same as CalcApp", "The same three lines as « Push Your CalcApp » (day 3): the repository name, the label "
     "gse-advisor, the invitation of nicolasguelfi as collaborator."),
    ("Why", "/gse-plan shows only the issues labelled gse-advisor, and on a public repository only a collaborator can "
     "put a label on an issue."),
    ("Command — gh api -X PUT \"repos/$r/collaborators/nicolasguelfi\"", "Asks GitHub to invite the trainer. Run "
     "again: the invitation is sent again, no harm. « Repository owner cannot be a collaborator »: the project "
     "belongs to the trainer's account, nothing to do."),
    ("One-line equivalent", "The kit also has ~/ai4se/ai4se-kit/tutor invite, which does the same; the slides show "
     "the three lines, as for CalcApp."),
    ("Source", "GSE-One spec §12.3 (external advisor tickets); « Push Your CalcApp » (day 3)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, INVITE_TITLE, tag=t.div, toc_lvl="+1", label="Invite your trainer")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {INVITE_TITLE}", entries=_NOTES, position="left",
                                     width="55vw")
        with st_zoom(81):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.who, (bs.who_label, "For: "), "everyone, once, on day 5.", tag=t.div)
            st_write(bs.step, "0. Before you start, check:", tag=t.div)
            st_write(bs.body, "• You are in the terminal, in your project's folder, and « tutor check » says « OK » "
                     "on every line except « label gse-advisor » and « trainer ».", (bs.not_yet, "  Not yet? "),
                     f"Slide « {CHECK_TITLE} ».", tag=t.div)
            st_write(bs.step, "1. Invite your trainer to your repository — your trainer receives an e-mail:",
                     tag=t.div)
            with st_zoom(140):
                st_code(s.none, code=INVITE, language="bash", line_numbers=False)
            st_write(bs.step, "2. Check again — the last line must say « All OK. »:", tag=t.div)
            with st_zoom(140):
                st_code(s.none, code=CHECK, language="bash", line_numbers=False)
            st_space("v", "2vh")
            st_write(bs.foot, "« trainer invited » is OK: your trainer accepts it. Then: next slide.", tag=t.div)
