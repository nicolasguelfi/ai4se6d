"""Slide — CCSET14: how GSE-One delivers and capitalises (concept only, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — concept only, nothing to type. Learners run these commands in the exercise « Full Cycle and '
     'Continuity », which starts right after (13:30). The message: GSE-One turns delivery and lessons into steps that '
     'cannot be skipped by accident.'),
    ('Finding',
     'A problem found by the review of the sprint (/gse-review): a defect, a missing test, a risk. Each finding has a '
     'severity: HIGH, MEDIUM or LOW.'),
    ('Command — /gse-fix',
     'Fixes the review findings you decide to fix, on their own branch. Regression test first: it first writes an '
     'automated test that reproduces the defect and fails, then fixes the code until the test passes; the test stays '
     'in the suite so the defect cannot come back unnoticed.'),
    ('Command — /gse-deliver',
     'Brings the sprint into main (the previous slides): the merge strategy is chosen at a Gate, then a version tag '
     '(v0.2) and release notes for the sprint (docs/sprints/sprint-NN/release.md).'),
    ('Gate',
     'A decision the agent does not take alone: it shows the options and their consequences, then waits for you.'),
    ('Delivery stops on purpose',
     "/gse-deliver waits for the learner's decision on an open HIGH finding or an untested requirement (a « must » "
     "requirement with no test): expected, not a bug. The learner fixes it, or accepts it as a known limit — the "
     "decision is recorded (DEC-) and listed in the release notes."),
    ('Command — /gse-compound',
     'At the end of the sprint, writes the lessons on three axes — the project, the method (GSE-One itself), your '
     'competencies — in docs/sprints/sprint-NN/compound.md. The next slide details them.'),
    ('Command — /gse-pause · /gse-resume',
     '/gse-pause commits the work in progress and saves a checkpoint (where you are, what is next); /gse-resume, in '
     'a later session, reloads it and tells you where you were. Useful because the agent forgets everything when '
     'opencode is closed.'),
    ('Command — /gse-backlog',
     'Shows and manages the backlog, the list of work kept for later: an idea that comes up during the sprint goes '
     'there instead of into the code.'),
    ('Source',
     'gse-one/src/activities/fix.md, deliver.md (Steps 1, 4, 6), compound.md, pause.md, resume.md, backlog.md.'),
]


def build():
    gse_solution(
        zoom=84,  # tuned by measure: bottom <= 1000 px at 1920x1080
        cycle="Delivery, maintenance, capitalisation",
        label="GSE-One solution — delivery and learning",
        problem="Delivery is rushed, nobody knows what was shipped, and the lessons vanish with the session.",
        solution=[
            ((CMD, "/gse-fix"), " fixes the findings you keep, each on its branch, regression test first."),
            ((CMD, "/gse-deliver"), ": the merge strategy is a Gate; a version tag, release notes; "
             "no delivery over an open HIGH finding or untested requirement without your decision."),
            ((CMD, "/gse-compound"), " captures lessons on three axes: the project, the method, your competencies."),
            ((CMD, "/gse-pause"), " and ", (CMD, "/gse-resume"), " keep the thread between sessions; ",
             (CMD, "/gse-backlog"), " keeps ideas for later."),
        ],
        foot="Now: exercise « Full Cycle and Continuity ».",
        notes=_NOTES,
    )
