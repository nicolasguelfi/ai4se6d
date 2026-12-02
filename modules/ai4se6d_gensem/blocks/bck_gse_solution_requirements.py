"""Slide — CCSET10: how GSE-One elicits requirements (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide closing the elicitation cycle; learners run "
     "/gse-reqs this afternoon in E13."),
    ("Command — /gse-reqs", "The requirements activity of GSE-One. It starts with a conversation: you describe the "
     "need in your own words and the agent reformulates it. It then writes the functional requirements with their "
     "acceptance criteria, the non-functional ones with a metric, a target and a measurement, and the technical questions still open. The "
     "result is saved in reqs.md, in the current sprint's folder under docs/sprints/."),
    ("REQ-…", "The identifier of each requirement: REQ-001, REQ-002… Tasks, tests and commits quote it, so that "
     "everything can be traced back to a need."),
    ("Given / When / Then", "Reminder: Given the starting situation, When the action, Then the expected result — "
     "the format of each acceptance criterion, each one becoming an acceptance test."),
    ("Traceability", "REQ- identifiers link each requirement to its tasks and tests; /gse-status shows the chain in E13. "
     "A requirement with no test, or code with no requirement, shows up as a gap."),
    ("Gate", "A decision the agent may not take alone: it presents the options and waits for your explicit "
     "validation. At the end of /gse-reqs the requirements are presented for approval."),
    ("Before design starts", "Design (/gse-design) and production build on approved requirements; GSE-One blocks "
     "production while no requirements exist."),
    ("Source", "GSE-One specification, /gse-reqs activity (conversational elicitation, test-driven requirements, "
     "approval Gate)."),
]


def build():
    gse_solution(
        zoom=95,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Requirements elicitation",
        label="GSE-One solution — requirements",
        problem="Requirements left implicit are decided by the agent, and nobody can check them later.",
        solution=[
            ((CMD, "/gse-reqs"), " starts with a conversation in plain language, before any formal writing."),
            "Each requirement gets an identifier (REQ-…) and testable acceptance criteria (Given / When / Then).",
            "Every requirement is linked to the tasks and tests that cover it: that link is traceability.",
            "The requirements are validated at a Gate before design starts.",
        ],
        foot="This afternoon: exercise « Requirements and Design ».",
        notes=_NOTES,
    )
