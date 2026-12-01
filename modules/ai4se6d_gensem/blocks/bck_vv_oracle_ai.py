"""Slide — The oracle problem when the agent writes both code and tests (CCSET12, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Oracle problem styles."""
    heading = s.project.titles.heading
    callout = Style.create(s.project.titles.body + s.center_txt, "oracle_callout")
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "oracle_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "oracle_title")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: the expected result must come from the "
     "requirement, never from the code under test."),
    ("Oracle", "Whatever tells you the correct result of a test: a requirement, a hand calculation, a reference "
     "implementation, a user. Without an oracle, a test can only check that the code does not crash."),
    ("The test copies the bug", "If the agent reads its code to decide the expected value, a wrong total in the "
     "code becomes the « expected » total in the test: the test passes and proves nothing."),
    ("Expected results from the requirements", "Take the numbers from the acceptance criteria (Food total 20.00 in "
     "the Given / When / Then acceptance criterion of day 3), not from running the code."),
    ("Red, then green (day 2)", "Reminder: write the test first and see it fail (red) — the code does not exist "
     "yet, so it cannot have dictated the expected value; then write the code until it passes (green)."),
    ("The mutant trick (day 2)", "Reminder: break the code on purpose (change a + into a −); a good test must go "
     "red. If it stays green, it checks nothing."),
    ("Sources", "Barr, E. T. et al. (2015). The Oracle Problem in Software Testing: A Survey. IEEE Transactions on "
     "Software Engineering 41(5). — Wang, J. et al. (2024). Software Testing With Large Language Models: Survey, "
     "Landscape, and Vision. IEEE Transactions on Software Engineering 50(4) (102 studies)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(104):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Who Says What Is Correct?", tag=t.div, toc_lvl="+1", label="The oracle problem")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Who Says What Is Correct?", entries=_NOTES,
                                     position="left", width="60vw")
            with st_block(s.project.containers.callout):
                st_write(bs.callout, "A test needs an oracle: the expected result. "
                         "If the agent reads its own code to write it, the test copies the bug.", tag=t.div)
            st_space("v", "2vh")
            rules = [
                ("From the requirements", "Take expected results from the requirements, not from the code"),
                ("Test first", "Write or read the test before the code (day 2: red, then green)"),
                ("Make it fail (mutant)", "Check a test can fail: the mutant trick"),
            ]
            row_grid("6% 30% 64%",
                     rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, rule)]
                           for i, (title, rule) in enumerate(rules, 1)])
            st_space("v", "2vh")
            st_write(bs.source, cite("barr-oracle2015"), " · ", cite("wang-llm-testing2025"), tag=t.div)
