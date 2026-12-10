"""Slides — Receive the course file: the learner's side in two slides (« Receive the Course File »: copy, go to the
folder you deploy, check .env is ignored; « Paste the Course File »: nano, DEPLOY_USER=v07, check), then the trainer's
side. The project's folder first, CalcApp only to rehearse (sub-steps 2.a / 2.b, NG's QCM 2026-12-10); « v07, not
learner07 »; never save .env.training or env-training.txt in the project (day-5 incidents relayed by the advisor session, kit cf25faf,
syllabus/hd12-day6-pm.md). NG via ss2-ul-gse, 2026-12-03: « the slides must contain everything: learner AND trainer
actions »."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, options, step, who


# Grid design (NG, 2026-12-02): two empty 5% margins; one colour per column — blue = the trainer, green = the
# learner — header fill stronger, light text in the column's colour; the warning in amber below.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "tr"), ("39, 174, 96", "#27AE60", "#BFF0D2", "le")]


def _fill(rgb, hexa, alpha, border, key, center=True):
    base = Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
                 "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"cfile_fill_{key}")
    return Style.create(base + s.container.layouts.vertical_center_layout + (s.center_txt if center else s.none),
                        f"cfile_fill_{key}_c")


class BlockStyles:
    """Course file styles: the trainer's coloured column between two 5% margins, an amber warning."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    body_cells = [s.none] + [_fill(rgb, hexa, 0.16, 2, f"b_{k}", center=False) for rgb, hexa, _, k in _TONES] \
        + [s.none]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"cfile_hfg_{k}"),
                        f"cfile_hdr_{k}") for _, _, light, k in _TONES]
    txt = [Style.create(s.project.titles.table_cell + Style(f"color: {light}; hyphens: none;", f"cfile_tfg_{k}"),
                        f"cfile_txt_{k}") for _, _, light, k in _TONES]
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "cfile_cmd_fg"), "cfile_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "cfile_foot")
    warn_cells = [s.none, _fill("243, 156, 18", "#F39C12", 0.25, 3, "warn"), s.none]
    warn = Style.create(s.project.titles.table_cell + s.bold + s.center_txt + Style("color: #FFE2B0; hyphens: none;", "cfile_w_fg"),
                        "cfile_warn")
bs = BlockStyles

_TRAINER = [
    ["In ", (bs.cmd, ".env.training"), ", write ", (bs.cmd, "DEPLOY_USER=vXX"), " instead of ",
     (bs.cmd, "DEPLOY_USER=learnerXX"), " (a copy named ", (bs.cmd, "env-training.txt"),
     " if an app hides files whose name starts with a dot)."],
    ["Send the course file as a private Teams message to each learner whose sprint plans a "
     "deployment — never in a group channel, a repository or a slide."],
    ["Walk around: ", (bs.cmd, "git status"), " does not list ", (bs.cmd, ".env"), ", and ", (bs.cmd, "DEPLOY_USER"),
     " is v + two digits (", (bs.cmd, "v07"), ", not ", (bs.cmd, "learner07"), ")."],
    ["After the course: ", (bs.cmd, "/gse-deploy --training-reap"), " (confirm all), delete the data folders on the "
     "server, revoke the course token."],
]

# the folder the learner deploys: the project first, CalcApp only to rehearse (NG's QCM, 2026-12-10: « les deux en
# parallèle »; advisor relay: « ils ne sont plus sur calcapp, on travaille sur le mini-projet »)
FOLDERS = [("Your project", "# a project you already had: cd followed by its path\ncd ~/ai4se/miniproject"),
           ("CalcApp, to rehearse", "cd ~/ai4se/calcapp")]
PASTE_TITLE = "Paste the Course File"
# step 3, verbatim from the kit's syllabus/hd12-day6-pm.md (kit 022720a, NG 2026-12-10): .env.training was not
# ignored in 4 of the 7 public mini-projects; idempotent, works without a .gitignore or its final newline
IGNORE = ("# adds each name to .gitignore when it is missing\n"
          "for f in .env .env.training env-training.txt; do grep -qxF \"$f\" .gitignore 2>/dev/null "
          "|| printf '\\n%s\\n' \"$f\" >> .gitignore; done\n"
          "# check: prints the three names\n"
          "git check-ignore .env .env.training env-training.txt\n"
          "# says « nothing to commit » when they were already there\n"
          "git add .gitignore && git commit -m \"chore: ignore .env and the course file\"")
_WARNING = ("Never paste this file into opencode or any chat, never commit it: it can change every app on the "
            "server. It is revoked after the course.")

