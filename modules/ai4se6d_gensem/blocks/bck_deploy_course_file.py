"""Slide — Receive the course file (optional deployment appendix, NG board d56a, 2026-12-09): what the trainer does and what each learner does
(day 5, 09:35; NG via ss2-ul-gse, 2026-12-03: « the slides must contain everything: learner AND trainer actions »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, who


# Grid design (NG, 2026-12-02): two empty 5% margins; one colour per column — blue = the trainer, green = the
# learner — header fill stronger, light text in the column's colour; the warning in amber below.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "tr"), ("39, 174, 96", "#27AE60", "#BFF0D2", "le")]


def _fill(rgb, hexa, alpha, border, key, center=True):
    base = Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
                 "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"cfile_fill_{key}")
    return Style.create(base + s.container.layouts.vertical_center_layout + (s.center_txt if center else s.none),
                        f"cfile_fill_{key}_c")


class BlockStyles:
    """Course file styles: a two-colour grid between two 5% margins, an amber warning."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    body_cells = [s.none] + [_fill(rgb, hexa, 0.16, 2, f"b_{k}", center=False) for rgb, hexa, _, k in _TONES] \
        + [s.none]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"cfile_hfg_{k}"),
                        f"cfile_hdr_{k}") for _, _, light, k in _TONES]
    txt = [Style.create(s.project.titles.table_cell + Style(f"color: {light}; hyphens: none;", f"cfile_tfg_{k}"),
                        f"cfile_txt_{k}") for _, _, light, k in _TONES]
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "cfile_cmd_fg"), "cfile_cmd")
    warn_cells = [s.none, _fill("243, 156, 18", "#F39C12", 0.25, 3, "warn"), s.none]
    warn = Style.create(s.project.titles.table_cell + s.bold + s.center_txt + Style("color: #FFE2B0; hyphens: none;", "cfile_w_fg"),
                        "cfile_warn")
bs = BlockStyles

_TRAINER = [
    ["Before the session: copy ", (bs.cmd, ".env.training"), " to a file named ", (bs.cmd, "env-training.txt"),
     " (some mail and chat apps hide files whose name starts with a dot)."],
    ["Send ", (bs.cmd, "env-training.txt"), " as a private Teams message to each learner who reaches the appendix — "
     "never in a group channel, a repository or a slide."],
    ["Walk around: ", (bs.cmd, "git status"), " does not list ", (bs.cmd, ".env"), ", and ", (bs.cmd, "DEPLOY_USER"),
     " is v + two digits."],
    ["After the course: ", (bs.cmd, "/gse-deploy --training-reap"), " (confirm all), delete the data folders on the "
     "server, revoke the course token."],
]
_LEARNER = [
    ["In Teams, open the trainer's private message and the file ", (bs.cmd, "env-training.txt"),
     "; select all its text and copy it."],
    ["Open a second terminal (opencode stays open; this file never goes through opencode): ",
     (bs.cmd, "nano ~/ai4se/calcapp/.env")],
    ["Paste. On the line ", (bs.cmd, "DEPLOY_USER="), ", write v + your number in the tracking sheet (e.g. ",
     (bs.cmd, "DEPLOY_USER=v07"), "). Save: Ctrl+O, Enter, then Ctrl+X."],
    ["Check: ", (bs.cmd, "cd ~/ai4se/calcapp && git status"), " does not list ", (bs.cmd, ".env"), "; then ",
     (bs.cmd, "grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env"), " prints 1."],
]

_NOTES = [
    ("Trainer action", "Both do it — this slide is the learners' side, the next slide the trainer's side. Send the "
     "file when a learner reaches the appendix, then check the two lines of the learner column with them."),
    ("Why env-training.txt", "Some mail and chat apps hide or refuse a file whose name starts with a dot; the copy "
     "under a plain name arrives intact. The learners paste its text, so the name does not matter on their side."),
    ("Why nano and copy-paste", "On Windows (WSL) the Downloads folder is under /mnt/c/Users/<name>/Downloads, a path "
     "that changes with the machine; pasting into nano works the same on Windows (WSL), Ubuntu and macOS."),
    ("Command — nano ~/ai4se/calcapp/.env", "Opens (or creates) the file .env in CalcApp in the terminal editor nano. "
     "Ctrl+O writes the file (Enter confirms the name), Ctrl+X quits."),
    ("Command — grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env", "Counts the lines that are exactly DEPLOY_USER= followed "
     "by v and two digits: 1 = the identifier is set; 0 = still the placeholder or a typo."),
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


def render(part: str = "learner") -> None:
    """One column per slide (split 2026-12-09, NG: « deux slides si la compression est trop grande »): « learner » =
    who, step 0, the learner's commands and the warning; « trainer » = the trainer's actions, on the next slide."""
    learner = part == "learner"
    title = "Receive the Course File" + ("" if learner else " — Trainer")
    i, head, items = (1, "Learner — one command at a time", _LEARNER) if learner else (0, "Trainer", _TRAINER)
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, title, tag=t.div, toc_lvl="+1", label=title[0] + title[1:].lower())
                with h.cell():
                    st_hover_tooltip(title=f"Trainer notes — {title}", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(63):  # content, tuned by measure (bottom <= 1000 px)
            if learner:
                who("those who deploy, once.")
                before([("Your trainer sent you « env-training.txt » in a private Teams message.",
                         "Tell your trainer your number in the tracking sheet; they send it."),
                        ("Your folder « ~/ai4se/calcapp » exists.", "Ask your trainer: it is set up with you.")])
            else:
                who("the trainer: what happens on the trainer's side of the previous slide.")
            cols = "5% 90% 5%"
            with st_grid(cols=cols, gap="0.6vw", cell_styles=[s.none, bs.hdr_cells[i + 1], s.none]) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            with st_grid(cols=cols, gap="0.6vw", cell_styles=[s.none, bs.body_cells[i + 1], s.none]) as g:
                with g.cell():
                    pass
                _column(g, i, items)
                with g.cell():
                    pass
            st_space("v", "1.5vh")
            with st_grid(cols="5% 90% 5%", cell_styles=bs.warn_cells) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(bs.warn, "Never paste this file into opencode or any chat, never commit it: it can "
                             "change every app on the server. It is revoked after the course.", tag=t.div)
                with g.cell():
                    pass


def build():
    render("learner")
