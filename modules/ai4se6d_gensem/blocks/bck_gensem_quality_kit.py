"""Slide — Bring the quality kit (CI + coverage) into your CalcApp, at the start of day 4 (edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quality kit styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "quality_kit_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "quality_kit_foot")
bs = BlockStyles

_KIT = (
    "git fetch origin --tags\n"
    "git checkout quality-kit -- .github/workflows/ci.yml\n"
    "npm install -D @vitest/coverage-v8@4.0.18\n"
    "npm pkg set scripts.test:coverage=\"vitest run --coverage\"\n"
    "git add .github package.json package-lock.json\n"
    "git commit -m \"ci: lint, tests with coverage, build\" && git push mine --all"
)


_NOTES = [
    ('Trainer action',
     'Learners do it — on their machine, at 09:00, in ~/ai4se/calcapp. Everyone runs the lines now; check that the push reaches their own repository (mine), then the CI starts on GitHub.'),
    ('Known issue (2026-11-28)',
     'Learners who merged origin/main on day 2 already have ci.yml and test:coverage: git commit may print « nothing to commit » and the push is skipped. Then run git push mine --all alone.'),
    ('Command — git fetch origin --tags',
     "Downloads the starter's tags (origin = the course starter cloned on day 2), among them quality-kit."),
    ('Command — git checkout quality-kit -- .github/workflows/ci.yml',
     'Copies one file from the tag quality-kit into your project, without changing branch: the CI workflow (install, lint, tests with coverage, build). -- separates the tag from the file path.'),
    ('Command — npm install -D @vitest/coverage-v8@4.0.18',
     "Installs the coverage tool as a development dependency (-D), at the exact version that matches the project's Vitest."),
    ('Command — npm pkg set scripts.test:coverage=…',
     'Adds the script test:coverage to package.json, so npm run test:coverage runs the tests and measures coverage.'),
    ('Command — git add … && git commit … && git push mine --all',
     'Stages the three changes, commits them as « ci: lint, tests with coverage, build », then pushes every branch to your own repository (mine), which starts the CI.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(108):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "First: the Quality Kit", tag=t.div, toc_lvl="+1", label="Quality kit")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — First: the Quality Kit', entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "From now on, every push runs lint, tests with coverage and the build on GitHub.", tag=t.div)
            with st_zoom(195):
                st_code(s.none, code=_KIT, language="bash", line_numbers=False)
            st_write(bs.foot, "You read the results at 11:45 (exercise E15).", tag=t.div)
