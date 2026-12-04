"""Slide — Welcome of day 5: refresh the kit, reopen the mini-project, /gse-resume (edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Resume styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "resume_project_body")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "resume_project_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "resume_project_foot")
bs = BlockStyles

_START = (
    "~/ai4se/ai4se-kit/tutor update     # in the tutor window\n"
    "PROJECT=~/ai4se/miniproject        # your project's folder\n"
    'cd "$PROJECT"\n'
    "opencode\n"
    "/gse-resume                        # in opencode"
)

_NOTES = [
    ("Trainer action", "Learners do it — on their machine, 10 min (09:35): the five lines, then they read what "
     "/gse-resume says. Walk around: everyone should see their own mini-project in Full mode, not CalcApp."),
    ("Command — ~/ai4se/ai4se-kit/tutor update", "Downloads the latest version of the course kit (sheets, tutor "
     "pages), as at the start of every half-day. Run it in the tutor window (the terminal that shows the tutor), "
     "not in opencode."),
    ("Command — PROJECT=~/ai4se/miniproject", "Stores the folder of the learner's mini-project in a shell variable "
     "named PROJECT (no spaces around =). miniproject is the folder created in PRACTICE-21 (the card) and made a repository in PRACTICE-22; a learner whose project is in another "
     "folder writes that folder instead. The next lines then use \"$PROJECT\" and stay identical for everyone."),
    ("Command — cd \"$PROJECT\"", "Goes into that folder. The quotes keep the path in one piece if it contains "
     "spaces."),
    ("Command — opencode", "Starts the coding agent in this folder: it reads this project's AGENTS.md and .gse/ "
     "folder, not CalcApp's."),
    ("Command — /gse-resume", "Typed in opencode. Reloads the checkpoint saved by /gse-pause yesterday evening, "
     "checks the branches and worktrees, and says where the work stopped and what to do next. It changes nothing "
     "in the code."),
    ("Command — ~/ai4se/ai4se-kit/tutor add \"$PROJECT\"", "Only for a project outside ~/ai4se, and only once: "
     "adds its folder to the list the tutor window may read, so the tutor can help on it. Run it in the same "
     "terminal right after the PROJECT= line, before opencode."),
    ("Full mode", "The complete GSE-One cycle chosen yesterday for the mini-project, as on CalcApp: plan, "
     "requirements, design if needed, tests, production, review, fix if needed, delivery, capitalisation "
     "(previous slides)."),
    ("Card validated", "The project card written on day 4 in docs/project.md (the user, the problem, 2 to 4 "
     "requirements, what is out of scope), marked « green » by the trainer: the next step is the plan."),
    ("Source", "GSE-One spec §3.1 (/gse:resume, /gse:pause); ai4se-kit tutor (update, add)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Back to Your Project", tag=t.div, toc_lvl="+1",
                             label="Welcome — resume the mini-project")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Back to Your Project", entries=_NOTES,
                                     position="left", width="60vw")
            st_write(bs.body, "Yesterday you framed it and started it in Full mode. Pick it up where you stopped.",
                     tag=t.div)
            with st_zoom(130):
                st_code(s.none, code=_START, language="bash", line_numbers=False)
            st_write(bs.body, "Project outside ", (bs.cmd, "~/ai4se"), "? Once: ",
                     (bs.cmd, '~/ai4se/ai4se-kit/tutor add "$PROJECT"'),
                     ", right after the PROJECT= line — so your tutor window can read it.", tag=t.div)
            st_write(bs.foot, "/gse-resume should say: Full mode, card validated, next step the plan.", tag=t.div)
