"""Slide — practice-session opener for the sheet "deliver_freeze", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners deliver with /gse-deliver, tag the demo version and push; after it, no more change to the code. Then they hand in their sessions: the closure (15:00)."),
    ("Timing", "From 14:30, about 20 minutes: delivery, tag demo, push. 14:50: hand in the sessions (PRACTICE-26). At 15:00 the closure: the demos and final reviews start."),
    ("Deliver", "/gse-deliver merges the sprint's reviewed task branches into main. In Full mode the review "
     "(/gse-review) comes first: a HIGH finding must be fixed or accepted at a Gate before the merge."),
    ("Release tag · demo tag", "/gse-deliver tags main with a version number (a release tag, e.g. v0.1.0). The "
     "learners add their own tag demo on the same commit: the afternoon demo runs exactly that version."),
    ("Freeze", "From the closure, no more change to the app's code. Software teams call it a code freeze: before a "
     "release or a demo, only rehearsal and documentation, because a last-minute change is the classic way to "
     "break what worked. GSE-One also freezes the delivered sprint: new work goes to a new sprint."),
    ("Honest about its limits", "The README's « Known limits » section: what does not work yet, said by the "
     "author before a visitor finds it."),
    ("Source", "GSE-One spec §3 (/gse:deliver), §13.2 (Full mode: review before delivery), lifecycle guardrail « Sprint "
     "Freeze »."),
]


def build():
    try_it("deliver_freeze", notes=_NOTES, mode="in opencode, on your mini-project", zoom=113)
