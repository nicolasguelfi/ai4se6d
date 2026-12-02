"""Slide — Day 3 practice, Phase 2: start from a clean CalcApp (the reference v0.1, tag p3-start), for whoever
joins on day 3 and whoever wants to restart clean, whatever they did before (NG, 2026-12-02: atomic numbered
phases; the only instruction to skip is « go to Phase N »). Same recipe as the day-2 restart slide; the old
folder is kept aside as calcapp-day2, never deleted. Rehearsed 2026-12-02: README.md conflict, then 41 tests green."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Restart from p3-start — styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.text.wrap.hyphens, "restart_v01_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "restart_v01_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "restart_v01_foot")
    num = Style.create(s.project.titles.table_label + s.center_txt, "restart_v01_num")
    txt = s.project.titles.table_cell
    skip = Style.create(s.project.titles.body + s.bold + s.project.colors.highlight + s.center_txt, "phase_skip")
bs = BlockStyles

_CODE_ZOOM = 112  # one line per command; tuned by measure (bottom <= 1000 px at 1920x1080)

_RESTART = """\
cd ~/ai4se && test ! -e calcapp || mv calcapp calcapp-day2      # your old CalcApp, kept aside
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
cd calcapp && git switch -C main p3-start && git tag v0.1      # « have diverged »: expected
git merge --no-edit origin/main      # README.md conflicts: keep the tag's (next line)
git checkout --ours README.md && git add README.md && git commit --no-edit
npm ci && npm run test:run           # every test green"""

