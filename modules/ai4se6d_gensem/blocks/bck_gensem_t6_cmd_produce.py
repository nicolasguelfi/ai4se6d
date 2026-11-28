"""Slide — /gse:produce: create code in isolated worktrees."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_cell = s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md + s.center_txt
_cell_acc = s.project.containers.cell_accent_bg + s.project.containers.cell_pad_md + s.center_txt


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t6cp_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t6cp_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t6cp_acc")
bs = BlockStyles


def build():
    st_marker("/gse:produce")
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(106):
                    st_write(bs.heading, "/gse:produce \u2014 Build It Right", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(
                    title="/gse:produce \u2014 Isolated Production",
                    entries=[
                        ('Trainer action', 'Read and comment — nothing to type yet. Learners run /gse-produce in E14, step 3: point at the acceptance test committed red (gse(…/test)) before the code.'),
                        ("Step 2", "Git Setup — create a feature branch + worktree for the task. All work is isolated from main and other tasks."),
                        ("Step 3", "Execute the task in the isolated worktree. For a code task with acceptance criteria (testing.strategy auto/atdd): the acceptance test first, run and seen failing, committed gse(…/test); then the code until it passes, committed gse(…/feat). Unit tests come with the code."),
                        ("Step 4", "Run the test suite after production (canonical test run). Results attached as evidence (screenshots, coverage) + campaign report in docs/sprints/sprint-NN/test-reports/."),
                        ("Complexity tracking", "New dependencies detected during production are logged, their complexity cost checked against the sprint budget (P10)."),
                        ("Guardrails", "If the sprint goes over budget: Soft warning at 80%, Gate at 100%. The agent never silently exceeds the budget."),
                    ],
                    position="left", width="50vw",
                )

        with st_zoom(106):
            with st_grid(cols="1fr 1fr 1fr", gap="12px") as g:
                with g.cell():
                    with st_block(_cell_acc):
                        st_write(bs.keyword + s.center_txt, "\U0001f333 Branch + Worktree")
                        st_space("v", 0.5)
                        st_write(bs.body, "Isolated from main")
                        st_write(bs.body, "One branch per task")
                with g.cell():
                    with st_block(_cell):
                        st_write(bs.keyword + s.center_txt, "\u2699\ufe0f Code + Commit")
                        st_space("v", 0.5)
                        st_write(bs.body, "Execute production plan")
                        st_write(bs.body, "Track dependencies")
                with g.cell():
                    with st_block(_cell_acc):
                        st_write(bs.keyword + s.center_txt, "\U0001f9ea Tests + Evidence")
                        st_space("v", 0.5)
                        st_write(bs.body, "Auto-run test suite")
                        st_write(bs.body, "Save TCP-NNN report")

            st_space("v", "2vh")
            st_write(bs.accent, "Every task in its own worktree \u2014 parallel work without interference.")
