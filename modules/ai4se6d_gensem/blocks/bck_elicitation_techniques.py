"""Slide — Elicitation techniques: when to use which (Zowghi & Coulin) (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid


class BlockStyles:
    """Elicitation techniques styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "techniques_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "techniques_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Interview", "goals, context, the \"why\"", "people say what they think they do"),
    ("Observation", "the real work, tacit habits", "slow; being watched changes behaviour"),
    ("Workshop", "conflicts between stakeholders", "the loudest voice wins"),
    ("Questionnaire", "many users, simple facts", "no follow-up question"),
    ("Scenarios", "concrete steps, exceptions", "misses the rare cases"),
    ("Prototype", "\"I'll know it when I see it\"", "the mock-up becomes the product"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(89):
            st_write(bs.heading, "Elicitation Techniques", tag=t.div, toc_lvl="+1", label="Elicitation techniques")
            row_grid("20% 38% 38%", header=[(bs.hdr, "Technique"), (bs.hdr, "Best for"), (bs.hdr, "Watch out")],
                     rows=[[(bs.lbl, name), (bs.txt, best), (bs.txt, limit)] for name, best, limit in ROWS])
            st_write(bs.source, "Combine several techniques — ", cite("zowghi-coulin-elicitation2005"), tag=t.div)
