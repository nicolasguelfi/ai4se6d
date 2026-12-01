"""Slide — Stakeholders and sources of requirements (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Stakeholders styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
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


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(112):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Who and Where to Ask", tag=t.div, toc_lvl="+1", label="Stakeholders and sources")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Who and Where to Ask", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(auto-fit, minmax(420px, 1fr))", gap="32px") as g:
                with g.cell():
                    st_write(bs.label, "Stakeholders", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "Users — each kind of user")
                        with l.item(): st_write(bs.body, "The customer, who pays")
                        with l.item(): st_write(bs.body, "Operations and support")
                        with l.item(): st_write(bs.body, "Regulators: law, data protection")
                with g.cell():
                    st_write(bs.label, "Sources", tag=t.div)
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item(): st_write(bs.body, "The current process and its tools")
                        with l.item(): st_write(bs.body, "Existing documents and systems")
                        with l.item(): st_write(bs.body, "Complaints and support tickets")
                        with l.item(): st_write(bs.body, "Competing products")
            st_write(bs.foot, "A requirement nobody can trace to a stakeholder is a guess.", tag=t.div)
