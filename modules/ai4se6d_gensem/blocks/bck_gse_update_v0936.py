"""Slide — Update GSE-One (v0.93.6), part 1: quit, kit, clean git status (day 4, 09:15, when the laptops open;
part 2 = bck_gse_update_v0936_install; NG via ss2-ul-gse, 2026-12-03 evening: the slides follow GSE-One v0.93.6, « the slides must contain
everything: learner AND trainer actions »). Steps rehearsed by ss2-ul-gse, 2026-12-03 evening."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# Grid design (NG, 2026-12-02): two empty 5% margins; one colour per column — blue = the trainer, green = the
# learner — header fill stronger, light text in the column's colour.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "tr"), ("39, 174, 96", "#27AE60", "#BFF0D2", "le")]


def _fill(rgb, hexa, alpha, border, key, center=True):
    base = Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
                 "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"gseup_fill_{key}")
    return Style.create(base + s.container.layouts.vertical_center_layout + (s.center_txt if center else s.none),
                        f"gseup_fill_{key}_c")


class BlockStyles:
    """Update styles: a two-colour grid between two 5% margins."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    body_cells = [s.none] + [_fill(rgb, hexa, 0.16, 2, f"b_{k}", center=False) for rgb, hexa, _, k in _TONES] \
        + [s.none]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"gseup_hfg_{k}"),
                        f"gseup_hdr_{k}") for _, _, light, k in _TONES]
    txt = [Style.create(s.project.titles.table_cell + Style(f"color: {light}; hyphens: none;", f"gseup_tfg_{k}"),
                        f"gseup_txt_{k}") for _, _, light, k in _TONES]
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "gseup_cmd_fg"), "gseup_cmd")
bs = BlockStyles

_TRAINER = [
    ["Announce the update and why: GSE-One v0.93.6 corrects the method for the mini-project (an Emergency "
     "guardrail is refused, with no override; one format for the decision journal; one sprint planned at a time)."],
    ["Walk around: before the install (next slide), ", (bs.cmd, "git status"), " in ", (bs.cmd, "~/ai4se/calcapp"),
     " prints « nothing to commit »."],
    ["Mini-projects installed from today get v0.93.6 by themselves: nothing to do for them."],
]
_LEARNER = [
    ["Quit opencode and the tutor window: type ", (bs.cmd, "/exit"), " in each."],
    ["Update the kit: ", (bs.cmd, "~/ai4se/ai4se-kit/tutor update")],
    ["It prints a ", (bs.cmd, "fix:"), " line for GSE-One? Copy that line and run it as printed (it replaces the "
     "reading copy ", (bs.cmd, "~/ai4se/gensem"), " used by the tutor)."],
    ["Check that nothing is pending in your CalcApp: ", (bs.cmd, "cd ~/ai4se/calcapp && git status"),
     " prints « nothing to commit ». Otherwise commit your work first, or put it aside with ", (bs.cmd, "git stash"),
     "."],
]

_NOTES = [
    ("Trainer action", "Both do it — the trainer column is the trainer's, the learner column the learners'. "
     "First thing when the laptops open, before /gse-resume. About 10 minutes with the next slide."),
    ("What changes in v0.93.6", "Emergency guardrails are absolute: the agent refuses, with no override; a user "
     "who still wants the action runs it outside the agent (dedicated commands such as /gse-deploy --destroy keep "
     "their own confirmation). A Hard stop's exit is « Override — proceed anyway », with a one-sentence reason "
     "recorded as a DEC-. One DEC- format in .gse/decisions.md; at a Gate every option shows its 3 horizons, only "
     "the chosen one is recorded. P5: the project level is the backlog (goals in docs/intent.md, ordered work in "
     ".gse/backlog.yaml); GSE-One plans one sprint at a time."),
    ("Why quit opencode first", "opencode reads the GSE-One files when it starts: it sees the new version only "
     "after a restart."),
    ("Why a clean git status", "The install changes files that git tracks (.opencode/, AGENTS.md); they are "
     "committed on their own on the next slide. Uncommitted work before switching branch is a Hard guardrail."),
    ("Command — /exit", "Typed in opencode (and in the tutor window, which is also opencode): quits it."),
    ("Command — ~/ai4se/ai4se-kit/tutor update", "Downloads the latest course kit with git pull, then checks the "
     "reading copy of GSE-One (~/ai4se/gensem); if it is old, it prints a fix: line with the right path."),
    ("The fix: line", "rm -rf of the reading copy ~/ai4se/gensem, then setup-learner.sh, which clones it again. "
     "Copy and run it as printed; no fix: line = nothing to do."),
    ("Command — cd ~/ai4se/calcapp && git status", "Goes into CalcApp and lists the files changed since the last "
     "commit; « nothing to commit, working tree clean » = ready."),
    ("Command — git stash", "Puts the uncommitted changes aside; git stash pop brings them back after the update."),
    ("No « Or ask opencode » here", "opencode is closed during the update: every step is typed in the terminal."),
    ("Source", "ss2-ul-gse, 2026-12-03 evening: rehearsal of the reinstall v0.93.5 → v0.93.6 on a CalcApp with "
     "sprint 1 delivered (.gse/ byte-identical, code untouched)."),
]


def column(g, i, items):
    """One ordered list in a coloured cell; i = 0 trainer, 1 learner (also used by part 2)."""
    with g.cell():
        with st_list(l_style=bs.txt[i], li_style=bs.txt[i], list_type=lt.ordered) as lst:
            for item in items:
                with lst.item():
                    st_write(bs.txt[i], *item)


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
        with st_zoom(78):  # content, tuned by measure (bottom <= 1000 px)
            cols = "5% calc(38% - 0.3vw) calc(52% - 0.3vw) 5%"
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                with g.cell():
                    pass
                for i, head in enumerate(("Trainer", "Learner — one command at a time")):
                    with g.cell():
                        st_write(bs.hdr[i], head, tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            with st_grid(cols=cols, gap="0.6vw", cell_styles=bs.body_cells) as g:
                with g.cell():
                    pass
                column(g, 0, _TRAINER)
                column(g, 1, _LEARNER)
                with g.cell():
                    pass
