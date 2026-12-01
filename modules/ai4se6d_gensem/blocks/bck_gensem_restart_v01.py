"""Slide — No v0.1 on main yet? Restart from the tag p3-start (day 3 welcome, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
# Same recipe as the day-2 restart slide (bck_tasks_catchup): new clone, tag, folder swap guarded by
# test ! -e calcapp-old (NG, planche j34a « retour=rattrapage », 2026-11-28).
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Restart from p3-start — styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.text.wrap.hyphens, "restart_v01_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "restart_v01_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "restart_v01_foot")
bs = BlockStyles

_CODE_ZOOM = 112  # one line per command; tuned by measure (bottom <= 1000 px at 1920x1080)

_RESTART = """\
cd ~/ai4se
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp-restart
cd calcapp-restart && git switch -C main p3-start && git tag v0.1
git merge --no-edit origin/main      # README.md conflicts: keep yours (next line)
git checkout --ours README.md && git add README.md && git commit --no-edit && npm ci
# first quit opencode and stop npm run dev, then:
cd ~/ai4se && test ! -e calcapp-old && mv calcapp calcapp-old && mv calcapp-restart calcapp"""

_NOTES = [
    ("Trainer action",
     "Learners do it — on their machine. Only those whose main does not hold a delivered v0.1 (day 2 not finished, "
     "or git switch -C main mywork not done). The others wait 5 minutes or read the next slide. Everyone pushes to "
     "GitHub on the next slide, so this comes first."),
    ("How to know",
     "cd ~/ai4se/calcapp && git log --oneline -1 main && git tag: main shows your « docs: README » commit (or "
     "later) and the tag v0.1 is listed? Nothing to do. Otherwise, restart here."),
    ("What the commands do",
     "Clone the starter into a new folder (calcapp-restart), put main on the tag p3-start (the reference CalcApp "
     "v0.1: tasks T1 to T8, review fixes RVW-1 and RVW-2, README), tag that commit v0.1 as on day 2, add the "
     "starter updates, install the exact dependencies. The old folder stays as it was."),
    ("What to carry over",
     "AGENTS.md from ~/ai4se/calcapp-old (your own rules, with your Testing rules): cp ~/ai4se/calcapp-old/AGENTS.md . "
     "then git add AGENTS.md && git commit -m \"docs: my rules\". Keep the tag's docs/plan.md: it is the plan of "
     "the v0.1 you now have."),
    ("The tone",
     "A recovery tag is a safety net, not a failure: today is about the method, on any v0.1."),
    ("Or ask opencode — not here",
     "No prompt on this slide: the restart starts from a new clone in a new folder, and opencode works in the "
     "folder where it was started. Once opencode runs in ~/ai4se/calcapp, it can copy AGENTS.md back: « Give me "
     "the commands to copy AGENTS.md from ~/ai4se/calcapp-old into this project and commit it as 'docs: my "
     "rules', then run them. »"),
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
    ("Command — git clone (address) calcapp-restart",
     "Copies the course starter from GitHub, with its history and its tags, into a new folder calcapp-restart "
     "inside ~/ai4se. The folder must not exist yet: if it does, git refuses; pick calcapp-restart2 and use it in "
     "the next lines."),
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
    ("Command — npm ci",
     "Installs the libraries exactly at the versions of package-lock.json (ci = clean install). Needed once per "
     "fresh clone."),
    ("Command — swap the folders",
     "First quit opencode and stop npm run dev (Ctrl+C). test ! -e calcapp-old = go on only if no calcapp-old "
     "exists yet; mv renames a folder. Your old work stays in ~/ai4se/calcapp-old; the fresh copy becomes "
     "~/ai4se/calcapp, so every later command works as written. calcapp-old already exists (restart on day 2)? "
     "The line stops before moving anything: raise your hand."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(70):
                st_write(bs.heading, "No v0.1 on main Yet? Restart from p3-start", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — No v0.1 on main Yet? Restart from p3-start", entries=_NOTES,
                                 position="left", width="50vw")
        with st_zoom(92):
            st_write(bs.body, "Restart from the tag p3-start (the reference CalcApp v0.1, tests green):", tag=t.div)
            st_space("v", "2vh")
            with st_zoom(_CODE_ZOOM):
                st_code(s.none, code=_RESTART, language="bash", line_numbers=False, font_size="26pt")
            st_space("v", "2vh")
            with st_list(list_type=lt.unordered, l_style=bs.body, li_style=bs.body,
                         text_align="left", item_gap=0.6) as l:
                with l.item():
                    st_write(bs.body, "Copy back ", (bs.cmd, "AGENTS.md"), " from ", (bs.cmd, "~/ai4se/calcapp-old"),
                             " and commit it; keep the tag's ", (bs.cmd, "docs/plan.md"))
                with l.item():
                    st_write(bs.body, "Then ", (bs.cmd, "cd ~/ai4se/calcapp && opencode"), " and continue with the next slide")
            st_space("v", "2vh")
            st_write(bs.foot, "A recovery tag is a safety net, not a failure.", tag=t.div)
