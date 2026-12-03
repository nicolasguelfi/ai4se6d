"""Slide — /gse-tests: test strategy, execution, and evidence (checked against gse-one-spec.md §6.1, §6.3, §6.5 and
gse-one/src/activities/tests.md, v0.93.5; NG, 2026-12-01: terms explained, notes complete)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_cell = s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_acc = s.project.containers.cell_accent_bg + s.project.containers.cell_pad_md + s.center_txt
_hdr_cell = s.project.containers.table_header_cell
_normal_cell = s.project.containers.table_normal_cell


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t6ct_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t6ct_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t6ct_acc")
    table_hdr = s.project.titles.table_header
    table_txt = s.project.titles.table_cell
    table_lbl = s.project.titles.table_label
bs = BlockStyles

_TEST_TYPES = [
    ("Unit", "verification", "One function, in isolation", "Design, code"),
    ("Integration", "verification", "Modules working together", "Design, requirements"),
    ("End-to-end", "validation", "A complete user workflow", "Requirements"),
    ("Visual", "validation", "What the screen shows", "Screen requirements"),
    ("Acceptance", "validation", "A requirement met (user view)", "Acceptance criteria"),
    ("Regression", "both", "An old bug does not come back", "Past review findings"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. In the exercise « Test Strategy, Production, "
     "Review » the learners run /gse-tests --strategy (step 2), ask "
     "opencode to explain its levels and its edge cases, then decide; to refuse a point, they tell opencode why."),
    ("Command — /gse-tests", "Manages the whole testing life: the strategy (which types, how many of each, what "
     "first), the setup (finds or installs the test tool, e.g. Vitest for CalcApp), writing the tests, running "
     "them and keeping the evidence. The strategy goes to docs/sprints/sprint-NN/test-strategy.md; each test gets "
     "an id TST-001, TST-002…"),
    ("Kind — verification, validation, both", "Reminder of day 3: verification = « build the thing right », "
     "checked against the design; validation = « build the right thing », checked against the requirements. A "
     "regression can be either, depending on what broke."),
    ("Unit, Integration", "Unit test = one function alone, e.g. « total() of 3 expenses returns their sum ». "
     "Integration test = several modules together, e.g. the form really saves the expense in storage."),
    ("End-to-end (E2E)", "Plays a complete user workflow through the real app in a browser, e.g. open the page, "
     "add an expense, see it in the list. Often with Playwright, a browser-automation tool."),
    ("Visual", "Takes screenshots of the app and compares or analyses them; for web and mobile apps only."),
    ("Acceptance", "Checks one acceptance criterion of a requirement (Given / When / Then, day 3) from the user's "
     "point of view. With the acceptance-test-first strategy, /gse-produce writes it and sees it fail before the "
     "code (next slide)."),
    ("Regression", "A test that keeps an old bug from coming back. During /gse-review the whole suite is run "
     "again; a test that passed last sprint and fails now is flagged REGRESSION, severity HIGH."),
    ("Traces to", "Each test records what it checks: a design decision (DES-…), a requirement (REQ-…), or a past "
     "review finding (RVW-…). So you can ask « which requirement has no test? »."),
    ("The test pyramid by kind of project", "The share of each test type is calibrated by the kind of project "
     "(8 domains: web frontend, API, CLI tool, data pipeline, mobile…). Example, web frontend: 20% unit, 20% "
     "integration, 30% end-to-end and visual, 20% acceptance, 5% policy (rules on the code's structure, licences), "
     "5% other (accessibility, performance). The pyramid was seen on day 3."),
    ("Evidence", "Every run saves its results (pass/fail, coverage, screenshots) in tests/evidence/, and a test "
     "report (id TCP-…, test campaign) in docs/sprints/sprint-NN/test-reports/. The agent shows a short summary in "
     "the chat after each run."),
    ("Source", "GSE-One spec §6.1 (test types, Kind column, pyramid by domain), §6.3 (canonical test run, "
     "evidence), §6.5 (test review); gse-one/src/activities/tests.md (v0.93.5)."),
]


def build():
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(97):
                    st_write(bs.heading, "/gse-tests \u2014 How Do We Verify?", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — /gse-tests — How Do We Verify?", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(91):
            row_grid("18% 15% 40% 27%",
                     header=[(bs.table_hdr, h) for h in ("Type", "Kind", "Purpose", "Traces To")],
                     rows=[[(bs.table_lbl, test_type), (bs.table_txt, kind), (bs.table_txt, purpose),
                            (bs.table_txt, traces)] for test_type, kind, purpose, traces in _TEST_TYPES])

            st_space("v", "2vh")
            st_write(bs.accent, "How many tests of each type depends on the kind of project: the test pyramid.")