_NOTES = [
    ("Trainer action",
     "Learners do it — on their machine. Phase 2 is for whoever joins on day 3 (after Phase 1) and for whoever wants "
     "to restart from a clean CalcApp, whatever they did on day 2. The others go to Phase 3. Closing every terminal "
     "first stops opencode and npm run dev if they run (they would keep working in the renamed folder), and does "
     "nothing otherwise: the learner does not need to know what is running."),
    ("Keep or restart?",
     "A learner whose main holds a delivered v0.1 (git log --oneline -1 main shows the « docs: README » commit or "
     "later, and git tag lists v0.1) may keep it: Phase 3. Anyone else restarts here: a v0.1 that is late, broken or "
     "different from the exercises costs more time than it saves."),
    ("calcapp-day2",
     "The old folder is renamed, never deleted: test ! -e calcapp || mv … renames it only if it exists, so the line "
     "does nothing for a newcomer. calcapp-day2 already exists (restart on day 2)? mv then puts calcapp inside it: "
     "nothing is lost, ask the trainer."),
    ("« have diverged »",
     "git switch -C main p3-start puts main on the reference v0.1, while the starter's main (origin/main) received 6 "
     "updates after the tag: git reports that both moved apart. Expected; do not type git pull — the next line merges."),
    ("What the commands do",
     "Put the old CalcApp aside (if any), clone the starter into ~/ai4se/calcapp, put main on the tag p3-start (the "
     "reference CalcApp v0.1: tasks T1 to T8, review fixes RVW-1 and RVW-2, README), tag that commit v0.1 as on day 2, "
     "add the starter updates (merge of origin/main), install the exact dependencies and run the tests."),
    ("Your own rules (optional)",
     "A learner who had personal rules in the day-2 AGENTS.md can copy them back later: cp ~/ai4se/calcapp-day2/AGENTS.md . "
     "then git add AGENTS.md && git commit -m \"docs: my rules\" — check first that the starter's GSE-One rules stay."),
    ("The tone",
     "A recovery tag is a safety net, not a failure: today is about the method, on any v0.1."),
    ("Or ask opencode — not here",
     "No prompt on this phase: opencode must be stopped while its folder is renamed. Restart it in ~/ai4se/calcapp "
     "afterwards."),
    ("Tag — p3-start (tests green)",
     "A tag the trainer prepared in the starter repository: the reference CalcApp v0.1 from which this afternoon's "
     "practice starts, on which all the tests pass (« green »). The later tags p5-start, p6-start, p7-start play "
     "the same role for the next exercises (« If stuck » line of each sheet)."),
    # Command recap: every command and option of the slide, in plain words (same recipe as day 2)
    ("Command — cd ~/ai4se",
     "Go into the course folder. ~ = your home folder; cd = change directory."),
    ("Symbol — &&",
     "Runs the next command only if the previous one succeeded: one failure stops the line, nothing is half done."),
    ("Symbol — #",
     "Starts a comment: the shell ignores the rest of the line. Here it tells you what to watch (README.md "
     "conflict) or what to do first (quit opencode)."),
    ("Word — origin/main",
     "origin = the GitHub repository you cloned from (here the course starter); origin/main = its main branch as "
     "git last downloaded it."),
    ("Command — git clone (address) calcapp",
     "Copies the course starter from GitHub, with its history and its tags, into the folder calcapp inside ~/ai4se "
     "(free now: the previous line renamed the old one)."),
    ("Command — git switch -C main p3-start",
     "-C = create the branch, or reset it if it exists (right after a clone, main exists): main now points at the "
     "tag p3-start. From day 3, GSE-One takes main as its reference, so we restart on main, not on mywork."),
    ("Command — git tag v0.1",
     "Puts the label v0.1 on the current commit, as you did at the end of day 2: your delivered version has a name."),
    ("Command — git merge --no-edit origin/main",
     "Adds the starter updates published after the tag (AGENTS.md git rules, lint settings for GSE-One, quality "
     "kit). README.md conflicts, tested: the next line keeps the tag's README (--ours = the branch you are on), "
     "then git commit --no-edit ends the merge with its default message."),
    ("Command — git checkout --ours README.md && git add README.md && git commit --no-edit",
     "Ends the README.md conflict: keep the version of the branch you are on (the tag's README), mark the conflict "
     "as solved (git add), and commit the merge with git's default message."),
    ("Command — cd calcapp",
     "Goes into the folder just cloned, ~/ai4se/calcapp: every next command works there."),
    ("Command — npm run test:run",
     "Runs every test once and prints the result: the last lines must say that all tests passed."),
    ("Command — npm ci",
     "Installs the libraries exactly at the versions of package-lock.json (ci = clean install). Needed once per "
     "fresh clone."),
    ("Command — test ! -e calcapp || mv calcapp calcapp-day2",
     "test ! -e calcapp = « true if there is no calcapp »; || runs the mv only otherwise. mv renames the old folder "
     "calcapp-day2: your work stays there, untouched."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(80):
                st_write(bs.heading, "Phase 2 — Start From a Clean CalcApp", tag=t.div, toc_lvl="+1",
                         label="Phase 2 — Start from a clean CalcApp")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Phase 2 — Start From a Clean CalcApp", entries=_NOTES,
                                 position="left", width="50vw")
        with st_zoom(92):
            st_write(bs.skip, "Keeping your day-2 CalcApp (v0.1 on main)? Go to Phase 3.", tag=t.div)
            st_space("v", "2vh")
            row_grid("6% 90%", rows=[
                [(bs.num, "1"), (bs.txt, "Close every terminal window (this also stops opencode and npm run dev).")],
                [(bs.num, "2"), (bs.txt, "Open a new terminal, as on day 1 (Windows: the Ubuntu app).")],
                [(bs.num, "3"), (bs.txt, "Copy these lines into it, one after the other:")],
            ])
            st_space("v", "1vh")
            with st_zoom(_CODE_ZOOM):
                st_code(s.none, code=_RESTART, language="bash", line_numbers=False, font_size="26pt")
            st_space("v", "1vh")
            st_write(bs.body, "Done when the last line shows every test passed. Your old CalcApp stays in "
                     "~/ai4se/calcapp-day2: nothing is deleted.", tag=t.div)
