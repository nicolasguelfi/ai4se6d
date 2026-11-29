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
]


def build():
    gse_solution(
        zoom=96,  # tuned by measure: bottom <= 1000 px at 1920x1080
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
