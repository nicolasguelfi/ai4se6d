"""Slide — The quality kit (CI + coverage) is already in your CalcApp: check it at the start of day 4 (edition 2).

The kit (tag quality-kit of the starter) is an ancestor of origin/main: every learner merged origin/main on
day 2 (bck_git_exercise), so ci.yml and test:coverage are already there and the CI runs since the first push
of day 3. Installing it again made git commit print « nothing to commit » and skipped the push
(NG, planche j34b « kit=verifier », 2026-11-28).
"""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_ask_opencode, st_hover_tooltip


class BlockStyles:
    """Quality kit styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "quality_kit_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "quality_kit_foot")
bs = BlockStyles

_CHECK = (
    "cd ~/ai4se/calcapp           # stay on your branch: ci.yml is on every branch since day 2\n"
    "ls .github/workflows        # ci.yml: continuous integration (CI)\n"
    "npm run test:coverage       # the tests, then the coverage table"
)

_RUNS = (
    "gh run list --limit 5                              # your last 5 CI runs on GitHub\n"
    "echo \"$(gh repo view --json url -q .url)/actions\"  # the link to their page on GitHub"
)

_ASK = ("In my project ~/ai4se/calcapp, check that it has a continuous-integration workflow for GitHub and a "
        "script that measures test coverage; then run the tests with coverage and show me the coverage table.")

_NOTES = [
    ('Trainer action',
     'Learners do it — on their machine, at 09:20, in ~/ai4se/calcapp. Everyone checks now: ci.yml is listed and '
     'the coverage table prints. Then they open the Actions tab of their own repository on GitHub: one CI run '
     'per push since day 3.'),
    ('Why « check », not « install »',
     'The kit (starter tag quality-kit) is part of the starter\'s main, which everyone merged on day 2 '
     '(git merge origin/main). Installing it again would end with « nothing to commit » and skip the push.'),
    ('No ci.yml?',
     'Only for whoever never merged origin/main: git fetch origin && git merge --no-edit origin/main && npm ci, '
     'then git push mine --all. Restarted from p6-start or p7-start? The kit is already in the tag.'),
    ('Command — cd ~/ai4se/calcapp',
     'Goes into the project. No git switch: GSE-One may be on its sprint branch since yesterday, and ci.yml is on '
     'every branch made from main.'),
    ('Command — ls .github/workflows',
     'Lists the CI workflows of the project: ci.yml runs install, lint, tests with coverage and the build on '
     'GitHub at every push.'),
    ('Command — npm run test:coverage',
     'Runs the tests and measures which lines they executed (Vitest + coverage-v8): a percentage per file. You '
     'read it again at 11:45 (PRACTICE-19).'),
    ('CI — continuous integration',
     'Every push is checked automatically on a clean machine of GitHub, not only on yours. ci.yml asks GitHub '
     'Actions to run, in order: npm ci (install), npm run lint, npm run test:coverage, npm run build. One red step '
     '= the run is red.'),
    ('.github/workflows and the Actions tab',
     'GitHub Actions is the CI service of GitHub: it runs every workflow file found in .github/workflows. The '
     'Actions tab of the repository lists each run (one per push), green or red, and each step\'s output.'),
    ('Lint',
     'A tool (eslint here) reads the code without running it and reports rule breaks and suspicious code: an unused '
     'variable, a missing await. npm run lint.'),
    ('Tests with coverage',
     'Coverage = the share of lines (and statements, branches, functions) that the tests executed. It says what was '
     'run, not what was checked (slide « Coverage Is Not Quality »).'),
    ('Build',
     'npm run build = tsc -b (the TypeScript compiler checks the types of every file) then vite build (packages the '
     'app for the browser). It can fail while the tests pass (slide « Green Tests, Red Build »).'),
    ('Command — gh run list --limit 5',
     'Lists the last 5 CI runs of the learner\'s repository on GitHub (gh targets it: gh repo set-default was run at '
     'the set-up): ✓ green or X red, the branch, the commit message, when. No run = nothing pushed: git push mine --all.'),
    ('Command — echo "$(gh repo view --json url -q .url)/actions"',
     'gh repo view --json url -q .url prints the address of the learner\'s repository; $( … ) puts it in the line, '
     'echo prints it followed by /actions: the page of GitHub Actions that lists every run and each step\'s output.'),
    ('Prompt — Or ask opencode',
     'The same check in one sentence for whoever prefers to let the agent type: it lists the workflow, runs '
     'npm run test:coverage and shows the table.'),
    ('git push mine --all',
     'Reminder of day 3: mine = the remote of the learner\'s own GitHub repository (created with gh repo create … '
     '--remote=mine); --all pushes every branch. No push, no CI run.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Quality Kit: Already There", tag=t.div, toc_lvl="+1", label="Quality kit")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — The Quality Kit: Already There', entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(80):  # content, tuned by measure (bottom <= 1000 px); the title keeps its own zoom
            st_write(bs.body, "You merged it on day 2: every push already runs lint, tests with coverage and the "
                     "build on GitHub. Check it:", tag=t.div)
            with st_zoom(165):
                st_code(s.none, code=_CHECK, language="bash", line_numbers=False)
            st_ask_opencode(_ASK, zoom=87)
            st_write(bs.body, "CI (continuous integration): after each push, GitHub runs your lint, tests and build on "
                     "its own servers; each push = one run, green ✓ or red ✗. See your runs:", tag=t.div)
            with st_zoom(165):
                st_code(s.none, code=_RUNS, language="bash", line_numbers=False)
            st_write(bs.body, "Open the link it prints: Cmd+click (macOS), Ctrl+click (Windows WSL, Ubuntu).", tag=t.div)
            st_write(bs.foot, "You read the results later this morning (exercise « Measure Your CalcApp »).", tag=t.div)
