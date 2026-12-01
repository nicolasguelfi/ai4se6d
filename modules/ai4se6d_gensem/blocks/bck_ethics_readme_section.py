"""Slide — The README section "Ethics and compliance" (exercise E23, edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Ethics README section styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "ethics_readme_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "ethics_readme_foot")
bs = BlockStyles

_SECTION = (
    "## Ethics and compliance\n"
    "- AI Act: <does the app use AI? risk level; how users are told>\n"
    "- Licences: <this repository's licence; dependencies checked; any doubt>\n"
    "- Secrets: <.env never committed; history checked on <date>>\n"
    "- Personal data: <which, where, why, how long — or \"none\">"
)

_NOTES = [
    ("Trainer action", "Read and comment — learners write this section now, in the 12:15 audit session. Show one "
     "filled example aloud; insist that an honest « not sure, because… » is accepted."),
    ("Angle brackets", "Each part between angle brackets is replaced by the learner's answer, brackets included: "
     "e.g. « - AI Act: no AI in the app » or « - AI Act: the summaries come from an AI model; minimal risk; a "
     "sentence under each summary says it is AI-generated »."),
    ("AI Act line", "Does the app itself use AI (not: was it coded with AI)? If so, its risk level and how users "
     "are told (transparency, Article 50 of the EU AI Act)."),
    ("Licences line", "The licence of this repository (its LICENSE file) and whether the direct dependencies' "
     "licences allow this use (e.g. checked with npm view react license or pip show requests)."),
    ("Secrets line", ".env is the file that holds the keys; it must be listed in .gitignore and never committed. "
     "« history checked » means git log --all --oneline -- .env printed nothing on that date."),
    ("Personal data line", "Which personal data the app keeps, where (file, database), why and for how long — the "
     "GDPR's questions (EU General Data Protection Regulation). « none » is a valid answer."),
    ("Command — /gse-task", "Typed in opencode. Opens a task outside the plan, on its own branch. The morning's "
     "sprint is delivered and therefore frozen, so GSE-One asks first: start the next sprint (the recommended "
     "option) or the quick path for a small change (/gse-task --quick)."),
    ("Command — /gse-deliver, then push", "/gse-deliver merges that task into main; then git push origin main "
     "--tags puts the README on GitHub, where the trainer reads it. The demo tag stays on the morning's "
     "delivery: no app code changed."),
    ("Source", "GSE-One spec §3.1 (/gse:task, --quick) and lifecycle guardrail « Sprint Freeze »; sheet « Audit "
     "Your Project »."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your README: Ethics and Compliance", tag=t.div, toc_lvl="+1",
                             label="README section — ethics and compliance")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your README: Ethics and Compliance", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.body, "Four short answers. \"Not sure, because…\" is a valid answer.", tag=t.div)
            with st_zoom(120):
                st_code(s.none, code=_SECTION, language="markdown", line_numbers=False)
            st_write(bs.foot, "The first task of a new sprint: /gse-task, then /gse-deliver; then push.", tag=t.div)
