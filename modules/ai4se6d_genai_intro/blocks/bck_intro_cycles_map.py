"""Slide — How every topic works: the 16 CCSET cycles of the week (edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s


class BlockStyles:
    """Cycle map styles."""
    heading = s.project.titles.heading
    steps = Style.create(s.project.titles.body_accent + s.center_txt, "cycles_steps")
    day = Style.create(s.project.titles.table_header + s.center_txt, "cycles_day")
    item = s.project.titles.table_cell
    tool = Style.create(s.project.titles.caption + s.center_txt, "cycles_tool")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "cycles_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "cycles_card")
bs = BlockStyles

DAYS = [
    ("Day 1", "by hand", ["Generative AI", "VibeCoding → VibeEngineering", "Tools, AI Act"]),
    ("Day 2", "by hand", ["Git", "Driving an agent", "Planning", "Tests", "Review, delivery"]),
    ("Day 3", "with GSE-One", ["SE concepts, your GenSEM", "Requirements elicitation",
                               "Non-functional requirements", "Verification & validation"]),
    ("Day 4", "with GSE-One", ["Measuring quality", "Delivery, capitalisation", "Framing a project"]),
    ("Day 5", "with GSE-One", ["Deployment"]),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(60):
            st_write(bs.heading, "How Every Topic Works", tag=t.div, toc_lvl="+1", label="How every topic works")
            st_write(bs.steps, "Theory → How GSE-One solves it → Exercise → Debrief", tag=t.div)
            # no CCSET code on screen (NG, planche j34d « ccset=A », 2026-11-29)
            with st_grid(cols="repeat(auto-fit, minmax(260px, 1fr))", gap="16px", cell_styles=bs.card) as g:
                for day, tool, items in DAYS:
                    with g.cell():
                        st_write(bs.day, day, tag=t.div)
                        st_write(bs.tool, tool, tag=t.div)
                        with st_list(l_style=bs.item, li_style=bs.item, list_type=lt.unordered) as l:
                            for item in items:
                                with l.item():
                                    st_write(bs.item, item)
            st_write(bs.foot, "Days 5-6: your mini-project uses all these topics.", tag=t.div)
