"""Slide — Continuous integration: every push is checked (Fowler) (CCSET13, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """CI styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.table_label + s.center_txt, "ci_step")
    arrow = Style.create(s.project.titles.subtitle + s.center_txt, "ci_arrow")
    body = Style.create(s.project.titles.body + s.center_txt, "ci_body")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

STEPS = ["push", "install", "lint", "tests + coverage", "build", "green / red"]

_TITLE = "Continuous Integration"

_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: the checks of the previous slide run by themselves at every "
     "push, on a clean machine. Learners open their own CI runs in the exercise « Measure Your CalcApp »."),
    ("Continuous integration (CI)",
     "A practice described by Martin Fowler: everyone merges their work often into a shared branch, and every "
     "change is built and tested automatically, so a defect is seen within minutes, by everyone, and fixed "
     "first. The CI is also the name of the service that runs those checks."),
    ("push",
     "git push sends the commits to GitHub; for CalcApp, GitHub Actions then starts the workflow "
     ".github/workflows/ci.yml (also on each pull request)."),
    ("install",
     "npm ci: installs exactly the versions of package-lock.json on a fresh machine. A dependency that only "
     "exists on your laptop shows up here."),
    ("lint",
     "npm run lint (eslint): rule breaks and suspicious code, found without running the app."),
    ("tests + coverage",
     "npm run test:coverage (vitest run --coverage): every test, then the coverage table."),
    ("build",
     "npm run build: tsc -b (the type check of every file, tests included) then vite build (the packaged app)."),
    ("green / red",
     "The run is green when every step succeeds; the first red step stops it. GitHub shows the colour next to "
     "each commit and in the Actions tab of the repository."),
    ("A clean machine",
     "A new virtual machine (ubuntu-latest, Node 22) for each run: no file left over from your laptop, no tool you "
     "installed by hand. « It works on my machine » is no longer enough."),
    ("Red means stop",
     "Fowler's rule: fixing a broken build comes before any other work, because every change merged on top of a "
     "red build hides the cause."),
    ("Source",
     "Martin Fowler, « Continuous Integration », martinfowler.com, 2006. CalcApp's workflow: "
     ".github/workflows/ci.yml of the starter (quality kit)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(135):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Continuous integration")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left",
                                     width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(170px, 1fr))", gap="10px",
                         cell_styles=s.project.containers.table_normal_cell) as g:
                for name in STEPS:
                    with g.cell():
                        st_write(bs.step, name, tag=t.div)
            st_write(bs.body, "The same checks, on a clean machine, at every push — not only when someone remembers.", tag=t.div)
            st_write(bs.body, "Red means: stop and fix before anything else is merged.", tag=t.div)
            st_write(bs.source, cite("fowler-ci2006"), tag=t.div)
