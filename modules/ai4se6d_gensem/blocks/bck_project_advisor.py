"""Slide — Your trainer as advisor: how advice reaches the mini-project (NG, planche j34j « explain=A », 2026-12-01).

Facts: GSE-One spec §12.3 (« External advisor tickets ») and gse-one/src/activities/plan.md Step 0.4 (v0.93.5);
ai4se-kit/trainer/ADVISOR-MANUAL.md. Short sprints on the mini-project: the advice is read when
each new sprint opens (short sprints of about 3 points, often 4 to 8 per project, NG 2026-12-01)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Advisor slide styles."""
    heading = s.project.titles.heading
    num = Style.create(s.project.titles.table_label + s.center_txt, "advisor_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "advisor_title")
    body = s.project.titles.body
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "advisor_cmd")
    foot = Style.create(s.project.titles.body_accent + s.center_txt, "advisor_foot")
bs = BlockStyles

ROWS = [
    ("You push", ["The trainer sees only what is on GitHub: push every evening."]),
    ("The trainer reads", ["Your plan, requirements, decisions and code — read-only, never a change in your files."]),
    ("Advice as an issue", ["A GitHub issue labelled ", (bs.cmd, "gse-advisor"), " on your repository."]),
    ("You decide", [(bs.cmd, "/gse-plan"), " opens each sprint with one question: accept, keep for later, or "
                    "decline with a reason."]),
    ("GSE-One answers", ["Your decision is recorded and written on the issue; accepted advice closes when you "
                         "deliver it."]),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Say when you will read their projects: tonight (after "
     "the card), during the sprints, and tomorrow evening. Insist on « you decide »: an advice is not an order, a "
     "reasoned refusal is a good answer — the same principle as at every Gate."),
    ("Advisor", "An external expert — here the trainer, at work a mentor or an architect — who follows a project from "
     "outside: reads it, advises, never writes in it."),
    ("Push", "Send your commits to GitHub (git push). What is only on your laptop is invisible to the trainer."),
    ("Read-only", "The trainer clones your repository into a private folder to read it, and a tool summarises every "
     "project on one page (plan, requirements, decisions, deployment); nothing is ever written back. A private "
     "repository is public; the learner invites nicolasguelfi as a collaborator and creates the label gse-advisor on "
     "day 5 (slide « Invite Your Trainer », the same block as CalcApp): only a collaborator can label an issue."),
    ("Issue", "A ticket on GitHub (Issues tab of the repository): a title, a text, a discussion. The label gse-advisor "
     "tells GSE-One it is advice from an advisor."),
    ("Command — /gse-plan", "Opens a sprint. Its first step lists the open gse-advisor issues not yet handled and asks "
     "one grouped question: Accept into this sprint (it becomes a task, counted in the budget), Keep in the pool "
     "(the backlog, for later), Decline (a one-line reason is required). The agent may recommend; you decide, even "
     "in the most autonomous profile."),
    ("When advice is read", "Only when a sprint opens, never in the middle of one, so it does not break the work in "
     "progress. Your mini-project runs in short sprints (about 3 points, one to two hours): advice is read at the "
     "next sprint, usually within the hour; advice left tonight is read tomorrow at 09:45."),
    ("Recorded and answered", "Each decision becomes a DEC- entry in the decision journal, and GSE-One comments on the "
     "issue; a declined issue is closed at once, an accepted one when /gse-deliver delivers its task."),
    ("Source", "GSE-One spec §12.3 « External advisor tickets »; plan.md Step 0.4; ai4se-kit trainer/ADVISOR-MANUAL.md."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(84):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Trainer as Advisor", tag=t.div, toc_lvl="+1",
                             label="Your trainer as advisor")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Trainer as Advisor", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "3vh")
            row_grid("6% 24% 70%",
                     rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                           for i, (title, desc) in enumerate(ROWS, 1)])
            st_space("v", "3vh")
            st_write(bs.foot, "The advisor advises; you decide.", tag=t.div)
