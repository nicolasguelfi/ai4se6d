"""Slide — GenAI impact across the SDLC (1/2): requirements, architecture, code generation.

NG, 2026-12-01: every term on the slide is defined in the trainer notes; « Gherkin specs » becomes « Given–When–Then
specs » with an example; the last column says something in a short sentence. Figures checked against the
bibliography: 67.3% = Cheng et al. 2026 (238 studies, not SOEN-101 as cited before); 38% = Esposito et al. 2025
(18 of 46 studies); 15% = SOEN-101 (FlowGenScrum, Pass@1 on HumanEval, average gain over raw GPT-3.5)."""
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
    ("Requirements Engineering", "Generation of requirements, user stories and Given / When / Then acceptance criteria",
     "GPT models are used in 67.3% of 238 studies"),
    ("Architecture & Design", "AI-assisted design decisions, pattern selection and trade-off analysis",
     "Helping the architect decide is the focus of 38% of 46 studies"),
    ("Code Generation", "Three ways of working: completion, chat, autonomous agent",
     "Agents that follow a Scrum-like process solve about 15% more problems"),
]

_HEADERS = ("Phase", "GenAI Impact", "What the research shows")

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: GenAI helps in every phase, not only when "
     "writing code."),
    ("SDLC", "Software Development Life Cycle: the phases a piece of software goes through — requirements, "
     "architecture and design, code, testing, deployment, maintenance."),
    ("Requirements engineering", "Finding out, writing down and checking what the software must do."),
    ("User story", "The sentence of a functional requirement, from the user's side: « As a student, I want to save my results so that "
     "I can review them later. »"),
    ("Acceptance criterion", "A checkable condition a requirement must meet to be accepted. Each one becomes an "
     "acceptance test."),
    ("Given / When / Then", "The format of an acceptance criterion: Given the starting situation, When the "
     "action, Then the expected result. Example:<br>"
     "&nbsp;&nbsp;Scenario: Log in with valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Given Alice has an active account<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;When she logs in with her valid credentials<br>"
     "&nbsp;&nbsp;&nbsp;&nbsp;Then she sees her dashboard<br>"
     "Its formal language is called Gherkin (test tools such as Cucumber run it); « Scenario: » is its keyword. "
     "GSE-One writes its acceptance criteria this way."),
    ("GPT", "The family of language models from OpenAI, behind ChatGPT."),
    ("67.3% of 238 studies", "A review of 238 studies on generative AI for requirements engineering found that "
     "67.3% used a GPT model: the research depends heavily on one vendor (Cheng et al., 2026)."),
    ("Architecture & design", "The main structure of the software: its parts, their roles and how they talk to "
     "each other."),
    ("Design pattern", "A named, proven solution to a recurring design problem, for example Observer (notify the "
     "parts that depend on a change) or Repository (one place to read and write the data)."),
    ("Trade-off analysis", "Comparing options on what each one gains and loses: speed against cost, simplicity "
     "against flexibility."),
    ("38% of 46 studies", "The AI proposes and compares design options; the architect decides. This decision "
     "support is the focus of 18 of the 46 studies on GenAI for architecture (Esposito et al., 2025)."),
    ("Completion", "The AI finishes the line or the function you are typing in the editor."),
    ("Chat", "You ask in a conversation and copy the answer into your code."),
    ("Autonomous agent", "The agent reads the project, edits the files and runs the commands itself — opencode in "
     "this course."),
    ("About 15% more problems", "SOEN-101 (Lin et al., ICSE 2025): GPT-3.5 agents playing the roles of a Scrum "
     "team (plan, design, code review, test) solve on average about 15% more HumanEval programming problems on the "
     "first try than GPT-3.5 alone, with far fewer code smells. A process around the model pays off — the idea "
     "behind GSE-One."),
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
                        st_write(bs.heading, "GenAI Impact Across SDLC (1/2)", tag=t.div, toc_lvl="+1")
                with g.cell():
                    st_hover_tooltip(title="Trainer notes — GenAI Impact Across SDLC (1/2)", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")

        with st_zoom(90):
            _render_table(_PHASES)
            st_space("v", "2vh")
            st_write(bs.source, cite("cheng-genai-re2025"), "  ", cite("esposito-architecture2025"), "  ",
                     cite("soen101-2024"))
