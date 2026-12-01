"""Slide — practice-session opener « Try it: … » for the sheet "project_card" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "15:00: theory 15, GSE-One 5, then this opener inside the exercise: exercise 25 min (15:20)."),
    ("Goal", "A one-page project card: the user, the problem, 2-4 requirements, what is out of scope, the "
     "technology and the demo. « A day and a half » = the working time left for the mini-project until the delivery "
     "of day 6 at 11:30."),
]


def build():
    try_it("project_card", notes=_NOTES, mode="on paper, then with your tutor", next_line='The sheet follows.', zoom=125)
