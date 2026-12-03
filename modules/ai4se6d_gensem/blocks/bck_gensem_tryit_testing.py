"""Slide — practice-session opener « Try it: … » for the sheet "testing" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:25: this opener and the recall 10 min (commands, GSE-One in git), exercise 80 min, break, 30 min, debrief 15 min."),
    ("Test strategy", "Before any test is written: which levels (unit = one function; integration = several parts "
     "together; acceptance = the requirement seen by the user, its Given / When / Then acceptance criteria) and which edge cases "
     "(empty list, amount 0, negative value…). GSE-One proposes it (/gse-tests --strategy); learners question it and decide. Production and review are PRACTICE-17 and 18."),
    ("Production", "/gse-produce, task by task: the acceptance test first, seen failing, then the code and its unit "
     "tests (next slides: GSE-One in git)."),
    ("Review", "/gse-review: several reviewer sub-agents read what each task changed and list findings, sorted HIGH, "
     "MEDIUM, LOW; the learner triages them — fix, or refuse with a reason."),
    ("Sprint", "The short iteration planned on day 3 with /gse-plan: its 2 or 3 tasks are produced and reviewed "
     "this morning, delivered after lunch."),
    ("Source", "gse-one/src/activities/tests.md, produce.md, review.md."),
]


def build():
    try_it("testing", practice=16, title="Try it: Your Test Strategy", notes=_NOTES, duration="About 30 minutes",
           goal="GSE-One's test strategy for your sprint — read, questioned, decided by you.", mode="in opencode, on your CalcApp", zoom=125)
