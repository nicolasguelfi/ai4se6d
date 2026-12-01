"""Slide — practice-session opener for the sheet "deliver_freeze", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners deliver with /gse-deliver, tag the demo version, then stop changing the code at 12:00."),
    ("Timing", "11:30-12:15: delivery and tag until 12:00, then the freeze and the rehearsal."),
    ("Deliver", "/gse-deliver merges the sprint's task branches into main. In Lightweight mode it first runs a "
     "minimal integrity check of what the agent wrote (libraries and APIs that really exist, versions, unchecked "
     "claims): at most 5 findings; a HIGH one stops the merge until the learner decides."),
    ("Release tag · demo tag", "/gse-deliver tags main with a version number (a release tag, e.g. v0.1.0). The "
     "learners add their own tag demo on the same commit: the afternoon demo runs exactly that version."),
    ("Freeze", "From 12:00, no more change to the app's code. Software teams call it a code freeze: before a "
     "release or a demo, only rehearsal and documentation, because a last-minute change is the classic way to "
     "break what worked. GSE-One also freezes the delivered sprint: new work goes to a new sprint."),
    ("Honest about its limits", "The README's « Known limits » section: what does not work yet, said by the "
     "author before a visitor finds it."),
    ("Source", "GSE-One spec §3 (/gse:deliver), §13.2 (minimal integrity pass), lifecycle guardrail « Sprint "
     "Freeze »."),
]


def build():
    try_it("deliver_freeze", notes=_NOTES, mode="in opencode, on your mini-project", next_line='The sheet follows.', zoom=125)
