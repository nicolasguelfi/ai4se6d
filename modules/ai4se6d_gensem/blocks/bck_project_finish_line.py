"""Slide — Day 6: until the closure (15:00), finish rather than start; the last task holds empty shells and README (NG, 2026-12-09)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip
from two_ways import info, who


class BlockStyles:
    """Finish line styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "finish_line_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "finish_line_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "finish_line_cmd")
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "finish_line_lesson")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type now; learners apply it in their sprints until the closure (15:00). "
     "The message: a small thing that works beats a big one that does not run."),
    ("Finish, do not start", "A task started half an hour before the closure will not be finished, tested and delivered in time: it ends "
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
    ("Tests green", "All the task's tests pass (green in the test output) before the last /gse-deliver: a red test "
     "delivered is a bug shown in the demo."),
    ("Gate · finding · refusal", "A Gate: a question where GSE-One stops and the learner decides. A finding: a "
     "problem GSE-One reports (e.g. in the review before delivery). A refusal: an agent proposal the learner "
     "said no to. They are the lived moments of the GSE-One opinion in the final demo slides."),
    ("Source", "GSE-One spec §3.1 (/gse:status), §3.4 and §12.3 (backlog)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(58):  # tuned by measure: the title on one line
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Before the Closure: Finish, Do Not Start", tag=t.div, toc_lvl="+1",
                             label="Finish the sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Before the Closure: Finish, Do Not Start", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(72):  # tuned by measure (bottom <= 1000 px)
            info("apply it in your last sprints, until the closure; nothing to type now.")
            who("everyone.")
            st_space("v", "1vh")
            rows = [
                ("Finish current", ["Finish the task in progress; start a new one only if it fits"]),
                ("Last task", ["Hunt the empty shells (what looks done but does nothing), write the README "
                                       "project card (sheet «\u00a0Deliver, Then Freeze\u00a0»)"]),
                ("Status", [(bs.cmd, "/gse-status"), ": what is left? Move what will not make it to the backlog"]),
                ("Tests green", ["Every task's tests green before the delivery"]),
                ("Demo slides", ["Note what helped you and what was in your way with GSE-One"]),
            ]
            row_grid("6% 26% 68%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "2vh")
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "A small thing that works beats a big one that does not run.", tag=t.div)
