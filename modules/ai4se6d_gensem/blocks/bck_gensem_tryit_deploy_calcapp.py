"""Slide — opener of the optional deployment appendix, sheet "deploy_calcapp" (NG, board d56a, 2026-12-09: deployment
becomes an appendix for the learners who reach it; their own project first, CalcApp as a fallback)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment with each learner who reaches the appendix — the goal and the mode; then "
     "give them the course file (next slides)."),
    ("Optional", "Only for learners who delivered an increment of their project; the others keep sprinting. No "
     "fixed time, no waves (NG, 2026-12-09)."),
    ("Your project first", "A project started from one of the two course stacks deploys with the stack's Dockerfile "
     "as it is. CalcApp (days 3-4, Dockerfile ready and tested) is the fallback to learn the path when the project "
     "does not build yet."),
    ("Its own address", "Each app gets a public HTTPS address: the project name, a dash, the learner identifier "
     "(e.g. v07), never a name."),
]


def build():
    try_it("deploy_calcapp", notes=_NOTES, mode="optional, on your own, on your project", zoom=104)
