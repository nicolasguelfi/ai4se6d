"""Slide — Day 5, before the first sprint: /gse-collect then /gse-assess, the first two activities of the Full
lifecycle that /gse-go stopped before on day 4 (NG, board d56b « collect=oui », 2026-12-09).
GSE-One go.md: Full → LC01 COLLECT > ASSESS > PLAN; collect.md internal mode inventories the project (card, intent,
starter code); assess.md Step 0 resolves the open questions marked « resolves_in: ASSESS », then the gap analysis."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, code, step, who


class BlockStyles:
    """Collect and assess styles."""
    heading = s.project.titles.heading
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "collect_assess_foot")
bs = BlockStyles

COLLECT = "/gse-collect"
ASSESS = "/gse-assess"

_NOTES = [
    ("Trainer action", "Learners do it — about 10 to 15 minutes, once, before the first sprint."),
    ("Command — /gse-collect", "Typed in opencode. Inventories what the project holds now: the card, the intent of "
     "day 4, and the code of the course stack (or of the existing project). Changes no code."),
    ("Command — /gse-assess", "Typed in opencode. Compares this inventory with the goals of the intent: what is "
     "covered, partial or missing. It first asks the open questions of the card that it must settle now: the "
     "learner answers or decides."),
    ("Why now", "On day 4, /gse-go stopped after the mode Gate, before COLLECT. In Full mode the first sprint "
     "starts with COLLECT > ASSESS > PLAN (GSE-One go.md): the plan then knows the starter code."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Collect and Assess", tag=t.div, toc_lvl="+1", label="Collect and assess")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Collect and Assess", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(73):  # tuned by measure (bottom <= 1000 px)
            who("everyone, once, before your first sprint.")
            before([
                ("A new project: your stack is installed, tested and pushed, and opencode follows « STACK.md ».",
                 "Slide « Start From Your Stack »."),
                ("A project you already had: you know the requirement of your project's language.",
                 "Slide « Existing Project: Keep Your Technology »."),
            ])
            step("1. In opencode, type — GSE-One lists what your project holds:")
            code(COLLECT, language="bash")
            step("2. Then type — GSE-One compares it with your goals; answer its questions:")
            code(ASSESS, language="bash")
            step("3. Read its summary: what is covered, partial, missing. Your first sprint starts from it.")
            st_write(bs.foot, "These are GSE-One commands: they are typed in opencode only. Next slide: your sprint.",
                     tag=t.div)
