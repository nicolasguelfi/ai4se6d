"""Slide — What AI-generated code forgets: qualities nobody asked for (CCSET11, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """AI blind spots styles."""
    heading = s.project.titles.heading
    stat = s.project.titles.stat_hero_critical
    body = s.project.titles.body
    caption = Style.create(s.project.titles.body + s.center_txt, "blind_spots_caption")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: an agent builds the qualities you ask for; "
     "the others are left to chance."),
    ("45%", "Veracode (2025) asked more than 100 language models to write code in Java, Python, C# and JavaScript: "
     "45% of the code samples failed security tests and contained vulnerabilities from the OWASP Top 10."),
    ("OWASP Top 10", "OWASP (Open Worldwide Application Security Project) is a non-profit; its Top 10 lists the most "
     "common web vulnerabilities, such as injection or broken access control."),
    ("Security test", "Automated checks that look for known weaknesses in code (for example user input pasted into a "
     "database query)."),
    ("Asked for qualities, a model proposes relevant ones", "Almonte et al. (2025) had language models generate "
     "1,593 non-functional requirements; experts agreed with the quality category the model gave in 80.4% of "
     "cases."),
    ("« It works on my screen »", "The happy path: the demo case works, on the developer's machine, with tidy "
     "data. Errors, load, attacks and other users are not considered."),
    ("Sources", "Veracode (2025). GenAI Code Security Report. — Almonte, J. T. et al. (2025). Automated "
     "Non-Functional Requirements Generation in Software Engineering with Large Language Models. "
     "arXiv:2503.15248."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(106):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What the Agent Forgets", tag=t.div, toc_lvl="+1", label="AI blind spots on qualities")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What the Agent Forgets", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.stat, "45%", tag=t.div)
            st_write(bs.caption, "of AI-generated code samples failed security tests.", tag=t.div)
            st_write(bs.source, cite("veracode-genai2025"), tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "Asked for qualities, a model proposes relevant ones — ",
                                        (s.project.citation, cite("lima-nfr-iso25010-2025")))
                with l.item(): st_write(bs.body, "Not asked, it optimises for \"it works on my screen\"")
