"""Slide — Command form: the slides write /gse:…, in opencode you type /gse-… (decision P3, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Command form styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "command_form_body")
    big = Style.create(s.project.titles.stat_hero_primary, "command_form_big")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "command_form_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "command_form_foot")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Say it once, clearly: the next slides may show /gse:plan; "
     "in opencode learners always type /gse-plan."),
    ("Why two forms", "The GSE-One documentation uses the Claude Code form (/gse:…); opencode names the same "
     "commands with a dash (/gse-…)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(122):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "One Command Form", tag=t.div, toc_lvl="+1", label="Command form in opencode")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — One Command Form", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "Some slides show ", (bs.cmd, "/gse:plan"), " — the Claude Code form.", tag=t.div)
            st_write(bs.big, "/gse-plan", tag=t.div)
            st_write(bs.body, "In opencode, always type the dash form: ", (bs.cmd, "/gse-…"), tag=t.div)
            st_write(bs.foot, "Same command, same behaviour — only the separator changes.", tag=t.div)
