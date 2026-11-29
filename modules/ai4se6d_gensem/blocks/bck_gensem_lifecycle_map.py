"""Slide — The GSE-One lifecycle and its commands, phase by phase (April p. 65, 67, 71, 78; checked against
gse-one-spec.md §3.10 « Commands by Lifecycle Phase »; NG, j34e « lifecycle=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Lifecycle map styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "lcmap_th")
    phase = Style.create(s.project.titles.table_label, "lcmap_phase")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.table_cell
                       + Style("white-space: nowrap;", "lcmap_nowrap"), "lcmap_cmd")  # a command never splits
    sep = s.project.titles.table_cell
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.body_accent + s.center_txt, "lcmap_foot")
bs = BlockStyles

_COLS = "26% 40% 32%"
ROWS = [
    ("Onboarding", "/gse-hug", "Your profile; the project is set up"),
    ("Discovery and planning", "/gse-collect · /gse-assess · /gse-plan", "What exists, what is missing, the sprint"),
    ("Development", "/gse-reqs · /gse-design · /gse-preview · /gse-tests · /gse-produce", "Specify, design, test, build"),
    ("Quality and delivery", "/gse-review · /gse-fix · /gse-deliver", "Check, fix, ship"),
    ("Capitalisation", "/gse-compound · /gse-integrate", "Learn from the sprint"),
    ("Any time", "/gse-status · /gse-health · /gse-backlog · /gse-pause · /gse-resume …", "Where am I, and the rest"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Point at the row of each exercise: discover (onboarding, "
     "discovery), plan, requirements and design today; tests, production, review, delivery and capitalisation tomorrow."),
    ("Source", "GSE-One spec §3.10 (phases LC00 to LC03 and the cross-cutting commands); April edition p. 65, 67, 71. "
     "The plan is cross-cutting too: the agent keeps it up to date in every phase."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(76):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "One Sprint, Phase by Phase", tag=t.div, toc_lvl="+1",
                             label="The GSE-One lifecycle")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — One Sprint, Phase by Phase", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("Phase", "Commands", "What for"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for phase, cmds, what in ROWS:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.phase, phase)
                    with g.cell():
                        parts = []
                        for i, c in enumerate(cmds.split(" · ")):
                            parts += ([" · "] if i else []) + [(bs.cmd, c)]
                        st_write(bs.sep, *parts)
                    with g.cell(): st_write(bs.txt, what)
            st_space("v", "2vh")
            st_write(bs.foot, "You do not need to remember it: /gse-go finds where you are and proposes the next step.",
                     tag=t.div)
