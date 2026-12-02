"""Slide — The details of the GSE-One plugin are in the kit's guide syllabus/gse-guide.md: which section answers
which question (NG, 2026-12-02: interim solution before the « GSE-One in Detail » module, issue #6; guide checked
against gensem v0.93.5 and completed by ss2-ul-gse, kit 79ea5fd, § 8 « What the plugin installs in opencode »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """GSE guide styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "gse_guide_th")
    txt = s.project.titles.table_cell
    sec = Style.create(s.project.titles.table_label + s.center_txt, "gse_guide_sec")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "gse_guide_foot")
    url = Style.create(s.project.titles.caption + s.text.fonts.font_monospace + s.project.colors.accent + s.center_txt
                       + Style("white-space: nowrap;", "gse_guide_nowrap"), "gse_guide_url")
bs = BlockStyles

_ROWS = [
    ("What was installed, and what acts without the agent?", "§ 8"),
    ("What does a /gse-… command do, step by step?", "§ 4"),
    ("Who reviews, who coaches, who runs as a sub-agent?", "§ 5"),
    ("Which GSE-One document answers my question?", "§ 1"),
    ("How do I search the specification?", "§ 7"),
]

_NOTES = [
    ("Trainer action", "Read and comment — 1 minute, nothing to type now. Learners open the guide in a browser tab "
     "and keep it next to the orientation page until day 6; they use it during the exercises of days 3-4 and in "
     "their project on days 5-6."),
    ("Why this guide", "The slides show the method; the guide lists every part of the GSE-One plugin and says where "
     "the full text is. It is checked against GSE-One v0.93.5, the version the course installs."),
    ("§ 8 — What the plugin installs", "Category by category: AGENTS.md (the orchestrator, read on every request), "
     "the 24 skills and commands, the specialised agents, the hooks file (plain code: blocks a commit on main and "
     "a force push), 29 templates, 5 scripts, 3 reference notes, the permissions in opencode.json. Key line: code "
     "acts without the model (hooks, scripts); instructions are applied by the model (AGENTS.md, skills, agents)."),
    ("§ 4 and § 5", "One row per command, with its file in the GSE-One source; one row per agent, and which ones run "
     "as sub-agents in their own context (review perspectives, devil's advocate, one per task in /gse-produce)."),
    ("Sub-agent", "A separate session the coding agent starts with its own instructions and a fresh context, without "
     "the conversation history; it works on its own and returns a report."),
    ("§ 7 — Search recipes", "Ready-made git grep commands into the GSE-One clone (~/ai4se/gensem); the tutor window "
     "uses the same recipes. Never read the specification whole: it is about 270 KB."),
    ("Where it lives", "In the kit: ~/ai4se/ai4se-kit/syllabus/gse-guide.md, also on GitHub at "
     "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md (the address on the slide). The "
     "tutor window reads the kit too."),
    ("Source", "Kit syllabus/gse-guide.md (commit 79ea5fd); GSE-One v0.93.5: INSTALL-OPENCODE.md § 3, "
     "plugins/gse-guardrails.ts, orchestrator « Context Architecture »."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):  # the title: same size as the neighbouring slides
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Find GSE-One's Details in Your Guide", tag=t.div, toc_lvl="+1",
                             label="GSE-One guide")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Find GSE-One's Details in Your Guide", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(106):  # content, tuned by measure (bottom <= 1000 px)
            row_grid("71% 25%", header=[(bs.hdr, "Your question"), (bs.hdr, "In gse-guide.md")],
                     rows=[[(bs.txt, question), (bs.sec, section)] for question, section in _ROWS])
            st_space("v", "1vh")
            st_write(bs.foot, "Open it now and keep the tab open until day 6:", tag=t.div)
            st_write(bs.url, "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md", tag=t.div,
                     link="https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/gse-guide.md")
            st_write(bs.foot, "Or ask your tutor window: « Using gse-guide.md, tell me what /gse-review does ».",
                     tag=t.div)
