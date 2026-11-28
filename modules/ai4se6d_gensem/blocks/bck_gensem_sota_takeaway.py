"""Slide — Key takeaways from SOTA review."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from streamtex.bib import cite
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """Takeaway slide styles."""
    heading = s.project.titles.slide_title + s.center_txt
    body = s.project.titles.body
    keyword = s.bold + s.project.colors.accent
    stat = s.bold + s.project.colors.highlight
    transition = Style.create(
        s.project.titles.body_accent + s.center_txt,
        "gs_takeaway_transition",
    )
bs = BlockStyles

def build():
    st_marker("3 Takeaways → GSE-One")
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(80):
                    st_write(bs.heading, "Key Takeaways", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(
                    title="SOTA Review Takeaways",
                    entries=[
                        ("Disciplinary foundation", "Structured processes consistently outperform ad-hoc approaches \u2014 this is a principle of the discipline, not of any single methodology."),
                        ("Methodology multiplier", "Bain (2025): basic code assistants bring about 10% gains; some companies report 25-30% by pairing generative AI with end-to-end process transformation (self-reported). Generative SE methodologies operationalize this multiplier."),
                        ("Plan and review first", "Compound Engineering (Every) puts about 80% of an engineer's time into planning and review, 20% into execution. It is the advice of one method, about time, not a measured share of quality."),
                    ],
                    position="left", width="50vw",
                )

        with st_zoom(96):  # tuned by measure (bottom <= 1000 px)
            st_space("v", 2)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.ordered) as l:
                with l.item():
                    st_write(bs.body, (bs.keyword, "Process discipline persists"), " across all paradigms \u2014 from waterfall to agentic, structured processes consistently outperform ad-hoc approaches")
                with l.item():
                    st_write(bs.body, (bs.keyword, "The methodology is the multiplier: "), "tool alone yields ", (bs.stat, "~10%"), " gains; tool + process yields ", (bs.stat, "25\u201330%"), " in some companies \u2014 ", cite("bain2025"))
                with l.item():
                    st_write(bs.body, (bs.keyword, "Plan and review first: "), "Compound Engineering puts about ", (bs.stat, "80%"), " of an engineer\u2019s time into planning and review, ", (bs.stat, "20%"), " into execution \u2014 ", cite("compound-engineering"))

            st_space("v", 3)
            with st_block(s.center_txt):
                st_write(bs.transition, "These takeaways define a discipline: Generative Software Engineering. Let\u2019s practice it through GSE-One.")
