"""Slide — practice-session opener for the sheet "lessons", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners first write alone, then work at their table; one voice per table reports to the room."),
    ("Timing", "15:45-16:35."),
    ("Lessons learned", "A short look back on the week: what to keep, to change, to drop — about the agent, the "
     "method and one's own habits. Software teams call it a retrospective."),
    ("Link with GSE-One", "GSE-One has the same step for a project: /gse-compound writes down the lessons of a "
     "sprint (the project, the method, what the user learned) and /gse-integrate routes them to the project's "
     "rules or to the method's issue tracker. Today the learners do it by hand, for the whole week."),
    ("Monday-morning plan", "One concrete change to start at work on Monday, with a first step and a visible sign "
     "that it worked (slide « Your Monday-Morning Plan »)."),
    ("Source", "GSE-One spec §3.9 (/gse:compound, /gse:integrate)."),
]


def build():
    try_it("lessons", notes=_NOTES, mode="in groups, then on your own", next_line='The sheet follows.', zoom=125)
