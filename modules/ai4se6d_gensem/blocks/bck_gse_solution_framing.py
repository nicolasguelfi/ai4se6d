"""Slide — CCSET15: how GSE-One fits the method to a small project — Full mode in short sprints (concept only;
NG, 2026-12-01: the mini-project in Full mode, short sprints that may cover only some artefacts)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Say it explicitly: the mini-project runs in Full mode, the '
     'cycle they know from CalcApp; what keeps it small is the size of each sprint, not a shorter cycle.'),
    ('Full mode',
     'The complete GSE-One cycle used on CalcApp: plan → requirements → design (only if needed) → tests → production '
     '→ review → fix (only if needed) → delivery → capitalisation; 8 health dimensions; one branch per task.'),
    ('The mode Gate',
     'At the start, /gse-go proposes one of the three modes (Micro, Lightweight, Full) from the project\'s structure. '
     'For a small project (few dependencies, one component, no persistent data store) it proposes Lightweight, a '
     'shorter cycle without design, tests, review or capitalisation. The proposal is a Gate: in this course the '
     'learner chooses Full, to practise the whole cycle once more on their own work without learning a second cycle.'),
    ('Short sprints',
     'About 3 complexity points each, one to two hours. A short sprint may deliver only some artefacts: the first one '
     'often only the plan and the requirements, a later one a single feature with its tests and its review.'),
    ('Complexity budget · backlog',
     'Each task costs complexity points (rough guide: 1 point ≈ 1 hour of AI work plus your review); /gse-plan checks '
     'the sprint against its budget and proposes to move the rest to the backlog, the list of work kept for later.'),
    ('Command — /gse-go --adopt',
     'Starts GSE-One on a project that already exists: it collects what is there (code, documents, git history) instead of starting from an empty folder.'),
    ('Source',
     'GSE-One spec §13.2 (the three modes; the recommended mode is a Gate the user confirms or overrides), §2 P10 '
     '(complexity budget); gse-one/src/activities/go.md (mode Gate, Step 8 adopt), plan.md Step 4.'),
]


def build():
    gse_solution(
        zoom=84,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Framing a project",
        label="GSE-One solution — sizing the method",
        problem="A full method on a one-day project costs more than it gives; no method lets the scope explode.",
        solution=[
            ("The same ", (CMD, "Full"), " cycle as CalcApp, in short sprints of about 3 points."),
            "A short sprint may deliver only some artefacts: the plan and the requirements, or one feature.",
            ("At the mode Gate, ", (CMD, "/gse-go"), " proposes Lightweight for a small project: here you choose Full."),
            "The sprint has a complexity budget: what does not fit goes to the backlog.",
            ((CMD, "/gse-go --adopt"), " brings an existing project under GSE-One without starting again."),
        ],
        foot="Now: exercises « Your Project Card » and « Start Your Mini-Project ».",
        notes=_NOTES,
    )
