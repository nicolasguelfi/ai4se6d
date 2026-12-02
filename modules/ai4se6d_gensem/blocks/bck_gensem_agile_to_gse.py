"""Slide — From agile to GSE-One: the same notions, adapted to one person and an agent (April p. 60,
bck_gensem_t2_agile_bridge; checked against gse-one-spec.md §1.2 adaptation table; NG, j34e « agile=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Agile bridge styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "agile_th")
    lbl = s.project.titles.table_label
    txt = s.project.titles.table_cell
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "agile_foot")
bs = BlockStyles


ROWS = [
    ("Sprint", "Time-boxed (2 weeks)", "Bounded by a complexity budget (points), no fixed duration"),
    ("Story points", "Effort estimate", "Complexity points: about one hour of you + the agent per point"),
    ("User story", "As a …, I want …", "REQ-… with Given / When / Then acceptance criteria"),
    ("Definition of done", "One quality checklist for every sprint; each story adds its acceptance criteria",
     "The same guardrails every sprint (no delivery without requirements, tests and review); each REQ adds its "
     "Given / When / Then"),
    ("Retrospective", "The team reflects", "/gse-compound: project, method, your skills"),
    ("Scrum master", "A facilitator", "The agent guides the process; you are the product owner"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Most learners know Scrum: use their words. Then /gse-plan "
     "(next slides): a sprint of 2 or 3 tasks, the rest in the backlog. The message: nothing new to learn, the same "
     "ideas adapted to one person and an agent."),
    ("Scrum", "The most widespread agile method: a team works in sprints, with a product owner who sets the "
     "priorities and a Scrum master who runs the process."),
    ("Sprint", "In Scrum, a fixed period (often 2 weeks) that ends with a working increment. In GSE-One the sprint "
     "ends when its budget of complexity points is used or its tasks are delivered — a solo developer with an agent "
     "has no fixed rhythm."),
    ("Story points, complexity points", "Story points: the team's relative estimate of a task's effort. Complexity "
     "points: what a task adds in code complexity, agent work and human review; indicatively 1 point ≈ one focused "
     "hour of you + the agent. A new dependency costs 1-2 points, an architecture change 3-5."),
    ("User story, REQ-…", "User story: « As a [actor], I want [a function], so that [a reason] », the sentence of a functional "
     "requirement. GSE-One writes it as a requirement REQ-001… (Actor, function, Rationale) whose acceptance criteria (Given / When / Then) are directly the specification of a test."),
    ("Definition of done, guardrails", "In Scrum the definition of done is the team's quality standard: the same "
     "for every increment of every sprint (Scrum Guide 2020), strengthened over time; what is specific to each story "
     "is its acceptance criteria, and to each sprint its Sprint Goal. GSE-One has the same two levels: generic = the "
     "guardrails, identical every sprint (no production without a requirement with testable criteria, no production "
     "without a test strategy in Full, no delivery with an undecided finding), tuned only in .gse/config.yaml; "
     "specific = the Given / When / Then of each REQ, which gives each task its acceptance test."),
    ("Retrospective, /gse-compound", "Retrospective: the end-of-sprint meeting on how to work better. /gse-compound "
     "writes the lessons on three axes: the project, the method itself, and your skills."),
    ("Scrum master, product owner", "The agent plays the facilitator (it guides the process and proposes the next "
     "step); you are the product owner: you decide what is built and in what order."),
    ("Backlog", "The single list of all tasks (TASK-…): the pool of what is not planned yet, and the current sprint."),
    ("Source", "GSE-One spec §1.2 « How GSE-One adapts agile for solo AI-assisted development » (complexity-boxed "
     "sprint, complexity points, test-driven requirements, lifecycle guardrails, /gse-compound, the agent as "
     "facilitator), P10 and §8.1 (1 point ≈ 1 pair-session hour, indicative; point costs), §1.5 (backlog); April "
     "edition p. 60."),
]

_COLS = "20% 25% 55%"

def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(78):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From Agile to GSE-One", tag=t.div, toc_lvl="+1",
                             label="From agile to GSE-One")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From Agile to GSE-One", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, header=[(bs.hdr, head) for head in ("Notion", "In Scrum", "In GSE-One")],
                     rows=[[(bs.lbl, notion), (bs.txt, scrum), (bs.txt, gse)] for notion, scrum, gse in ROWS])
            st_space("v", "2vh")
            st_write(bs.foot, "Same agile ideas, adapted to one person working with an agent.", tag=t.div)
