"""Slide — What AI-generated code forgets: the same models without and with the quality asked for (CCSET11, edition 2;
NG, 2026-12-01: the contrast made explicit as a grid)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """AI blind spots styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "blind_spots_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "blind_spots_tl")
    bad = Style.create(s.project.titles.table_cell + s.project.colors.critical, "blind_spots_bad")
    good = Style.create(s.project.titles.table_cell + s.project.colors.success, "blind_spots_good")
    cell = s.project.titles.table_cell
    cite_style = s.project.citation
    foot = Style.create(s.project.titles.body + s.center_txt, "blind_spots_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the two columns as a contrast: the same models, "
     "without and with the quality in the request. The message: the agent can handle qualities, but only those "
     "you ask for; the others are left to chance."),
    ("You do not ask — 45%", "Veracode (2025) gave 80 coding tasks to more than 100 language models, in Java, "
     "Python, C# and JavaScript. The code worked, but in 45% of the cases it contained a known security flaw from "
     "the OWASP Top 10. The tasks carried no security instruction (as reported by SC World and Veracode's CTO; "
     "the report's headline gives the 45% without stating the condition)."),
    ("Works on the demo", "What developers call « it works on my screen »: the demonstration case runs on the "
     "developer's machine with tidy data; errors, load, attacks and other users are not considered."),
    ("OWASP Top 10", "OWASP (Open Worldwide Application Security Project) is a non-profit; its Top 10 lists the most "
     "common web vulnerabilities, such as injection or broken access control."),
    ("You ask — valid and applicable", "Almonte et al. (2025) asked language models to propose non-functional "
     "requirements for 34 functional requirements, using the ISO/IEC 25010 quality model. Experts rated them "
     "valid and applicable: on a 1-to-5 scale, 4.63 on average for validity and 4.59 for applicability. The "
     "median was 5: at least half of the requirements got the top mark, not all of them. Experts also agreed with "
     "the quality the model chose in 80.4% of the cases."),
    ("So", "Ask for each quality, with a metric and a target. /gse-reqs does it for you: it ends with a quality "
     "checklist that shows the qualities nobody asked for."),
    ("Sources", "Veracode (2025). GenAI Code Security Report. — Almonte, J. T., Boominathan, S. A. and Nascimento, "
     "N. (2025). Automated Non-Functional Requirements Generation in Software Engineering with Large Language "
     "Models: A Comparative Study. arXiv:2503.15248 (CASCON 2025)."),
]

def _rows():
    """Built at render time: cite() needs the bibliography loaded by the book."""
    return [
        ("What the agent does",
         (bs.bad, "Code that works on the demo; security left to chance"),
         (bs.good, "Relevant non-functional requirements")),
        ("Evidence",
         (bs.cell, "45% of code samples had a known security flaw — no security instruction ",
          (bs.cite_style, cite("veracode-genai2025"))),
         (bs.cell, "Experts rated them valid and applicable: 4.6 out of 5 on average ",
          (bs.cite_style, cite("lima-nfr-iso25010-2025")))),
    ]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(98):  # tuned by measure (bottom <= 1000 px)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What the Agent Forgets", tag=t.div, toc_lvl="+1", label="AI blind spots on qualities")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What the Agent Forgets", entries=_NOTES,
                                     position="left", width="60vw")
            with st_zoom(110):
                row_grid("17% 41% 41%",
                        header=[(bs.hdr, ""), (bs.hdr, "You do not ask for the quality"),
                                (bs.hdr, "You ask for the quality")],
                        rows=[[(bs.lbl, name), a, b] for name, a, b in _rows()])
            st_space("v", "2vh")
            st_write(bs.foot, "So ask for each quality, with a metric and a target: /gse-reqs ends with a quality "
                     "checklist.", tag=t.div)
