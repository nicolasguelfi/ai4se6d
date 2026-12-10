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
    label = s.project.titles.label
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Build log", "while the image is built", "an install, test or compile step that failed — day 4's continuous "
     "integration (CI) again"),
    ("Runtime log", "while the container runs", "crashes, errors, the requests it received"),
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
     "a line per request received. In the course, read it with /gse-deploy --logs."),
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
            row_grid("18% 26% 52%", header=[(bs.hdr, "Log"), (bs.hdr, "Written"), (bs.hdr, "Tells you")],
                     rows=[[(bs.lbl, name), (bs.txt, when), (bs.txt, what)] for name, when, what in ROWS])
            st_space("v", "4vh")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered, item_gap="4vh") as l:
                with l.item(): st_write(bs.body, "The app writes to its standard output; the platform collects it")
                with l.item(): st_write(bs.body, "Read for the first error, not the last line")
                with l.item(): st_write(bs.body, (bs.label, "Health check"), ": an address the platform calls "
                                        "to know the container is alive")
                with l.item(): st_write(bs.body, (bs.label, "Healthy ≠ the right version"), ": compare the commit "
                                        "that is live with the one you pushed")
            st_write(bs.source, cite("wiggins-twelvefactor2011"), tag=t.div)
