"""Slide — start of PRACTICE-15, Resume Your Work (NG, planche j34t « decoupe=A », 2026-12-02)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import practice_start


class BlockStyles:
    """Layout and styles come from the shared component."""
bs = BlockStyles

_NOTES = [
    ('Trainer action', 'Read and comment — 30 seconds: /gse-resume, then the Actions tab (next slide).'),
    ('Timing', '09:15 (trainer only).'),
]


def build():
    practice_start(15, 'Resume Your Work', 'GSE-One picks up where you stopped yesterday, and you check that your CI runs.', duration='About 5 minutes', mode='in opencode, on your CalcApp', notes=_NOTES)
