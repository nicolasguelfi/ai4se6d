"""Slide — Update the kit and GSE-One (v0.93.7) in CalcApp, right after « Try it: Your Project Card » (day 4,
PRACTICE-21). NG via ss2-ul-gse, 2026-12-04: one slide, learners only, no « if ». Same gesture as the rehearsed
v0.93.6 update (bck_gse_update_v0936 and _install): the install goes on a branch, then is merged into main. The mini-project
gets v0.93.7 at its own install in PRACTICE-22. The v0.93.6 slides were deleted on 2026-12-04 (git history)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Update styles: numbered step lines and a large code block."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + Style("text-align: left; hyphens: none;", "gseup_step_al"),
                        "gseup_step")
    num = Style.create(s.bold + s.project.colors.highlight, "gseup_num")
    accent = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "gseup_accent")
bs = BlockStyles

_CMD = (
    "~/ai4se/ai4se-kit/tutor update\n"
    "rm -rf ~/ai4se/gensem && sh ~/ai4se/ai4se-kit/setup-learner.sh\n"
    "cd ~/ai4se/calcapp\n"
    "git switch -C chore/gse-one-0937 main\n"
    "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/v0.93.7/install.sh \\\n"
    "  | GSE_PLATFORM=opencode GSE_VERSION=v0.93.7 sh\n"
    "git add .opencode AGENTS.md && git commit -m \"chore: update GSE-One to v0.93.7\"\n"
    "git switch main && git merge --no-ff --no-edit chore/gse-one-0937\n"
    "git branch -d chore/gse-one-0937\n"
    "cat .opencode/VERSION && sh ~/ai4se/ai4se-kit/check-learner.sh"
)

_NOTES = [
    ("Trainer action", "Learners do it — about 5 minutes, before the project card. Walk around: cat .opencode/VERSION "
     "prints 0.93.7 and every check line is green. Before the session: GSE-One v0.93.7 is published (tag and release) "
     "and the kit is pushed (ai4se-kit 8cb3173, with syllabus/project-card-template.md)."),
    ("What v0.93.7 brings", "Long sprints followed better: the next sprint is prepared when a sprint closes, and the "
     "requirements are carried from one sprint to the next; tasks not delivered are proposed again; the sprint freeze "
     "is respected by every activity; Python/Streamlit Dockerfiles fixed (requirements.txt alone is accepted); "
     "/gse-deploy --redeploy is open to learners."),
    ("Only CalcApp", "CalcApp is the only project with GSE-One so far. The mini-project gets v0.93.7 when GSE-One is "
     "installed in it, in PRACTICE-22."),
    ("Command — /gse-pause, then /exit", "Commits the work in progress and saves a checkpoint, then quits opencode: "
     "opencode reads the GSE-One files when it starts, so it sees v0.93.7 only after a restart."),
    ("Command — ~/ai4se/ai4se-kit/tutor update", "Downloads the latest course kit with git pull; it also brings the "
     "project card template used in this practice (syllabus/project-card-template.md)."),
    ("Command — rm -rf ~/ai4se/gensem && sh ~/ai4se/ai4se-kit/setup-learner.sh", "Deletes the old reading copy of "
     "GSE-One that the tutor reads (v0.93.6), then setup-learner.sh clones v0.93.7 again (the kit now pins v0.93.7)."),
    ("Command — git switch -C chore/gse-one-0937 main", "Creates the branch chore/gse-one-0937 from main and moves onto "
     "it; -C resets it if a first try already created it, so the block can be run again as is."),
    ("Command — curl -fsSL …/v0.93.7/install.sh | GSE_PLATFORM=opencode GSE_VERSION=v0.93.7 sh", "Downloads the "
     "install script of GSE-One v0.93.7 and runs it for opencode. The variables go after the pipe, in front of sh: "
     "in front of curl they would be ignored. The project state .gse/ stays identical (rehearsal of 2026-12-03)."),
    ("Command — git add .opencode AGENTS.md && git commit …", "Commits the files the install changed, on the branch "
     "(GSE-One blocks a commit of .opencode on main). « nothing to commit » = already up to date: the next lines "
     "still run."),
    ("Command — git switch main && git merge --no-ff --no-edit …", "Goes back to main and merges the branch with a "
     "merge commit and its default message; then git branch -d deletes the merged branch."),
    ("Command — cat .opencode/VERSION && sh ~/ai4se/ai4se-kit/check-learner.sh", "Prints the GSE-One version of "
     "the project (0.93.7), then checks the set-up line by line: ✓ green or ✗ red with the fix."),
    ("Source", "ss2-ul-gse, 2026-12-04: GSE-One v0.93.7 pushed (main 7269bb2, tag v0.93.7); kit 8cb3173."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(76):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Update the Kit and GSE-One (v0.93.7)", tag=t.div, toc_lvl="+1",
                             label="Update the kit and GSE-One (v0.93.7)")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Update the Kit and GSE-One (v0.93.7)", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(90):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.step, (bs.num, "1. "), "In opencode, type ", (bs.accent, "/gse-pause"), ", then ",
                     (bs.accent, "/exit"), ". In the tutor window, type ", (bs.accent, "/exit"), ".", tag=t.div)
            st_space("v", "1.5vh")
            st_write(bs.step, (bs.num, "2. "), "Copy the whole block into the terminal and run it:", tag=t.div)
            with st_zoom(148):  # readable in the room; longest line on one line
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_write(bs.step, (bs.num, "3. "), "Check: the terminal shows ", (bs.accent, "0.93.7"),
                     " and only green lines.", tag=t.div)
            st_space("v", "1.5vh")
            st_write(bs.step, (bs.num, "4. "), "Open the tutor in a second terminal: ",
                     (bs.accent, "~/ai4se/ai4se-kit/tutor"), ". Then go to the next slide: your project card.", tag=t.div)
