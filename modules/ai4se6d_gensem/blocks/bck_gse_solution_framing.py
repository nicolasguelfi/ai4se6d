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
    ('Lightweight mode',
     'One of the three GSE-One modes (Micro, Lightweight, Full), proposed by /gse-go from the project\'s structure: '
     'Lightweight for a simple project — few dependencies, one component, no persistent data store; the learner may choose it anyway. Its cycle: plan → requirements '
     '→ production → delivery; 3 health dimensions instead of 8; one branch per task, without separate folders.'),
    ('Fewer Gates',
     'Reminder: a Gate is a decision the agent leaves to you (options and consequences, then it waits). In '
     'Lightweight mode the decisions are simplified: the agent decides the low-risk ones (Auto) and keeps Gates for '
     'the important ones.'),
    ("Devil's advocate · integrity check",
     "Devil's advocate = someone who argues against a proposal to test it. Here the agent challenges its own work "
     "before the merge: do the libraries and functions it used really exist, are the versions right, are critical "
     "claims verified? At most 5 findings."),
    ('HIGH finding',
     'A finding is a problem found by a check; HIGH is its most serious level (then MEDIUM, LOW). A HIGH finding stops '
     'the merge until you decide: fix it now, or accept the risk (the decision is recorded).'),
    ('Complexity budget · backlog',
     'Each task costs complexity points (rough guide: 1 point ≈ 1 hour of AI work plus your review); /gse-plan checks '
     'the sprint against its budget (10 by default) and proposes to move the rest to the backlog, the list of work '
     'kept for later.'),
    ('Source',
     'GSE-One spec §13.2 (Lightweight mode), §2 P10 (complexity budget); gse-one/src/activities/deliver.md Step 1.6, '
     'plan.md Step 4, go.md Step 8 (adopt).'),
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
