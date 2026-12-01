"""Title slide — Generative Software Engineering Methods."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.config import IS_EDITABLE
from custom.prompts import AI_PREFIX as _PREFIX, AI_SUFFIX_LANDSCAPE as _SUFFIX
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """Title slide styles."""
    title = Style.create(
        s.Huge + s.bold + s.center_txt + s.project.colors.primary
        + Style("line-height:1.1;", "gs_title_lh"),
        "gs_title",
    )
    subtitle = Style.create(
        s.project.titles.subtitle + s.center_txt,
        "gs_title_subtitle",
    )
    info = Style.create(
        s.project.titles.caption + s.center_txt,
        "gs_title_info",
    )
bs = BlockStyles

HERO_PROMPT = (
    f"{_PREFIX} A balanced scale with code symbols on one side and a structured process "
    "flowchart on the other, both glowing in electric blue and teal. The scale is perfectly "
    "balanced, symbolizing the equilibrium between AI-assisted coding speed and engineering "
    f"discipline. Geometric, minimal. {_SUFFIX}"
)

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Open days 3 to 6: same CalcApp as day 2, now built with a "
     "method that runs the loop for you."),
    ("Generative software engineering", "The emerging discipline where AI agents generate the artefacts (code, "
     "tests, documents) while humans specify what they want, orchestrate the agents, validate the results and keep "
     "the lessons learned."),
    ("Method", "A defined way of working: which activities, in which order, what is written down, who decides what. "
     "Scrum is a method; « ask the agent and hope » is not."),
    ("GSE-One", "Generative Software Engineering One: the method used from today. It is a plugin for coding agents "
     "(opencode in this course; commands typed /gse-…) with 16 principles, 4 lifecycle stages, 24 commands and 11 "
     "agent roles (one orchestrator and 10 specialists). It illustrates the discipline and prepares you to adapt to "
     "other methods. It is the trainer's own method: say so."),
    ("VibeCoding", "Reminder of day 1: asking the AI for code and accepting what comes, without requirements, tests "
     "or review (FreeSelfApp)."),
    ("Disciplined generative engineering", "The same AI, inside a method: requirements, tests first, review, human "
     "decisions at the risky points."),
    ("Days 3 to 6", "GSE-One on CalcApp (days 3-4), then on your own mini-project (framed at the end of day 4, built on "
     "days 5-6)."),
    ("Source", "GSE-One spec §1.3 (overview), §1.6 (agent roles), §2 (principles), §3.10 (lifecycle phases)."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        with st_block(s.center_txt):
            with st_zoom(90):  # whole slide in one zoom (NG 2026-11-28); tuned by measure (bottom <= 1000 px)
                with st_grid(
                    cols="95% 5%",
                    gap="0px",
                    cell_styles=s.project.containers.grid_cell_centered,
                ) as g:
                    with g.cell():
                        st_write(bs.title, "Generative Software Engineering Methods", tag=t.div, toc_lvl="1")
                    with g.cell():
                        st_hover_tooltip(title="Trainer notes — Generative Software Engineering Methods",
                                         entries=_NOTES, position="left", width="60vw")
                st_image(
                    s.none,
                    width="80%",
                    editable=IS_EDITABLE,
                    name="hero_gensem_title",
                    prompt=HERO_PROMPT,
                    provider="openai",
                    ai_size="1536x1024",
                )
                st_space("v", "2vh")
                st_write(bs.subtitle, "GSE-One \u2014 From VibeCoding to Disciplined Generative Engineering", tag=t.div)
                st_write(bs.info, "AI for Software Engineering \u2014 Days 3 to 6", tag=t.div)
