"""Slide — Day 6, after the README card and before « Deliver, Then Freeze »: prepare the final demo slides with
opencode in the GSE-One session, in docs/demo/slides.md (NG, 2026-12-11: « ils faut qu'ils utilisent opencode et la
session gse pour préparer les slides finaux »; 1' intro, 2' delivered — features, qualities, artefacts —, 2' numbers —
size, test coverage —, 2' personal opinion on GSE-One; QCM 1A 2A 3A 4 5A). Part 4, the check of the numbers in a
terminal and the commit: next slides (bck_project_demo_finish in opencode, bck_project_demo_numbers in a terminal). Coverage commands tested on both course starters (2026-12-11)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who

DEMO_TITLE = "Prepare Your Final Demo"
SLIDES_FILE = "docs/demo/slides.md"


class BlockStyles:
    """Prepare demo styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "demo_prepare_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "demo_prepare_title")
bs = BlockStyles

PARTS = [
    ("1 min", "Intro", "the domain, the user, the goals of your product"),
    ("2 min", "Delivered", "three tables: the features, the qualities (non-functional requirements), the artefacts "
                           "(code, tests, specification, design)"),
    ("2 min", "Numbers", "lines of code, tests and docs; the test coverage table"),
    ("2 min", "GSE-One", "your opinion: 3 strengths and 3 weaknesses, each with a moment you lived"),
]

PROMPT = (
    "Add a doc task to this sprint: write my final demo slides in docs/demo/slides.md, in Markdown, one slide per "
    "part, slides separated by a line ---, from this project's GSE-One files (.gse/, docs/) and its code. 7 minutes "
    "in all:\n"
    "1. Intro (1 min): the domain, the user, the goals of the product.\n"
    "2. Delivered (2 min): three tables. Features: requirement id, name, delivered or in the backlog. Qualities: "
    "non-functional requirement id, quality, target, met or not. Artefacts: code, tests, specification and design "
    "documents, with their path.\n"
    "3. Numbers (2 min): lines of code, tests and docs, counted with git ls-files and wc -l; the test coverage "
    "table (TypeScript: install @vitest/coverage-v8 at the version of vitest, then npx vitest run --coverage; "
    "Python: uv run --with pytest-cov pytest --cov=app --cov-report=term-missing, then delete .coverage). Put the "
    "commands you ran and their output in a last slide « Appendix »; invent no number.\n"
    "4. GSE-One (2 min): two empty lists, « Strengths » and « Weaknesses ». I write them myself.\n"
    "Show me the file, then commit it with the files the coverage tool changed."
)

_NOTES = [
    ("Trainer action", "Learners do it — after the README card, before « Deliver, Then Freeze », about 20 minutes. "
     "Walk around: check that the numbers come from a command (the « Appendix » slide), and that part 4 is written "
     "by the learner, not by the agent."),
    ("Why in the project", "docs/demo/slides.md is committed before the delivery: the tag demo holds the slides with "
     "the code they describe."),
    ("Markdown slides", "One Markdown file, parts separated by a line ---. Shown with the Markdown preview of the "
     "editor (VS Code: Ctrl+Shift+V, macOS: Cmd+Shift+V) or on the project's GitHub page. Marp, if a learner has it, "
     "shows the same file as a slide show."),
    ("Features and qualities", "From the requirements GSE-One wrote (docs/sprints/…/reqs.md): REQ ids for the "
     "features, the quality coverage matrix for the non-functional requirements; the backlog (/gse-backlog) for what "
     "was not delivered."),
    ("Artefacts", "The code (src/, server/ or app/), the tests (tests/), the specification (requirements, test "
     "strategy) and the design documents in docs/, and GSE-One's state in .gse/."),
    ("Coverage", "TypeScript: the starter has no coverage tool and no « test:coverage » script; the prompt installs "
     "@vitest/coverage-v8 at the exact version of vitest (package.json changes: commit it). Python: pytest-cov runs "
     "without being added to the project; .coverage is deleted afterwards."),
    ("Invent no number", "An agent may « estimate » a number it did not measure. The « Appendix » slide with the "
     "commands and their output is the proof; a number without it is removed."),
    ("GSE-One opinion", "The learner's own words: what helped, what was in the way, with one lived moment each (a "
     "Gate, a review finding, a refusal, a slow step). It feeds the analysis of GSE-One after the course."),
    ("A project you already had", "The prompt adapts the commands to its technology; the coverage tool is the usual "
     "one of that language."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, DEMO_TITLE, tag=t.div, toc_lvl="+1", label="Prepare your final demo")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {DEMO_TITLE}", entries=_NOTES, position="left",
                                     width="60vw")
        with st_zoom(54):  # tuned by measure (bottom <= 1000 px)
            who("everyone, after your README card, before « Deliver, Then Freeze ». About 20 minutes.")
            before([("Your README card is written; your last sprint is open in opencode.",
                     "Slide « README: Your Project Card ».")])
            st_write(bs.body, "Your demo slides: 7 minutes, 4 parts.", tag=t.div)
            row_grid("10% 16% 74%", rows=[[(bs.num, dur), (bs.title, name), (bs.body, desc)]
                                          for dur, name, desc in PARTS])
            step("1. In opencode, ask for your slides:")
            code(PROMPT, zoom=118)
            step("Then: next slide.")
