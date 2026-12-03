"""Slide — CCSET13: how GSE-One measures quality (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Learners run /gse-health in PRACTICE-19, step 6 this slide.'),
    ('Command form',
     'The slide writes /gse-health, the opencode form; the GSE-One documentation writes /gse:health (Claude Code '
     'form). Same command.'),
    ('Command — /gse-health',
     'Reads the project\'s files (backlog, test evidence, review findings, git) and prints a dashboard: one score '
     'from 0 to 10 per dimension, an overall score, and an alert under 7. It does not touch the code; it saves its scores in .gse/status.yaml and docs/health-history.yaml.'),
    ('8 dimensions',
     'requirements coverage, test pass rate, design debt, review findings, complexity budget, traceability, git '
     'hygiene, AI integrity (next entries).'),
    ('Tests passing',
     'test_pass_rate = passing tests ÷ all tests, from the last test campaign of each task. No test at all = 0.'),
    ('Review findings',
     'Starts at 10 and loses points for each finding still open: 1.5 per HIGH, 0.8 per MEDIUM, 0.3 per LOW.'),
    ('Git hygiene',
     'How tidy the repository is: few active branches, no stale branch, no uncommitted change, no merge conflict, '
     'main clean and tagged, no branch left unreviewed.'),
    ('Requirements coverage',
     'Share of the requirements (REQ-) that have at least one piece of code traced to them — not code coverage.'),
    ('Traceability',
     'Share of the tasks whose chain requirement → design → code → test is complete, thanks to the Traces: '
     'trailers and the artefact IDs.'),
    ('The other three',
     'Design debt (design findings of the review), complexity budget (points left in the sprint), AI integrity '
     '(unverified claims, invented libraries, and how often you accept without changing anything).'),
    ('Lightweight mode',
     'One of GSE-One\'s three project modes (Micro, Lightweight, Full): the agent proposes one from the shape of '
     'the project and you confirm it at a Gate. Lightweight = fewer ceremonies, and /gse-health computes only '
     'tests, review findings and git hygiene. CalcApp runs in Full mode (chosen on day 3): all 8 dimensions; the '
     'mini-project will run in Full mode too.'),
    ('Tests leave evidence',
     'Each test run writes a test campaign report (TCP-…) and a test_evidence block on the task: what ran, what '
     'passed, when. The review and the health score read those files, not the agent\'s « all green ».'),
    ('Source',
     'gse-one/src/activities/health.md — Step 1 (the 8 dimensions, Lightweight = 3 of 8), Step 2 (overall '
     'score); gse-one-spec.md §6.3 (canonical test run).'),
]


def build():
    gse_solution(
        zoom=99,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Measuring quality",
        label="GSE-One solution — health",
        problem="The agent says \"done\"; nothing says how healthy the project is.",
        solution=[
            ((CMD, "/gse-health"), " scores the project on up to 8 dimensions: tests passing, "
             "review findings, git hygiene, requirements coverage, traceability…"),
            "In Lightweight mode it keeps 3 of them: tests, review findings, git hygiene.",
            "Tests leave evidence; the review reads the results of your tools, not the agent's word.",
        ],
        foot="Now: exercise « Measure Your CalcApp ».",
        notes=_NOTES,
    )
