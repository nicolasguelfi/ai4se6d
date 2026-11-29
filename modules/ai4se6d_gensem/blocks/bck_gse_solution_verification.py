"""Slide — CCSET12: how GSE-One handles verification and validation (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide closing the morning; learners apply it "
     "tomorrow morning in E14 (/gse-tests, /gse-produce, /gse-review)."),
    ("The oracle", "The acceptance test is written from the requirement and run red before the code: the agent cannot "
     "copy its own bug into the expected result."),
]


def build():
    gse_solution(
        zoom=78,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Verification and validation",
        label="GSE-One solution — verification and validation",
        problem="Tests written after the code, by the same agent, check what was built — not what was asked.",
        solution=[
            ((CMD, "/gse-tests"), " derives a test strategy from the requirements first: "
             "verification and validation, level by level."),
            "Validation tests trace to the requirements, verification tests to the design.",
            ((CMD, "/gse-produce"), " writes each code task's acceptance test first and runs it red: "
             "the requirement, not the code, decides what is checked."),
            "Test runs leave evidence; delivery is blocked while a requirement's tests have not passed.",
            ((CMD, "/gse-review"), " is the static side: several reviewers, findings ranked HIGH / MEDIUM / LOW."),
        ],
        foot="Tomorrow morning: exercise « Test Strategy, Production, Review ».",
        notes=_NOTES,
    )
