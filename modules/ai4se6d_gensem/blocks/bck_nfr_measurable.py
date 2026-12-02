"""Slide — Making a quality requirement measurable: metric, target, measurement — Gilb's scale, goal, meter
(CCSET11, edition 2; NG board j34k « measure=A »: one trio on screen, Gilb in the notes)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Measurable NFR styles."""
    heading = s.project.titles.heading
    bad = Style.create(s.project.titles.body + s.project.colors.critical + s.center_txt, "measurable_bad")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "measurable_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Metric", "seconds from a click on \"Summary\" to the totals shown"),
    ("Target", "under 0.2 s"),
    ("Measurement", "an automated test with 1,000 stored expenses, on the course laptop"),
    ("Tolerable", "under 1 s — beyond that, it is a defect"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the bad sentence, then the four lines: each one "
     "removes a way to argue about « fast »."),
    ("Metric", "What you measure, with its unit: here, seconds between the click and the totals on screen."),
    ("Target", "The value you aim for: under 0.2 s (200 milliseconds)."),
    ("Measurement", "How you measure it, so that anyone gets the same number: an automated test, with 1,000 stored "
     "expenses, on a stated machine."),
    ("Tolerable", "The worst value still accepted. Beyond it, the requirement is not met: it is a defect, not a "
     "nice-to-have."),
    ("Why it matters with an agent", "« Fast » gives the agent nothing to check. A target and a measurement become a "
     "test it can run, and that fails when the quality is lost."),
    ("Source", "Gilb, T. (2005). Competitive Engineering. Elsevier. Gilb's Planguage (planning language) writes "
     "each quality with a scale, a meter, the past value, a goal and a tolerable level. Correspondence: Scale = "
     "Metric, Goal = Target, Meter = Measurement — the words GSE-One uses in its quality model."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(119):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Make It Measurable", tag=t.div, toc_lvl="+1", label="Measurable quality requirement")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Make It Measurable", entries=_NOTES,
                                     position="left", width="60vw")
            with st_zoom(110):
                st_write(bs.bad, "✗ \"The summary is fast.\"", tag=t.div)
                row_grid("30% 66%", rows=[[(bs.lbl, name), (bs.txt, value)] for name, value in ROWS])
            st_write(bs.source, "Quantified qualities — ", cite("gilb-competitive2005"), tag=t.div)
