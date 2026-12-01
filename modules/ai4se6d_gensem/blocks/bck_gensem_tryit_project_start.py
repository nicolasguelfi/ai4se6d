"""Slide — practice-session opener « Try it: … » for the sheet "project_start" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "15:45: this opener inside the exercise: exercise 45 min."),
    ("Goal", "The mini-project has its folder, its repository, GSE-One installed in Lightweight mode, and a card "
     "validated « green » by the trainer."),
    ("Lightweight mode", "The shorter GSE-One cycle for a simple project: plan → requirements → production → "
     "delivery, without the review, fix and capitalisation steps and with 3 health dimensions instead of 8. "
     "Chosen at /gse-go."),
]


def build():
    try_it("project_start", notes=_NOTES, mode="on your mini-project", next_line='The sheet follows.', zoom=125)
