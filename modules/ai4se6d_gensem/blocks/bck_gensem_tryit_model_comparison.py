"""Slide — practice-session opener for the sheet "model_comparison", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:45-10:45, together with the plan of the sprint."),
    ("Model", "The AI language model that answers behind opencode (seen on day 1). Two models given the same "
     "instruction do not produce the same requirements: different questions, different gaps, different cost."),
    ("Two models, the same instruction", "Model A is the course model, model B a backup one; the learner runs "
     "/gse-reqs with both, gives the same answers, and compares the results with a grid (next slides)."),
    ("Requirements", "Reminder of day 3: what the software must do, each with testable acceptance criteria (Given / "
     "When / Then); /gse-reqs writes them."),
]


def build():
    try_it("model_comparison", notes=_NOTES, mode="two models, the same instruction", next_line='The sheet follows.', duration="60 min, with the plan", zoom=125)
