"""Slide — start of PRACTICE-11, Set Up CalcApp for GSE-One (NG, planche j34t « decoupe=A », 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import practice_start


class BlockStyles:
    """Layout and styles come from the shared component."""
bs = BlockStyles

_NOTES = [
    ('Trainer action', 'Read and comment — 30 seconds. Phases 1-2 only for newcomers and clean restarts (« Go to Phase N »); Phases 3-6 for everyone.'),
    ('Timing', '13:30-13:50 (trainer only).'),
]


def build():
    practice_start(11, 'Set Up CalcApp for GSE-One', 'Your CalcApp on GitHub, with GSE-One installed and your orientation page open.', duration='About 20 minutes', mode='in a terminal, phase by phase', notes=_NOTES)
