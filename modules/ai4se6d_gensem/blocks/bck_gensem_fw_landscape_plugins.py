"""Slide — The Methodological Landscape (2/2): process plugins are hybrids — they adapt agile practices and add
mechanisms designed for agents (NG, planche j34h « slide=A, découper en deux » and « notes=A », 2026-12-01).

GSE-One: the inherited / added lists come from gse-one-spec.md §1.2 (« How GSE-One adapts agile », « What GSE-One adds
beyond standard agile »). Compound Engineering: its six phases come from its repository (references.bib
« compound-engineering »); the link with the agile retrospective is the course's reading, not a claim of Every — hence
« echoes » on screen and the note « our reading »."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Process plugins styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    keyword = s.project.titles.keyword
    label = s.project.titles.label
    cat_label = Style.create(s.Large + s.bold + s.project.colors.highlight, "gs_fwp_cat_label")
    name = Style.create(s.project.titles.keyword + s.Large + s.center_txt, "gs_fwp_name")
    message = Style.create(s.project.titles.body_accent + s.center_txt, "gs_fwp_message")
bs = BlockStyles

_PLUGINS = [
    ("GSE-One", "Inherits from agile:", "sprints, backlog, user stories with acceptance criteria, retrospective",
     "Adds for agents:", "Gates on risky decisions, AI-integrity checks, a complexity budget, three modes"),
    ("Compound Engineering", "Echoes agile:", "a plan → work → review loop, lessons learned after each cycle",
     "Adds for agents:", "each lesson written into the agent's rules, so the next cycle starts smarter"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: a process plugin is not a third, separate "
     "family. It takes known practices (mostly agile) and adds what is needed when the developer works with an "
     "agent. « Plugin » says how the method is delivered — installed inside your coding agent — not where it comes "
     "from. Ask: « which of these words did you already use on day 2? »"),
    ("Process plugin", "A method packaged as a plugin for coding agents: commands, rules and checks the agent follows "
     "inside your project. The same method can be installed in several agents (opencode, Claude Code, Cursor…)."),
    ("Hybrid", "Partly an adaptation of agile, partly new: the adapted part makes it familiar, the new part covers "
     "what agile never had to handle — a teammate that can hallucinate, flatter you, or produce a lot of code very "
     "fast."),
    ("GSE-One — what it inherits", "Its specification (§1.2) maps agile to GSE-One: the sprint is bounded by a "
     "budget of complexity points instead of two weeks; the user is the product owner and the agent the facilitator "
     "(the Scrum master's role); user stories become testable requirements (REQ- with Given / When / Then acceptance criteria); the "
     "Definition of Done becomes guardrails the agent enforces; the retrospective becomes /gse-compound; pair "
     "programming becomes human + agent."),
    ("GSE-One — what it adds", "Things standard agile does not have: AI integrity (confidence levels, a devil's "
     "advocate review that hunts the agent's own errors), Gates that keep risky decisions human, a complexity budget "
     "that blocks scope creep, three modes (Micro, Lightweight, Full) that scale the ceremony to the project, and "
     "knowledge transfer to the user during the work."),
    ("Compound Engineering", "Every Inc. (2025): a plugin with six phases — brainstorm, plan, work, simplify, review, "
     "compound. In the compound phase the lessons of the cycle are written into the agent's instructions and "
     "documentation, so each cycle makes the next one easier: the knowledge « compounds »."),
    ("« Echoes agile » — our reading", "Every does not present Compound Engineering as an agile method. The plan → "
     "work → review loop and the lessons written down after each cycle recall the agile iteration and its "
     "retrospective: that link is the course's reading, say it as such."),
    ("Next slide", "The comparison table rates both plugins with the other methods: Compound Engineering just "
     "above GSE-One."),
    ("Source", "GSE-One spec §1.2 (« How GSE-One adapts agile », « What GSE-One adds beyond standard agile »); "
     "Compound Engineering plugin repository (bibliography: compound-engineering)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as g:
            with g.cell():
                with st_zoom(80):
                    st_write(bs.heading, "The Methodological Landscape (2/2)", tag=t.div, toc_lvl="+1")
            with g.cell():
                st_hover_tooltip(title="Trainer notes — The Methodological Landscape (2/2)", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(78):
            st_space("v", "2vh")
            with st_block(s.project.containers.cell_active_bg + s.project.containers.cell_pad_md):
                st_write(bs.cat_label, "Process Plugins",
                         (bs.body, " — a method installed inside your coding agent: agile practices adapted, "
                                   "plus new mechanisms designed for agents"), tag=t.div)
                st_space("v", 1)
                with st_grid(cols="repeat(auto-fit, minmax(420px, 1fr))", gap="16px",
                             cell_styles=s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md) as g:
                    for name, inh_lbl, inherits, add_lbl, adds in _PLUGINS:
                        with g.cell():
                            st_write(bs.name, name, tag=t.div)
                            st_space("v", 1)
                            st_write(bs.body, (bs.label, inh_lbl + " "), inherits, tag=t.div)
                            st_space("v", 1)
                            st_write(bs.body, (bs.label, add_lbl + " "), adds, tag=t.div)
            st_space("v", 2)
            st_write(bs.message, "We’ll compare all these methods, then deep-dive into GSE-One.")
