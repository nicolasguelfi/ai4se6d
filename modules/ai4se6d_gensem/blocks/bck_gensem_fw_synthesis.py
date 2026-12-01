"""Slide — Synthesis: which framework? Comparison table."""
# @guideline: minimalist-visual + maximize-viewport
# @pattern: ptn_comparison_table
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """Framework synthesis table styles."""
    heading = s.project.titles.slide_title + s.center_txt
    header_text = s.project.titles.table_header
    cell_text = s.project.titles.table_cell
    label = s.project.titles.table_label
    label_active = s.project.titles.table_label_active
    weak = Style.create(
        s.project.titles.table_cell + s.project.colors.critical,
        "gs_synth_weak",
    )
    discussion = Style.create(
        s.project.titles.body_accent + s.center_txt,
        "gs_synth_discussion",
    )
bs = BlockStyles

_WEAK = "\u2717"  # ✗

_HEADERS = ("Framework", "Practical", "Agile", "Tool Support", "Enterprise", "Learning effort")

_ROWS = [
    ("AgileGen", "\u2713", "\u2713\u2713", "\u2717", "\u2717", "Medium", False),
    ("Agentic DevOps", "\u2717", "\u2713", "\u2713\u2713", "\u2713\u2713", "High", False),
    ("SE 3.0", "\u2717", "\u2717", "\u2717", "\u2713", "High", False),
    ("V-Bounce", "\u2713", "\u2713", "\u2717", "\u2717", "Medium", False),
    ("Promptware Engineering", "\u2713\u2713", "\u2713", "\u2713", "\u2713", "Low", False),
    ("Compound Engineering", "\u2713\u2713", "\u2713", "\u2713\u2713", "\u2713", "Low", False),
    ("GSE-One", "\u2713\u2713", "\u2713\u2713", "\u2713\u2713", "\u2713\u2713", "Low", True),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read one row and one column, not the whole table; then "
     "ask the discussion question at the bottom."),
    ("Generative software engineering", "Building software with AI agents that generate the artefacts, under human "
     "control. Methodology = method: a defined way of working."),
    ("Symbols", "✓✓ = strong, ✓ = partial, ✗ (red) = weak or only theoretical."),
    ("Practical", "Can a team apply it tomorrow, with concrete steps and examples?"),
    ("Agile", "Does it work in short iterations with frequent feedback, as Scrum does?"),
    ("Tool Support", "Is there a tool (plugin, commands, templates) that applies it for you, or only a paper?"),
    ("Enterprise", "Does it fit a company setting: several people, governance, traceability, audits?"),
    ("Learning effort", "How long it takes to become productive with it: Low = quick to learn, High = long."),
    ("The rows", "The methods of the two previous slides (AgileGen, Agentic DevOps, SE 3.0, V-Bounce, Promptware "
     "Engineering, Compound Engineering) plus GSE-One; MAISTRO is not rated (not in the course bibliography)."),
    ("Compound Engineering row", "Practical ✓✓: concrete commands for each phase. Agile ✓: an iterative loop with "
     "lessons after each cycle, but no formal sprint, backlog or budget. Tool Support ✓✓: a plugin for more than "
     "ten coding tools. Enterprise ✓: review agents, but no traceability from requirements to tests and no "
     "journal of decisions. Learning Low: a few commands to start. In the April edition it was the course's method "
     "(the highlighted row); GSE-One replaced it on 15 April 2026."),
    ("Built on", "Where each method comes from: AgileGen — agile (user stories, Given / When / Then acceptance criteria); Agentic "
     "DevOps — DevOps; SE 3.0 — none, a new vision of software engineering with AI teammates; V-Bounce — the V-model "
     "(each design step paired with a test step); Promptware Engineering — classic software engineering applied to "
     "prompts; GSE-One — agile adapted, plus mechanisms designed for agents (spec §1.2). Compound Engineering "
     "echoes the agile retrospective — the course's reading."),
    ("Honesty", "The ratings are the trainer's own assessment, not a published benchmark — and GSE-One is the "
     "trainer's method: say so."),
    ("Discipline view", "All these methods answer the same emerging discipline, generative software engineering; "
     "each covers different facets, none is complete alone."),
    ("GSE-One in this training", "Used here because it covers the widest scope. The principles transfer to any of "
     "these methods."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_block(s.center_txt):
            with st_grid(
                cols="95% 5%",
                gap="0px",
                cell_styles=s.project.containers.grid_cell_centered,
            ) as g:
                with g.cell():
                    with st_zoom(70):
                        with st_zoom(84):
                            st_write(bs.heading, "Generative Engineering Methods: A Panorama", tag=t.div, toc_lvl="+1")
                with g.cell():
                    st_hover_tooltip(title="Trainer notes — Generative Engineering Methods: A Panorama",
                                     entries=_NOTES, position="left", width="60vw")
            with st_zoom(85):
                st_space("v", "2vh")

                # Grid with margins and alternating rows; GSE-One stands out by its label colour
                row_grid("28% 12% 12% 13% 13% 12%", header=[(bs.header_text, h) for h in _HEADERS],
                         rows=[[(bs.label_active if is_active else bs.label, framework)]
                               + [(bs.weak if _WEAK in val else bs.cell_text, val)
                                  for val in (practical, agile, tool, enterprise, learning)]
                               for framework, practical, agile, tool, enterprise, learning, is_active in _ROWS])

                st_space("v", 2)
                st_write(bs.discussion, "Ratings: the trainer's own assessment, not a published benchmark.")
                st_write(bs.discussion, "Discussion: Which methodology best fits your context? What principles are shared across all of them?")
