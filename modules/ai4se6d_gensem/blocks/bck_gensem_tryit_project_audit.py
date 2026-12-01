"""Slide — practice-session opener for the sheet "project_audit", days 5-6 (NG, j34g « d56=A », 2026-11-29)."""
# @guideline: minimalist-visual + maximize-viewport
from try_it import try_it


class BlockStyles:
    """Layout and styles come from the shared try_it component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — 30 seconds: the duration, the mode and the goal; the session starts now. "
     "Learners check their own repository; nothing is installed. The recall of day 1 comes on the next slide."),
    ("Timing", "12:15-12:45."),
    ("Audit", "Here: a self-check of the learner's own project against four rules, with written answers. It is "
     "not GSE-One's /gse-audit (which checks the method was followed) and not a legal audit."),
    ("AI Act", "The EU Artificial Intelligence Act (Regulation 2024/1689), seen on day 1: an AI system gets a risk "
     "level, and people must know when they deal with an AI or with AI-made content (Article 50)."),
    ("Licences", "A licence says what others may do with code. The repository needs one (a LICENSE file), and "
     "each dependency's licence must allow the use: MIT or Apache allow almost everything; GPL asks that "
     "derived code be shared under the same licence."),
    ("Secrets · personal data", "Secrets: API keys, passwords, .env files — never in git. Personal data: names, "
     "e-mails, health… — the GDPR (the EU General Data Protection Regulation, 2016) asks to keep the fewest."),
    ("Source", "Regulation (EU) 2024/1689 (AI Act), Art. 50; Regulation (EU) 2016/679 (GDPR), Art. 5."),
]


def build():
    try_it("project_audit", notes=_NOTES, mode="on your mini-project", next_line='The recall and the sheet follow.', zoom=125)
