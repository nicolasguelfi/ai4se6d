"""Slide — practice-session opener « Try it: … » for the sheet "project_start" (NG, j34d « pratique=A », j34f « openers=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now."),
    ("Timing", "15:45: this opener inside the exercise: exercise 45 min."),
    ("Goal", "The mini-project has its folder, its repository, GSE-One installed in Full mode, and a card "
     "validated « green » by the trainer."),
    ("Full mode", "The complete GSE-One cycle, as on CalcApp. For a small project /gse-go proposes Lightweight (a "
     "shorter cycle without design, tests, review or capitalisation): at that Gate the learner chooses Full, to "
     "practise the whole cycle on their own project."),
]


def build():
    try_it("project_start", notes=_NOTES, mode="on your mini-project", next_line='The sheet follows.', zoom=125)
