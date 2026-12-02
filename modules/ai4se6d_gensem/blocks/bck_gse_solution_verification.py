"""Slide — CCSET12: how GSE-One handles verification and validation (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. A concept slide closing the morning; learners apply it "
     "tomorrow morning in E14 (/gse-tests, /gse-produce, /gse-review)."),
    ("« By the same agent »", "The problem, without a method: the coding agent writes the code, then writes tests "
     "that read that code — so the tests confirm what it built, mistakes included, not what was asked. GSE-One does "
     "not solve this by giving the tests to another agent: in /gse-produce the same sub-agent still writes the "
     "acceptance test and then the code of a task. It solves it by order and by freezing, see the next notes."),
    ("The oracle", "The acceptance test is written from the requirement's Given / When / Then criterion — fixed in "
     "/gse-reqs and accepted by you at a Gate — and run red before the code: the agent cannot copy its own bug into "
     "the expected result."),
    ("The test is frozen", "The failing test is committed first, alone. The /gse-produce skill then tells the agent "
     "to check with git that the test has not changed before committing the code; if it thinks the test itself is "
     "wrong, it must stop and ask you at a Gate (fix the test, keep it, discuss). It is an instruction, not a lock — "
     "but the test and the code are in two separate commits, so any later change to the test shows in the history."),
    ("Where a second pair of eyes comes in", "Three times: (1) /gse-tests has its test specifications checked by the "
     "test-strategist sub-agent; (2) /gse-review runs each reviewer (code reviewer, security auditor, test "
     "strategist…) as a separate sub-agent with a fresh context — it did not write the code; (3) the devil's "
     "advocate also runs in a fresh context, if possible with a different model than the one that produced the "
     "work."),
    ("Agent, skill, sub-agent", "The coding agent is opencode, the program you talk to. A skill is a set of "
     "instructions it loads into its own context: each /gse-… command is a skill. A sub-agent is a separate session "
     "the coding agent starts with its own instructions and a fresh context, without the conversation history; it "
     "works on its own and returns a report. GSE-One starts one sub-agent per task in /gse-produce, one after the "
     "other, and several sub-agents at once in /gse-review."),
    ("Command — /gse-tests", "The test activity. It first writes a test strategy from the requirements and the "
     "design — which levels (unit, integration, end-to-end), what each test checks — saved in test-strategy.md; it "
     "can then set up the test tools, write the tests, run them and collect the evidence."),
    ("Validation and verification tests", "Validation tests trace to a requirement (REQ-) and check the user's need; "
     "verification tests trace to the design and check that it is built right."),
    ("Command — /gse-produce", "The production activity: the agent codes the planned tasks, each in its own branch. "
     "In acceptance-test-first mode (often called ATDD, acceptance-test-driven development) each code task starts "
     "with its acceptance test, shown to you in plain language, run and seen failing (red) before the code."),
    ("Evidence", "Each test run is recorded with its results for the task it covers. At delivery, a must-have "
     "requirement with no test covering it blocks the delivery; you can only override it with a written reason, "
     "and it is then listed as a known limit."),
    ("Command — /gse-review", "The review activity: several specialised reviewer roles (code reviewer, security "
     "auditor, test strategist, a devil's advocate that challenges the agent's own claims…) read the work."),
    ("HIGH / MEDIUM / LOW", "The severity of each review finding. A task with HIGH or MEDIUM findings goes to "
     "/gse-fix before delivery (or you accept the risk explicitly, with a recorded reason); LOW findings are "
     "recorded and do not block."),
    ("Static side", "Reminder: static = checking by reading, without running the code."),
    ("Source", "GSE-One specification: /gse-tests, /gse-produce (acceptance test first), /gse-deliver (test "
     "evidence), /gse-review (review layering, severities)."),
]


def build():
    gse_solution(
        zoom=78,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Verification and validation",
        label="GSE-One solution — verification and validation",
        problem="Tests written after the code, by the same agent, check what was built — not what was asked.",
        solution=[
            ((CMD, "/gse-tests"), " derives a test strategy from the requirements first: "
             "verification and validation, level by level."),
            "Validation tests trace to the requirements, verification tests to the design.",
            ((CMD, "/gse-produce"), " writes each code task's acceptance test first and runs it red: "
             "the requirement, not the code, decides what is checked."),
            "Test runs leave evidence; delivery is blocked while a requirement's tests have not passed.",
            ((CMD, "/gse-review"), " is the static side: several reviewers, findings ranked HIGH / MEDIUM / LOW."),
        ],
        foot="Tomorrow morning: exercise « Test Strategy, Production, Review ».",
        notes=_NOTES,
    )
