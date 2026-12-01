"""Slide — practice-session opener « Try it: … » for the sheet "discover" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Goal — bring your CalcApp under GSE-One", "Install GSE-One in the CalcApp folder, then let /gse-go set the "
     "project up: the profile questions, the mode, the .gse/ folder where GSE-One keeps its state."),
    ("Your first Gate", "A Gate is a decision the agent may not take alone: it shows the options and their "
     "consequences and waits for the learner's answer. The first one is the choice of mode (Full today); the learner "
     "applies the 3-question grid of this morning."),
    ("In opencode, on your CalcApp", "opencode is the coding agent of days 1-2; CalcApp is the expense app delivered "
     "as v0.1 at the end of day 2. GSE-One commands are typed in opencode as /gse-…"),
    ("Timing", "13:30-14:35: opening slides 20 min (cycle, modes, day 1-2-GSE-One, this opener, tutor and starter fix, push, "
     "install), exercise 40 min (13:50), debrief 5 min."),
]


def build():
    try_it("discover", notes=_NOTES, mode="in opencode, on your CalcApp", next_line='Then: install GSE-One in your CalcApp (next slide), then the sheet.', zoom=125)
