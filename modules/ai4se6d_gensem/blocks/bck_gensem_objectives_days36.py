"""Slide — What you will be able to do at the end of days 3 to 6 (from the April objectives, p. 3; NG, j34e « obj=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Objectives styles."""
    heading = s.project.titles.heading
    verb = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "obj36_verb")
    num = Style.create(s.project.titles.table_label + s.center_txt, "obj36_num")
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "obj36_foot")
bs = BlockStyles

OBJECTIVES = [
    ("Explain", "how generative AI moves the work: less writing code, more specifying, orchestrating, validating."),
    ("Compare", "generative software engineering methods, and name what a method must define."),
    ("Drive", "a full sprint with GSE-One: plan, requirements, tests, production, review, delivery."),
    ("Decide", "at every Gate (the agent stops and asks you) what you accept, change or refuse — and keep a trace."),
    ("Deliver", "your own mini-project, deployed, audited (EU AI Act, licences, secrets) and shown to the others."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One sentence per line; come back to this slide at the "
     "day-6 lessons learned (« which one can you do now? »)."),
    ("Explain — specifying, orchestrating, validating", "Specifying = saying precisely what the software must do "
     "(requirements, acceptance criteria). Orchestrating = giving the work to the agent in the right order and size. "
     "Validating = checking that what the agent produced is right (tests, review). Writing code becomes a smaller "
     "share of the work."),
    ("Compare — generative software engineering methods", "A method = a defined way of working with AI agents: "
     "which activities, in which order, what is written down, who decides. This morning compares several (GenSEM = "
     "generative software engineering method) and lists what such a method must define."),
    ("Drive — GSE-One", "Generative Software Engineering One, the method used from this afternoon: a plugin for "
     "opencode, commands typed /gse-…, first on CalcApp, then on the mini-project."),
    ("Sprint", "A short, fixed period of work that ends with a delivered version — here, a few hours to a day. The "
     "activities listed (plan, requirements, tests, production, review, delivery) are the GSE-One commands of days "
     "3 and 4, one per step of the sprint."),
    ("Gate", "A decision point where the agent stops, shows the options and their consequences, and waits for your "
     "choice; it never decides for you. Explained in full later this morning (decision tiers)."),
    ("Keep a trace", "Each decision asked or explained is written in the project's decision journal "
     "(.gse/decisions.md, entries DEC-001, DEC-002…), so you can see later why a choice was made."),
    ("Mini-project", "Each learner's own small project, run with GSE-One from day 4 to day 6 in two sprints, then "
     "delivered and shown."),
    ("Deployed", "Running on a server, reachable at a web address, not only on your laptop (day 5)."),
    ("Audited — EU AI Act, licences, secrets", "Day-6 check of your own project. EU AI Act = the European regulation "
     "on AI seen on day 1 (risk levels: unacceptable, high, low, minimal). Licences = the right to use each "
     "library your project depends on. Secrets = passwords and API keys that must never be committed to git."),
    ("Shown to the others", "The day-6 gallery demo: each learner presents their project in a few minutes."),
    ("Source", "The five learning objectives of the April edition (p. 3), rewritten for edition 2: opencode, "
     "GSE-One, the mini-project."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(90):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What You Will Be Able to Do", tag=t.div, toc_lvl="+1",
                             label="Objectives of days 3-6")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What You Will Be Able to Do", entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "3vh")
            row_grid("6% 16% 78%",
                     rows=[[(bs.num, str(i)), (bs.verb, verb), (bs.body, rest)]
                           for i, (verb, rest) in enumerate(OBJECTIVES, 1)])
            st_space("v", "2vh")
            st_write(bs.foot, "By the end of day 6 — we check them together at the lessons learned.", tag=t.div)
