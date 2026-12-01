"""Slide — Stakeholders, who to ask for requirements, as a table like « A Good Requirement » (CCSET10, edition 2;
NG, 2026-12-01: split from « Who and Where to Ask », fonts +60%; the sources are on bck_elicitation_sources)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Stakeholders styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "stakeholders_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "stakeholders_tl")
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "stakeholders_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Ask the room: who are the stakeholders of CalcApp? "
     "The next slide: where else its requirements can be found."),
    ("Stakeholder", "Anyone who affects the system or is affected by it: who uses it, pays for it, runs it or "
     "regulates it. Each one sees different needs."),
    ("Users — each kind of user", "A beginner and a daily user, an employee and an administrator do not need the "
     "same thing. List each kind separately."),
    ("The customer, who pays", "Often not the person who uses the software. The customer cares about cost and "
     "deadlines, the user about comfort and speed."),
    ("Operations and support", "The people who install, monitor and repair the software and answer users. They "
     "need logs, backups and simple deployment — needs no user will mention."),
    ("Regulators", "The law sets requirements nobody in the room will state, for example the GDPR (General Data "
     "Protection Regulation, the European Union's law on personal data) or accessibility rules."),
    ("Trace to a stakeholder", "Each requirement should name who asked for it. If nobody did, it is a guess — and "
     "an agent makes many such guesses."),
]


_STAKEHOLDERS = [
    ("Each kind of user", "Their daily tasks"),
    ("The customer", "Pays: cost and deadlines"),
    ("Operations, support", "Logs, backups, deployment"),
    ("Regulators", "The law: data, accessibility"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):  # the title keeps its size (NG, 2026-12-01: only the content is enlarged)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Who to Ask", tag=t.div, toc_lvl="+1", label="Stakeholders")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Who to Ask", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(136):  # content only, tuned by measure (bottom <= 1000 px)
            row_grid("40% 56%", header=[(bs.hdr, "Stakeholder"), (bs.hdr, "What they bring")],
                     rows=[[(bs.lbl, who), (bs.txt, what)] for who, what in _STAKEHOLDERS])
            st_write(bs.foot, "A requirement nobody can trace to a stakeholder is a guess.", tag=t.div)
