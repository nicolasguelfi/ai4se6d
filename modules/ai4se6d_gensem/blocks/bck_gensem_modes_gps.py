"""Slide — Three modes (Micro, Lightweight, Full), and /gse-go as a GPS versus the commands as a map (April p. 69,
70 and 220; checked against gse-one-spec.md §13.2 mode matrix; NG, j34e « lifecycle=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Modes styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "modes_th")
    lbl = s.project.titles.table_label
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "modes_txt")
    gps = Style.create(s.project.titles.body + s.center_txt, "modes_gps")
    key = Style.create(s.project.titles.body + s.bold + s.project.colors.accent, "modes_key")
bs = BlockStyles

_COLS = "22% 26% 26% 26%"
ROWS = [
    ("For", "A trivial script", "A small project", "A complex project"),
    ("Lifecycle", "produce → deliver", "plan → reqs → produce → deliver", "the whole lifecycle"),
    ("Git", "Direct commits", "One branch per task", "One worktree per task"),
    ("Review, capitalisation", "No", "No (a short integrity pass at delivery)", "Yes"),
    ("In this course", "—", "—", "CalcApp (days 3-4) and your mini-project (days 5-6)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. In the first exercise the learners choose Full at the "
     "mode Gate; their mini-project also runs in Full, chosen at the same Gate even if /gse-go proposes Lightweight. /gse-go is the GPS; this week they also use the "
     "commands one by one, to see each phase. The message: the ceremony scales with the project."),
    ("Mode", "How much of the method GSE-One applies. /gse-go recommends one from structural signals of the project "
     "(dependencies, data storage, several components, existing tests, automatic builds), not from its size in "
     "files; you confirm or override it at a Gate, and you can move up a mode later."),
    ("Micro", "For a trivial project: no package manifest, no git history, at most 2 source files. Only produce and "
     "deliver, commits straight on main, a single state file."),
    ("Lightweight", "For a simple project: few dependencies, one component, no stored data, no automatic build. Plan, "
     "requirements, produce, deliver; no design, preview, review or capitalisation."),
    ("Full", "For a complex project: stored data, several components, automatic builds, many dependencies — or "
     "existing tests with more than 3 dependencies. The whole lifecycle, with the complexity budget and the health "
     "score on 8 dimensions."),
    ("Branch, worktree", "A branch = a separate line of commits (day 2). A worktree = a separate folder on disk where "
     "one branch is checked out, so two tasks never touch the same files; GSE-One puts them in .worktrees/."),
    ("A short integrity pass at delivery", "Lightweight has no review, so at delivery the agent runs a minimal "
     "devil's-advocate check of its own work: do the libraries and functions it used really exist, are the versions "
     "right, are critical claims verified."),
    ("Review, capitalisation", "Review = /gse-review, several reviewers plus a devil's advocate. Capitalisation = "
     "/gse-compound, the lessons of the sprint written down. Both only in Full."),
    ("Command — /gse-go", "The GPS: it reads where the project is and proposes the next step. The individual "
     "commands (/gse-plan, /gse-reqs…) are the map: you choose the step yourself."),
    ("Source", "GSE-One spec §13.2 (Full / Lightweight / Micro matrix: lifecycle, git strategy, review and compound "
     "only in Full, minimal integrity pass at Lightweight delivery; complexity-to-mode mapping); April edition p. 69, "
     "70, 220."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(85):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Three Modes, a GPS and a Map", tag=t.div, toc_lvl="+1",
                             label="Modes, GPS or map")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Three Modes, a GPS and a Map", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            row_grid(_COLS, header=[(bs.hdr, h) for h in ("", "Micro", "Lightweight", "Full")],
                     rows=[[(bs.lbl, row[0])] + [(bs.txt, cell) for cell in row[1:]] for row in ROWS])
            st_space("v", "3vh")
            st_write(bs.gps, (bs.key, "/gse-go"), " = the GPS: it proposes the next step.   ",
                     (bs.key, "The commands"), " = the map: you choose.", tag=t.div)
