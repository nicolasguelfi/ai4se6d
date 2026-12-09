"""Slide — Days 5-6: close each sprint — /gse-deliver, then push; the second half of the sprint rhythm (split from
« Your Rhythm », NG 2026-12-09: « tu dois décider de mettre sur deux slides si la compression est trop grande »)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, manual, step, who
from blocks.bck_project_sprint_rule import CLOSE_TITLE, RULE_TITLE, _DELIVER, _PUSH, _PUSH_PROMPT


class BlockStyles:
    """Sprint close styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "sprint_close_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — learners apply it at the end of each sprint, until the day review (day 5) "
     "and until the closure (day 6)."),
    ("Command — /gse-deliver", "Closes the sprint: the reviewed tasks go to main. An unfinished task: « Deliver "
     "partial », the next /gse-plan proposes it again."),
    ("Command — git push --all origin", "Sends every branch to the learner's GitHub repository: the trainer reads "
     "what is on GitHub, not what is on the laptop. After each push, run Claude on the repository and leave advice "
     "as GitHub issues labelled gse-advisor."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, CLOSE_TITLE, tag=t.div, toc_lvl="+1", label="Sprint close")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {CLOSE_TITLE}", entries=_NOTES, position="left",
                                     width="55vw")
        with st_zoom(71):  # tuned by measure (bottom <= 1000 px)
            who("everyone, at the end of each sprint.")
            before([("Your sprint's tasks are reviewed (/gse-review, then /gse-fix when it finds a HIGH or MEDIUM "
                     "problem).", "Sheet « Your Mini-Project in Short Sprints ».")])
            step("1. Close the sprint:")
            code(_DELIVER, language="bash")
            step("2. Push:")
            code(_PUSH_PROMPT)
            step(f"3. Open the next sprint: slide « {RULE_TITLE} », step 2, at your own pace.")
            manual([("say", "Step 2 in a second terminal (opencode stays open in the first one):"),
                    ("code", _PUSH)], title="Manual variant of step 2 — in a terminal", zoom=85)
            st_space("v", "1vh")
            st_write(bs.foot, "Delivered an increment? Deploying it is optional: « Appendix — Deploy Your Project », "
                     "at the end of the book.", tag=t.div)
