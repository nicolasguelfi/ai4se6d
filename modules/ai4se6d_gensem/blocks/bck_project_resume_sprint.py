"""Slide — Day 6, first step of the morning session: reopen the mini-project (after « Check Your Project »), /gse-resume, then open
the next sprint (NG, j34g « d56=A »). Opencode first with the manual variant (NG, 2026-12-09); who and step 0 (NG,
board d56b, 2026-12-09)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who
from blocks.bck_project_stack_start import PROJECT
from blocks.bck_project_check_project import CHECK_TITLE
from blocks.bck_project_sprint_rule import _SPRINT


class BlockStyles:
    """Resume styles."""
    heading = s.project.titles.heading
    label = Style.create(s.project.titles.label + s.center_txt, "resume_sprint_label")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "resume_sprint_foot")
bs = BlockStyles

_OPEN_NEW = f"cd {PROJECT} && opencode"
_OPEN_OWN = "opencode"  # in its folder; the kit update and « tutor add » are on « Check Your Project » (NG, 2026-12-10)
_RESUME = "/gse-resume"

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, about 10 minutes; they read what /gse-resume says, "
     "then /gse-plan --strategic opens the next sprint with your gse-advisor tickets of last night. Walk around: everyone sees their "
     "own project, not CalcApp, and decides each ticket with the 3-question grid."),
    ("Before this slide", "« Check Your Project » (the daily gate): tutor update, then tutor check in the project "
     "until « All OK. » — git, GitHub, GSE-One at the course version, label and trainer, everything pushed."),
    ("Command — opencode", "Starts the coding agent in this folder: it reads this project's AGENTS.md and .gse/ "
     "folder, not CalcApp's."),
    ("Command — /gse-resume", "Typed in opencode. Reloads the checkpoint saved by /gse-pause yesterday evening "
     "(sprint, task in progress, decisions), checks the branches and worktrees, and says where the work stopped "
     "and what to do next. It changes nothing in the code."),
    ("Command — /gse-plan --strategic", "Opens the next sprint (--strategic makes sure a new sprint is opened after "
     "yesterday's delivery). First the advisor tickets (GitHub issues labelled gse-advisor) in one grouped question: "
     "accept into the sprint, keep in the pool, decline with a reason; then the unfinished tasks of the last sprint "
     "(include, return to the pool, discard); then 3 complexity points. The last sprint before the closure "
     "holds the empty-shell hunt and the README."),
    ("Expected answer", "/gse-resume says which sprint was delivered and where the work stopped; /gse-plan lists the "
     "trainer's advice. No /gse-pause yesterday evening? /gse-status still shows the state of the project."),
    ("Source", "GSE-One spec §3.1 (/gse:resume, /gse:pause, /gse:status); ai4se-kit tutor (update, check)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Back to Your Project: Next Sprint", tag=t.div, toc_lvl="+1",
                             label="Day 6 — resume, then open the next sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Back to Your Project: Next Sprint", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(67):  # tuned by measure (bottom <= 1000 px)
            who("everyone.")
            before([("You are in a terminal, and « tutor check » says « All OK. » in your project today.",
                     f"Slide « {CHECK_TITLE} »."),
                    ("Your project has had at least its first sprint.",
                     "Day 5, slide « Your Path to the First Sprint », then come back here.")])
            step("1. In the terminal, open your project in opencode — the box of your project:")
            with st_grid(cols="1fr 1fr", gap="24px") as g:
                with g.cell():
                    st_write(bs.label, "Your mini-project", tag=t.div)
                    code(_OPEN_NEW, zoom=115, language="bash")
                with g.cell():
                    st_write(bs.label, "A project you already had: in its folder", tag=t.div)
                    code(_OPEN_OWN, zoom=115, language="bash")
            step("2. In opencode, type one line at a time — the second line opens your next sprint:")
            code(f"{_RESUME}\n{_SPRINT}", language="bash")
            st_write(bs.foot, "/gse-plan shows your trainer's advice first, then the unfinished tasks of yesterday.", tag=t.div)
