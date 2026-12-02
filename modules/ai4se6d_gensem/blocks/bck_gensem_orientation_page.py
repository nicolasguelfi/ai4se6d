"""Slide — Open your orientation page (kit syllabus/orientation.md): "Where am I?" and "When the agent drifts"
(P12, edition 2). Moved from the day-3 morning theory into the first GSE-One practice session, just before the
sheet; no printing (NG, 2026-12-01: « on a l'impression ici que tu demandes d'imprimer une page ? »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_ask_opencode, st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Orientation page styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    item = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "orientation_cmd")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "orientation_card")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "orientation_foot")
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "orientation_th")
    step = Style.create(s.project.titles.body + s.bold + s.center_txt, "orientation_step")
    url = Style.create(s.project.titles.caption + s.text.fonts.font_monospace + s.project.colors.accent + s.center_txt
                       + Style("white-space: nowrap;", "orientation_nowrap"), "orientation_url")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Learners do it — 1 minute, just before the sheet. Each learner opens the page in a browser "
     "tab (or asks the tutor window to show it) and keeps it open until day 6. Walk through « Where am I? » in "
     "one minute; « When the agent drifts » is for the moments when the agent goes off track. Nothing is printed."),
    ("Why now", "The learners are about to type /gse-go for the first time: the left part tells them where they "
     "are in the lifecycle, the right part what to do when the agent goes off track."),
    ("Activities, from plan to capitalisation", "The GSE-One lifecycle of a sprint (a short iteration of work): "
     "plan, requirements, design, tests, production, review, fix, delivery, then capitalisation — the lessons "
     "written down for the next sprint."),
    ("Command — /gse-status", "Shows where the project stands: current sprint, current activity, what is written, "
     "what waits for review, the health score, the open branches. Changes nothing: safe to type whenever you are "
     "lost."),
    ("Full mode for both", "Full mode: the whole lifecycle with design, review and capitalisation — CalcApp, then "
     "the mini-project in short sprints. Lightweight mode (plan, requirements, production, delivery) exists for small "
     "projects; in this course we keep one cycle."),
    ("One command form in opencode", "In opencode every GSE-One command is typed /gse-… (for example /gse-go). Other "
     "agents use another form (/gse:go); ignore it in this course."),
    ("Agent drifts", "The agent goes beyond what was asked, loops on the same error, or changes things you did not "
     "plan. Stop it before it goes further."),
    ("Stop and discuss: ask why", "Interrupt the agent (Esc in opencode) and ask it to explain what it is doing "
     "and why, before letting it continue."),
    ("Refuse the change", "At a Gate choose another option or Discuss; outside a Gate say no and explain what you "
     "want instead. Every merge is a Gate: nothing reaches main without your validation."),
    ("Command — /gse-pause, then /gse-resume", "/gse-pause commits the work in progress and saves a checkpoint "
     "(sprint state, pending tasks, decisions). /gse-resume reloads it, checks the branches and tells you where the "
     "work stopped — use the pair to restart a session cleanly."),
    ("Safety tag gse-backup/…", "Before a risky operation (a merge, deleting a branch) GSE-One sets a git tag named "
     "gse-backup/ followed by the sprint and the operation; it is kept 30 days. To go back to it, ask the agent "
     "or the trainer."),
    ("Where it lives", "In the kit: ~/ai4se/ai4se-kit/syllabus/orientation.md, also on GitHub at "
     "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/orientation.md (the address on the slide). The "
     "tutor window can show it too: it reads the kit."),
    ("Source", "GSE-One spec §3.1 (status, pause, resume), §10.6 (safety tags), §13.2 (modes)."),
]


_URL = "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/orientation.md"

# What the page holds, side by side (NG, 2026-12-02: the action first, under the title; content in a grid)
_ROWS = [
    ("The activities, in order, from plan to capitalisation", "1 · Stop and discuss: ask why"),
    (("Lost? ", (bs.cmd, "/gse-status")), ("2 · ", (bs.cmd, "/gse-status"), ": where are we?")),
    ("A sprint ends after delivery, then capitalisation", "3 · Refuse the change"),
    ("CalcApp and your mini-project in Full mode", ("4 · ", (bs.cmd, "/gse-pause"), ", then ", (bs.cmd, "/gse-resume"))),
    (("One command form in opencode: ", (bs.cmd, "/gse-…")), ("5 · Go back to a safety tag ", (bs.cmd, "gse-backup/…"))),
    ("", "6 · Call the trainer"),
]


def _cell(content):
    parts = content if isinstance(content, tuple) else (content,)
    return (bs.item, *parts)


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(72):  # one line
                st_write(bs.heading, "Phase 6 — Open Your Orientation Page", tag=t.div, toc_lvl="+1",
                         label="Phase 6 — Open your orientation page")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — Phase 6 — Open Your Orientation Page", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(90):  # content, tuned by measure (bottom <= 1000 px)
            st_write(bs.step+"zoom:0.7;", "Open this address in your browser, and keep the tab open until day 6:", tag=t.div)
            st_write(bs.url, _URL, tag=t.div, link=_URL)
            st_ask_opencode("Show me the orientation page of the course kit.", zoom=90, agent="tutor window")
            st_space("v", "2vh")
            row_grid("48% 48%", header=[(bs.hdr, "Where am I?"), (bs.hdr, "When the agent drifts")],
                     rows=[[_cell(left), _cell(right)] for left, right in _ROWS])
