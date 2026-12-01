"""Slide — The mini-project challenge, and what "professional" means here (CCSET15, edition 2; adapted from the edition-1 day-5 deck)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Challenge styles."""
    heading = s.project.titles.heading
    callout = Style.create(s.project.titles.body + s.bold + s.center_txt, "challenge_callout")
    label = s.project.titles.label
    body = s.project.titles.body
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "challenge_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "challenge_foot")
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — nothing to type. The four commands are the ones they used on CalcApp in Full mode; the mini-project uses them in Lightweight mode. '
     'The message: the mini-project is judged on the method, not on its size.'),
    ('Full mode · Lightweight mode',
     'Full mode = the complete GSE-One cycle used on CalcApp (with review, fix and capitalisation). Lightweight mode = '
     'the shorter cycle for a simple project: plan → requirements → production → delivery.'),
    ('Command — /gse-plan',
     'Plans the sprint: chooses the tasks from the backlog, checks they fit the complexity budget, and asks you to '
     'approve the plan before any code.'),
    ('Testable criteria',
     'Reminder of day 3: each requirement comes with acceptance criteria that a test can check, e.g. « Given an expense '
     'of 12.50, When I add it, Then the total shows 12.50 ».'),
    ('Command — /gse-reqs',
     'Writes the requirements of the sprint with their acceptance criteria; GSE-One refuses to code a task with no '
     'requirement traced to it.'),
    ('Command — /gse-produce',
     'Codes the tasks of the plan, each on its own branch, test first, then the code.'),
    ('Integrity check',
     'In Lightweight mode, /gse-deliver first runs a short « devil\'s advocate » pass on the AI\'s own work: do the '
     'libraries and functions used really exist, are the versions right, are critical claims verified? At most 5 '
     'findings; a HIGH one stops the merge until you decide.'),
    ('Day 1 and today',
     'On day 1 the learners asked the agent directly for code; today the same agent works inside a method that plans, '
     'specifies, tests and checks before delivering.'),
    ('Source',
     'GSE-One spec §13.2 (Lightweight mode) and §14.3 (no production without requirements); gse-one/src/activities/plan.md, reqs.md, '
     'produce.md, deliver.md (Step 1.6).'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(114):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Mini-Project", tag=t.div, toc_lvl="+1", label="The mini-project challenge")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Your Mini-Project', entries=_NOTES,
                                     position="left", width="50vw")
            with st_block(s.project.containers.callout):
                st_write(bs.callout, "Frame a small project of your own and drive it with GSE-One, end to end.", tag=t.div)
            st_write(bs.label, "\"Professional\" does not mean big. It means the method:", tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "Plan before you build — ", (bs.cmd, "/gse-plan"))
                with l.item(): st_write(bs.body, "Requirements with testable criteria before code — ", (bs.cmd, "/gse-reqs"))
                with l.item(): st_write(bs.body, "Code and tests, on a branch per task — ", (bs.cmd, "/gse-produce"))
                with l.item(): st_write(bs.body, "Deliver with an integrity check — ", (bs.cmd, "/gse-deliver"))
            st_write(bs.foot, "That is the difference between day 1 and today.", tag=t.div)
