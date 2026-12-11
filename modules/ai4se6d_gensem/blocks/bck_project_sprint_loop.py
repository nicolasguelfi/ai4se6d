"""Slide — The mini-project sprint in Full mode, the same cycle as CalcApp, in short sprints (NG, 2026-12-01: « si nous
leur faisons pratiquer le cycle de vie complet sur la petite application, alors c'est beaucoup plus simple de ne pas
changer… les sprints doivent rester petits et peuvent ne couvrir que certains artefacts »).

Spec gensem §13.2 (Full mode: DESIGN / PREVIEW conditional, REVIEW and COMPOUND), §14 LC02
REQS > DESIGN > PREVIEW > TESTS > PRODUCE > REVIEW > [FIX] > DELIVER ([FIX] only on HIGH or MEDIUM findings);
orchestrator: DESIGN skipped when no task involves an architecture decision, PREVIEW for web or mobile only.
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import info


class BlockStyles:
    """Sprint loop styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.table_label + s.center_txt, "sprint_loop_step")
    cmd = Style.create(s.project.titles.table_cell + s.text.fonts.font_monospace + s.project.colors.accent + s.center_txt,
                       "sprint_loop_cmd")
    body = s.project.titles.body
    label = s.project.titles.label
    inline = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "sprint_loop_inline")
bs = BlockStyles

STEPS = [
    ("Plan", "/gse-plan"), ("Requirements", "/gse-reqs"), ("(Design)", "/gse-design"), ("Tests", "/gse-tests"),
    ("Production", "/gse-produce"), ("Review", "/gse-review"), ("(Fix)", "/gse-fix"), ("Delivery", "/gse-deliver"),
    ("Lessons", "/gse-compound"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: exactly the cycle they ran on CalcApp on "
     "days 3 and 4, now on their own project, in short sprints; the learner drives it alone until day 6, 11:30."),
    ("Full mode", "The complete GSE-One cycle, the one used on CalcApp. For a small project /gse-go usually proposes "
     "Lightweight (a shorter cycle without design, tests, review or capitalisation); in this course the learner "
     "chooses Full at that Gate, to practise the whole cycle once more on their own work."),
    ("Short sprints", "3 complexity points each (budget set once, next slide), one to two hours. A short sprint does not have to produce "
     "everything: the first one may deliver only the plan and the requirements, a later one a single feature with "
     "its tests. Aim at 2 to 3 points if a sprint drags on: the full cycle takes longer than Lightweight."),
    ("Command — /gse-plan", "Opens the sprint: tasks sized in complexity points, ordered, written to the sprint "
     "plan; ends with a Gate where the learner changes or accepts the plan. With --strategic it first shows the "
     "trainer's advice (gse-advisor issues)."),
    ("Command — /gse-reqs", "Elicits the requirements by asking questions; each requirement gets testable acceptance "
     "criteria (Given / When / Then). No task can be produced without a requirement."),
    ("(Design) — /gse-design", "In brackets because it is skipped when no task of the sprint needs an architecture "
     "decision. The preview (/gse-preview, a mock-up before coding) is skipped too unless the project is a web or "
     "mobile application."),
    ("Command — /gse-tests", "Writes the test strategy before the code: which tests check the requirements and the "
     "design. Mandatory in Full mode."),
    ("Command — /gse-produce", "Produces the tasks one by one, each on its own git branch, its acceptance test first."),
    ("Command — /gse-review", "The agent reviews what was produced, from several points of view (code, security, "
     "tests, its own possible mistakes), and lists findings by severity: HIGH, MEDIUM, LOW."),
    ("Short sprints, long reviews", "The full review runs seven agents (six reviewers, then the devil's advocate), "
     "each in a fresh context: with 3-point sprints its cost is almost fixed. --devil-only still challenges the "
     "agent's work, and /gse-deliver accepts it. While a review runs: the learner reads git diff and compares their "
     "own findings, or tests the app against the acceptance criteria."),
    ("(Fix) — /gse-fix", "In brackets because it is inserted only when the review finds HIGH or MEDIUM problems."),
    ("Command — /gse-deliver", "Merges the reviewed tasks into main, tags the version and closes the sprint."),
    ("Command — /gse-compound", "Capitalisation: the sprint's lessons are written down so that the next sprint "
     "starts better."),
    ("Command — /gse-backlog", "Adds an idea to the backlog, the list of work for later, so that it does not enter "
     "this sprint."),
    ("Gate and the 3-question grid", "A Gate is a decision GSE-One asks the user to take. The grid of day 3: Do I "
     "understand what is proposed? What do I lose if it is wrong? Would I have chosen differently?"),
    ("No milestones", "Learners go at different speeds (NG, 2026-12-09): the common points are times, not "
     "steps — day 5, sprints until 16:00, then the day review; day 6, the closure at 15:00 (last delivery, tag "
     "demo, push), then the demo and the final review."),
    ("Source", "GSE-One spec §13.2 (Full mode) and §14 (LC02, [FIX] only on HIGH or MEDIUM findings); the "
     "orchestrator's rules for skipping design and preview."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Sprint, in Full Mode", tag=t.div, toc_lvl="+1",
                             label="The Full sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Sprint, in Full Mode", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(61):  # tuned by measure (bottom <= 1000 px)
                info("how each sprint runs. You start your first sprint on the next slide.")
                for row in (STEPS[:5], STEPS[5:]):
                    with st_grid(cols=f"repeat({len(row)}, 1fr)", gap="10px",
                                 cell_styles=s.project.containers.table_normal_cell) as g:
                        for step, cmd in row:
                            with g.cell():
                                st_write(bs.step, step, tag=t.div)
                                st_write(bs.cmd, cmd, tag=t.div)
                    st_space("v", "1vh")
                with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                    with l.item(): st_write(bs.body, "The same cycle as CalcApp; design and fix only when needed")
                    with l.item(): st_write(bs.body, "Short sprints of 3 points: a sprint may deliver only some "
                                            "artefacts, for example the plan and the requirements")
                    with l.item(): st_write(bs.body, "Every extra idea goes to ", (bs.inline, "/gse-backlog"),
                                            "; the 3-question grid at every Gate; push after each delivery")
                    with l.item(): st_write(bs.body, (bs.label, "Short sprints, long reviews"), ": two sprints out "
                                            "of three, ask only for the devil's advocate review — « For this sprint, "
                                            "run only the devil's advocate review, not the full review. The full review "
                                            "comes back every third sprint. » (", (bs.inline, "/gse-review --devil-only"),
                                            "); every third sprint, the full review (", (bs.inline, "/gse-review"),
                                            "). The agent does not remember this rhythm: count your sprints.")
                    with l.item(): st_write(bs.body, (bs.label, "Your pace"), ": no common step to reach; the day "
                                            "ends with your review, and on day 6 with the closure and your demo")
