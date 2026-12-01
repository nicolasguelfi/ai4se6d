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
     'Read and comment — nothing to type. The commands are the ones they used on CalcApp in Full mode; the mini-project runs the same Full cycle, in short sprints. '
     'The message: the mini-project is judged on the method, not on its size.'),
    ('Full mode',
     'The complete GSE-One cycle used on CalcApp: plan, requirements, design if needed, tests, production, review, '
     'fix if needed, delivery, capitalisation. For a small project /gse-go proposes Lightweight (a shorter cycle); '
     'in this course the learner chooses Full at that Gate.'),
    ('Command — /gse-plan',
     'Plans the sprint: chooses the tasks from the backlog, checks they fit the complexity budget, and asks you to '
     'approve the plan before any code.'),
    ('Testable acceptance criteria',
     'Reminder of day 3: each requirement comes with acceptance criteria that a test can check, e.g. « Given an expense '
     'of 12.50, When I add it, Then the total shows 12.50 ».'),
    ('Command — /gse-reqs',
     'Writes the requirements of the sprint with their acceptance criteria; GSE-One refuses to code a task with no '
     'requirement traced to it.'),
    ('Command — /gse-produce',
     'Codes the tasks of the plan, each on its own branch, test first, then the code.'),
    ('Command — /gse-tests',
     'Writes the test strategy before the code: which tests will check the requirements and the design.'),
    ('Command — /gse-review',
     'The agent reviews what was produced from several points of view (code, security, tests, its own possible '
     'mistakes) and lists findings by severity: HIGH, MEDIUM, LOW. /gse-fix follows only for HIGH or MEDIUM findings.'),
    ('Command — /gse-deliver · /gse-compound',
     '/gse-deliver merges the reviewed tasks into main and tags the version; /gse-compound writes down the lessons '
     'of the sprint (capitalisation).'),
    ('Day 1 and today',
     'On day 1 the learners asked the agent directly for code; today the same agent works inside a method that plans, '
     'specifies, tests and checks before delivering.'),
    ('Source',
     'GSE-One spec §13.2 (Full mode) and §14.3 (no production without requirements or without a test strategy); '
     'gse-one/src/activities/plan.md, reqs.md, tests.md, produce.md, review.md, deliver.md, compound.md.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(84):  # tuned by measure (bottom <= 1000 px)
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
                ("Requirements", ["Requirements with acceptance criteria before code \u2014 ", (bs.cmd, "/gse-reqs")]),
                ("Tests, then code", ["Test strategy, then code on a branch per task \u2014 ", (bs.cmd, "/gse-tests"),
                                      ", ", (bs.cmd, "/gse-produce")]),
                ("Review", ["Review, and fix if needed \u2014 ", (bs.cmd, "/gse-review")]),
                ("Deliver, learn", ["Deliver, then write down the lessons \u2014 ", (bs.cmd, "/gse-deliver"), ", ",
                                    (bs.cmd, "/gse-compound")]),
            ]
            row_grid("6% 26% 68%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "1vh")
            st_write(bs.foot, "That is the difference between day 1 and today.", tag=t.div)
