"""Slide — Update GSE-One (v0.93.6), part 1: quit opencode, update the kit, clean git status (day 4, 09:15, when the
laptops open; part 2 = bck_gse_update_v0936_install). Steps rehearsed by ss2-ul-gse, 2026-12-03 evening.
Learners only, copyable commands, rescues for the likely failures (NG, 2026-12-03: the trainer column was noise on a
slide the participants see)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


def _fill(rgb, hexa, alpha, key):
    base = Style(f"background-color: rgba({rgb}, {alpha}); border: 2px solid {hexa}; border-radius: 14px; "
                 "padding: 0.8vh 0.9vw; box-sizing: border-box; hyphens: none;", f"gseup_fill_{key}")
    return Style.create(base + s.container.layouts.vertical_center_layout, f"gseup_fill_{key}_c")


class BlockStyles:
    """Update styles: a body line, a large code block, a rescue grid (amber « If », green « Do »)."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "gseup_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "gseup_cmd_fg"), "gseup_cmd")
    accent = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "gseup_accent")
    rescue_cells = [s.none, _fill("243, 156, 18", "#F39C12", 0.22, "if"), _fill("39, 174, 96", "#27AE60", 0.16, "do"),
                    s.none]
    rescue_if = Style.create(s.project.titles.table_cell + s.bold + Style("color: #FFE2B0; hyphens: none;",
                             "gseup_if_fg"), "gseup_if")
    rescue_do = Style.create(s.project.titles.table_cell + Style("color: #BFF0D2; hyphens: none;", "gseup_do_fg"),
                             "gseup_do")
bs = BlockStyles


def rescues(rows, cols="5% 30% 60% 5%", code_zoom=115):
    """Likely failures, one coloured row each: « If … » (amber) → « do … » (green), with an optional copyable
    command under the action; also used by part 2."""
    for row in rows:
        cond, action, code = (row + (None,))[:3]
        with st_grid(cols=cols, gap="0.5vw", cell_styles=bs.rescue_cells) as g:
            with g.cell():
                pass
            with g.cell():
                st_write(bs.rescue_if, *cond, tag=t.div)
            with g.cell():
                st_write(bs.rescue_do, *action, tag=t.div)
                if code:
                    with st_zoom(code_zoom):
                        st_code(s.none, code=code, language="bash", line_numbers=False)
            with g.cell():
                pass
        st_space("v", "0.8vh")


_CMD = (
    "~/ai4se/ai4se-kit/tutor update\n"
    "cd ~/ai4se/calcapp && git status"
)

_RESCUES = [
    (["tutor update prints a ", (bs.cmd, "fix:"), " line"],
     ["Copy the whole line and run it as printed (it refreshes the GSE-One copy the tutor reads)."]),
    (["git status lists changed files"],
     ["Put them aside: ", (bs.cmd, "git stash"), " — you take them back at the end of the next slide."]),
]

_NOTES = [
    ("Trainer action", "Learners do it — first thing when the laptops open, before /gse-resume; about 10 minutes "
     "with the next slide. Before the session: GSE-One v0.93.6 is published (tag and main) and the kit is pushed."),
    ("What changes in v0.93.6", "Emergency guardrails are absolute: the agent refuses, with no override; a user "
     "who still wants the action runs it outside the agent. A Hard stop's exit is « Override — proceed anyway », "
     "with a one-sentence reason recorded as a DEC-. One DEC- format in .gse/decisions.md. P5: the project level is "
     "the backlog; GSE-One plans one sprint at a time."),
    ("Why quit opencode first", "opencode reads the GSE-One files when it starts: it sees the new version only "
     "after a restart (next slide)."),
    ("Command — /exit", "Typed in opencode and in the tutor window (also opencode): quits it."),
    ("Command — ~/ai4se/ai4se-kit/tutor update", "Downloads the latest course kit with git pull, then checks the "
     "reading copy of GSE-One (~/ai4se/gensem); if it is old, it prints a fix: line (rm -rf of that copy, then "
     "setup-learner.sh, which clones it again) with the right path."),
    ("Command — cd ~/ai4se/calcapp && git status", "Goes into CalcApp and lists the files changed since the last "
     "commit; « nothing to commit, working tree clean » = ready for the next slide."),
    ("Why a clean git status", "The install changes files that git tracks (.opencode/, AGENTS.md); they are "
     "committed on their own on the next slide. Uncommitted work before switching branch is a Hard guardrail."),
    ("Command — git stash", "Puts the uncommitted changes aside; git stash pop brings them back."),
    ("No « Or ask opencode » here", "opencode is closed during the update: every step is typed in the terminal."),
    ("Source", "ss2-ul-gse, 2026-12-03 evening: rehearsal of the reinstall v0.93.5 → v0.93.6 on a CalcApp with "
     "sprint 1 delivered (.gse/ byte-identical, code untouched)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Update GSE-One (v0.93.6)", tag=t.div, toc_lvl="+1",
                             label="Update GSE-One (v0.93.6)")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Update GSE-One (v0.93.6)", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(100):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.body, "Quit opencode and the tutor window: type ", (bs.accent, "/exit"),
                     " in each. Then, in a terminal:", tag=t.div)
            with st_zoom(190):  # readable in the room; longest line on one line
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_write(bs.body, "Ready when ", (bs.accent, "git status"), " prints ",
                     (bs.accent, "nothing to commit"), ".", tag=t.div)
            st_space("v", "1.5vh")
            rescues(_RESCUES)
