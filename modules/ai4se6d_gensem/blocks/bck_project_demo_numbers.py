"""Slide — the manual variant of « Finish Your Demo Slides » (bck_project_demo_finish): part 4 written in the editor,
the numbers of part 3 checked in a terminal (sizes, test coverage per course stack), then the commit (NG, 2026-12-11:
« tout doit toujours être proposé en deux modes: commandes terminal, prompt dans opencode gse »).
Every command tested in zsh -f on copies of both course starters (2026-12-11): sizes 171/58/28 (ts) and 171/36/29
(py); coverage table printed; .coverage removed; package.json + package-lock.json committed (ts)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, options, step, who
from blocks.bck_project_demo_prepare import SLIDES_FILE
from blocks.bck_project_demo_finish import FINISH_TITLE

NUMBERS_TITLE = "Demo Slides: Manual Variant"
SIZES = ("# a project you already had: cd followed by its path\n"
         "cd ~/ai4se/miniproject\n"
         "# lines of code, tests and docs, in the files git keeps\n"
         'echo "code:  $(git ls-files -- src server app | xargs cat | wc -l)"\n'
         'echo "tests: $(git ls-files -- tests | xargs cat | wc -l)"\n'
         'echo "docs:  $(git ls-files -- docs README.md | xargs cat | wc -l)"')
COVERAGE_TS = ("# installs the coverage tool at the version of vitest\n"
               'npm install -D "@vitest/coverage-v8@$(node -p "require(\'vitest/package.json\').version")"\n'
               'npx vitest run --coverage --coverage.include="src/**" --coverage.include="server/**"\n'
               'git add package.json package-lock.json && git commit -m "test: add the coverage tool"')
COVERAGE_PY = ("uv run --with pytest-cov pytest --cov=app --cov-report=term-missing\n"
               "# removes the coverage data file\n"
               "rm -f .coverage")
SAVE = f'git add {SLIDES_FILE} && git commit -m "docs: final demo slides"'


class BlockStyles:
    """Demo numbers styles."""
    heading = s.project.titles.heading
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — the manual variant of the previous slide, in a terminal and an editor: the "
     "same result, every command written out. Then « Deliver, Then Freeze »."),
    ("Save", "Commits the learner's part 4 and corrections. « nothing to commit »: the file was already saved."),
    ("Command — git ls-files … | xargs cat | wc -l", "Counts the lines of the files git keeps in those folders: "
     "src, server (TypeScript stack) or app (Python stack) for the code; tests; docs and README.md. A folder that "
     "does not exist counts 0."),
    ("Command — npm install -D @vitest/coverage-v8@…", "The coverage tool of vitest, at the exact version of vitest "
     "(a different version refuses to run). It changes package.json and package-lock.json: committed at once."),
    ("Command — npx vitest run --coverage", "Runs the tests once and prints the table: % of statements, branches, "
     "functions and lines run by the tests, per file, with the lines never run. The include options also list the "
     "files no test touches (0 %). The report folder coverage/ is already ignored by git."),
    ("Command — uv run --with pytest-cov pytest --cov=app", "Runs the tests with pytest-cov added for this run only "
     "(the project does not change). « Missing » lists the lines never run. It leaves a data file .coverage: "
     "removed afterwards."),
    ("Reading the coverage", "A % says which lines the tests run, not whether they check the right thing. A file at "
     "0 % that the demo uses is worth one sentence in the demo."),
    ("A project you already had", "Its folders and its coverage tool differ: the numbers of the prompt (previous "
     "slide, « Appendix ») are the reference; ask opencode which commands it ran."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, NUMBERS_TITLE, tag=t.div, toc_lvl="+1", label="Finish your demo slides, manual variant")
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {NUMBERS_TITLE}", entries=_NOTES, position="left",
                                     width="60vw")
        with st_zoom(52):  # tuned by measure (bottom <= 1000 px)
            who(f"everyone who does « {FINISH_TITLE} » by hand.")
            before([(f"opencode wrote {SLIDES_FILE}.", "Slide « Prepare Your Final Demo ».")])
            step(f"1. In your editor, write part 4 of {SLIDES_FILE}: 3 strengths, 3 weaknesses, each with a moment.")
            step("2. In a terminal, in your project's folder, check the lines of code, tests and docs:")
            code(SIZES, zoom=120, language="bash")
            step("3. Check the test coverage:")
            options(3, [("TypeScript stack", COVERAGE_TS), ("Python stack", COVERAGE_PY)], zoom=120,
                    language="bash")
            step("4. Compare with part 3 and « Appendix », correct the file where the numbers differ, read it in the "
                 "Markdown preview (Ctrl+Shift+V; macOS: Cmd+Shift+V), then save:")
            code(SAVE, zoom=120, language="bash")
