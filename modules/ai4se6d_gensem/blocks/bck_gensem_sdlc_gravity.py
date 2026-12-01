"""Slide 2 — The Shifting Center of Gravity: yesterday vs tomorrow."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from custom.config import IS_EDITABLE
from custom.prompts import AI_PREFIX as _PREFIX, AI_SUFFIX_PORTRAIT as _SUFFIX
from shared_widgets import st_hover_tooltip

_page_fill = s.project.containers.page_fill_top
_cell = Style.create(
    s.container.layouts.vertical_center_layout + s.center_txt,
    "grav_cell",
)


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.text.wrap.hyphens, "grav_body")
    keyword = Style.create(
        s.Large + s.bold + s.project.colors.primary + s.text.wrap.hyphens,
        "grav_kw",
    )
    accent = Style.create(
        s.Large + s.bold + s.project.colors.accent + s.text.wrap.hyphens,
        "grav_acc",
    )
    highlight = Style.create(
        s.Large + s.bold + s.project.colors.highlight + s.text.wrap.hyphens,
        "grav_hl",
    )
bs = BlockStyles

_PROMPT = (
    f"{_PREFIX} A person standing at a crossroads. Left path shows lines of code "
    "in electric blue fading away. Right path shows glowing nodes (representing "
    "AI agents) arranged in a constellation pattern in teal and amber. "
    "The person faces the right path. "
    f"{_SUFFIX}"
)


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Left: what a developer's day was made of. Right: what it "
     "is becoming with agents. The message: the hard part moves from writing code to saying what you want and "
     "checking what you get."),
    ("Yesterday", "Write code, debug (find and fix the cause of a bug), deploy (put the software in service)."),
    ("Specify intent", "Say precisely what the software must do and why, in requirements and acceptance criteria "
     "the agent can follow and a test can check."),
    ("Orchestrate agents", "Give the agents tasks in the right order, with the right context (AGENTS.md, the plan), "
     "and decide when to stop them — as a conductor, not as a player."),
    ("Validate results", "Check that what the agent produced is correct and is what was asked: run the tests, read "
     "the diff, try the feature."),
    ("Code recedes", "Writing and testing code is only about 25-35% of the time from idea to launch (Bain & "
     "Company, Technology Report 2025). Generative AI speeds up that part; the rest — specifying, deciding, "
     "validating — becomes the larger share."),
    ("Where this comes from", "The trainer's state-of-the-art synthesis (a review of the recent literature, "
     "section 9.1) lists 15 core software engineering tasks and sorts them into new, elevated and transformed by "
     "generative AI — next slide. Not yet externally validated: say so."),
    ("Why it matters", "The skills that make a good developer are changing: judgment and orchestration count more, "
     "typing speed and syntax less."),
]


def build():
    with st_block(_page_fill):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    with st_zoom(99):
                        st_write(
                            bs.heading,
                            "The Shifting Center of Gravity",
                            tag=t.div, toc_lvl="1",
                        )
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Shifting Center of Gravity", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="2fr 3fr", gap="24px", cell_styles=_cell) as g:
                with g.cell():
                    st_image(
                        s.none, width="80%",
                        editable=IS_EDITABLE,
                        name="gse_gravity_crossroads",
                        prompt=_PROMPT,
                        provider="openai",
                        ai_size="1024x1536",
                    )
                with g.cell():
                    with st_zoom(132):
                        st_write(
                            bs.body,
                            (bs.keyword, "Yesterday"),
                            (bs.body, " — write code, debug, deploy"),
                        )
                        st_space("v", "2vh")
                        st_write(
                            bs.body,
                            (bs.accent, "Tomorrow"),
                            (bs.body, " — specify intent, orchestrate agents, validate results"),
                        )
                        st_space("v", "2vh")
                        st_write(bs.highlight, "Code recedes. Orchestration advances.")
