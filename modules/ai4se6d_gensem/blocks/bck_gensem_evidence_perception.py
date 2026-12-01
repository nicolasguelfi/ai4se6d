"""Slide — The Perception-Reality Gap."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = s.project.titles.body
    stat = s.project.titles.stat
    label = s.project.titles.label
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

        with st_zoom(108):
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item():
                    st_write(
                        bs.body,
                        "In the METR study, developers felt ",
                        (bs.stat, "+20% faster"),
                        " \u2192 actual ",
                        (s.bold + s.project.colors.critical, "\u221219% slower"),
                        " (early-2025 tools)",
                    )
                with l.item():
                    st_write(
                        bs.body,
                        "Economists predicted ",
                        (bs.stat, "39% faster"),
                        " \u2192 wrong",
                    )
                with l.item():
                    st_write(
                        bs.body,
                        "Machine-learning experts predicted ",
                        (bs.stat, "38% faster"),
                        " \u2192 wrong",
                    )
                with l.item():
                    st_write(
                        bs.body,
                        "Stack Overflow: developers who trust AI accuracy fell from ",
                        (bs.label, "43%"), " to ", (bs.stat, "33%"),
                        " (2024\u21922025)",
                    )

            st_space("v", 2)
            with st_block(s.project.containers.callout):
                st_write(
                    bs.body,
                    "We systematically overestimate AI\u2019s current impact on productivity.",
                )

            st_space("v", "2vh")
            st_write(bs.source, cite("metr2025"), ", ", cite("so-survey2024"), ", ", cite("so-survey2025"))
