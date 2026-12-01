"""Slide — After the course: GSE-One goes with you — other agents, /gse-learn, your own settings (April p. 198-203,
209-212; checked against the gensem README and gse-one-spec.md §3.3 and §13; NG, j34e « beyond=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Beyond styles."""
    heading = s.project.titles.heading
    name = Style.create(s.project.titles.table_header + s.center_txt, "beyond_name")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "beyond_txt")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "beyond_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "beyond_card")
bs = BlockStyles

CARDS = [
    ("Your agent", "GSE-One also runs in Claude Code, Cursor, Codex and Gemini: same method, a different command "
                   "form (see « Written for opencode », day 1)."),
    ("Keep learning", "/gse-learn git branching: a 5-minute or 15-minute session on your project; "
                      "/gse-learn --roadmap: what you learned, what is next."),
    ("Make it yours", "In .gse/config.yaml: the mode, the budget, the guardrails, the test strategy — "
                      "the method adapts to your team and your domain."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One minute; link it to the Monday-morning plan: one of "
     "these three is a good first step at work."),
    ("Your agent", "GSE-One installs in five coding agents: opencode (this week), Claude Code (Anthropic), "
     "Cursor (an AI code editor), and — still experimental — Codex CLI (OpenAI) and Gemini CLI (Google). Same "
     "commands, a different form: /gse-plan in opencode and Cursor, /gse:plan in Claude Code and Gemini CLI, "
     "$gse-plan in Codex."),
    ("Command — /gse-learn git branching", "Starts a learning session on a topic, here « git branching » (any topic "
     "in plain words works). Quick mode: about 5 min, key ideas applied to the current project; deep mode: about "
     "15 min, with a small exercise in the project. Sessions are recorded in the user's competency map."),
    ("Option — --roadmap", "/gse-learn --roadmap shows the competency map: what the user has learned, the gaps "
     "left, and what GSE-One recommends next (about 2 min)."),
    (".gse/config.yaml", "The project's GSE-One settings file, in the hidden .gse folder. Examples: lifecycle.mode "
     "(micro, lightweight, full), complexity.budget_per_sprint (10 points by default), guardrails.sensitivity "
     "(relaxed, standard, strict), testing.strategy (acceptance test first or test after). /gse-hug --update "
     "changes the profile; the file can also be edited by hand."),
    ("Business Source License 1.1", "The licence of GSE-One: anyone may read, copy and modify the code, and use it "
     "to manage and develop their own software projects; offering it as a hosted service to others is not "
     "allowed. On 2030-11-29 it becomes Apache 2.0, a standard open-source licence."),
    ("Source", "gensem README (five coding agents, per-agent install); GSE-One spec §3.3 (/gse:learn: quick ~5 min, "
     "deep ~15 min, roadmap) and §13 (configuration and customisation); LICENSE file of the gensem repository; April edition p. 198-203 (« GSE-One "
     "everywhere », /gse:learn) and p. 209-212 (specialising GSE-One)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(115):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "GSE-One Goes With You", tag=t.div, toc_lvl="+1",
                             label="After the course")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — GSE-One Goes With You", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "3vh")
            with st_grid(cols="repeat(3, 1fr)", gap="18px", cell_styles=bs.card) as g:
                for name, text in CARDS:
                    with g.cell():
                        st_write(bs.name, name, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.txt, text, tag=t.div)
            st_space("v", "3vh")
            st_write(bs.foot, "Its source: github.com/nicolasguelfi/gensem (Business Source License 1.1)", tag=t.div)
