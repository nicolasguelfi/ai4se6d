"""Slide — Update GSE-One (v0.93.6), part 1: save and quit opencode, update the kit and the tutor's GSE-One copy
(day 4, 09:15, when the laptops open; part 2 = bck_gse_update_v0936_install). Steps rehearsed by ss2-ul-gse,
2026-12-03 evening. NG, 2026-12-03: learners only, simple and directive — every learner runs the same commands, no
« if » (the reading copy is refreshed for everyone; /gse-pause commits the pending work, so git status is clean)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Update styles: numbered step lines and large code blocks (also used by part 2)."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.body + Style("text-align: left; hyphens: none;", "gseup_step_al"),
                        "gseup_step")
    num = Style.create(s.bold + s.project.colors.highlight, "gseup_num")
    accent = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "gseup_accent")
bs = BlockStyles

_CMD = (
    "~/ai4se/ai4se-kit/tutor update\n"
    "rm -rf ~/ai4se/gensem && sh ~/ai4se/ai4se-kit/setup-learner.sh"
)

_NOTES = [
    ("Trainer action", "Learners do it — first thing when the laptops open; about 10 minutes with the next slide. "
     "Before the session: GSE-One v0.93.6 is published (tag and main) and the kit is pushed."),
    ("What changes in v0.93.6", "Emergency guardrails are absolute: the agent refuses, with no override; a user "
     "who still wants the action runs it outside the agent. A Hard stop's exit is « Override — proceed anyway », "
     "with a one-sentence reason recorded as a DEC-. One DEC- format in .gse/decisions.md. P5: the project level is "
     "the backlog; GSE-One plans one sprint at a time."),
    ("Command — /gse-pause", "Commits the work in progress and saves a checkpoint, so the project has no "
     "uncommitted change before the install. If GSE-One asks how to secure changes on main, take the recommended "
     "option (a rescue branch)."),
    ("Command — /exit", "Quits opencode; the same in the tutor window (also opencode). opencode reads the GSE-One "
     "files when it starts: it sees the new version only after a restart (next slide)."),
    ("Command — ~/ai4se/ai4se-kit/tutor update", "Downloads the latest course kit with git pull (it now pins "
     "GSE-One v0.93.6)."),
    ("Command — rm -rf ~/ai4se/gensem && sh ~/ai4se/ai4se-kit/setup-learner.sh", "Deletes the old reading copy of "
     "GSE-One that the tutor reads, then setup-learner.sh clones v0.93.6 again. It is the « fix: » line that tutor "
     "update would print: everyone has v0.93.5, so everyone runs it."),
    ("No « Or ask opencode » here", "opencode is closed during the update: every step is typed in the terminal."),
    ("Source", "ss2-ul-gse, 2026-12-03 evening: rehearsal of the reinstall v0.93.5 → v0.93.6 on a CalcApp with "
     "sprint 1 delivered (.gse/ byte-identical, code untouched); kit tutor and setup-learner.sh."),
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
        with st_zoom(125):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.step, (bs.num, "1. "), "In opencode, type ", (bs.accent, "/gse-pause"), ", then ",
                     (bs.accent, "/exit"), ". In the tutor window, type ", (bs.accent, "/exit"), ".", tag=t.div)
            st_space("v", "2vh")
            st_write(bs.step, (bs.num, "2. "), "In a terminal, run:", tag=t.div)
            with st_zoom(160):  # readable in the room; longest line on one line
                st_code(s.none, code=_CMD, language="bash", line_numbers=False)
            st_space("v", "2vh")
            st_write(bs.step, (bs.num, "3. "), "Go to the next slide.", tag=t.div)
