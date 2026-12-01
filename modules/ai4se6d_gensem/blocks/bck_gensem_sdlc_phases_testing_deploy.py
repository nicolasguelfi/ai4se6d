"""Slide — GenAI impact across the SDLC (2/2): testing, maintenance, deployment.

NG, 2026-12-01: every term on the slide is defined in the trainer notes; the last column says something in a short
sentence. Figures checked against the bibliography: 102 studies = Wang et al. 2024 (IEEE TSE); 26 challenges = Gao
et al. 2025 (TOSEM)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """SDLC phases impact table styles."""
    heading = s.project.titles.slide_title + s.center_txt
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_PHASES = [
    ("Testing", "Automated test generation, mutation testing, property-based testing with LLMs",
     "102 studies already use LLMs to write tests and find or repair bugs"),
    ("Maintenance", "Bug localization, refactoring suggestions, documentation generation",
     "Less mature than code and tests: many open challenges"),
    ("Deployment", "Agentic DevOps: AI agents managing CI/CD pipelines and infrastructure",
     "Emerging: few results from real projects yet"),
]

_HEADERS = ("Phase", "GenAI Impact", "What the research shows")

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: testing is where GenAI is best studied "
     "after code; maintenance and deployment are still young."),
    ("LLM", "Large language model: the kind of model behind ChatGPT, Claude or Gemini."),
    ("Test generation", "The AI writes test cases from the code or from the requirements."),
    ("Mutation testing", "Put small deliberate bugs (« mutants ») in the code — for example turn a plus into a "
     "minus — and check that the tests fail. A mutant that survives shows a weak test."),
    ("Property-based testing", "Instead of a few examples, state a rule that must always hold — for example "
     "« sorting a sorted list changes nothing » — and let the tool try hundreds of generated inputs to break it."),
    ("102 studies", "A survey of 102 studies on LLMs in software testing: writing unit tests, finding bugs, "
     "repairing them (Wang et al., IEEE TSE 2024)."),
    ("Maintenance", "Changing the software after its release: fixing, improving, adapting it."),
    ("Bug localization", "Finding the file and the lines that cause a reported bug."),
    ("Refactoring", "Improving the structure of the code without changing what it does."),
    ("Documentation generation", "The AI writes comments, the README or the API documentation from the code."),
    ("Less mature, open challenges", "Tools exist but are less evaluated than for code and tests. A 2025 study "
     "with 24 experts lists 26 open challenges of software engineering with LLMs (Gao et al., TOSEM 2025)."),
    ("Deployment", "Putting the software into service for its users."),
    ("DevOps", "Development and operations work as one team and automate the way from a change to production."),
    ("CI/CD", "Continuous integration: every change is built and tested automatically. Continuous delivery or "
     "deployment: every accepted change is ready to go, or goes, to production automatically."),
    ("Pipeline", "The automated chain of steps a change goes through: build, test, package, deploy."),
    ("Infrastructure", "The servers, networks and databases the software runs on, often described in files "
     "(infrastructure as code)."),
    ("Agentic DevOps", "AI agents that watch the pipeline and act on their own — fix a failed build, change a "
     "configuration — under human approval."),
    ("Emerging", "Few studies and few results from real projects so far. On day 5 you deploy with the agent's "
     "help and see where it helps and where you must check."),
]


def _render_table(phases):
    """Render a header row + data rows (grid with margins, alternating rows)."""
    row_grid("20% 45% 35%", header=[(s.project.titles.table_header, h) for h in _HEADERS],
             rows=[[(s.project.titles.table_label, name), (s.project.titles.table_cell, description),
                    (s.project.titles.table_label_active, key)] for name, description, key in phases])


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_block(s.center_txt):
            with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as g:
                with g.cell():
                    with st_zoom(90):
                        st_write(bs.heading, "GenAI Impact Across SDLC (2/2)", tag=t.div, toc_lvl="+1")
                with g.cell():
                    st_hover_tooltip(title="Trainer notes — GenAI Impact Across SDLC (2/2)", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
        with st_zoom(90):
            _render_table(_PHASES)
            st_space("v", "2vh")
            st_write(bs.source, cite("wang-llm-testing2025"), "  ", cite("gao-maintenance2025"))
