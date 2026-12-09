"""Slide — practice-session opener for the sheet "sprint", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "09:35: this opener and the resume 10 min (tutor update, /gse-resume), then the sprint from 09:45."),
    ("Mini-project", "The learner's own small application, framed on day 4 with a project card and started in "
     "GSE-One; presented in the final demo on day 6."),
    ("Full mode", "The complete GSE-One cycle, as on CalcApp: plan, requirements, design if needed, tests, "
     "production, review, fix if needed, delivery, capitalisation (previous slide). A short sprint may deliver only "
     "some artefacts, for example the plan and the requirements."),
    ("Sprint", "A period of work with a plan at the start and a delivery at the end, bounded by complexity points, "
     "not by time. Short sprints here (3 points, one to two hours), each one delivered and pushed: often 4 to 8 per "
     "project until the closure on day 6, at each learner's pace. Each /gse-plan --strategic first shows the trainer's advice (gse-advisor issues) left since "
     "the last sprint."),
    ("In opencode", "Reminder: the coding agent used since day 1; GSE-One's /gse-… commands are typed in it."),
]


def build():
    try_it("sprint", notes=_NOTES, mode="in opencode, on your mini-project", next_line='First: your path to the first sprint (next slide), then each slide in order.', duration="Short sprints, today and tomorrow morning", zoom=95)
