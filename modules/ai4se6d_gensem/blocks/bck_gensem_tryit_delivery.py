"""Slide — practice-session opener « Try it: … » for the sheet "delivery" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "13:15: theory 9, GSE-One 3, capitalisation commands 3, then this opener inside the exercise: exercise 60 min (13:30), debrief 15."),
    ("Goal", "« Close the sprint loop » = finish the CalcApp sprint opened this morning: fix, deliver v0.2, capture "
     "the lessons. « Pick your work up again » = /gse-pause, close opencode, reopen it, /gse-resume: the agent tells "
     "where you were."),
]


def build():
    try_it("delivery", notes=_NOTES, mode="in opencode, on your CalcApp", next_line='The sheet follows.', zoom=125)
