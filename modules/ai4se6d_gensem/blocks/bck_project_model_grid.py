"""Slide — The comparison grid of PRACTICE-27 (optional appendix): two models, the same /gse-reqs (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip
from two_ways import info, who


class BlockStyles:
    """Model grid styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "model_grid_th")
    lbl = s.project.titles.table_label
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "model_grid_td")
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "model_grid_lesson")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "model_grid_foot")
bs = BlockStyles

POINTS = [
    "Number of requirements",
    "Testable ones (Given / When / Then)",
    "Non-functional requirement forgotten",
    "Questions it asked you",
    "Cost (tokens, $ spent)",
]

_NOTES = [
    ("Trainer action", "Read and comment — learners copy this grid into their notes and fill it during the exercise "
     "(the sheet before this slide). The message: judge a model on the structure of what it produces — and on its "
     "cost — not on how well it writes."),
    ("Model A (course), model B (backup)", "A is the model the course uses by default; B is the backup model, also "
     "configured in opencode. Same instruction, same answers to its questions: only the model changes."),
    ("openrouter/… names", "The full name of a model in opencode: the provider, then the model maker, then the "
     "model. OpenRouter is a service that gives access to many AI models through one account and one API key; "
     "DeepSeek and MiniMax are the companies that make these two models; « flash » marks the fast, cheaper "
     "versions."),
    ("Command — /models", "Typed in opencode: opens the list of available models; type part of a name to filter, "
     "Enter to pick. The choice applies to the next messages."),
    ("Number of requirements", "How many REQ- entries /gse-reqs wrote. More is not better: count those that matter "
     "for the plan."),
    ("Testable ones (Given / When / Then)", "Requirements whose acceptance criteria can become a test: Given a "
     "situation, When the user does something, Then a visible result. Example: Given an empty list, When I add "
     "« milk », Then the list shows 1 item."),
    ("Non-functional requirement forgotten", "A quality the software must have rather than a function: speed, "
     "security, accessibility… e.g. « the page loads in under 2 seconds ». Which one did this model not ask about?"),
    ("Questions it asked you", "/gse-reqs elicits by asking questions. Better questions uncover what you had not "
     "said; count them, and note the most useful one."),
    ("Tokens", "Reminder of day 1: the word pieces a model reads (tokens in: the prompt and the whole context, "
     "re-sent at each turn of the agent) and writes (tokens out). Each request is billed by its tokens in and out."),
    ("$ spent and the price per model", "opencode's sidebar shows the tokens used and the session's cost in dollars. "
     "OpenRouter prices of 2026-11-22 (day-1 slide « Your Key · Tokens = Cost »), per million tokens in / out: "
     "model A about $0.05 / $0.20, model B about $0.075 / $0.30 — B costs about 1.5 times more for the same tokens. "
     "Each learner's key is capped at $30."),
    ("Compare the structure, not the words", "Two good versions use different words. Compare what is covered, what "
     "is testable and what is missing."),
    ("Source", "Course models (ai4se-kit opencode configuration) and OpenRouter prices checked 2026-11-22, as on the "
     "day-1 slide « Your Key · Tokens = Cost »; /gse-reqs: GSE-One spec."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(64):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Two Models, One Grid", tag=t.div, toc_lvl="+1",
                             label="Two-model comparison grid")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Two Models, One Grid", entries=_NOTES,
                                     position="left", width="60vw")
            info("the grid you fill in the sheet « Compare Two Models ».")
            who("those who compare two models (optional).")
            row_grid("44% 26% 26%", header=[(bs.hdr, "Point of comparison"), (bs.hdr, "Model A (course)"), (bs.hdr, "Model B (backup)")],
                     rows=[[(bs.lbl, point), (bs.txt, "…"), (bs.txt, "…")] for point in POINTS])
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "Compare the structure, not the words.", tag=t.div)
            st_write(bs.foot, "A: openrouter/deepseek/deepseek-v4.1-flash · B: openrouter/minimax/minimax-m3.1-flash "
                     "(switch with /models)", tag=t.div)
