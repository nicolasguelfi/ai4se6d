"""Slide 2/2 of the former multi-slide block bck_gensem_sdlc_orchestrator — one slide per block, strict separation as on days 1-2 (NG, 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.prompts import AI_PREFIX as _PREFIX, AI_SUFFIX_LANDSCAPE as _SUFFIX
from shared_widgets import st_hover_tooltip

_page_fill_center = s.project.containers.page_fill_center
_page_fill_top = s.project.containers.page_fill_top


class BlockStyles:
    heading = Style.create(
        s.project.colors.accent + s.bold + s.Huge + s.center_txt,
        "orch_heading",
    )
    slide_title = s.project.titles.slide_title + s.center_txt
    keyword = Style.create(
        s.Large + s.bold + s.project.colors.primary + s.center_txt,
        "orch_kw",
    )
    highlight = Style.create(
        s.Large + s.bold + s.project.colors.highlight + s.center_txt,
        "orch_hl",
    )
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "orch_body")
bs = BlockStyles

_PROMPT = (
    f"{_PREFIX} On the left, a single person typing on a keyboard, rendered in "
    "fading blue wireframe. On the right, the same person standing tall with arms "
    "extended, directing 5 glowing orbiting spheres (AI agents) in teal and amber. "
    "A large arrow of light connects left to right. "
    f"{_SUFFIX}"
)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Three verbs for the rest of the course; ask « which of "
     "the three did you find hardest on day 2? »"),
    ("Specify", "Formulate intent with precision: requirements and acceptance criteria clear enough that the agent "
     "cannot misread them and a test can check them. In GSE-One: /gse-reqs."),
    ("Orchestrate", "Coordinate the agents, the tools (git, tests, the editor) and the process: who does which task, "
     "in which order, with which context. In GSE-One: /gse-plan, then /gse-produce for each task."),
    ("Validate", "Verify (tests pass, the code is built right), review (read the diff, refuse what is wrong) and "
     "capitalize. In GSE-One: /gse-tests and /gse-review."),
    ("Capitalize", "Write down the lessons of the sprint so the next one starts better: patterns that worked, "
     "mistakes not to repeat. In GSE-One: /gse-compound at the end of each sprint."),
    ("Source", "GSE-One spec §3.5-3.9 (commands by activity)."),
]


def build():
    # Anti-scroll: invisible marker before first content

    # ── Slide 12: 3 Pillars ─────────────────────────────────────────
    with st_block(_page_fill_top):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(bs.slide_title, "What This Changes For You", tag=t.div, toc_lvl="+1")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What This Changes For You", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", 2)

            with st_grid(
                cols="repeat(auto-fit, minmax(280px, 1fr))",
                gap="24px",
            ) as g:
                with g.cell():
                    with st_block(s.project.containers.callout):
                        st_write(bs.keyword, "Specify")
                        st_space("v", 0.5)
                        st_write(bs.body, "Formulate intent with precision")

                with g.cell():
                    with st_block(s.project.containers.callout):
                        st_write(bs.highlight, "Orchestrate")
                        st_space("v", 0.5)
                        st_write(bs.body, "Coordinate agents, tools and processes")

                with g.cell():
                    with st_block(s.project.containers.callout):
                        st_write(bs.keyword, "Validate")
                        st_space("v", 0.5)
                        st_write(bs.body, "Verify, review, capitalize")
