"""Slide — The printed orientation page: front "where am I?", back "when the agent drifts" (P12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Orientation page styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    item = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "orientation_cmd")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "orientation_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "orientation_foot")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — hand out the printed page now (one per learner, front and back). Walk "
     "through the front in one minute; the back is for this afternoon, when the agent drifts. Nothing to type now."),
    ("Activities, from plan to capitalisation", "The GSE-One lifecycle of a sprint (a short iteration of work): "
     "plan, requirements, design, tests, production, review, fix, delivery, then capitalisation — the lessons "
     "written down for the next sprint."),
    ("Command — /gse-status", "Shows where the project stands: current sprint, current activity, what is written, "
     "what waits for review, the health score, the open branches. Changes nothing: safe to type whenever you are "
     "lost."),
    ("Full mode for both", "Full mode: the whole lifecycle with design, review and capitalisation — CalcApp, then "
     "the mini-project in short sprints. Lightweight mode (plan, requirements, production, delivery) exists for small "
     "projects; in this course we keep one cycle."),
    ("One command form in opencode", "In opencode every GSE-One command is typed /gse-… (for example /gse-go). Other "
     "agents use another form (/gse:go); ignore it in this course."),
    ("Agent drifts", "The agent goes beyond what was asked, loops on the same error, or changes things you did not "
     "plan. Stop it before it goes further."),
    ("Stop and discuss: ask why", "Interrupt the agent (Esc in opencode) and ask it to explain what it is doing "
     "and why, before letting it continue."),
    ("Refuse the change", "At a Gate choose another option or Discuss; outside a Gate say no and explain what you "
     "want instead. Every merge is a Gate: nothing reaches main without your validation."),
    ("Command — /gse-pause, then /gse-resume", "/gse-pause commits the work in progress and saves a checkpoint "
     "(sprint state, pending tasks, decisions). /gse-resume reloads it, checks the branches and tells you where the "
     "work stopped — use the pair to restart a session cleanly."),
    ("Safety tag gse-backup/…", "Before a risky operation (a merge, deleting a branch) GSE-One sets a git tag named "
     "gse-backup/ followed by the sprint and the operation; it is kept 30 days. To go back to it, ask the agent "
     "or the trainer."),
    ("Where it lives", "The same text is in the kit: ~/ai4se/ai4se-kit/syllabus/orientation.md."),
    ("Source", "GSE-One spec §3.1 (status, pause, resume), §10.6 (safety tags), §13.2 (modes)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(99):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Orientation Page", tag=t.div, toc_lvl="+1", label="Orientation page")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Orientation Page", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(460px, 1fr))", gap="24px", cell_styles=bs.card) as g:
                with g.cell():
                    st_write(bs.label, "Front — where am I?", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.item, "The activities, in order, from plan to capitalisation")
                        with l.item(): st_write(bs.item, "Lost? ", (bs.cmd, "/gse-status"))
                        with l.item(): st_write(bs.item, "A sprint ends after delivery, then capitalisation")
                        with l.item(): st_write(bs.item, "CalcApp and your mini-project in Full mode")
                        with l.item(): st_write(bs.item, "One command form in opencode: ", (bs.cmd, "/gse-…"))
                with g.cell():
                    st_write(bs.label, "Back — when the agent drifts", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.ordered) as l:
                        with l.item(): st_write(bs.item, "Stop and discuss: ask why")
                        with l.item(): st_write(bs.item, (bs.cmd, "/gse-status"), ": where are we?")
                        with l.item(): st_write(bs.item, "Refuse the change")
                        with l.item(): st_write(bs.item, (bs.cmd, "/gse-pause"), ", then ", (bs.cmd, "/gse-resume"))
                        with l.item(): st_write(bs.item, "Go back to a safety tag ", (bs.cmd, "gse-backup/…"))
                        with l.item(): st_write(bs.item, "Call the trainer")
            st_write(bs.foot, "Printed and handed out now. Also in your kit: syllabus/orientation.md.", tag=t.div)
