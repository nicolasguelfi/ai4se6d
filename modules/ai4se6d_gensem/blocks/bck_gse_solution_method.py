"""Slide — CCSET09: the GenSEM chosen for this course, GSE-One (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide: name the four ideas, then go to « Who "
     "decides? »; learners use GSE-One for the first time this afternoon."),
    ("GenSEM", "Generative software engineering method — the previous slide listed what one must define; GSE-One is "
     "the one chosen for the course."),
    ("16 principles", "The rules GSE-One follows, numbered P1 to P16. The four quoted: P3 artefacts are everything "
     "(what matters is written in files: requirements, plan, decisions, code); P4 human in the loop (you validate "
     "the important points); P7 risk classification (each decision is sorted by risk: Auto, Inform or Gate); P15 "
     "agent fallibility (the agent can be wrong, so it states its confidence and verifies)."),
    ("Sprint", "A short iteration of work (agile term). In GSE-One a sprint has a complexity budget and ends when "
     "the budget is used up or all its tasks are delivered — not on a calendar date."),
    ("The lifecycle, step by step", "Collect: inventory what exists. Assess: compare it with the goals, find the "
     "gaps. Plan: choose the tasks of the sprint. Requirements: what the software must do, with acceptance "
     "criteria. Design: how it is built. Preview: show what it will look like before building it. Tests: the "
     "strategy and the tests themselves. Production: the agent builds each task on its own branch. Review: the "
     "agent's reviewer roles and you check the work. Fix: correct what the review found. Delivery: merge, tag the "
     "version. Capitalisation: write down the lessons for the next sprint. Each step is a /gse-… command."),
    ("Three modes", "The amount of ceremony is sized to the project. Full: the whole lifecycle, used for CalcApp. "
     "Lightweight: plan, requirements, production, delivery — for a small project. Micro: production and "
     "delivery only, for a throw-away script. In this course CalcApp and the mini-project both run in Full: the "
     "learner chooses Full at the mode Gate even when /gse-go proposes Lightweight."),
    ("Gates", "The decisions GSE-One will not take alone: it shows the options and their consequences and waits "
     "for your choice. The 3-question grid helps you decide well — on the slide after next."),
    ("Where to read more", "https://github.com/nicolasguelfi/gensem/blob/v0.93.5/gse-one-spec.md § 1.4 (design philosophy), § 2 (principles), § 3.10 "
     "(commands by phase), § 13.2 (the three modes)."),
]


def build():
    gse_solution(
        zoom=80,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Software engineering concepts, defining your GenSEM",
        label="GSE-One solution — the method",
        problem="Without an explicit method, every session reinvents the lifecycle, "
                "and the agent decides what you forgot to decide.",
        solution=[
            "16 principles, among them: artefacts are everything, the human in the loop, "
            "risk classification, agent fallibility.",
            "Full lifecycle per sprint: collect → assess → plan → requirements → design → preview → tests → "
            "production → review → (fix if needed) → delivery → capitalisation.",
            ("Three modes sized to the project: ", (CMD, "Full"), ", ", (CMD, "Lightweight"), ", ", (CMD, "Micro"),
             "; this week, Full for CalcApp and for your mini-project."),
            "Gates where you decide, with a 3-question grid — next slide.",
        ],
        foot="This afternoon you use it on your CalcApp.",
        notes=_NOTES,
    )
