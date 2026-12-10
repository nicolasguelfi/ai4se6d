"""Slide — the daily gate of the mini-project (days 5 and 6): update the kit, then « tutor check » in the project
folder until « All OK. ». The check repairs the project in a fixed order — git, GitHub, .env, card, GSE-One at the
course version (tutor gse), .gse/, label and trainer, pushed — so no later command fails on a missing repository
(NG, 2026-12-10: « une solution propre, pérenne et maintenable même si c'est un hot fix pendant la formation »).
Single source of the checks: ai4se-kit tutor check (ss2-ul-gse). Terminal only, on purpose: opencode is started on
« Back to Your Project », once GSE-One is at the course version; a prompt would run the fixes in an opencode session
that must be restarted after « tutor gse »."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import KIT, PROJECT

CHECK_TITLE = "Check Your Project"
UPDATE = f"{KIT}/tutor update"
CHECK = f"{KIT}/tutor check"
CHECK_NEW = f"cd {PROJECT} && {CHECK}"
CHECK_OWN = CHECK  # run in the folder of a project the learner already had


class BlockStyles:
    """Check project styles."""
    heading = s.project.titles.heading
    label = Style.create(s.project.titles.label + s.center_txt, "check_project_label")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — first thing of day 5 and of day 6, in a terminal, opencode closed. About 2 "
     "minutes, plus the fixes. Walk around: nobody opens opencode before « All OK. »."),
    ("Command — tutor update", "Downloads the latest course kit (sheets, tutor pages, the two stacks, the course "
     "version of GSE-One). Harmless when already up to date."),
    ("Command — tutor check", "Read-only: it changes nothing, locally or on GitHub. One line per check, in this "
     "order: git repository; at least one commit; tutor window can read the folder; origin on GitHub; repository "
     "public; .gitignore lists .env; .env not tracked; docs/project.md committed; GSE-One started; GSE-One at the "
     "course version; .gse/ committed; label gse-advisor; trainer collaborator or invited; every branch pushed."),
    ("OK / TO DO / LATER / INFO", "OK: fine. TO DO: missing, with its exact fix command. LATER: depends on a line "
     "above, checked once that one is OK. INFO: uncommitted files, never blocking. Last line: « All OK. » or "
     "« n to do »."),
    ("GSE-One version", "Its fix is « tutor gse »: it installs the version pinned by the kit and commits only the "
     "GSE-One files. It comes after the git lines, so it never runs in a folder that is not a repository."),
    ("Label and trainer", "/gse-plan shows only the issues labelled gse-advisor, and on a public repository only a "
     "collaborator can put a label on an issue: the check asks for both. Accept each invitation on GitHub "
     "(e-mail or github.com/notifications); « trainer invited » is already OK for the learner."),
    ("GSE-One not started", "No .gse/config.yaml: the learner did not finish day 4, Practice 22. Its fix names "
     "/gse-go (or /gse-go --adopt for a project the learner already had); then run the check again."),
    ("Source", "ai4se-kit tutor (update, check, gse); syllabus/recovery.md « Your project: something is missing »."),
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
            who("everyone, first thing of day 5 and of day 6.")
            before([("You are in a terminal; opencode is not open.",
                     "In opencode, type /exit: you are back in the terminal.")])
            step("1. Update the kit:")
            code(UPDATE, language="bash")
            step("2. Check your project — the box of your project:")
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                with g.cell():
                    st_write(bs.label, "Your mini-project", tag=t.div)
                    code(CHECK_NEW, zoom=110, language="bash")
                with g.cell():
                    st_write(bs.label, "A project you already had: go to its folder, then", tag=t.div)
                    code(CHECK_OWN, zoom=110, language="bash")
            step("3. « TO DO »: run the fix it gives, then step 2 again. A « LATER » line is checked once the lines "
                 "above it are OK.")
            step("4. The last line says « All OK. »: next slide.")
