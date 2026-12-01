"""Slide — practice-session opener for the sheet "deploy_calcapp", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "Waves at 11:00, 11:40, 13:15 and 14:00; the others go on with their sprint."),
    ("Waves of 5 learners", "One server, one trainer: 5 learners at a time sit at the deployment table, receive the "
     "course file .env.training and run /gse-deploy. The tracking sheet says who is in which wave."),
    ("On CalcApp", "Learners deploy CalcApp, the course app of days 3-4 (its Dockerfile is ready and tested), to "
     "learn the path before deploying their own project."),
    ("Its own address", "Each learner's CalcApp gets a public HTTPS address built from the learner identifier "
     "(e.g. v07), never a name."),
]


def build():
    try_it("deploy_calcapp", notes=_NOTES, mode="in waves of 5 learners, on CalcApp", next_line='The sheet follows.', duration="35-45 min per wave", zoom=125)
