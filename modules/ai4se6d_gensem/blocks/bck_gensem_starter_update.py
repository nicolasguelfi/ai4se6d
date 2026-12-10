"""Slide — Take the starter's last fix into your CalcApp (day 3 welcome, edition 2).

calcapp-starter 98afd68 (ss2-ul-gse): the tests pass on Node 25+ (Node's own Web Storage turned off) and Vitest
ignores the GSE-One worktrees (.worktrees/**), so the E15 coverage counts each test once. The fix reaches a
learner's CalcApp only through a merge of origin/main, done before GSE-One is installed (NG, QCM « Merge J3 »,
2026-11-28). Learners who restarted from p3-start on the previous slide already merged origin/main.
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_ask_opencode, st_hover_tooltip


class BlockStyles:
    """Starter update styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "starter_update_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "starter_update_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "starter_update_foot")
bs = BlockStyles

_CMD = (
    "# it prints a fix: line for GSE-One? run that line\n"
    "~/ai4se/ai4se-kit/tutor update\n"
    "# in a second terminal: your tutor window\n"
    "~/ai4se/ai4se-kit/tutor\n"
    "cd ~/ai4se/calcapp && git switch main\n"
    "git fetch origin\n"
    "# conflict on README.md? the line after it keeps yours\n"
    "git merge --no-edit origin/main ||\n"
    "  { git checkout --ours README.md && git add README.md && git commit --no-edit; }\n"
    "npm ci && npm run test:run"
)

_ASK = ("In my project ~/ai4se/calcapp, bring the latest updates of the course starter into my main branch; if "
        "README.md conflicts, keep the README of my branch. Then reinstall the exact dependencies, run the tests and "
        "tell me whether they all pass.")

_NOTES = [
    ("Trainer action",
     "Learners do it — on their machine, first step of the 13:30 session (NG, j34g « j3am=A »): the tutor update "
     "and the tutor window, then the merge: for everyone (after Phase 2 the merge has nothing to add and prints "
     "« Already up to date »). Wait until all tests are green."),
    ("Why a fix: line",
     "On day 1 everyone cloned an older GSE-One into ~/ai4se/gensem. The course now uses v0.93.5 (it fixes the "
     "cleanup at /gse-deliver). setup-learner.sh never moves an existing clone, so tutor update checks the version "
     "and prints a fix: line (rm -rf …/gensem && sh …/setup-learner.sh) with the right path, even for a learner who "
     "chose another course folder. Copy and run that line as printed."),
    ("No fix: line?",
     "GSE-One is already the course version: nothing to do, go on to the tutor window."),
    ("Command — ~/ai4se/ai4se-kit/tutor update",
     "Downloads the latest course kit (notes, sheets) with git pull, then checks GSE-One."),
    ("Command — ~/ai4se/ai4se-kit/tutor",
     "Opens the tutor window: opencode in read-only mode on the course kit. Keep it open in its own terminal all "
     "day."),

    ("Why now",
     "The starter was fixed after day 2: the tests failed on Node 26 (Node's own localStorage), and Vitest also "
     "counted the copies of the tests that GSE-One keeps in .worktrees/, so the coverage of E15 was wrong. The "
     "merge brings the fix (vite.config.ts) before GSE-One is installed at 13:30."),
    ("Watch for",
     "« not something we can merge » → the remote origin is missing: git remote -v must list the course starter "
     "as origin. git switch main refuses (uncommitted work, or opencode still busy on another branch) → quit "
     "opencode, git stash, run the lines again, then git stash pop. A second conflict (often vite.config.ts, if the "
     "agent edited it on day 2): the learner first sees « Committing is not possible because you have unmerged "
     "files », then npm run test:run fails with « Build failed » (conflict markers) → git checkout --theirs "
     "vite.config.ts && git add vite.config.ts && git commit --no-edit, then npm run test:run again. The learner's "
     "own changes to vite.config.ts are replaced by the starter's (which carries the fix): re-add them if needed. "
     "« Already up to date » → nothing to do, go on. Tested 2026-11-28 (ss2-ul-gse): zsh and bash, Node 26, 41/41, "
     "second conflict and its recovery included."),
    ("Command — cd ~/ai4se/calcapp && git switch main",
     "Goes into the project and onto main, where the merge must land (GSE-One starts from main)."),
    ("Command — git fetch origin",
     "Downloads the new commits of the course starter (the remote origin) without changing your files."),
    ("Command — git merge --no-edit origin/main || { … }",
     "Merges the starter into your main with the default message (--no-edit). If git stops on a conflict (README.md: "
     "you wrote your own on day 2), the part after || runs: keep your README (--ours = the branch you are on), "
     "stage it, and end the merge with git commit --no-edit."),
    ("Symbol — origin/main",
     "The main branch of the remote called origin, i.e. the course starter on GitHub, as last downloaded by git "
     "fetch."),
    ("Symbol — # …",
     "Everything after # on a line is a shell comment: it is not run, it only tells the learner what to watch."),
    ("Symbol — || and { …; }",
     "a || b runs b only if a failed; { …; } groups several commands so that they run together as that b."),
    ("Coverage counted once",
     "Coverage = the share of the code that the tests execute. Before the fix, Vitest (the test runner) also ran the "
     "copies of the tests in GSE-One's .worktrees/ folders, so each test counted several times."),
    ("Symbol — p3-start",
     "A git tag of the course starter: a ready-made CalcApp at the start of this afternoon. Learners who restarted "
     "from it in Phase 2 already have the fix."),
    ("Command — npm ci && npm run test:run",
     "Installs the libraries exactly at the versions of package-lock.json (ci = clean install), then runs the "
     "tests once (test:run, not the watch mode of npm test). Every test must pass."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(93):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(86):  # the phase title: same size on the six phases
                    st_write(bs.heading, "Phase 3 — Update Tutor and Starter", tag=t.div, toc_lvl="+1",
                             label="Phase 3 — Update tutor and starter")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Phase 3 — Update Tutor and Starter", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "First your tutor, then the starter's fix (tests on Node 26, coverage counted once) "
                     "merged into your main:", tag=t.div)
            with st_zoom(112):
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_ask_opencode(_ASK, zoom=87)
            st_write(bs.body, "Done when every test passes. After Phase 2 the merge prints « Already up to date »: "
                     "normal.", tag=t.div)
