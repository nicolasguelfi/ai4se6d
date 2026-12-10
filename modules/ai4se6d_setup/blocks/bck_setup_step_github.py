"""Slide — Installation step 6a: GitHub account, gh CLI, gh auth login."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Installation step slide styles."""
    heading = s.project.titles.slide_title + s.center_txt
    step = Style.create(s.project.titles.caption + s.center_txt, "setup_step_caption")
    body = s.project.titles.body
    label = s.project.titles.label
    caption = s.project.titles.caption
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "setup_cmd")
    done_box = s.project.containers.callout
    done_label = Style.create(s.bold + s.project.colors.success, "setup_done_label")
bs = BlockStyles

_CODE_ZOOM = 118  # st_code font_size is not applied by Pygments: zoom instead
# One box per environment, always Windows, Ubuntu, macOS last (NG, 2026-11-24: learners copy the wrong lines)
# Ubuntu's own package is gh 2.4 on 22.04 (no « gh label », no « gh repo set-default »): GitHub's apt repository,
# as in ai4se-kit trainer/vm-template/1-system.sh (NG, 2026-12-10: a learner with gh 2.4 failed « gh label create »)
_KEYRING = "/etc/apt/keyrings/githubcli-archive-keyring.gpg"
_GH_WIN_UBUNTU = (
    "# Windows (WSL) | Ubuntu: GitHub's own package (Ubuntu's gh is too old)\n"
    "sudo mkdir -p -m 755 /etc/apt/keyrings\n"
    f"wget -qO- https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo tee {_KEYRING} > /dev/null\n"
    f"sudo chmod go+r {_KEYRING}\n"
    f'echo "deb [arch=$(dpkg --print-architecture) signed-by={_KEYRING}] https://cli.github.com/packages stable main" '
    "| sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null\n"
    "sudo apt update && sudo apt install gh -y\n"
    "gh --version"
)
_GH_MACOS = "# macOS\nbrew install gh"
_GH_LOGIN = "# then, every system: GitHub.com, HTTPS, browser\ngh auth login"

_NOTES = [
    ("Trainer action",
     "Learners do it — on their machine. Step 6 of the installation, first half: everyone logs in with gh "
     "auth login; wait until gh auth status says « Logged in »."),
    ("The message",
     "A GitHub account and the gh command line, logged in: git can then push without asking for a password."),
    ("No account yet",
     "github.com/signup — a personal account is fine."),
    ("The login",
     "gh auth login: choose GitHub.com, HTTPS, and log in with the browser."),
    ("No browser",
     "In WSL or the VM: copy the one-time code, open github.com/login/device yourself in ANY browser (even on your "
     "own computer) and type the code."),
    ("Ubuntu: Firefox messages",
     "On Ubuntu, gh opens Firefox, a snap: it prints many « update.go:193: cannot change mount namespace … » lines "
     "and Gtk / Glycin messages. They are harmless: do NOT press Ctrl+C (it kills gh and Firefox, the login is "
     "lost). Wait, or enter the code at github.com/login/device from any browser."),
    ("The trap and the check",
     "« git asks for a password » = not logged in: redo this step. Done when gh auth status says « Logged in »."),
    # Command recap: every command and option of the slide, in plain words (NG, 2026-11-24)
    ("Command — the Windows (WSL) | Ubuntu block",
     "sudo = as administrator (asks your password, nothing shows while you type). The first four lines add GitHub's "
     "own package source (its signing key, then its address) to apt, Ubuntu's installer: Ubuntu's own gh is version "
     "2.4 on Ubuntu 22.04, too old for the course (no « gh label », no « gh repo set-default »). Then apt update "
     "reads the sources and apt install gh -y installs gh without asking. gh --version must print 2.60 or more."),
    ("Already installed with sudo apt install gh?",
     "Run the same block: it replaces gh 2.4 by the current version; the GitHub login is kept."),
    ("Command — brew install gh",
     "macOS: Homebrew installs gh. No Homebrew? Raise your hand."),
    ("Command — gh auth login",
     "Logs gh into your GitHub account, with questions to answer by arrow keys + Enter: where = GitHub.com; protocol "
     "= HTTPS; « Authenticate Git with your GitHub credentials? » = Yes (this is what lets git push without a "
     "password); how = Login with a web browser. It prints a one-time code (8 characters), then opens the browser on "
     "github.com/login/device where you paste the code and authorise."),
    ("Command — gh auth status",
     "Shows which GitHub account gh is logged into and the protocol used: « Logged in to github.com account "
     "(your login) »."),
    ("Key — Ctrl+C",
     "Stops the command running in the terminal. During gh auth login it kills the login: start again. Use it only "
     "to stop something on purpose."),
]


def render(part: str) -> None:
    """part « install »: the account and gh; part « login »: gh auth login (split, NG 2026-12-10: the Ubuntu block of
    GitHub's apt repository no longer fits on one slide with the login)."""
    title = "6 · Install gh" if part == "install" else "6 · GitHub Login"
    with st_block(s.project.containers.page_fill_top):
        st_write(bs.step, "Installation · step 6 of 8 · ~10 min", tag=t.div)
        # title and « i » on the same line, title smaller (NG, 2026-11-23: same recipes as the intro module)
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(80):
                st_write(bs.heading, title, tag=t.div, toc_lvl="1" if part == "install" else "+1")
            with h.cell():
                st_hover_tooltip(title=f"Trainer notes — {title}", entries=_NOTES, position="left", width="50vw")
        if part == "install":
            with st_zoom(110):
                st_write(bs.body, (bs.label, "No account? "), (bs.cmd, "github.com/signup"), " (personal is fine)")
            st_space("v", "2vh")
            with st_zoom(96):  # tuned by measure: the longest lines of GitHub's apt block wrap once
                st_code(s.none, code=_GH_WIN_UBUNTU, language="bash", line_numbers=False)
            st_space("v", "1.5vh")
            with st_zoom(_CODE_ZOOM):
                st_code(s.none, code=_GH_MACOS, language="bash", line_numbers=False)
            st_space("v", "2vh")
            with st_zoom(115), st_block(bs.done_box):
                st_write(bs.body, (bs.done_label, "Done when: "), (bs.cmd, "gh --version"),
                         " says 2.60 or more. Then: next slide.")
        else:
            st_space("v", "6vh")
            with st_zoom(160):  # the login slide has room: larger code
                st_code(s.none, code=_GH_LOGIN, language="bash", line_numbers=False)
            st_space("v", "2vh")
            with st_zoom(115), st_block(bs.done_box):
                st_write(bs.body, (bs.done_label, "Done when: "), (bs.cmd, "gh auth status"), " says “Logged in”.")
            st_space("v", "2vh")
            with st_zoom(105):
                st_write(bs.caption, "Ubuntu: « update.go … mount namespace » lines are harmless (Firefox snap): "
                         "no Ctrl+C. No browser? Type the code at github.com/login/device, any browser.", tag=t.div)


def build():
    render("install")
