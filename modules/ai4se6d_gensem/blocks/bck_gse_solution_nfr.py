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
    ("Command — /gse-design", "The design activity. Each significant technical choice becomes a decision record "
     "(DEC-001, DEC-002…): context, options with pros and cons, the recommended option and why, consequences, and "
     "how costly it would be to reverse. You validate it at a Gate."),
    ("The review", "/gse-review runs specialised reviewer roles — among them a code reviewer and a security auditor "
     "— over the work."),
    ("Accessibility", "Usable by people with disabilities: with a screen reader, with the keyboard only, with enough "
     "colour contrast."),
    ("Source", "GSE-One specification, /gse-reqs (non-functional requirements, quality assurance checklist) and "
     "/gse-design (architecture decisions)."),
]


def build():
    gse_solution(
        zoom=86,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Non-functional requirements",
        label="GSE-One solution — qualities",
        problem="Qualities nobody asked for are not built, and not tested.",
        solution=[
            ((CMD, "/gse-reqs"), " asks for the qualities too, and writes them as requirements with a measure."),
            "It ends with a checklist inspired by ISO 25010: are the qualities complete and measurable?",
            ((CMD, "/gse-design"), " records each design decision with its reason and the qualities it serves."),
            "The review checks them again: performance, security, accessibility.",
        ],
        foot="This afternoon: exercise « Requirements and Design ».",
        notes=_NOTES,
    )
