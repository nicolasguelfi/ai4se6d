"""Slide — What the analysts say about AI in software development (April p. 50, bck_gensem_roadmap, figures checked
again on 2026-11-29; NG, j34e « roadmap=A »). The April « 50% of enterprises will try to replace developers » was
wrong (Forrester predicted one organisation trying to replace 50% of its developers); the 2025 Forrester row (one organisation trying to replace 50% of its developers) was replaced on
2026-12-01 by Forrester's 2026 prediction (NG: the old one said nothing); the April Fowler quote is
found only in a secondary article, so it is not quoted (see the trainer notes)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Analysts styles."""
    heading = s.project.titles.heading
    who = Style.create(s.project.titles.table_label + s.center_txt, "analysts_who")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "analysts_foot")
bs = BlockStyles

_COLS = "22% 76%"
ROWS = [
    ("Gartner, 2025", "90% of enterprise software engineers will use AI code assistants by 2028 "
                      "(under 14% in early 2024)."),
    ("Gartner, 2024", "80% of the engineering workforce will need to upskill through 2027."),
    ("Bain, 2025", "Writing and testing code is only 25-35% of the time from idea to launch. Code assistants alone "
                   "give 10-15% more productivity; some companies report 25-30% when they redesign the whole "
                   "process."),
    ("McKinsey, 2025", "The value comes from redesigning the whole development life cycle, not from AI in isolated steps."),
    ("Forrester, 2026", "Prediction: software development becomes AI's first use case, and vibe coding grows into "
                        "vibe engineering that covers the whole life cycle."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: tools spread fast, but the gains come "
     "from the process. Do not read every figure aloud."),
    ("Who they are", "Gartner and Forrester are IT research and advisory firms; Bain & Company and McKinsey are "
     "management consulting firms. Their figures come from surveys of companies and from forecasts, not from "
     "controlled experiments — weaker evidence than the studies of the previous slides."),
    ("Gartner, 2025 — 90% by 2028", "A forecast: by 2028, 90% of the software engineers in large companies will use "
     "AI code assistants — an AI that completes and writes code in the editor, such as GitHub Copilot — against "
     "under 14% in early 2024. (Gartner's April 2024 release said 75% by 2028.)"),
    ("Gartner, 2024 — 80% must upskill", "Generative AI will require 80% of the engineering workforce to upskill — "
     "learn new skills such as specifying for agents and validating their output — through 2027."),
    ("Bain, 2025 — 25-35%", "From idea to launch, writing and testing code takes only about a quarter to a third of "
     "the time; speeding up only that part has a limited effect. Teams that just add an assistant gain 10-15%; some "
     "companies report 25-30% when they change the whole way of working from idea to launch (self-reported)."),
    ("McKinsey, 2025", "A survey of about 300 companies: the value comes from using AI across the whole development "
     "life cycle — requirements, design, code, test, deployment — not in one isolated step."),
    ("Forrester, 2026", "Forrester's predictions for software development in 2026 (published October 2025): "
     "software development becomes the number-one use case of AI, and vibe coding — generating code by prompts "
     "(day 1) — evolves into « vibe engineering », which covers the whole life cycle: requirements, design, tests, "
     "delivery. Exactly the step from day 1 to days 3-6 of this course. A prediction, not a measurement. Forrester "
     "also predicts that the time to hire a developer will double, so upskilling your own people matters more."),
    ("Fowler", "The April slide quoted Martin Fowler (« current enthusiasm for replacing developers with AI "
     "fundamentally misunderstands what makes software development valuable »). Checked 2026-11-29: the sentence is "
     "found only in a secondary article (WebProNews), not on martinfowler.com, so it is not on the slide. Say it in "
     "your own words if you wish: writing code is not building software."),
    ("Sources", "Gartner press release 2025-07-01 (top strategic trends in software engineering); Gartner press "
     "release 2024-10-03 (80% upskilling); Bain Technology Report 2025 « From Pilots to Payoff »; McKinsey, "
     "« Unlocking the value of AI in software development »; Forrester, « Predictions 2026: Software "
     "Development Goes From Jamming To A Full Orchestra » (October 2025)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(88):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What the Analysts Say", tag=t.div, toc_lvl="+1",
                             label="What the analysts say")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What the Analysts Say", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, rows=[[(bs.who, who), (bs.txt, what)] for who, what in ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "Adoption is fast; the gains come from the method around the tool.", tag=t.div)
