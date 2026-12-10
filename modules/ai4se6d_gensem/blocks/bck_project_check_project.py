"""Slide — Day 5, after « Invite Your Trainer »: a deterministic check of the project — git, GitHub remote and
visibility, .env ignored, card and .gse/ committed, label and trainer, everything pushed — with « tutor check » from
the kit (NG, 2026-12-10: « pour qu'ils puissent de façon déterministe vérifier leur config du mini projet et git et
github remote »). The command is the kit's (ai4se-kit d278218, written by ss2-ul-gse); it changes nothing."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who
from blocks.bck_project_stack_start import KIT

CHECK_TITLE = "Check Your Project"
CHECK = f"{KIT}/tutor check"
_CHECK_PROMPT = f'Run "{CHECK}" in this project and show me what it printed. Change nothing.'


class BlockStyles:
    """Check project styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "check_project_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — about 2 minutes, then the fixes. Walk around: every line must say OK before "
     "the card check. Typical TO DO: the card or .gse/ never committed, a branch not pushed, the trainer not invited."),
    ("Command — tutor check", "From the kit (updated at the start of the day). Read-only: it changes nothing, locally "
     "or on GitHub. One line per check, in this order: git repository; at least one commit; origin on GitHub; "
     "repository public; .gitignore lists .env; .env not tracked; docs/project.md committed; GSE-One started "
     "(.gse/config.yaml); .gse/ committed; label gse-advisor; trainer collaborator or invited; every branch pushed."),
    ("OK / TO DO / LATER / INFO", "OK: fine. TO DO: missing, with its exact fix command. LATER: depends on a line "
     "above, checked once that one is OK. INFO: uncommitted files, never blocking. Last line: « All OK. » or "
     "« n to do »."),
    ("The trainer invited", "« OK trainer invited » is enough for the learner: you accept the invitation on GitHub."),
    ("Source", "ai4se-kit tutor (check), d278218; syllabus/recovery.md « Your project: something is missing »."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, CHECK_TITLE, tag=t.div, toc_lvl="+1", label="Check your project")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {CHECK_TITLE}", entries=_NOTES, position="left",
                                     width="55vw")
        with st_zoom(76):  # tuned by measure (bottom <= 1000 px)
            who("everyone; run it again whenever something looks wrong.")
            before([("You are in opencode, in your project, and your trainer is invited.",
                     "Slide « Invite Your Trainer ».")])
            step("1. Check git, GitHub and your project — type:")
            code(_CHECK_PROMPT, zoom=125)
            step("2. Read each line. « OK »: fine. « TO DO »: run the fix it gives, then step 1 again.")
            step("3. Go on when the last line says « All OK. ». A « LATER » line is checked once the lines above "
                 "it are OK.")
            manual([("say", "Step 1 in a second terminal, in your project's folder:"), ("code", CHECK)],
                   title="Manual variant of step 1 — in a terminal", zoom=90)
            st_write(bs.foot, "Then: next slide.", tag=t.div)
