"""Slide — start of PRACTICE-17, Produce Your Tasks (NG, planche j34t « decoupe=A », 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import practice_start


class BlockStyles:
    """Layout and styles come from the shared component."""
bs = BlockStyles

_NOTES = [
    ('Trainer action', 'Read and comment — 30 seconds: steps 6-8 of the sheet, one /gse-produce per task.'),
    ('Timing', 'about 09:45-10:45 (trainer only).'),
]


def build():
    practice_start(17, 'Produce Your Tasks', 'Each task of your sprint produced test-first: the acceptance test red, then the code green.', duration='About 50 minutes', mode='in opencode, on your CalcApp', notes=_NOTES)
