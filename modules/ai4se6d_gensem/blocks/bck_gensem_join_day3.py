"""Slide — Joining on day 3: the minimal commands to start with the others (NG, 2026-12-02). Placed just before
« No v0.1 on main Yet? » (bck_gensem_restart_v01), whose CalcApp recipe it reuses without the folder swap (a
newcomer has no ~/ai4se/calcapp yet). Toolchain: the day-1 install, in the kit's hd02-day1-pm.md."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_ask_opencode, st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Joining on day 3 — styles."""
    heading = s.project.titles.heading
    num = Style.create(s.project.titles.table_label + s.center_txt, "join_day3_num")
    txt = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "join_day3_cmd")
    url = Style.create(s.project.titles.caption + s.text.fonts.font_monospace + s.project.colors.accent
                       + s.center_txt, "join_day3_url")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "join_day3_foot")
bs = BlockStyles

_INSTALL_URL = "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/hd02-day1-pm.md"

_CALCAPP = """\
cd ~/ai4se
git clone https://github.com/nicolasguelfi/calcapp-starter calcapp
cd calcapp && git switch -C main p3-start && git tag v0.1
git merge --no-edit origin/main      # README.md conflicts: keep yours (next line)
git checkout --ours README.md && git add README.md && git commit --no-edit && npm ci"""

_GSE = (
    "cd ~/ai4se/calcapp && git switch -c chore/gse-one main\n"
    "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh | GSE_PLATFORM=opencode sh\n"
    "cp ~/ai4se/ai4se-kit/syllabus/tracking-sheet.md docs/tracking.md\n"
    "git add . && git commit -m \"chore: install GSE-One\"\n"
    "git switch main && git merge --no-ff --no-edit chore/gse-one"
)

_ASK = ("Run the commands of steps 3 and 4 of this slide in ~/ai4se, one at a time, and show me git log "
        "--oneline -3 and the version in .opencode/VERSION.")

_NOTES = [
    ("Trainer action",
     "Only for whoever joins the course on day 3. Point them to this slide at the start of the afternoon, sit them "
     "next to someone who was there on days 1-2. The installation takes about 75 minutes: they join the exercise "
     "« Discover GSE-One » late, which is expected."),
    ("Step 1 — the toolchain",
     "The day-1 installation, nine steps 0 to 8 with a « Done when » each: terminal, git and curl, opencode 2, "
     "Node.js, the model key, the course kit, GSE-One, GitHub (gh auth login), the check, the tutor window. All on "
     "GitHub in the kit's hd02-day1-pm.md « Installation in the room » (the address on the slide)."),
    ("Step 2 — the check",
     "Run from ~/ai4se/gse-check, the test project of installation step 5, as on day 1 (step 7): the script looks for "
     "the GSE-One plugin in the current folder, so from ~/ai4se its GSE-One line is red although the install "
     "worked. It prints a green or red line per tool; all green before going on; a red line names the step of day 1 "
     "to redo."),
    ("Step 3 — CalcApp v0.1",
     "The same recipe as « No v0.1 on main Yet? », without the folder swap: the starter cloned straight into "
     "~/ai4se/calcapp, main on the tag p3-start (the reference CalcApp v0.1, tests green), tagged v0.1, plus the "
     "starter updates, then npm ci. README.md conflicts during the merge: the next line keeps the tag's README."),
    ("Step 4 — GSE-One in CalcApp, for opencode",
     "The same commands as the slide « Install GSE-One » (exercise E11 step 1): a branch chore/gse-one, the GSE-One "
     "installer for opencode run in ~/ai4se/calcapp (it writes .opencode/, AGENTS.md and opencode.json in the "
     "project), the tracking sheet of days 3-4, a commit, then a merge into main. Check: cat .opencode/VERSION "
     "prints 0.93.5 or newer, and from ~/ai4se/calcapp check-learner.sh shows GSE-One green."),
    ("Step 5 — with the others",
     "Then the newcomer follows the next slides with everyone: push CalcApp to their own GitHub repository, open the "
     "orientation page, then the sheet. They skip « Install GSE-One »: running it again would end with « nothing to "
     "commit » and stop the line."),
    ("GSE-One: two installs", "Day 1 step 5 installs the plugin in the test project ~/ai4se/gse-check, and the kit "
     "clones a read-only copy in ~/ai4se/gensem (documentation). Neither is the plugin of CalcApp: GSE-One is "
     "installed per project, in its .opencode/ folder."),
    ("Days 1-2 in short",
     "The kit's syllabus, one sheet per half-day: hd01 to hd04 on GitHub "
     "(https://github.com/nicolasguelfi/ai4se-kit/tree/main/syllabus). Enough to follow day 3."),
    ("Prompt — Or ask opencode",
     "Once opencode runs (step 1), it can type steps 3 and 4 for the learner: start opencode in ~/ai4se, paste the "
     "sentence, check the git log and the version it shows."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(70):
                st_write(bs.heading, "Joining on Day 3? Start With the Others", tag=t.div, toc_lvl="+1",
                         label="Joining on day 3")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Joining on Day 3? Start With the Others", entries=_NOTES,
                                 position="left", width="55vw")
        with st_zoom(77):  # content, tuned by measure (bottom <= 1000 px)
            row_grid("6% 90%", rows=[
                [(bs.num, "1"), (bs.txt, "Install your toolchain: « Installation in the room », nine steps (about 75 minutes)")],
            ])
            st_write(bs.url, _INSTALL_URL, tag=t.div, link=_INSTALL_URL)
            st_space("v", "1vh")
            row_grid("6% 90%", rows=[
                [(bs.num, "2"), (bs.txt, "Check: ", (bs.cmd, "cd ~/ai4se/gse-check && sh ~/ai4se/ai4se-kit/check-learner.sh"))],
                [(bs.num, "3"), (bs.txt, "Get CalcApp v0.1, the reference version (tests green):")],
            ])
            with st_zoom(118):
                st_code(s.none, code=_CALCAPP, language="bash", line_numbers=False)
            row_grid("6% 90%", rows=[
                [(bs.num, "4"), (bs.txt, "Install GSE-One in CalcApp, for opencode:")],
            ])
            with st_zoom(118):
                st_code(s.none, code=_GSE, language="bash", line_numbers=False)
            st_ask_opencode(_ASK, zoom=90)
            row_grid("6% 90%", rows=[
                [(bs.num, "5"), (bs.txt, "Then, with everyone: push CalcApp, orientation page (skip « Install GSE-One »).")],
            ])
            st_write(bs.foot, "Days 1-2 in short: the kit's syllabus, sheets hd01 to hd04.", tag=t.div)
