"""Slide — /gse-reqs, /gse-design, /gse-preview: what each one does and what it writes (April p. 130-134, 137;
checked against gse-one-spec.md §3.6 and §12.1; NG, j34e « reqs=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Requirements, design, preview styles."""
    heading = s.project.titles.heading
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.table_header
                       + s.center_txt, "rdp_cmd")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "rdp_txt")
    out = Style.create(s.text.fonts.font_monospace + s.project.titles.caption + s.center_txt, "rdp_out")
    foot = Style.create(s.project.titles.body_accent + s.center_txt, "rdp_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "rdp_card")
bs = BlockStyles

CARDS = [
    ("/gse-reqs", "First a conversation in plain words, then the requirements: functions and qualities, each with "
                  "acceptance criteria.", "docs/sprints/sprint-01/reqs.md"),
    ("/gse-design", "Components, interfaces, shared state and technical choices; every significant choice goes to "
                    "the decision journal.", "design.md · decisions (DEC-…)"),
    ("/gse-preview", "Shows what will be built before building it: screens, API examples, a diagram — or a minimal "
                     "runnable scaffold.", "preview.md"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. In the exercise the learners answer the agent's "
     "questions in plain words; the requirements are validated at a Gate before design starts."),
    ("Traceability", "Each requirement gets an identifier (REQ-…); tasks and tests point to it, and /gse-status "
     "shows the chain."),
    ("Source", "GSE-One spec §3.6 (Engineering: reqs, design, preview) and §12.1 (sprint files); April edition "
     "p. 130-134, 137."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Requirements, Design, Preview", tag=t.div, toc_lvl="+1",
                             label="/gse-reqs, /gse-design, /gse-preview")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Requirements, Design, Preview", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(3, 1fr)", gap="18px", cell_styles=bs.card) as g:
                for cmd, what, out in CARDS:
                    with g.cell():
                        st_write(bs.cmd, cmd, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.txt, what, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.out, out, tag=t.div)
            st_space("v", "3vh")
            st_write(bs.foot, "Each step ends at a Gate: you validate before the next one starts.", tag=t.div)
