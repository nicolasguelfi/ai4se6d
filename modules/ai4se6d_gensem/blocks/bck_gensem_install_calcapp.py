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

# First line = the day-3 start command, repeated at the first GSE-One practical (NG, 2026-11-27)
_GSE = (
    "~/ai4se/ai4se-kit/tutor update   # it prints a fix: line for GSE-One? run that line first\n"
    "cd ~/ai4se/calcapp && git switch -c chore/gse-one main\n"
    "curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh \\\n"
    "  | GSE_PLATFORM=opencode sh\n"
    "cp ~/ai4se/ai4se-kit/syllabus/tracking-sheet.md docs/tracking.md   # your tracking sheet, days 3-4\n"
    "git add . && git commit -m \"chore: install GSE-One\"\n"
    "git switch main && git merge --no-ff --no-edit chore/gse-one"
)


_NOTES = [
    ("Trainer action", "Learners do it — on their machine, at the start of E11 (13:30). Everyone runs the commands; "
     "wait until all see .opencode printed by cat .gse/registry before /gse-go."),
    ("Command — ~/ai4se/ai4se-kit/tutor update",
     "Updates the tutor; if it prints a line starting with fix: for the GSE-One clone, run that line first."),
    ("Command — git switch -c chore/gse-one main",
     "Creates the branch chore/gse-one from main and switches to it: the install is a change like any other."),
    ("Command — curl … install.sh | GSE_PLATFORM=opencode sh",
     "Downloads the GSE-One installer and runs it for opencode, in the current folder: it installs the latest release."),
    ("Rescue — the rehearsed version",
     "Rehearsed with GSE-One v0.93.5 (2026-11-28); the check accepts v0.93.5 or newer. If the latest release misbehaves, install the rehearsed one: curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/v0.93.5/install.sh | GSE_PLATFORM=opencode GSE_VERSION=v0.93.5 sh"),
    ("Command — cp … tracking-sheet.md docs/tracking.md",
     "Copies the course tracking sheet into your project as docs/tracking.md (cp source destination). You fill it in at each Gate and exercise of days 3-4; it goes into the install commit, and the trainer reads it on GitHub."),
    ("Command — git add . && git commit",
     "Stages every new file of the install (.opencode/, .gse/, AGENTS.md changes) and commits them on the branch."),
    ("Command — git switch main && git merge --no-ff --no-edit chore/gse-one",
     "Back on main, merge the branch with a merge commit (--no-ff) and its default message (--no-edit): main only receives merges."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(89):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "GSE-One in Your CalcApp", tag=t.div, toc_lvl="+1", label="Install GSE-One in CalcApp")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — GSE-One in Your CalcApp", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "First update the tutor (and run the fix: line if it prints one). Then the same install "
                     "as on day 1, in your project folder this time.", tag=t.div)
            with st_zoom(196):  # readable in the room; longest line still on one line (NG, 2026-11-27)
                st_code(s.none, code=_GSE, language="bash", line_numbers=False)
            st_write(bs.body, "Done when ", (bs.cmd, "cat .gse/registry"), " prints ", (bs.cmd, ".opencode"), tag=t.div)
            st_write(bs.foot, "The new files are part of your project: committed on a branch, merged into main (main only receives merges).", tag=t.div)
