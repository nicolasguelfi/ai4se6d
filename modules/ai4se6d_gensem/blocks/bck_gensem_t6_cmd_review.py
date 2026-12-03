"""Slide — /gse-review: multi-perspective review with devil's advocate (checked against gse-one/src/activities/review.md
and gse-one-spec.md P16, §6.1, §6.5, v0.93.5; NG, 2026-12-01: terms explained, notes complete)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_cell = s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_acc = s.project.containers.cell_accent_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_act = s.project.containers.cell_active_bg + s.project.containers.cell_pad_md + s.center_txt


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t6crv_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t6crv_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t6crv_acc")
    highlight = Style.create(s.Large + s.bold + s.project.colors.highlight + s.center_txt, "t6crv_hl")
bs = BlockStyles

_AGENTS = [
    ("\U0001f50d", "requirements-analyst", "Every requirement covered?"),
    ("\U0001f3d7\ufe0f", "architect", "Does it fit the design?"),
    ("\U0001f4dd", "code-reviewer", "Clean, readable code?"),
    ("\U0001f6e1\ufe0f", "security-auditor", "Security holes, secrets?"),
    ("\U0001f9ea", "test-strategist", "Useful tests? An old test broken?"),
    ("\U0001f464", "ux-advocate", "Easy to use? (apps with screens)"),
    ("\U0001f608", "devil-advocate", "Challenges the agent's own work"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. Learners run /gse-review in part 2 of the exercise "
     "« Test Strategy, Production, Review », at 11:00 after the break, read the 3 most severe findings, then refuse "
     "at least one with a written reason."),
    ("Command — /gse-review", "Reviews everything the sprint changed — requirements, design, code, tests, docs — "
     "from 7 points of view, and writes the findings in docs/sprints/sprint-NN/review.md. It reviews only the "
     "sprint's changes: the difference between the sprint branch and the task branch (git diff), not the whole "
     "project. Tests must have run first, otherwise it stops and asks."),
    ("7 reviewers = 7 sub-agents", "Each point of view is a separate helper agent with its own fresh context, "
     "read only and change no file: the first 6 reviewers are launched together (ux-advocate only for apps with a "
     "UI); GSE-One waits for their reports, merges them into review.md, then runs the devil's advocate in a fresh "
     "context."),
    ("requirements-analyst", "Is each change linked to a requirement (REQ-…)? Which requirement has no test? Any "
     "change nobody asked for (scope creep)? Are the acceptance criteria met?"),
    ("architect", "Does the code follow the design decisions (DES-…) and keep the modules well separated?"),
    ("code-reviewer", "Naming, structure, duplication, error handling, performance, comments."),
    ("security-auditor", "Input checks, access rights, secrets written in the code (passwords, API keys), "
     "vulnerable libraries, injections (SQL, XSS = a script injected into a web page)."),
    ("test-strategist", "Are the written tests meaningful (real assertions, edge cases, no test that always "
     "passes)? Then it runs the whole suite: a test that passed last sprint and fails now is a REGRESSION, "
     "severity HIGH."),
    ("ux-advocate", "UX = user experience: accessibility, screens that adapt to the window size, a consistent "
     "flow, clear error messages. Runs only for projects with a user interface — CalcApp has one."),
    ("devil-advocate", "Runs after the others, in a fresh context so it does not inherit the agent's own "
     "justifications. It hunts hallucinations (does this library or function really exist?), challenges "
     "assumptions, asks whether you were only told what you wanted to hear, tests edge cases, checks for outdated "
     "knowledge. Its findings carry the tag AI-INTEGRITY. This is GSE-One principle P16, « adversarial "
     "self-review »."),
    ("Findings — RVW-…, HIGH / MEDIUM / LOW", "Each finding gets an id (RVW-001…) and a severity. A task with a HIGH "
     "or MEDIUM finding goes to status « fixing »: /gse-fix must deal with it before /gse-deliver; LOW findings "
     "are kept but do not block. You may refuse a finding — with a reason."),
    ("Health", "The project health score (/gse-health, 0 to 10) is recomputed after the review."),
    ("Source", "gse-one/src/activities/review.md (Steps 0-6); GSE-One spec P16 (devil's advocate), §6.1 "
     "(cross-sprint regression), §6.5 (test implementation review); v0.93.5."),
]


def build():
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(78):
                    st_write(bs.heading, "/gse-review \u2014 Challenge Everything", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — /gse-review — Challenge Everything", entries=_NOTES,
                                 position="left", width="60vw")

        with st_zoom(85):
            with st_grid(cols="repeat(4, 1fr)", gap="12px") as g:  # 4 + 3 cards: seven in one row wrapped every word (2026-11-28)
                for i, (icon, agent, focus) in enumerate(_AGENTS):
                    cell_style = _cell_act if agent == "devil-advocate" else (_cell_acc if i % 2 == 0 else _cell)
                    with g.cell():
                        with st_block(cell_style):
                            st_write(bs.body, f"{icon} ", (bs.keyword, agent))
                            st_write(bs.body, focus)

            st_space("v", "2vh")
            st_write(bs.highlight, "The agent reviews its own work \u2014 and challenges its own assumptions.")
