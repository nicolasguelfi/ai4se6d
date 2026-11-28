"""Slide — CCSET09: the GenSEM chosen for this course, GSE-One (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide: name the four ideas, then go to the Gate grid; "
     "learners use GSE-One for the first time this afternoon (E11)."),
    ("Where to read more", "~/ai4se/gensem/gse-one-spec.md § 1.4 (design philosophy), § 2 (principles), § 3.10 (commands by phase)."),
]


def build():
    gse_solution(
        zoom=84,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="CCSET09 · Software engineering concepts, defining your GenSEM",
        label="GSE-One solution — the method",
        problem="Without an explicit method, every session reinvents the lifecycle, "
                "and the agent decides what you forgot to decide.",
        solution=[
            "16 principles, among them: artefacts are everything, the human in the loop, "
            "risk classification, agent fallibility.",
            "One lifecycle per sprint: collect → assess → plan → requirements → design → preview → tests → "
            "production → review → fix → delivery → capitalisation.",
            ("Three modes sized to the project: ", (CMD, "Full"), " (CalcApp), ",
             (CMD, "Lightweight"), " (your mini-project), ", (CMD, "Micro"), "."),
            "Gates where you decide, with a 3-question grid — next slide.",
        ],
        foot="This afternoon you use it on your CalcApp.",
        notes=_NOTES,
    )
