"""Slide — The mini-project challenge, and what "professional" means here (CCSET15, edition 2; adapted from the edition-1 day-5 deck)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Challenge styles."""
    heading = s.project.titles.heading
    callout = Style.create(s.project.titles.body + s.bold + s.center_txt, "challenge_callout")
    label = s.project.titles.label
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "challenge_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "challenge_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + Style("white-space: nowrap;", "challenge_nowrap"), "challenge_cmd")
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
        with st_zoom(91):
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
            st_space("v", "1vh")
            rows = [
                ("Plan", ["Plan before you build \u2014 ", (bs.cmd, "/gse-plan")]),
                ("Requirements", ["Requirements with testable criteria before code \u2014 ", (bs.cmd, "/gse-reqs")]),
                ("Code + tests", ["Code and tests, on a branch per task \u2014 ", (bs.cmd, "/gse-produce")]),
                ("Deliver", ["Deliver with an integrity check \u2014 ", (bs.cmd, "/gse-deliver")]),
            ]
            row_grid("6% 26% 68%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "1vh")
            st_write(bs.foot, "That is the difference between day 1 and today.", tag=t.div)
