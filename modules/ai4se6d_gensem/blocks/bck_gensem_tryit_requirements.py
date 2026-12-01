"""Slide — practice-session opener « Try it: … » for the sheet "requirements" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Functional and non-functional requirements", "Functional = what the app does (« edit an expense »), with "
     "Given / When / Then acceptance criteria. Non-functional = how well it does it (speed, accessibility, "
     "security), with a metric, a target and a measure (this morning's course)."),
    ("Next version", "The version delivered tomorrow afternoon, after v0.1 of day 2."),
    ("A validated design", "/gse-design shows the learner the decisions that structure the sprint — components, "
     "data, interfaces, technologies — and the learner chooses at a Gate before anything is built. Each one is "
     "written in design.md (DES-…); the Gate is recorded in the decision journal (DEC-…)."),
    ("Timing", "15:40-16:45: this opener and the recall 5 min (/gse-reqs, /gse-design, /gse-preview, an example), exercise 55 min (15:45), debrief 5 min."),
]


def build():
    try_it("requirements", notes=_NOTES, mode="in opencode, on your CalcApp", zoom=125)