_NOTES = [
    ("Trainer action", "Both do it — these two slides are the learners' side (« Receive the Course File », then "
     "« Paste the Course File »), the next one the trainer's side. Send the file as soon as a learner's sprint plans "
     "a deployment, then check step 6 with them."),
    ("Why env-training.txt", "Some mail and chat apps hide or refuse a file whose name starts with a dot; the copy "
     "under a plain name arrives intact. The learners paste its text, so the name does not matter on their side."),
    ("Not in the project folder", "Seen on day 5 (2026-12-10): a learner saved the course file in the project and "
     "ignored « env.training* », which does not match the hyphen. Nothing was committed. The starters' .gitignore "
     "now ignore env-training* (kit), but .env.training is NOT ignored in 4 of the 7 public mini-projects (advisor, 2026-12-10): the learner copies the text only, never saves the file there."),
    ("learnerXX", "/gse-deploy --training-init writes DEPLOY_USER=learnerXX; two learners wrote learner01 and "
     "learner06. The course wants v + two digits: send the course file with vXX, and say « v07, not learner07 »."),
    ("Why nano and copy-paste", "On Windows (WSL) the Downloads folder is under /mnt/c/Users/<name>/Downloads, a path "
     "that changes with the machine; pasting into nano works the same on Windows (WSL), Ubuntu and macOS."),
    ("Command — for f in … >> .gitignore", "Adds .env, .env.training and env-training.txt to .gitignore, each "
     "only when it is missing (grep -qxF: exact whole line); a second run changes nothing. Then git check-ignore "
     "prints the three names, and the commit records .gitignore (« nothing to commit » when already there)."),
    ("Command — nano .env", "Opens (or creates) the file .env of the current folder in the terminal editor nano. "
     "Ctrl+O writes the file (Enter confirms the name), Ctrl+X quits."),
    ("Command — grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env", "Counts the lines that are exactly DEPLOY_USER= followed "
     "by v and two digits: 1 = the identifier is set; 0 = still the placeholder (learnerXX, vXX) or a typo."),
    ("Wrong identifier already deployed", "An app named …-learner07 exists: fix the line, /gse-deploy creates the "
     "right app; remove the old one in the course Coolify (or at --training-reap)."),
    ("Command — /gse-deploy --training-reap", "Instructor role: lists every app of the course on the server and "
     "deletes the ones the trainer confirms. Then delete /srv/ai4se-data on the server and revoke the token in "
     "Coolify (Keys & Tokens)."),
    ("The course token", "It can change or delete every app on the server and mount any of its folders: private "
     "message only, never pasted into opencode or a chat."),
]


def _column(g, i, items):
    with g.cell():
        with st_list(l_style=bs.txt[i], li_style=bs.txt[i], list_type=lt.ordered) as lst:
            for item in items:
                with lst.item():
                    st_write(bs.txt[i], *item)


def _header(title: str) -> None:
    with st_zoom(100):  # title on one line, its own zoom
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                st_write(bs.heading, title, tag=t.div, toc_lvl="+1", label=title[0] + title[1:].lower())
            with h.cell():
                st_hover_tooltip(title=f"Trainer notes — {title}", entries=_NOTES, position="left", width="60vw")


def _warning() -> None:
    with st_grid(cols="5% 90% 5%", cell_styles=bs.warn_cells) as g:
        with g.cell():
            pass
        with g.cell():
            st_write(bs.warn, _WARNING, tag=t.div)
        with g.cell():
            pass


def render(part: str = "learner") -> None:
    """« learner » = steps 0-3 (copy the text, go to the folder you deploy, make git ignore .env and the course file); « paste » =
    steps 4-6 (nano, the identifier, the check) on the next slide; « trainer » = the trainer's actions, one coloured
    column (split 2026-12-09 and 2026-12-10, NG: « deux slides si la compression est trop grande »)."""
    with st_block(s.project.containers.page_fill_top):
        if part == "learner":
            _header("Receive the Course File")
            with st_zoom(54):  # tuned by measure (bottom <= 1000 px)
                who("those whose sprint plans a deployment — once, on day 5 or 6.")
                before([("Your trainer sent you the course file (« .env.training » or « env-training.txt ») in a private "
                         "Teams message.",
                         "Tell your trainer your number in the tracking sheet; they send it.")])
                step("1. In Teams, open the course file, select all its text and copy it. Never save « .env.training » or "
                     "« env-training.txt » in your project's folder.")
                step("2. Open a second terminal (this file never goes through opencode) and go to the folder you "
                     "deploy:")
                options(2, FOLDERS, zoom=170, language="bash")
                step("3. Make git ignore « .env » and both names of the course file — the check prints the three "
                     "names:")
                code(IGNORE, zoom=125, language="bash")
                step("   Then: next slide.")
            return
        if part == "paste":
            _header(PASTE_TITLE)
            with st_zoom(54):  # tuned by measure (bottom <= 1000 px)
                who("those whose sprint plans a deployment — once, on day 5 or 6.")
                before([("You are in the second terminal, in the folder of step 2, and « git check-ignore .env » "
                         "prints « .env ».", "Slide « Receive the Course File », step 3.")])
                step("4. Open the file:")
                code("nano .env", zoom=170, language="bash")
                step("5. Paste. On the line « DEPLOY_USER= », write v + your two-digit number in the tracking sheet, "
                     "and nothing else — « v07 », not « learner07 »:")
                code("DEPLOY_USER=v07", zoom=170)
                step("   Save: Ctrl+O, Enter, then Ctrl+X.")
                step("6. Check — the first command prints nothing, the second prints « 1 »:")
                code("git status --short .env\ngrep -c '^DEPLOY_USER=v[0-9][0-9]$' .env", zoom=170, language="bash")
                st_write(bs.foot, "Wrong identifier already deployed (e.g. « myapp-learner07 »)? Fix the line, then "
                         "/gse-deploy creates the right app; tell your trainer, who removes the old one.", tag=t.div)
                st_space("v", "1vh")
                _warning()
            return
        _header("Receive the Course File — Trainer")
        with st_zoom(61):  # content, tuned by measure (bottom <= 1000 px)
            who("the trainer: what happens on the trainer's side of the two previous slides.")
            cols = "5% 90% 5%"
            with st_grid(cols=cols, gap="0.6vw", cell_styles=[s.none, bs.hdr_cells[1], s.none]) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(bs.hdr[0], "Trainer", tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            with st_grid(cols=cols, gap="0.6vw", cell_styles=[s.none, bs.body_cells[1], s.none]) as g:
                with g.cell():
                    pass
                _column(g, 0, _TRAINER)
                with g.cell():
                    pass
            st_space("v", "1.5vh")
            _warning()


def build():
    render("learner")
