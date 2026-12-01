"""Slides 11-12 — Implementer to Orchestrator + 3 Pillars."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.config import IS_EDITABLE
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
    ("Trainer action", "Read and comment — nothing to type. A concept slide: the developer's work moves from writing "
     "code to specifying, orchestrating and validating."),
    ("Implementer", "The developer who turns a specification into code with their own hands, line by line."),
    ("Orchestrator", "The developer who directs several AI agents: gives each a clear task and its context, decides "
     "the order, checks and accepts or refuses the results — as a conductor directs musicians without playing every "
     "instrument."),
    ("What changed", "Coding is a minority of a developer's time: writing and testing code is about 25-35% of the time "
     "from idea to launch (Bain & Company, 2025). With agents, specifying, orchestrating and validating take a larger "
     "share."),
    ("Evidence", "Gartner (press release, 3 October 2024): generative AI will require 80% of the engineering "
     "workforce to upskill — learn new skills — through 2027. Gartner is an IT research and advisory firm."),
    ("GSE-One link", "GSE-One gives each of the three roles a command: Specify with /gse-reqs (writes the "
     "requirements and their acceptance criteria), Orchestrate with /gse-produce (the agent builds a task on its own "
     "branch), Validate with /gse-review (the agent and its reviewer roles check the work). Seen from this "
     "afternoon."),
    ("Source", "Bain Technology Report 2025 « From Pilots to Payoff »; Gartner press release 2024-10-03; GSE-One "
     "spec §3.6-3.7."),
]


def build():
    # Anti-scroll: invisible marker before first content

    # ── Slide 11: Implementer → Orchestrator ────────────────────────
    with st_block(_page_fill_center):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(90):
                        st_write(
                        bs.heading,
                        "Implementer  →  Orchestrator",
                        tag=t.div, toc_lvl="+1",
                        )
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Implementer → Orchestrator", entries=_NOTES,
                                     position="left", width="60vw")
            st_image(
                s.none, width="60%",
                editable=IS_EDITABLE,
                name="gse_implementer_orchestrator",
                prompt=_PROMPT,
                provider="openai",
                ai_size="1536x1024",
            )
