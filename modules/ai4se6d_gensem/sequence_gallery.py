"""Slide sequence — day 6 afternoon (15:00-17:00): demo and final review in plenary, open discussion, questionnaire.

Changed by NG on 2026-12-09: the gallery (PRACTICE-28), the lessons learned (PRACTICE-29) and the Monday-morning plan
leave the sequence; keep / change / drop and Monday morning become points of the final review (8 participants).
"""
import blocks
from sequence_appendix import BLOCKS_APPENDIX

BLOCKS_GALLERY = [
    # 15:00 — Demo and final review, plenary, about 11 minutes each (NG, 2026-12-09)
    blocks.bck_project_final_review,
    # 16:30 — Open discussion on the training (15 min)
    blocks.bck_closing_discussion,
    # 16:45 — Final questionnaire (15 min), then certificates, resources
    blocks.bck_closing_questionnaire,
    blocks.bck_closing_beyond,  # April « GSE-One everywhere », /gse-learn (NG, j34e « beyond=A »)
    blocks.bck_closing_resources,
    # Appendix — optional: deploy your project (NG, board d56a, 2026-12-09)
    *BLOCKS_APPENDIX,
    blocks.bck_closing_server_cleanup,  # trainer, after the course (NG via ss2, 2026-12-03)
]
