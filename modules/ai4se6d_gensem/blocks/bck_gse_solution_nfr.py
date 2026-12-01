"""Slide — CCSET11: how GSE-One handles non-functional requirements (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide closing the qualities cycle; in E13 learners "
     "add at least one measurable non-functional requirement themselves."),
    ("Why insist", "Not asked, the agent optimises for « it works on my screen »: the quality checklist at the end of "
     "/gse-reqs is where a missing quality shows up."),
    ("Command — /gse-reqs (qualities)", "Besides the functions, /gse-reqs writes non-functional requirements by "
     "category — performance, security, usability, reliability, maintainability — each with a metric, a "
     "target and a measurement, for example « the monthly summary shows in under 200 ms »."),
    ("ISO 25010-inspired checklist", "Reminder: ISO 25010 is the international software quality model of the "
     "earlier slide. GSE-One checks seven quality dimensions (performance, security, reliability, usability, "
     "maintainability, accessibility, compatibility). For each quality requirement it asks: is a target set, a way "
     "to measure it, the conditions? Gaps are ranked HIGH, MEDIUM or LOW; HIGH gaps (security, reliability, "
     "performance) raise a warning. The result is a quality coverage table saved in reqs.md."),
    ("Command — /gse-design", "Shows you the decisions that structure the sprint — components, data, interfaces, "
     "technologies — with their options, pros and cons, the recommended one and why, the consequences and how "
     "costly it would be to reverse. You choose at a Gate. Each decision is written in design.md (DES-…); the Gate "
     "is recorded in the decision journal .gse/decisions.md (DEC-…), which points to it. The small code choices "
     "inside one task are made by the agent during production and listed at the end of /gse-produce: you can go "
     "back on each."),
    ("The review", "/gse-review runs specialised reviewer roles — among them a code reviewer and a security auditor "
     "— over the work."),
    ("Accessibility", "Usable by people with disabilities: with a screen reader, with the keyboard only, with enough "
     "colour contrast."),
    ("Source", "GSE-One specification, /gse-reqs (non-functional requirements, quality assurance checklist) and "
     "/gse-design (design decisions, design.md)."),
]


def build():
    gse_solution(
        zoom=92,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Non-functional requirements",
        label="GSE-One solution — qualities",
        problem="Qualities nobody asked for are not built, and not tested.",
        solution=[
            ((CMD, "/gse-reqs"), " asks for the qualities too, each with a metric and a target."),
            "It ends with an ISO 25010 checklist: are the qualities complete and measurable?",
            ((CMD, "/gse-design"), " shows you the design decisions; you choose."),
            "The review checks them again: performance, security, accessibility.",
        ],
        foot="This afternoon: exercise « Requirements and Design ».",
        notes=_NOTES,
    )
