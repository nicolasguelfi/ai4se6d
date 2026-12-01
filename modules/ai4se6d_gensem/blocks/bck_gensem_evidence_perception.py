"""Slide — The Perception-Reality Gap."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = s.project.titles.body
    stat = s.project.titles.stat
    label = s.project.titles.label
    th = Style.create(s.project.titles.table_header + s.center_txt, "perception_th")
    who = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "perception_who")
    slower = s.bold + s.project.colors.critical
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask « how much faster do you think the AI made you "
     "yesterday? » before showing the figures. The message: our feeling of speed is not a measure."),
    ("METR study", "METR, an independent research lab that evaluates AI models, ran a controlled experiment in early "
     "2025: 16 experienced open-source developers, 246 real tasks on their own projects, half of the tasks with AI "
     "allowed (Cursor, Claude 3.5/3.7 Sonnet), half without."),
    ("Felt 20% faster, were 19% slower", "Before the study the developers expected to be 24% faster; afterwards "
     "they believed they had been 20% faster; measured, the tasks took 19% longer with AI. METR's February 2026 "
     "follow-up: probably faster with late-2025 tools, but its design can no longer measure it reliably."),
    ("Economists, machine-learning experts", "Before the results, METR also asked outside experts to forecast the "
     "effect: economists expected about 39% faster, machine-learning experts (specialists of AI models) about 38%. "
     "Both were wrong in the same direction as the developers."),
    ("Stack Overflow survey", "The yearly survey of the developer Q&A site Stack Overflow (tens of thousands of "
     "answers). Developers who trust the accuracy of AI tools: 43% in 2024, 33% in 2025, while 46% now distrust it. "
     "The often-quoted 40% → 29% counts only the « somewhat trust » answer."),
    ("GSE-One link", "If we overestimate the gain, we need measurement and guardrails built into the process, not "
     "left to our impression."),
    ("Source", "METR, 10 July 2025 (arXiv 2507.09089) and 24 February 2026; Stack Overflow Developer Survey 2024 and "
     "2025, AI section."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(97):
                    st_write(bs.heading, "The Perception-Reality Gap", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — The Perception-Reality Gap", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(84):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            row_grid("28% 34% 38%",
                     header=[(bs.th, "Who"), (bs.th, "Expected"), (bs.th, "Reality")],
                     rows=[
                         [(bs.who, "METR developers"),
                          (bs.body, "Felt ", (bs.stat, "+20% faster")),
                          (bs.body, "Actual ", (bs.slower, "\u221219% slower"), " (early\u20112025 tools)")],
                         [(bs.who, "Economists"),
                          (bs.body, "Predicted ", (bs.stat, "39% faster")),
                          (bs.body, "Wrong")],
                         [(bs.who, "Machine-learning experts"),
                          (bs.body, "Predicted ", (bs.stat, "38% faster")),
                          (bs.body, "Wrong")],
                         [(bs.who, "Stack Overflow survey"),
                          (bs.body, "Developers who trust AI accuracy: ", (bs.label, "43%"), " (2024)"),
                          (bs.body, "Fell to ", (bs.stat, "33%"), " (2025)")],
                     ])

            st_space("v", 2)
            with st_block(s.project.containers.callout):
                st_write(
                    bs.body,
                    "We systematically overestimate AI\u2019s current impact on productivity.",
                )

            st_space("v", "2vh")
            st_write(bs.source, cite("metr2025"), ", ", cite("so-survey2024"), ", ", cite("so-survey2025"))
