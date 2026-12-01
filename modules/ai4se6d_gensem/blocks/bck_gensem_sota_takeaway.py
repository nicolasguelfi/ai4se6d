"""Slide — Key takeaways from SOTA review."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from streamtex.bib import cite
from row_grid import row_grid
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """Takeaway slide styles."""
    heading = s.project.titles.slide_title + s.center_txt
    body = s.project.titles.body
    keyword = s.bold + s.project.colors.accent
    num = Style.create(s.project.titles.table_label + s.center_txt, "gs_takeaway_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "gs_takeaway_title")
    stat = s.bold + s.project.colors.highlight
    transition = Style.create(
        s.project.titles.body_accent + s.center_txt,
        "gs_takeaway_transition",
    )
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Three sentences to remember from the state of the art "
     "(the review of recent research and practice), then the move to GSE-One."),
    ("Paradigms, from waterfall to agentic", "The successive ways of organising development: waterfall (phases one "
     "after the other: requirements, design, code, test), agile (short iterations), and now agentic (AI agents do "
     "much of the work). Ad hoc = improvised, without a defined process."),
    ("Process discipline persists", "In every paradigm, structured processes consistently do better than improvised "
     "ones — a principle of the discipline, not of one method. With agents too: GPT-3.5 agents that follow Waterfall, "
     "TDD or Scrum solve about 15% more problems than the model alone (SOEN-101, Lin et al., ICSE 2025)."),
    ("10-15% vs 25-30%", "Bain & Company (2025): teams that only add an AI assistant gain 10-15% productivity; some "
     "companies report 25-30% when they pair generative AI with a transformation of the whole process from idea to "
     "launch (figures reported by the companies themselves). Methods such as GSE-One aim at the second case."),
    ("Compound Engineering", "A method published by the company Every as a plugin for coding agents: brainstorm, "
     "plan, work, simplify, review, compound — the last phase writes the lessons down so each cycle makes the next "
     "one easier."),
    ("80% plan and review, 20% execution", "The advice of Compound Engineering about how an engineer should spend "
     "their time — not a measured share of quality."),
    ("Generative Software Engineering", "The discipline these takeaways define: AI agents generate, humans specify, "
     "orchestrate, validate and capitalise. GSE-One is one method for it."),
    ("Source", "Bain Technology Report 2025 « From Pilots to Payoff »; Every Inc., Compound Engineering plugin "
     "(GitHub, 2025); Lin et al., SOEN-101, ICSE 2025."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(80):
                    st_write(bs.heading, "Key Takeaways", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Key Takeaways", entries=_NOTES, position="left",
                                 width="60vw")

        with st_zoom(86):  # tuned by measure (bottom <= 1000 px)
            st_space("v", 2)
            rows = [
                ("Process discipline persists",
                 ["From waterfall to agentic, structured processes consistently outperform ad-hoc approaches"]),
                ("The methodology is the multiplier",
                 ["Tool alone yields ", (bs.stat, "10\u201315%"), " more productivity; tool + process yields ",
                  (bs.stat, "25\u201330%"), " in some companies \u2014 ", cite("bain2025")]),
                ("Plan and review first",
                 ["Compound Engineering puts about ", (bs.stat, "80%"), " of an engineer\u2019s time into planning "
                  "and review, ", (bs.stat, "20%"), " into execution \u2014 ", cite("compound-engineering")]),
            ]
            row_grid("6% 26% 68%",
                     rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                           for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", 3)
            with st_block(s.center_txt):
                st_write(bs.transition, "These takeaways define a discipline: Generative Software Engineering. Let\u2019s practice it through GSE-One.")
