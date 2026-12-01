"""Slide — Your Monday-morning plan: one concrete change at work (exercise E25, edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Monday plan styles."""
    heading = s.project.titles.heading
    template = Style.create(s.project.titles.body + s.bold + s.center_txt, "monday_template")
    body = s.project.titles.body
    label = s.project.titles.label
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "monday_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — at 16:15, alone, 5 minutes: they fill the sentence in the tracking sheet, "
     "then tell it to their neighbour in one minute. Walk around and push for small, visible actions."),
    ("The sentence", "Each part between angle brackets is replaced by the learner's own words. A filled example: "
     "« On Tuesday, I will write a plan before asking the agent for code on the invoicing module. First step: ask "
     "for a plan only, no code. I will know it worked when the plan is attached to the pull request. »"),
    ("I will know it worked when", "Something one can see or count (a file, a test, a review comment), not a "
     "feeling: otherwise nobody can tell on Friday whether the change happened."),
    ("A written plan before code", "Days 3-5: /gse-plan and /gse-reqs before /gse-produce. Without GSE-One: ask "
     "the agent for a plan first, read it, then let it code."),
    ("One branch per task, tests first", "Days 3-5: each task on its own git branch; its acceptance test "
     "written and seen failing before the code (test-driven)."),
    ("The 3-question grid", "The grid of every GSE-One Gate: do I understand what is proposed? What do I lose if it "
     "is wrong? Would I have chosen differently? Applied here before merging code an AI suggested."),
    ("A README that states its limits", "Today's project card: a « Known limits » section written by the author."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Monday-Morning Plan", tag=t.div, toc_lvl="+1",
                             label="Monday-morning plan")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Monday-Morning Plan", entries=_NOTES,
                                     position="left", width="60vw")
            with st_block(s.project.containers.callout):
                st_write(bs.template, "On <day>, I will <one concrete action> on <project or team>. "
                         "First step: <…>. I will know it worked when <something I can see>.", tag=t.div)
            st_write(bs.label, "For example", tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "a written plan before asking an agent for code")
                with l.item(): st_write(bs.body, "one branch per task, tests first")
                with l.item(): st_write(bs.body, "the 3-question grid before merging an AI suggestion")
                with l.item(): st_write(bs.body, "a README that states its limits")
            st_write(bs.foot, "One action, small enough to start on Monday.", tag=t.div)
