"""Slide — /gse-plan: sprint planning at any level, any time (checked against gse-one-spec.md P5, §12.3 and
gse-one/src/activities/plan.md v0.93.5; advisor tickets explained in full on day 4, bck_project_advisor — NG, 2026-12-01)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t3cp_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t3cp_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t3cp_acc")
    table_hdr = s.project.titles.table_header
    table_txt = s.project.titles.table_cell
    table_lbl = s.project.titles.table_label
    advisor_box = Style.create(
        Style("background-color: rgba(243, 156, 18, 0.16); border: 3px solid #F39C12; border-radius: 14px; "
              "padding: 1.2vh 1.2vw; box-sizing: border-box;", "t3cp_adv_box_css"), "t3cp_adv_box")
    advisor_title = Style.create(s.Large + s.bold + s.center_txt + Style("color: #FFE2B0;", "t3cp_adv_t_fg"),
                                 "t3cp_adv_title")
    advisor_txt = Style.create(s.Large + s.center_txt + Style("color: #FFE2B0; hyphens: none;", "t3cp_adv_fg"),
                               "t3cp_adv_txt")
    cmd = Style.create(s.Large + s.text.fonts.font_monospace + s.project.colors.accent, "t3cp_cmd")
bs = BlockStyles

_LEVELS = [
    ("Project", "Backlog: goals, ordered work", "Gate"),
    ("Sprint", "Tasks + complexity budget", "Gate"),
    ("Task", "How to build one task", "Inform"),
    ("Micro", "Step order inside one command", "Auto"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. Read the 4 levels, then the plan line; learners run "
     "/gse-plan (or let /gse-go chain to it) in the exercise « Plan the Sprint with GSE-One », right after this "
     "slide. The advisor line is only announced today: no advice on CalcApp."),
    ("Command — /gse-plan", "Opens or adjusts a sprint. Without an option it plans a new sprint when none is open "
     "(--strategic: picks tasks from the backlog pool, may create new ones, writes .gse/plan.yaml, creates the "
     "sprint branch and names each task's branch, created later by /gse-produce), otherwise it re-plans the "
     "current one (--tactical: reorders, adjusts the scope, refines the plan)."),
    ("4 levels", "Project = the project backlog: goals in docs/intent.md, ordered work in .gse/backlog.yaml (GSE-One plans one sprint at a time, never a sequence of sprints); Sprint = what is delivered this sprint and its budget; "
     "Task = how one task is built; Micro = the order of the small steps inside one command. Planning is not a "
     "phase: it can happen at any level, at any time (GSE-One principle P5, « Planning at every level »)."),
    ("Approval — Gate, Inform, Auto", "Reminder of this morning's decision tiers. Gate = the agent shows the "
     "options and waits for you; Inform = it decides and tells you why in one line; Auto = it decides and only logs "
     "it. Sprint creation is a Gate; later updates of the sprint plan are automatic."),
    ("Project backlog", "The goals of the project (docs/intent.md) and the work to do, in order (.gse/backlog.yaml). The next sprint is chosen from it at /gse-plan --strategic, calibrated by the pace of the previous sprint."),
    ("Complexity budget", "Reminder of the previous slide: each task costs complexity points; the sprint has a "
     "maximum (GSE-One principle P10). Warning at 80%, Gate at 100%."),
    ("The plan line — one living file", "The sprint plan is not a separate document to maintain by hand: it is "
     "the backlog tasks chosen for this sprint plus where the work stands (which command is active, what is "
     "pending, budget used), in .gse/plan.yaml. The agent updates it after every command."),
    ("What the agent watches", "Non-blocking alerts (Inform): budget pressure (more than 80% used with tasks "
     "left), scope drift (more than half of the planned tasks changed), velocity risk (at the current pace the "
     "sprint may not be finished). It proposes to re-plan when a task costs more than twice its estimate, a new dependency or a "
     "wrong assumption appears, the budget is at risk, or you change priorities."),
    ("Planning debt", "If you say « just do it » and skip planning, the agent records a planning-debt item in the "
     "backlog; it comes back at the end-of-sprint lessons (/gse-compound)."),
    ("Advisor tickets", "Advice the trainer leaves as GitHub issues labelled gse-advisor on the learner's "
     "repository (an issue = a ticket in the Issues tab). When a sprint opens, /gse-plan asks one grouped "
     "question: accept into the sprint, keep for later (in the pool), or decline with a reason; the decision is "
     "recorded (DEC-…) and written on the issue. Used on the mini-project only, which runs in short sprints: "
     "advice is read each time a sprint opens. Explained in full on day 4, "
     "slide « Your Trainer as Advisor »."),
    ("Source", "GSE-One spec P5 (planning levels, re-planning triggers, planning debt), P10 (complexity budget), "
     "§12.3 (external advisor tickets); gse-one/src/activities/plan.md (Step 0.4) and the orchestrator's plan "
     "coherence checks; planning-at-every-level.md, v0.93.6."),
]


def build():
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(90):
                    st_write(bs.heading, "/gse-plan — Plan at Every Level", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — /gse-plan — Plan at Every Level", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(86):  # content, tuned by measure (bottom <= 1000 px)
            row_grid("30% 40% 30%", header=[(bs.table_hdr, h) for h in ("Level", "Scope", "Approval")],
                     rows=[[(bs.table_lbl, level), (bs.table_txt, scope), (bs.table_txt, approval)]
                           for level, scope, approval in _LEVELS])

            st_space("v", "2vh")
            st_write(bs.accent, "The sprint plan = the backlog tasks of this sprint + where the work stands, "
                     "kept up to date by the agent.")
            st_space("v", "1.5vh")
            with st_grid(cols="5% 90% 5%", cell_styles=[s.none, bs.advisor_box, s.none]) as g:
                with g.cell():
                    pass
                with g.cell():  # framed (NG, 2026-12-02): gse-advisor is a GitHub label, not a command or an agent
                    st_write(bs.advisor_title, "Advisor tickets", tag=t.div)
                    st_write(bs.advisor_txt, "When a sprint opens, ", (bs.cmd, "/gse-plan"), " shows the GitHub issues "
                             "your trainer labelled ", (bs.cmd, "gse-advisor"), " on your repository. For each one, "
                             "you decide: accept it, keep it for later, or decline it with a reason.", tag=t.div)
                with g.cell():
                    pass
