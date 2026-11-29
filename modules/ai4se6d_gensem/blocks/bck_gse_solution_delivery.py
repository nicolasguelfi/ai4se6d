"""Slide — CCSET14: how GSE-One delivers and capitalises (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Learners run these commands in E16, which starts right after (13:30).'),
    ('Delivery stops on purpose',
     "/gse-deliver waits for the learner's decision on an open HIGH finding or an untested requirement: expected, not a bug."),
]


def build():
    gse_solution(
        zoom=84,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Delivery, maintenance, capitalisation",
        label="GSE-One solution — delivery and learning",
        problem="Delivery is rushed, nobody knows what was shipped, and the lessons vanish with the session.",
        solution=[
            ((CMD, "/gse-fix"), " fixes the findings you keep, each on its branch, regression test first."),
            ((CMD, "/gse-deliver"), ": the merge strategy is a Gate; a tag, a change log; "
             "no delivery over an open HIGH finding or untested requirement without your decision."),
            ((CMD, "/gse-compound"), " captures lessons on three axes: the project, the method, your competencies."),
            ((CMD, "/gse-pause"), " and ", (CMD, "/gse-resume"), " keep the thread between sessions; ",
             (CMD, "/gse-backlog"), " keeps ideas for later."),
        ],
        foot="Now: exercise « Full Cycle and Continuity ».",
        notes=_NOTES,
    )
