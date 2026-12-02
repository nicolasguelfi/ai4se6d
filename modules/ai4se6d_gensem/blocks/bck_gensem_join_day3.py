"""Slide — Day 3 practice, Phase 1: install your toolchain (only for whoever joins on day 3).

NG, 2026-12-02: the day-3 practice starts with atomic, numbered phases; only the first phases may concern part of
the room, and the only instruction to skip is « go to Phase N »; every later phase is for everyone.
Phase 1 = toolchain (newcomers) · Phase 2 = a clean CalcApp (newcomers and whoever restarts clean) ·
Phases 3-6 = everyone (tutor and starter, GitHub, GSE-One, orientation page)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Phase 1 — styles."""
    heading = s.project.titles.heading
    num = Style.create(s.project.titles.table_label + s.center_txt, "join_day3_num")
    txt = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "join_day3_cmd")
    url = Style.create(s.project.titles.caption + s.text.fonts.font_monospace + s.project.colors.accent
                       + s.center_txt, "join_day3_url")
    skip = Style.create(s.project.titles.body + s.bold + s.project.colors.highlight + s.center_txt, "phase_skip")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "join_day3_foot")
bs = BlockStyles

_INSTALL_URL = "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/hd02-day1-pm.md"

_NOTES = [
    ("Trainer action",
     "Only for whoever joins the course on day 3: everyone who installed on day 1 goes straight to Phase 2. Sit the "
     "newcomer next to someone who was there on days 1-2. The installation takes about 75 minutes: they join the "
     "exercise « Discover GSE-One » late, which is expected."),
    ("The phases of this start",
     "Phase 1 toolchain (newcomers) · Phase 2 a clean CalcApp (newcomers, and whoever wants to restart clean) · "
     "Phases 3 to 6 for everyone: tutor and starter, CalcApp on GitHub, GSE-One in CalcApp, orientation page. The "
     "only instruction to skip is « go to Phase N »."),
    ("Step 1 — the toolchain",
     "The day-1 installation, nine steps 0 to 8 with a « Done when » each: terminal, git and curl, opencode 2, "
     "Node.js, the model key, the course kit, GSE-One in a test project, GitHub (account, gh auth login, git "
     "identity), the check, the tutor window. All on GitHub in the kit's hd02-day1-pm.md « Installation in the "
     "room » (the address on the slide)."),
    ("Step 2 — the check",
     "Run from ~/ai4se/gse-check, the test project of installation step 5, as on day 1 (step 7): the script looks for "
     "the GSE-One plugin in the current folder, so from ~/ai4se its GSE-One line is red although the install worked. "
     "All green before Phase 2; a red line names the step of day 1 to redo."),
    ("Command — cd ~/ai4se/gse-check",
     "Goes into the test project of installation step 5, where GSE-One was installed on day 1."),
    ("Command — sh ~/ai4se/ai4se-kit/check-learner.sh",
     "Runs the course check script (sh runs a script file): one green or red line per tool of the installation."),
    ("Days 1-2 in short",
     "The kit's syllabus, one sheet per half-day: hd01 to hd04 on GitHub "
     "(https://github.com/nicolasguelfi/ai4se-kit/tree/main/syllabus). Enough to follow day 3."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(80):
                st_write(bs.heading, "Phase 1 — Install Your Toolchain", tag=t.div, toc_lvl="+1",
                         label="Phase 1 — Install your toolchain")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Phase 1 — Install Your Toolchain", entries=_NOTES,
                                 position="left", width="55vw")
        with st_zoom(100):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.skip, "Installed on day 1? Go to Phase 2.", tag=t.div)
            st_space("v", "2vh")
            row_grid("6% 90%", rows=[
                [(bs.num, "1"), (bs.txt, "Install your toolchain: « Installation in the room », nine steps (about 75 "
                                 "minutes)")],
            ])
            st_write(bs.url, _INSTALL_URL, tag=t.div, link=_INSTALL_URL)
            st_space("v", "2vh")
            row_grid("6% 90%", rows=[
                [(bs.num, "2"), (bs.txt, "Check: ", (bs.cmd, "cd ~/ai4se/gse-check && sh ~/ai4se/ai4se-kit/check-learner.sh"),
                                 " — all green")],
            ])
            st_space("v", "2vh")
            st_write(bs.foot, "Days 1-2 in short: the kit's syllabus, sheets hd01 to hd04.", tag=t.div)
