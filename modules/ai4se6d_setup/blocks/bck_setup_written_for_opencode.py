"""Slide — The course is written for opencode; the main differences for Claude Code, Cursor and Codex (NG, planche
j34f « kitgse=B », 2026-11-29). Facts from the gensem README at v0.93.5 (« Install » table and « Your first session »),
confirmed by ss2-ul-gse from install.sh l.11 and l.86-92."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Written for opencode styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "wfo_body")
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "wfo_th")
    lbl = s.project.titles.table_label
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.project.titles.table_cell
                       + s.center_txt, "wfo_cmd")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "wfo_txt")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "wfo_foot")
bs = BlockStyles

_COLS = "22% 26% 22% 28%"
ROWS = [
    ("opencode (this course)", "GSE_PLATFORM=opencode", "/gse-go", ".opencode/"),
    ("Claude Code", "GSE_PLATFORM=claude", "/gse:go", ".claude/ — then /reload-plugins"),
    ("Cursor", "GSE_PLATFORM=cursor", "/gse-go", ".cursor/"),
    ("Codex", "GSE_PLATFORM=codex", "$gse-go or /skills", ".codex/ + .agents/skills/ — approve /hooks once"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Everything in the slides, sheets and kit is written for "
     "opencode: commands are typed /gse-…, the files are in .opencode/. A learner who uses another agent at work "
     "translates with this table."),
    ("Rules file", "opencode and Codex read AGENTS.md; Claude Code reads CLAUDE.md; Cursor reads its rules in "
     ".cursor/rules/ (and AGENTS.md)."),
    ("Gemini CLI", "Also supported: GSE_PLATFORM=gemini, commands /gse:go, files in .gemini/, accept the folder "
     "trust prompt at first launch."),
    ("Source", "gensem README at v0.93.5 (« Install » table, « Your first session ») and install.sh (GSE_PLATFORM "
     "accepts claude, cursor, opencode, codex, gemini, all). One install per project; every agent also writes "
     ".gse/registry."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(84):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Written for opencode", tag=t.div, toc_lvl="+1",
                             label="Written for opencode")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Written for opencode", entries=_NOTES,
                                     position="left", width="50vw")
            st_write(bs.body, "All the commands of this course are written for opencode. With another coding agent, "
                     "GSE-One works the same — only these details change:", tag=t.div)
            st_space("v", "2vh")
            with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_header_cell) as g:
                for head in ("Agent", "Install with", "Commands", "Files in the project"):
                    with g.cell():
                        st_write(bs.hdr, head)
            for agent, plat, cmd, files in ROWS:
                with st_grid(cols=_COLS, gap="6px", cell_styles=s.project.containers.table_normal_cell) as g:
                    with g.cell(): st_write(bs.lbl, agent)
                    with g.cell(): st_write(bs.cmd, plat)
                    with g.cell(): st_write(bs.cmd, cmd)
                    with g.cell(): st_write(bs.txt, files)
            st_space("v", "2vh")
            st_write(bs.foot, "The GSE-One documents write /gse:go (Claude Code's form): in opencode, type /gse-go.",
                     tag=t.div)
