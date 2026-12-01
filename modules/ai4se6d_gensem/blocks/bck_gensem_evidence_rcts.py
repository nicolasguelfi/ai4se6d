"""Slide — The Productivity Paradox (synthesizes Peng +55%, Cui +26%, METR -19%)."""
# @guideline: minimalist-visual + maximize-viewport
# @pattern: ptn_evidence_insight
# @reuse: bck_gensem_evidence_peng, _cui, _metr, _paradox (v01) — condensed into 1 slide
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.config import IS_EDITABLE
from custom.prompts import AI_PREFIX as _PREFIX, AI_SUFFIX_PORTRAIT as _SUFFIX
from shared_widgets import st_hover_tooltip

_page_fill = s.project.containers.page_fill_top

_cell = Style.create(
    s.container.layouts.vertical_center_layout + s.center_txt,
    "rct_cell",
)


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "rct_body")
    keyword = Style.create(
        s.Large + s.bold + s.project.colors.primary, "rct_kw",
    )
    critical = Style.create(
        s.Large + s.bold + s.project.colors.critical + s.center_txt, "rct_crit",
    )
    success = Style.create(
        s.Large + s.bold + s.project.colors.success, "rct_ok",
    )
    takeaway = Style.create(
        s.Large + s.bold + s.project.colors.accent + s.center_txt, "rct_takeaway",
    )
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_PROMPT_PARADOX = (
    f"{_PREFIX} A large question mark made of two halves: "
    "left half in green/teal (positive, upward arrow), "
    "right half in red/amber (negative, downward arrow). "
    "The two halves are joined but pulling apart. "
    f"{_SUFFIX}"
)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Two controlled experiments with opposite results; ask the "
     "room why before giving the resolution."),
    ("Controlled experiment", "The researchers split developers at random into a group with AI and a group without, "
     "give them the same work and compare. The papers call it an RCT (randomized controlled trial): the most reliable "
     "way to measure an effect, because the groups differ only by the AI."),
    ("55% faster", "Peng et al. (2023): 95 professional developers; those with GitHub Copilot wrote a small HTTP web "
     "server from scratch 55.8% faster. One simple task, and the margin of error is wide: the true gain lies "
     "somewhere between 21% and 89% (95% confidence interval)."),
    ("19% slower", "METR (2025): 16 experienced open-source developers on 246 real tasks of the projects they had "
     "worked on for years, with Cursor and Claude 3.5/3.7 Sonnet. Tasks took 19% longer with AI, although they "
     "expected to be 24% faster. METR is an independent research lab that evaluates AI models; its February 2026 "
     "follow-up says developers are probably faster with late-2025 tools, but its design can no longer measure it "
     "reliably."),
    ("Open-source developers", "Developers of software whose code is public and maintained by a community; METR "
     "chose people who knew their own code base very well."),
    ("Cui et al. (third source)", "Three field experiments at Microsoft, Accenture and a Fortune 100 company "
     "(4,867 developers, 2 to 8 months): 26% more tasks completed with an AI assistant. Recent hires gained "
     "27-39%, long-tenured developers 8-13% (noisy estimates). The gain shrinks with experience."),
    ("Resolution", "The gain depends on the task (simple or complex), the developer (novice or expert) and how well "
     "they know the code. Without a structured process, AI can create as many problems as it solves."),
    ("Source", "Peng et al., arXiv 2302.06590 (2023); METR, 10 July 2025 and 24 February 2026; Cui et al., "
     "Management Science 72(11), 2026."),
]


def build():
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(99):
                        st_write(
                        bs.heading, "The Productivity Paradox",
                        tag=t.div, toc_lvl="1",
                        )
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Productivity Paradox", entries=_NOTES,
                                     position="left", width="60vw")

            with st_grid(cols="2fr 3fr", gap="24px", cell_styles=_cell) as g:
                with g.cell():
                    st_image(
                        s.none, width="80%",
                        editable=IS_EDITABLE,
                        name="gse_evidence_paradox",
                        prompt=_PROMPT_PARADOX,
                        provider="openai",
                        ai_size="1024x1536",
                    )
                with g.cell():
                    with st_zoom(132):
                        st_write(
                            bs.body,
                            (bs.success, "55% faster"),
                            (bs.body, " on a simple task  vs  "),
                            (bs.critical, "19% slower"),
                            (bs.body, " on familiar code (early-2025 tools)"),
                        )
                        st_space("v", "2vh")
                        st_write(
                            bs.takeaway,
                            "Scale, context, and expertise determine whether AI helps or hinders.",
                        )
                        st_space("v", "2vh")
                        st_write(
                            bs.source,
                            cite("peng-copilot2023"), " | ",
                            cite("cui-fieldexperiments2024"), " | ",
                            cite("metr2025"),
                        )
