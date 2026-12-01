"""Slide — 15 software engineering tasks and what generative AI does to them: new, elevated, transformed (April
p. 12-15, bck_gensem_sdlc_15tasks, on one slide; worded as the trainer's synthesis, NG, j34b « 15taches » and
j34e « tasks15=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Three fates styles."""
    heading = s.project.titles.heading
    col = Style.create(s.project.titles.table_header + s.center_txt, "fates_col")
    sub = Style.create(s.project.titles.caption + s.center_txt, "fates_sub")
    task = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "fates_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "fates_card")
bs = BlockStyles

COLUMNS = [
    ("4 new", "did not exist before", ["Intent specification", "Context engineering", "Agent supervision",
                                       "Knowledge curation"]),
    ("4 elevated", "far more important", ["Code review and validation", "Test strategy", "Version control and branching",
                                          "Requirements elicitation"]),
    ("7 transformed", "same task, new nature", ["Architecture and design", "Code generation, orchestrated",
                                                "Debugging", "Refactoring", "Documentation",
                                                "Dependencies and security",
                                                "CI/CD (automated tests)"]),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. One example per column; ask « which new task did you "
     "already do on day 2? » (context engineering: AGENTS.md)."),
    ("Status of this list", "The trainer's synthesis of the literature (state of the art AI-4-SE, section 9.1), "
     "not yet externally validated: say so."),
    ("New, elevated, transformed", "New: a task that did not exist before agents. Elevated: an existing task that "
     "becomes far more important. Transformed: the same task, done differently."),
    ("Intent specification", "Writing what you want precisely enough for an agent to build it and a test to check "
     "it: requirements, acceptance criteria, constraints."),
    ("Context engineering", "Choosing what the agent reads before it works — project rules (AGENTS.md), the plan, "
     "the relevant files — so it does not guess."),
    ("Agent supervision", "Following what the agent does, stopping it when it drifts, deciding at the risky points."),
    ("Knowledge curation", "Keeping the project's written knowledge (decisions, lessons, rules) correct and up to "
     "date, because the agent relies on it."),
    ("Code review and validation", "Reading every change the agent makes and checking it does what was asked: the "
     "agent writes fast, so more code must be checked."),
    ("Test strategy", "Deciding what to test, at which level (unit, integration, end-to-end) and how much: tests "
     "are the main safety net against agent errors."),
    ("Version control and branching", "Reminder of day 2: git, one branch per task, so any agent change can be "
     "seen and undone."),
    ("Requirements elicitation", "Finding out what the users really need before writing it down — the topic of "
     "10:20."),
    ("Architecture and design", "The main structure of the software; the AI proposes options, the architect "
     "decides."),
    ("Code generation, orchestrated", "Code is written by agents, task by task, inside a plan, instead of typed by "
     "hand."),
    ("Debugging, refactoring, documentation", "Debugging: finding the cause of a bug. Refactoring: improving the "
     "structure of the code without changing what it does. Documentation: explaining the code and its use. The "
     "agent does the first draft of each; the human checks."),
    ("Dependencies and security", "Choosing and checking the external packages the project uses, and its weak "
     "points: agents may propose packages that do not exist or have known flaws."),
    ("CI/CD", "Continuous integration / continuous delivery: at every push, a server builds the project and runs "
     "the tests automatically (CI), then can deliver it (CD). Seen in practice on day 4."),
    ("Source", "April edition, p. 12-15 (four slides), condensed here into one."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(98):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "15 Tasks, Three Fates", tag=t.div, toc_lvl="+1",
                             label="15 tasks: new, elevated, transformed")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — 15 Tasks, Three Fates", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(3, 1fr)", gap="18px", cell_styles=bs.card) as g:
                for name, sub, tasks in COLUMNS:
                    with g.cell():
                        st_write(bs.col, name, tag=t.div)
                        st_write(bs.sub, sub, tag=t.div)
                        st_space("v", "1vh")
                        for task in tasks:
                            st_write(bs.task, "· " + task, tag=t.div)
            st_space("v", "2vh")
            st_write(bs.foot, "The trainer's synthesis of the literature — not yet externally validated.", tag=t.div)
