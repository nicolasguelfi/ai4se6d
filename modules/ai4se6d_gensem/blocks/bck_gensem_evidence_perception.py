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


def build():
    st_marker("Perception vs Reality Gap")
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(97):
                    st_write(bs.heading, "The Perception-Reality Gap", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(
                    title="Perception vs Reality in AI Productivity",
                    entries=[
                        ("METR gap", "Developers predicted +24% speed gain but were actually 19% slower with early-2025 tools — a 43-point perception error. METR's February 2026 follow-up: likely faster now, but its design can no longer measure it reliably."),
                        ("Expert predictions", "Both economists and ML specialists predicted ~38-39% improvement — equally wrong."),
                        ("SO confidence drop", "Stack Overflow survey: developers who trust AI accuracy fell from 43% (2024) to 33% (2025); 46% now distrust it. The often-quoted 40% to 29% counts only the « somewhat trust » answer."),
                        ("GSE-One link", "Systematic overestimation means process guardrails and measurement are essential, not optional."),
                    ],
                    position="left", width="50vw",
                )

        with st_zoom(108):
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item():
                    st_write(
                        bs.body,
                        "METR developers estimated ",
                        (bs.stat, "+20% faster"),
                        " \u2192 actual ",
                        (s.bold + s.project.colors.critical, "\u221219% slower"),
                        " (early-2025 tools)",
                    )
                with l.item():
                    st_write(
                        bs.body,
                        "Economists predicted ",
                        (bs.stat, "39% improvement"),
                        " \u2192 wrong",
                    )
                with l.item():
                    st_write(
                        bs.body,
                        "ML specialists predicted ",
                        (bs.stat, "38% improvement"),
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
