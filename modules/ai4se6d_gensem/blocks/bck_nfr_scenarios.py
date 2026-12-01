"""Slide — Finding the metric and the target of a quality with the six parts of Bass, Clements, Kazman (« quality
attribute scenario ») (CCSET11, edition 2; NG board j34k « measure=A »: no « scenario » in the title)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Quality scenario styles."""
    heading = s.project.titles.heading
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "scenario_tl")
    txt = s.project.titles.table_cell
    source = s.project.citation + s.large + s.center_txt
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "scenario_foot")
bs = BlockStyles

ROWS = [
    ("Source", "a user"),
    ("Stimulus", "closes the browser in the middle of adding an expense"),
    ("Artefact", "the stored list of expenses"),
    ("Environment", "normal use, no network"),
    ("Response", "on reopening, every confirmed expense is there"),
    ("Measure", "0 confirmed expense lost over 100 trials"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the six lines as one sentence: « A user closes the "
     "browser… ». Then the bottom line: the six parts turn « reliable » into a metric, a target and a measurement."),
    ("The six parts", "A short, concrete description of one quality in a precise situation, used by architects to "
     "make a quality testable and to compare designs. Bass, Clements and Kazman call it a « quality attribute "
     "scenario »; in this course « scenario » is kept for the Given / When / Then keyword."),
    ("Bottom line", "From the six parts to the acceptance criterion of the non-functional requirement: the Response "
     "gives the metric (confirmed expenses lost), the Measure gives the target (0) and the trials give the "
     "measurement (100 browser closings)."),
    ("Source (of the stimulus)", "Who or what triggers the event: a user, another system, an attacker…"),
    ("Stimulus", "The event: a click, a crash, a peak of 1,000 users, an attack."),
    ("Artefact", "The part of the system concerned: here, the stored list of expenses."),
    ("Environment", "The conditions at that moment: normal use, overload, no network…"),
    ("Response", "What the system must do."),
    ("Measure", "How you check the response with a number: here, 0 confirmed expense lost over 100 trials."),
    ("Qualities shape the architecture", "Where and when CalcApp saves an expense is a design decision: decide the "
     "quality first, then the design."),
    ("Source", "Bass, L., Clements, P. and Kazman, R. (2021). Software Architecture in Practice, 4th edition. "
     "Addison-Wesley."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(108):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Find the Metric and Target", tag=t.div, toc_lvl="+1",
                             label="Metric and target from a situation")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Find the Metric and Target", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("22% 74%", rows=[[(bs.lbl, name), (bs.txt, value)] for name, value in ROWS])
            st_write(bs.source, cite("bass-sap2021"), tag=t.div)
            st_write(bs.foot, "Metric: confirmed expenses lost · Target: 0 · Measurement: 100 browser closings", tag=t.div)
