"""Slide — Stakeholders and sources of requirements, as two tables like « A Good Requirement » (CCSET10, edition 2;
NG, 2026-12-01)."""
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
    ("Trainer action", "Read and comment — nothing to type. Ask the room: who are the stakeholders of CalcApp, and "
     "where else could its requirements come from?"),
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
    ("Sources", "Requirements also hide in what already exists: the spreadsheet a user keeps today, the forms, "
     "the old system's screens and database."),
    ("Support ticket", "A user's request or complaint recorded in a help-desk tool: a list of real problems, in "
     "the users' own words."),
    ("Competing products", "Show what users already expect — and what they complain about."),
    ("Trace to a stakeholder", "Each requirement should name who asked for it. If nobody did, it is a guess — and "
     "an agent makes many such guesses."),
]


_STAKEHOLDERS = [
    ("Users — each kind", "Their daily tasks: a beginner and a daily user need different things"),
    ("The customer, who pays", "Cost and deadlines"),
    ("Operations and support", "Logs, backups, simple deployment"),
    ("Regulators", "The law: data protection, accessibility"),
]

_SOURCES = [
    ("The current process", "The spreadsheet a user keeps today, the forms"),
    ("Existing systems", "The old system's screens and its database"),
    ("Support tickets", "Real problems, in the users' own words"),
    ("Competing products", "What users already expect, and what they complain about"),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Who and Where to Ask", tag=t.div, toc_lvl="+1", label="Stakeholders and sources")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Who and Where to Ask", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("30% 66%", header=[(bs.hdr, "Stakeholder"), (bs.hdr, "What they bring")],
                     rows=[[(bs.lbl, who), (bs.txt, what)] for who, what in _STAKEHOLDERS])
            st_space("v", "2vh")
            row_grid("30% 66%", header=[(bs.hdr, "Source"), (bs.hdr, "What you find there")],
                     rows=[[(bs.lbl, where), (bs.txt, what)] for where, what in _SOURCES])
            st_write(bs.foot, "A requirement nobody can trace to a stakeholder is a guess.", tag=t.div)
