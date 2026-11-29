"""Slide — CCSET15: how GSE-One fits the method to a small project (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Say it explicitly: the mini-project runs in Lightweight mode, with no review, fix or capitalisation step, so nobody waits for them.'),
    ('Command — /gse-go --adopt',
     'Starts GSE-One on a project that already exists: it collects what is there (code, documents, git history) instead of starting from an empty folder.'),
]


def build():
    gse_solution(
        zoom=84,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Framing a project",
        label="GSE-One solution — sizing the method",
        problem="A full method on a one-day project costs more than it gives; no method lets the scope explode.",
        solution=[
            ("The ", (CMD, "Lightweight"), " mode runs a shorter cycle with fewer Gates: "
             "plan → requirements → production → delivery — no review, fix or capitalisation step."),
            ("Its net: ", (CMD, "/gse-deliver"), " runs a minimal integrity check (devil's advocate, at most 5 "
             "findings); a HIGH finding stops the merge until you decide."),
            "The sprint has a complexity budget: what does not fit goes to the backlog.",
            ((CMD, "/gse-go --adopt"), " brings an existing project under GSE-One without starting again."),
        ],
        foot="Now: exercises « Your Project Card » and « Start Your Mini-Project ».",
        notes=_NOTES,
    )
