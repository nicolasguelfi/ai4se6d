"""Slide — CCSET13: how GSE-One measures quality (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Learners run /gse-health in E15, step 4, right after this slide.'),
    ('Command form',
     'The slide writes /gse-health, the opencode form; the GSE-One documentation writes /gse-health.'),
]


def build():
    gse_solution(
        zoom=99,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Measuring quality",
        label="GSE-One solution — health",
        problem="The agent says \"done\"; nothing says how healthy the project is.",
        solution=[
            ((CMD, "/gse-health"), " scores the project on up to 8 dimensions: tests passing, "
             "review findings, git hygiene, requirements coverage, traceability…"),
            "In Lightweight mode it keeps 3 of them: tests, review findings, git hygiene.",
            "Tests leave evidence; the review reads the results of your tools, not the agent's word.",
        ],
        foot="Now: exercise « Measure Your CalcApp ».",
        notes=_NOTES,
    )
