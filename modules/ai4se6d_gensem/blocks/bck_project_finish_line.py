"""Slide — Day 6 morning: until 11:30, finish rather than start; from 11:00 the last task, empty shells and README (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Finish line styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "finish_line_cmd")
    label = s.project.titles.label
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "finish_line_lesson")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type now; learners apply it during the sprint until 11:30. "
     "The message: a small thing that works beats a big one that does not run."),
    ("Finish, do not start", "A task started at 10:45 will not be finished, tested and delivered by 11:30: it ends "
     "up as an empty shell in the demo. Better to move it to the backlog and say it in the known limits."),
    ("Empty shells", "Parts of the app that look done but do nothing: a button without action, a function that "
     "only raises NotImplemented or returns a fixed value, a TODO or FIXME comment left by the agent. Coding "
     "agents leave them often, and the app still compiles. The hunt: search the code, click every button, run the "
     "demo once."),
    ("README project card", "The README.md file rewritten as a card for visitors: pitch, how to run it, live "
     "address, known limits (next slide)."),
    ("Command — /gse-status", "Typed in opencode. Shows the current sprint, its tasks and their state, and what is "
     "waiting for a decision. It changes nothing."),
    ("Backlog", "GSE-One's list of work not done yet (/gse-backlog): items in the « pool » wait for a future "
     "sprint. Moving a task there is a decision, not a failure."),
    ("Tests green", "All the task's tests pass (green in the test output) before /gse-deliver at 11:30: a red test "
     "delivered is a bug shown in the demo."),
    ("Gate · finding · refusal", "A Gate: a question where GSE-One stops and the learner decides. A finding: a "
     "problem GSE-One reports (e.g. at the delivery's integrity check). A refusal: an agent proposal the learner "
     "said no to. These are the « GSE moments » of the gallery demo."),
    ("Source", "GSE-One spec §3.1 (/gse:status), §3.4 and §12.3 (backlog)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(68):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Until 11:30: Finish, Do Not Start", tag=t.div, toc_lvl="+1",
                             label="Finish the sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Until 11:30: Finish, Do Not Start", entries=_NOTES,
                                     position="left", width="60vw")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "Finish the task in progress; start a new one only if it fits")
                with l.item(): st_write(bs.body, (bs.label, "From 11:00, the last task"), ": hunt the empty shells (what looks done "
                                        "but does nothing), write the README project card (sheet « Deliver, Then Freeze »)")
                with l.item(): st_write(bs.body, (bs.cmd, "/gse-status"), ": what is left? Move what will not make it "
                                        "to the backlog")
                with l.item(): st_write(bs.body, "Every task's tests green before the delivery")
                with l.item(): st_write(bs.body, "Note the moments you will show this afternoon: a Gate you changed, "
                                        "a finding, a refusal")
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "A small thing that works beats a big one that does not run.", tag=t.div)
