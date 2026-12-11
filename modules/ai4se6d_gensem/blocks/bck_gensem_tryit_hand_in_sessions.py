"""Slide — practice-session opener for the sheet "hand_in_sessions" (PRACTICE-26), day 6, the closure at 15:00: hand
in the opencode sessions with « tutor sessions » (NG, 2026-12-11, via ss2-ul-gse, kit 1eec655)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds, right after the tag demo is pushed. Say the zip password aloud "
     "now (16 characters or more, used nowhere else). Learners run one command in a plain terminal; the closure is "
     "at 15:00."),
    ("Why", "The sessions show how GSE-One and the agent worked with each learner: the questions, the Gates, the "
     "refusals, the errors. They feed the analysis of GSE-One's reliability after the course; the code alone does "
     "not show them."),
    ("Data protection", "The zip is password-protected and sent to the trainer's private upload service; only a "
     "pseudonymous label goes with it. The command reports how many times the course key appears in the sessions: "
     "a learner with a number above 0 tells the trainer."),
    ("Terminal only", "Not in opencode: the password would land in a session, the very data being handed in."),
]


def build():
    try_it("hand_in_sessions", notes=_NOTES, mode="in a plain terminal, on your mini-project", zoom=84)  # tuned by measure: the title on one line
