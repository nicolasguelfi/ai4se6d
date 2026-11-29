"""Slide — What most generative SE methods leave out, and what GSE-One adds (April p. 215 « What's missing
everywhere », checked against gse-one-spec.md §1.2 « What GSE-One adds beyond standard agile » and « Positioning »;
NG, j34e « fw=annexe » — this slide in session, the method details in annex later)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Missing pieces styles."""
    heading = s.project.titles.heading
    name = Style.create(s.project.titles.table_header + s.center_txt, "missing_name")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "missing_txt")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "missing_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "missing_card")
bs = BlockStyles

CARDS = [
    ("Capitalisation", "Lessons of a sprint feed the next one: /gse-compound, then /gse-integrate."),
    ("AI integrity", "The agent states its confidence and a devil's advocate challenges its own work."),
    ("Adaptive communication", "Explanations follow your profile: level, language, how much you want to decide."),
    ("Portability", "One method on five coding agents: opencode, Claude Code, Cursor, Codex, Gemini."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The four gaps most methods of the panorama leave open; "
     "they are the reasons the course uses GSE-One."),
    ("Sources", "April edition, p. 215; GSE-One spec §1.2 (what GSE-One adds beyond standard agile: AI integrity "
     "P15-P16, adaptive communication P9, …; positioning: governance, adaptivity, integrity) and the README "
     "(Claude Code, Cursor, opencode, Codex CLI, Gemini CLI)."),
    ("Honesty", "This is the trainer's reading of the panorama, and GSE-One is the trainer's own method: say so."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(102):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What Most Methods Leave Out", tag=t.div, toc_lvl="+1",
                             label="What most methods leave out")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What Most Methods Leave Out", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "3vh")
            with st_grid(cols="repeat(2, 1fr)", gap="20px", cell_styles=bs.card) as g:
                for name, text in CARDS:
                    with g.cell():
                        st_write(bs.name, name, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.txt, text, tag=t.div)
            st_space("v", "3vh")
            st_write(bs.foot, "The trainer's reading of the panorama — and GSE-One is the trainer's own method.",
                     tag=t.div)
