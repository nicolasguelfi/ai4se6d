"""Slide — Push your CalcApp to your own GitHub repository (day 3 welcome, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Push CalcApp styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "push_calcapp_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "push_calcapp_foot")
bs = BlockStyles

_CMD = (
    "cd ~/ai4se/calcapp && git switch main\n"
    "r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null) \\\n"
    "  && gh repo rename calcapp-day2 -R \"$r\" --yes   # old calcapp kept as calcapp-day2\n"
    "gh repo create calcapp --public --source=. --remote=mine\n"
    "gh repo set-default \"$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner)\"   # gh: your repository\n"
    "git push mine --all && git push mine --tags\n"
    "gh repo view calcapp --json url -q .url      # your repository address: copy it into your browser"
)


_NOTES = [
    ("Trainer action", "Learners do it — on their machine, now. Everyone creates their own public repository and "
     "pushes; collect the addresses (Teams direct message or e-mail) before the exercise starts at 13:50."),
    ("Watch for", "No GitHub account, or gh not logged in → installation step 6 of day 1 (kit hd02-day1-pm.md: "
     "github.com/signup, gh auth login, git identity). calcapp-day2 already exists on GitHub → the rename fails and "
     "so does the creation (« name already exists »): rename that one by hand on GitHub, or ask the trainer."),
    ("A calcapp already on your GitHub (lines 2-3)",
     "Many learners already have a repository called calcapp (a rehearsal, another course, an earlier try). The "
     "line keeps it, renamed calcapp-day2 — nothing is deleted, it stays readable and can be renamed back — so that "
     "the new, clean calcapp can be created with the same name for everyone. No such repository? The line does "
     "nothing and the next one creates calcapp."),
    ("Command — r=$(gh repo view calcapp --json nameWithOwner -q .nameWithOwner 2>/dev/null)",
     "Asks GitHub for your repository calcapp and keeps its full name (your-login/calcapp) in r. It fails silently "
     "if there is none (2>/dev/null hides the error), and then && stops the line."),
    ("Command — gh repo rename calcapp-day2 -R \"$r\" --yes",
     "Renames that repository calcapp-day2 on GitHub, without asking for a confirmation (--yes)."),
    ("Remote", "A remote is a named address of another copy of the repository. origin = the course starter "
     "(cloned on day 1); mine = the learner's own repository, created by the next command."),
    ("Command — cd ~/ai4se/calcapp && git switch main",
     "Go into the project and onto main, which holds the delivered v0.1 since the end of day 2."),
    ("Command — gh repo create calcapp --public --source=. --remote=mine",
     "Creates the repository calcapp on the learner's GitHub account. --public = anyone can read it; "
     "--source=. = from the current folder; --remote=mine = the name of the new remote (origin stays the course starter)."),
    ("Command — git push mine --all && git push mine --tags",
     "Sends every branch, then every tag (v0.1 included) to the learner's own repository."),
    ("Command — gh repo set-default \"$(gh repo view calcapp …)\"",
     "The project has two GitHub repositories: origin (the course starter) and mine (yours). Without this line gh "
     "picks origin: gh repo view, gh run list (CI runs, day 4) and GSE-One's advisor tickets would all look at the "
     "course starter. The line makes your own repository the default for gh in this folder (tested: without it gh "
     "answers nicolasguelfi/calcapp-starter)."),
    ("Command — gh repo view calcapp --json url -q .url",
     "Prints the address of the repository (https://github.com/<your login>/calcapp) on every system: copy it into "
     "your browser and send it to the trainer. Not --web: under Windows (WSL) it often fails to open a browser."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(98):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell(), st_zoom(82):  # the phase title: same size on the six phases
                    st_write(bs.heading, "Phase 4 — Push CalcApp to GitHub", tag=t.div, toc_lvl="+1",
                             label="Phase 4 — Push CalcApp to GitHub")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Phase 4 — Push CalcApp to GitHub", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "Your work goes to your own repository, pushed before each break and every evening.", tag=t.div)
            with st_zoom(138):
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_write(bs.body, "Send the repository address to the trainer by a Teams direct message to the trainer or an e-mail to "
                     "nicolas.guelfi@ros.lu (with your GitHub account name).", tag=t.div)
            st_write(bs.foot, "No GitHub account, or gh not logged in? Installation step 6 of day 1 (kit hd02-day1-pm.md). "
                     "No secret in the repository: it is public.", tag=t.div)
