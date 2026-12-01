"""Slide — Day 5 debrief at 16:30: the milestone and the deployment (cycle 16) (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 5 debrief styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    item = s.project.titles.table_cell
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "day5_debrief_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "day5_debrief_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 16:40, laptops closed. Ask the six questions, two or three answers each, "
     "from different learners. The message: cutting scope and reading logs are skills, not failures."),
    ("How many sprints did you deliver?", "Each sprint ends with /gse-deliver (« Deliver partial » for an "
     "unfinished task, which comes back in the next sprint). Expected: two to four today, the last one at 16:15. "
     "List who delivered none; they deliver first thing tomorrow, before /gse-plan."),
    ("Advice accepted, kept or declined", "The advisor tickets read by /gse-plan this morning. Expected answers: one "
     "accepted (and why it was worth the points), one kept for later, sometimes one declined with a reason — a "
     "reasoned refusal is a good answer. Tonight you read the projects again and leave the advice for tomorrow's "
     "first sprint."),
    ("Backlog", "The list of work for later (/gse-backlog). Features moved out of a sprint to deliver it on time "
     "are the sign of a realistic plan."),
    ("Gate", "A decision GSE-One asks the user to take (accept, change, discuss). Expected answers: a task split or "
     "removed at the plan Gate, a requirement reworded at the requirements Gate — with the reason."),
    ("What got stuck?", "Typical causes: the repository not pushed (the server builds what is on GitHub), DEPLOY_USER "
     "not set in .env, a failing test that stops the build, a 503 page while the container starts."),
    ("Build log or runtime log", "Build log: written while the image is built — a failed install, test or compile. "
     "Runtime log: written while the app runs — crashes and requests, read with /gse-deploy --logs. Which one to "
     "read depends on whether the container started."),
    ("Was the live version the one you pushed?", "A healthy app can still serve an old build; /gse-deploy compares "
     "the live version with the pushed commit. Ask who checked."),
    ("Robots in the logs", "Learners usually see requests they did not make: automated scanners that probe every "
     "public address for known weaknesses (the question of the sheet « Deploy CalcApp »)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 5 Debrief", tag=t.div, toc_lvl="+1", label="Day 5 debrief")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Day 5 Debrief", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(460px, 1fr))", gap="24px", cell_styles=bs.card) as g:
                with g.cell():
                    st_write(bs.label, "Your sprints and the milestone", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.item, "How many sprints did you deliver?")
                        with l.item(): st_write(bs.item, "Which advice did you accept, keep or decline — and why?")
                        with l.item(): st_write(bs.item, "Which Gate did you change, and why?")
                with g.cell():
                    st_write(bs.label, "The deployment", tag=t.div)
                    with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.item, "What got stuck?")
                        with l.item(): st_write(bs.item, "Build log or runtime log: where did you look first?")
                        with l.item(): st_write(bs.item, "Was the live version the one you pushed?")
