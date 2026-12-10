"""Slide — Logs: build log, runtime log, health check; healthy is not the right version (CCSET16, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Logs styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "deploy_logs_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "deploy_logs_tl")
    txt = s.project.titles.table_cell
    body = s.project.titles.body
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "deploy_logs_cmd")
    label = s.project.titles.label
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

# (log, written, tells you, in the course) — the last column: what a learner can open (NG, 2026-12-10;
# GSE-One deploy.md « --logs Option »: learners have no Coolify dashboard, the build log is the trainer's)
ROWS = [
    ("Build log", "while the image is built", "an install, test or compile step that failed — day 4's continuous "
     "integration (CI) again",
     ["Your tests on your machine: ", (bs.cmd, "npm run test:run"), " or ", (bs.cmd, "uv run pytest"),
      ". The full log: your trainer"]),
    ("Runtime log", "while the container runs", "crashes, errors, the requests it received",
     ["In opencode: ", (bs.cmd, "/gse-deploy --logs")]),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: when a deployment fails, the answer is in a "
     "log; and an app that answers is not proof that your last version is live."),
    ("Log", "The text a program writes, line by line, while it works: start-up messages, errors, requests received. "
     "It is what really happened, as opposed to what you think happened."),
    ("Build log", "Written while the server builds the image: each Dockerfile step and its output. A failed test or "
     "install shows here; the container never starts."),
    ("Continuous integration (CI)", "Reminder of day 4: a server runs the build and the tests on every push (GitHub "
     "Actions). The build log of a deployment reads like a CI run."),
    ("Runtime log", "Written while the container runs: everything the app prints, its errors and stack traces, and "
     "a line per request received. In the course, read it with /gse-deploy --logs (--lines 300 for more)."),
    ("In the course — build log", "Learners have no Coolify dashboard: only the trainer sees the build log. A failed "
     "build leaves no runtime log (/gse-deploy --logs says no container is running). The usual cause is a test that "
     "fails in stage 1 of the Dockerfile: the learner runs the same tests on the laptop (TypeScript: npm run "
     "test:run; Python: uv run pytest). Otherwise, open the build log in Coolify and read it with the learner."),
    ("In the course — runtime log", "/gse-deploy --logs needs a course token with Coolify's read:sensitive "
     "permission (or root); without it every learner gets a 403. Check it once on a test deployment before the "
     "course."),
    ("Standard output", "The default text output of a program — what console.log or print writes. The app does not "
     "manage log files; the platform collects this output (Twelve-Factor, factor XI Logs)."),
    ("The first error, not the last line", "One error often causes many others after it; the last line is usually "
     "a consequence. Scroll up to the first error message."),
    ("Health check", "An address of the app (often the home page or /health) that the platform calls regularly: an "
     "answer means alive; no answer means the container is restarted or reported unhealthy."),
    ("Healthy ≠ the right version", "A healthy app may still run the previous version (cache, a failed redeploy "
     "rolled back silently). /gse-deploy compares the live version with the commit you pushed."),
    ("Source", "Wiggins, The Twelve-Factor App (2011), factor XI Logs — logs as event streams; GSE-One spec, "
     "/gse-deploy (live-version check)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(90):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Logs: What Really Happened", tag=t.div, toc_lvl="+1",
                             label="Logs and health")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Logs: What Really Happened", entries=_NOTES,
                                     position="left", width="60vw")
            with st_zoom(72):  # tuned by measure (bottom <= 1000 px): the table gained « In the course »
                row_grid("14% 18% 32% 32%", header=[(bs.hdr, "Log"), (bs.hdr, "Written"), (bs.hdr, "Tells you"),
                                                     (bs.hdr, "In the course")],
                         rows=[[(bs.lbl, name), (bs.txt, when), (bs.txt, what), (bs.txt, *where)]
                               for name, when, what, where in ROWS])
            st_space("v", "4vh")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered, item_gap="4vh") as l:
                with l.item(): st_write(bs.body, "The app writes to its standard output; the platform collects it")
                with l.item(): st_write(bs.body, "Read for the first error, not the last line")
                with l.item(): st_write(bs.body, (bs.label, "Health check"), ": an address the platform calls "
                                        "to know the container is alive")
                with l.item(): st_write(bs.body, (bs.label, "Healthy ≠ the right version"), ": compare the commit "
                                        "that is live with the one you pushed")
            st_write(bs.source, cite("wiggins-twelvefactor2011"), tag=t.div)
