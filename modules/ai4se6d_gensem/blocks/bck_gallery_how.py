"""Slide — How the gallery works: two rotations, half presents, half visits (open point 10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Gallery styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "gallery_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "gallery_tl")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "gallery_td")
    body = Style.create(s.project.titles.body + s.center_txt, "gallery_body")
    label = s.project.titles.label
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "gallery_foot")
bs = BlockStyles

ROWS = [
    ("13:45", "prepare", "prepare"),
    ("14:00 — rotation 1", "present", "visit"),
    ("14:45 — rotation 2", "visit", "present"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Split the room into two halves now (A and B, e.g. by "
     "table) and say who presents first. Then the « Try it » slide starts the preparation."),
    ("Gallery", "A « gallery walk »: as in an art gallery, the projects stay in place and the visitors move from "
     "one to the next. Everyone presents once and visits once, without a long series of talks at the front."),
    ("Rotation", "One 45-minute round. In rotation 1, half A presents and half B visits; in rotation 2 they swap. "
     "A presenter gives the same demo to each small group that arrives."),
    ("13:45 — prepare", "15 minutes: start the app from the demo tag (the version delivered this morning), open the "
     "files to show, rehearse once."),
    ("5-7 minutes", "The demo plan, in this order: the problem (who, what) · the product, live · one GSE moment · "
     "one lesson · questions. Short enough to repeat several times per rotation."),
    ("One GSE moment", "One point where the method changed the result: a Gate where the learner decided against "
     "the agent's proposal, a finding of the delivery's integrity check, a refusal. It shows the process, not "
     "only the product."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Gallery", tag=t.div, toc_lvl="1", label="Gallery demos")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Gallery", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("36% 30% 30%", header=[(bs.hdr, "When"), (bs.hdr, "Half A"), (bs.hdr, "Half B")],
                     rows=[[(bs.lbl, when), (bs.txt, a), (bs.txt, b)] for when, a, b in ROWS])
            with st_block(s.project.containers.callout):
                st_write(bs.body, (bs.label, "5-7 minutes, at your laptop: "),
                         "the problem · the product, live · one GSE moment · one lesson · questions", tag=t.div)
            st_write(bs.foot, "You give your demo again to each new group of visitors.", tag=t.div)
