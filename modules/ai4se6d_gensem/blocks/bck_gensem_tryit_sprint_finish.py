"""Slide — practice-session opener for the sheet "sprint", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners reopen opencode on their own mini-project (next slide), not on CalcApp."),
    ("Timing", "Day 6, 09:02: this opener, then the resume and /gse-plan --strategic of the next sprint (13 min); sprints until "
     "the delivery at 14:30 (break 10:30-10:45, lunch); about 14:00 the last task (empty shells and README) and the "
     "final demo slides; 14:30 « Deliver, Then Freeze »; 14:50 « Hand In Your Sessions »; the closure at 15:00."),
    ("Sprint", "Short sprints of 3 complexity points (GSE-One's rough measure of effort per task), each opened "
     "with /gse-plan --strategic (the trainer's advice first) and closed with /gse-deliver. The last one holds the "
     "empty-shell hunt and the README, then the final demo slides; it ends with the delivery (14:30), then the "
     "hand-in of the sessions (14:50), the closure at 15:00."),
    ("Full mode", "The complete GSE-One cycle, the one used on CalcApp: plan, requirements, design if needed, "
     "tests, production, review, fix if needed, delivery, capitalisation. Chosen on day 4 at the mode Gate; each "
     "short sprint goes through it, even if it delivers only some artefacts."),
    ("Finish rather than start", "A started task left unfinished is an empty shell in the demo. If a task will not "
     "make it before the last task, it goes back to the backlog (the list of work not yet planned)."),
    ("Source", "GSE-One spec §13.2 (Full mode); sheet « Your Mini-Project in Short Sprints »."),
]


def build():
    try_it("sprint", notes=_NOTES, mode="in opencode, on your mini-project", next_line='First: back to your project and open the next sprint (next slide); finish rather than start.', title="Try it: Your Last Sprints", practice=24, duration="Until the closure, at your own pace", zoom=104)
