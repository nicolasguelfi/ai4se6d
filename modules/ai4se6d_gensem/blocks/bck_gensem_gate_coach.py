"""Slide — Real case: the GSE-One coach flags rubber-stamping at the Gates (decision P13, edition 2).

Source: reference rehearsal of days 1-4 (2026-11-10), day 3. The plan, requirements, design and
preview Gates had all been accepted with the recommended option; the coach (an AI sub-agent that
watches the collaboration) then wrote the message quoted below (verbatim from the session).
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Gate coach styles."""
    heading = s.project.titles.heading
    caption = Style.create(s.project.titles.caption + s.center_txt, "gatecoach_caption")
    quote = Style.create(s.project.titles.body + s.italic, "gatecoach_quote")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "gatecoach_tl")
    txt = s.project.titles.table_cell
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "gatecoach_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "gatecoach_foot")
bs = BlockStyles

QUOTE = ("“Your coach again (medium, dismissible): you've now taken the recommended option "
         "4 times in a row — past the point where it suggests a deliberate challenge. "
         "At the next checkpoint, pick ‘Discuss’ once … One genuine pushback re-calibrates "
         "the loop — it isn't a sign anything was wrong.”")

ROWS = [
    ("Why it matters", "Four Gates passed, no decision taken: the plan, the requirements, the design and the "
                       "preview are the agent's, not yours. A Gate you always accept is not a Gate."),
    ("What to do", "At the next Gate, ask the 3 questions; then choose Discuss, or change one thing "
                   "(split, reorder or remove a task; add a requirement)."),
    ("What it gave", "In the rehearsal: the task for automatic test runs at each push back to the backlog, "
                     "and a measurable non-functional requirement added (1,000 expenses listed in under 200\u00a0ms)."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Read the quote aloud, then the three rows. The message: "
     "accepting every recommendation hands the decisions to the agent; one real « Discuss » or one change per "
     "activity keeps you the decider. Link it to the 3-question grid of this morning."),
    ("The coach", "One of GSE-One's specialised agent roles (a sub-agent = a second AI role the main agent calls). It "
     "watches the collaboration — learning, sprint pace, workflow, quality, engagement — and gives advice; it never "
     "blocks anything. « Medium, dismissible » = the importance of the advice, and you may ignore it."),
    ("Rubber-stamping", "Approving without reading or questioning. GSE-One counts it as passive acceptance: you "
     "choose the agent's recommended option at a Gate, or answer « yes », « ok », « 1 » to a plan, design or set of "
     "requirements without changing or asking anything."),
    ("Discuss", "One of the options at every Gate: instead of choosing, you ask questions or propose something else. "
     "Choosing it resets the counter."),
    ("Symbol — consecutive_acceptances", "The counter in .gse/status.yaml: +1 for each recommended option accepted "
     "as is; back to 0 when you choose Discuss, ask « why? », propose an alternative, modify a proposal or pick a "
     "non-recommended option. The coach speaks at 3 for a beginner, 5 for an intermediate, 8 for an expert profile."),
    ("Measurable non-functional requirement", "A quality of the app with a number you can test: here « 1,000 expenses "
     "listed in under 200 ms » (ms = milliseconds). « The app is fast » is only a wish."),
    ("Automatic test runs at each push", "Continuous integration (CI): a server re-runs the tests at every push. "
     "The agent had planned it; the learner judged it not needed in a short sprint and moved it to the backlog."),
    ("Source", "Reference rehearsal of days 1-4 (2026-11-10), day 3: the coach's message quoted verbatim. GSE-One "
     "spec P16 « User Pushback Encouragement » (passive acceptance counter, thresholds beginner 3 / intermediate 5 / "
     "expert 8), §1.6 (the coach role)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(79):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "When the Coach Says “Discuss Once”", tag=t.div, toc_lvl="+1",
                             label="Real case — the coach and the Gates")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — When the Coach Says “Discuss Once”", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.caption, "Real case — our rehearsal of this afternoon. The coach is a GSE-One sub-agent "
                     "that watches how you and the agent work together.", tag=t.div)
            with st_block(s.project.containers.callout):
                st_write(bs.quote, QUOTE, tag=t.div)
            row_grid("20% 76%", rows=[[(bs.lbl, name), (bs.txt, what)] for name, what in ROWS])
            st_write(bs.foot, "A nudge, not a block. See the counter in ", (bs.cmd, ".gse/status.yaml"), ": ",
                     (bs.cmd, "consecutive_acceptances"), " (for a beginner the coach speaks from 3; "
                     "one real pushback resets it to 0).", tag=t.div)
