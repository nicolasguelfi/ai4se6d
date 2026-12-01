"""Slide — practice-session opener for the sheet "gallery_demo", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Form the two halves (A and B) now, so that the 14:00 rotation starts on time."),
    ("Timing", "13:45 preparation, 14:00 and 14:45 the two rotations."),
    ("Gallery", "A « gallery walk »: like an art gallery, the projects stay in place and the visitors move. Half of "
     "the room presents at their laptop, the other half visits; at 14:45 they swap."),
    ("Show your approach", "Not only the product: the visitors also want one moment of the method (a Gate the "
     "learner changed, a finding, a refusal) and one lesson."),
    ("Test the projects of the others", "Visitors try the product themselves and ask the 3 questions of the "
     "visitor grid (slide « Visitors: 3 Questions »)."),
]


def build():
    try_it("gallery_demo", notes=_NOTES, mode="half of you present, half visit", next_line='The sheet follows.', zoom=125)
