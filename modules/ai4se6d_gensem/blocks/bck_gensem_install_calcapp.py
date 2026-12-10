"""Slide — Install GSE-One (latest release) in your CalcApp folder (exercise E11, step 1, edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Install slide styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "install_calcapp_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "install_calcapp_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "install_calcapp_foot")
bs = BlockStyles

# The tutor update moved to the starter-fix slide, first step of this session (NG, j34g « j3am=A »)
_GSE = (
    "cd ~/ai4se/calcapp && git switch -c chore/gse-one main\n"
    "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh \\\n"
    "  | GSE_PLATFORM=opencode sh\n"
    "# your tracking sheet, days 3-4\n"
    "cp ~/ai4se/ai4se-kit/syllabus/tracking-sheet.md docs/tracking.md\n"
    "git add . && git commit -m \"chore: install GSE-One\"\n"
    "git switch main && git merge --no-ff --no-edit chore/gse-one"
)


_NOTES = [
    ("Trainer action", "Learners do it — on their machine, at the start of E11 (13:30). Everyone runs the commands; "
     "wait until all see .opencode printed by cat .gse/registry before /gse-go."),
    ("Command — cd ~/ai4se/calcapp",
     "Goes into your CalcApp project: GSE-One is installed per project, so the installer must run here."),
    ("Command — git switch -c chore/gse-one main",
     "Creates the branch chore/gse-one from main and switches to it: the install is a change like any other."),
    ("Command — curl … install.sh | GSE_PLATFORM=opencode sh",
     "Downloads the GSE-One installer and runs it for opencode, in the current folder: it installs the latest release. "
     "curl downloads a web address; sh runs what it receives."),
    ("Symbol — \\ and |", "A \\ at the end of a line continues the command on the next line. | (pipe) sends the "
     "output of curl (the installer script) to sh, which runs it."),
    ("Symbol — GSE_PLATFORM=opencode", "An environment variable set for this one command: it tells the installer to "
     "install GSE-One for opencode (the commands appear in .opencode/ and are typed /gse-…)."),
    ("Symbol — curl -fsSL", "-f fails on an HTTP error instead of running an error page; -s silent; -S still shows "
     "errors; -L follows redirections."),
    ("Rescue — the rehearsed version",
     "Course version: GSE-One v0.93.7 (kit pin, 2026-12-04); the check accepts v0.93.7 or newer. If the latest release misbehaves, install the course version: curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/v0.93.7/install.sh | GSE_PLATFORM=opencode GSE_VERSION=v0.93.7 sh"),
    ("Command — cp … tracking-sheet.md docs/tracking.md",
     "Copies the course tracking sheet into your project as docs/tracking.md (cp source destination). You fill it in at each Gate and exercise of days 3-4; it goes into the install commit, and the trainer reads it on GitHub."),
    ("Command — git add . && git commit",
     "Stages every new file of the install (.opencode/, .gse/, AGENTS.md changes) and commits them on the branch."),
    ("Symbol — chore/gse-one", "The branch name: chore/ is the usual prefix for a change that is neither a feature "
     "nor a fix (the same convention as the commit message « chore: … »)."),
    ("Command — git switch main && git merge --no-ff --no-edit chore/gse-one",
     "Back on main, merge the branch with a merge commit (--no-ff) and its default message (--no-edit): main only receives merges."),
    ("Command — cat .gse/registry", "Prints the file where the installer records where it put GSE-One for "
     "this project; « .opencode » = in the project's own .opencode/ folder, where opencode finds the /gse-… "
     "commands. An opencode started before the install does not see them: quit and restart it in this folder."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(89):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(90):  # the phase title: same size on the six phases
                    st_write(bs.heading, "Phase 5 — Install GSE-One in CalcApp", tag=t.div, toc_lvl="+1",
                             label="Phase 5 — Install GSE-One in CalcApp")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Phase 5 — Install GSE-One in CalcApp", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "The same install as on day 1, in your project folder this time (the tutor was "
                     "updated two slides ago).", tag=t.div)
            with st_zoom(196):  # readable in the room; longest line still on one line (NG, 2026-11-27)
                st_code(s.none, code=_GSE, language="bash", line_numbers=False)
            st_write(bs.body, "Done when ", (bs.cmd, "cat .gse/registry"), " prints ", (bs.cmd, ".opencode"), tag=t.div)
            st_write(bs.foot, "The new files are part of your project: committed on a branch, merged into main (main only receives merges).", tag=t.div)
