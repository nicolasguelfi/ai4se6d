"""Slide — /gse-produce: create code in isolated worktrees (checked against gse-one/src/activities/produce.md and
gse-one-spec.md §6.3, v0.93.5; NG, 2026-12-01: terms explained, notes complete)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_cell = s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_acc = s.project.containers.cell_accent_bg + s.project.containers.cell_pad_md + s.center_txt


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t6cp_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t6cp_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t6cp_acc")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. Learners run /gse-produce in the exercise « Test "
     "Strategy, Production, Review », steps 6-8, once per task of the sprint: point at the acceptance test committed "
     "failing (commit gse(…/test)) before the code — is it their requirement?"),
    ("Command — /gse-produce", "Builds one task of the sprint plan (the next one by priority, or --task followed by "
     "its id): creates its branch and folder, writes the test then the code, commits, runs the tests and saves "
     "the evidence. --all builds the tasks one after the other, never in parallel."),
    ("Branch + worktree", "Reminder of day 2: a branch = a separate line of commits. GSE-One creates one per task "
     "(e.g. gse/sprint-01/feat/edit-expense) from the sprint branch, and a worktree = a second folder of the same "
     "repository (.worktrees/sprint-01-feat-edit-expense) where that branch is checked out. main is never touched "
     "until delivery."),
    ("Acceptance test first, then the code", "GSE-One's default test mode (auto): for a code task whose "
     "requirement has Given / When / Then acceptance criteria, the agent first writes the acceptance test, runs it and sees it "
     "fail for the right reason (the feature is missing), commits it alone as gse(sprint-NN/test); then writes "
     "the code and its unit tests without changing that test, until it passes, and commits gse(sprint-NN/feat). "
     "This is ATDD, acceptance-test-driven development: the requirement is turned into a check before the code."),
    ("Red, green", "Test vocabulary seen on day 2: red = the test fails, green = it passes. The acceptance test "
     "must be red before the code (the feature does not exist yet) and green after."),
    ("Self-check before each commit", "Before every commit the agent checks its own changes: do the libraries and "
     "functions it used really exist? Which assumptions did it make? Exactly what was asked, no more, no less? "
     "Edge cases (empty input, very large values)? Up-to-date versions?"),
    ("Run all the tests", "After the code, the whole test suite runs in the task's folder, with coverage when the "
     "tool supports it; a failure gives a Gate: fix, skip (flagged HIGH at review) or discuss."),
    ("Test report (TCP-…)", "Each run is saved: raw results in tests/evidence/sprint-NN/TASK-NNN/, and a test "
     "report with an id TCP-… (test campaign) in docs/sprints/sprint-NN/test-reports/. A short summary appears in "
     "the chat."),
    ("Budget", "Each finished task's complexity points are taken from the sprint budget (GSE-One principle P10). "
     "Warning at 80%, Gate at 100%: the agent never silently goes over budget."),
    ("Main stays stable", "Because every task lives in its own folder and branch, an unfinished or broken task "
     "never breaks main or the other tasks; /gse-deliver merges it later, after review."),
    ("Source", "gse-one/src/activities/produce.md (Steps 2, 3, 3.1, 4) and GSE-One spec §6.3 (canonical test run, "
     "acceptance test first), v0.93.5."),
]


def build():
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(106):
                    st_write(bs.heading, "/gse-produce \u2014 Build It Right", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — /gse-produce — Build It Right", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(106):
            with st_grid(cols="1fr 1fr 1fr", gap="12px") as g:
                with g.cell():
                    with st_block(_cell_acc):
                        st_write(bs.keyword + s.center_txt, "\U0001f333 Branch + Worktree")
                        st_space("v", 0.5)
                        st_write(bs.body, "Isolated from main")
                        st_write(bs.body, "One branch per task")
                with g.cell():
                    with st_block(_cell):
                        st_write(bs.keyword + s.center_txt, "\u2699\ufe0f Test, then Code")
                        st_space("v", 0.5)
                        st_write(bs.body, "Acceptance test: red")
                        st_write(bs.body, "Code until green")
                with g.cell():
                    with st_block(_cell_acc):
                        st_write(bs.keyword + s.center_txt, "\U0001f9ea Tests + Evidence")
                        st_space("v", 0.5)
                        st_write(bs.body, "Run all the tests")
                        st_write(bs.body, "Save a test report")

            st_space("v", "2vh")
            st_write(bs.accent, "Every task in its own branch and folder (worktree) \u2014 main stays stable.")
