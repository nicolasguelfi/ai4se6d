"""Slide — The ISO/IEC 25010:2023 product quality model, nine characteristics (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Quality model styles."""
    heading = s.project.titles.heading
    name = Style.create(s.project.titles.table_label + s.center_txt, "quality_model_name")
    hint = Style.create(s.project.titles.table_cell + s.center_txt, "quality_model_hint")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

CHARACTERISTICS = [
    ("Functional suitability", "complete, correct"),
    ("Performance efficiency", "time, resources"),
    ("Compatibility", "coexists, exchanges"),
    ("Interaction capability", "learnable, inclusive"),
    ("Reliability", "available, recovers"),
    ("Security", "confidential, accountable"),
    ("Maintainability", "modular, testable"),
    ("Flexibility", "adaptable, installable"),
    ("Safety", "no harm to people"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Use it as a checklist: for CalcApp, which of the nine "
     "matter, and which can be ignored?"),
    ("ISO/IEC 25010", "The international standard model of software product quality, published by ISO "
     "(International Organization for Standardization) and IEC (International Electrotechnical Commission). The "
     "2023 edition has nine characteristics, each split into sub-characteristics (the small words under each name)."),
    ("Functional suitability", "The functions are complete, correct and fit the users' tasks."),
    ("Performance efficiency", "Response time and the resources used (memory, processor, network)."),
    ("Compatibility", "Works alongside other software (coexists) and exchanges data with it (for example imports a "
     "bank's CSV file)."),
    ("Interaction capability", "Formerly « usability »: easy to learn and use, and inclusive — usable by people "
     "of different abilities, ages and languages."),
    ("Reliability", "Available when needed, and recovers after a failure without losing data."),
    ("Security", "Confidential (only the right people see the data) and accountable (each action can be traced to "
     "who did it)."),
    ("Maintainability", "Easy to change: modular (parts can be changed separately) and testable."),
    ("Flexibility", "Formerly « portability »: adapts to other environments and is easy to install."),
    ("Safety", "New in 2023: the system does not put people, property or the environment in danger."),
    ("Source", "ISO/IEC 25010:2023, Systems and software Quality Requirements and Evaluation (SQuaRE) — Product "
     "quality model."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(108):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "A Checklist of Qualities", tag=t.div, toc_lvl="+1", label="ISO/IEC 25010 quality model")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — A Checklist of Qualities", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(330px, 1fr))", gap="12px",
                         cell_styles=s.project.containers.table_normal_cell) as g:
                for name, hint in CHARACTERISTICS:
                    with g.cell():
                        st_write(bs.name, name, tag=t.div)
                        st_write(bs.hint, hint, tag=t.div)
            st_write(bs.source, "ISO/IEC 25010, the international standard for software product quality: nine characteristics — ",
                     cite("iso25010-2023"), tag=t.div)
