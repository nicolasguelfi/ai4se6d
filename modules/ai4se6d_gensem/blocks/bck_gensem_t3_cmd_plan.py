"""Slide — /gse:plan: sprint planning at any level, any time."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

_pf = s.project.containers.page_fill_top
_hdr_cell = s.project.containers.table_header_cell
_normal_cell = s.project.containers.table_normal_cell


class BlockStyles:
    heading = s.project.titles.slide_title + s.center_txt
    body = Style.create(s.Large + s.center_txt + s.text.wrap.hyphens, "t3cp_body")
    keyword = Style.create(s.Large + s.bold + s.project.colors.primary, "t3cp_kw")
    accent = Style.create(s.Large + s.bold + s.project.colors.accent + s.center_txt, "t3cp_acc")
    table_hdr = s.project.titles.table_header
    table_txt = s.project.titles.table_cell
    table_lbl = s.project.titles.table_label
bs = BlockStyles

_LEVELS = [
    ("Project", "Multi-sprint roadmap", "Gate"),
    ("Sprint", "Tasks + complexity budget", "Gate"),
    ("Task", "Implementation approach", "Inform"),
    ("Micro", "Step ordering within activity", "Auto"),
]


def build():
    st_marker("/gse:plan")
    with st_block(_pf):
        with st_grid(cols="95% 5%", gap="0px", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell():
                with st_zoom(90):
                    st_write(bs.heading, "/gse:plan \u2014 Plan at Every Level", tag=t.div, toc_lvl="+1")
            with h.cell():
                st_hover_tooltip(
                    title="/gse:plan \u2014 Cross-Cutting Planning",
                    entries=[
                        ("Trainer action", "Read and comment — nothing to type yet. Read the 4 levels and the advisor tickets; learners run /gse-plan (or let /gse-go chain to it) in E12, right after this slide."),
                        ("Purpose", "Select items from the backlog pool and promote them to the current sprint. Create new items if needed. Creates the sprint branch at strategic level; assigns branch names to each task at tactical level."),
                        ("4 levels", "Project (roadmap) \u2192 Sprint (budget) \u2192 Task (how) \u2192 Micro (ordering). Each has its own approval tier."),
                        ("Cross-cutting", "Planning is not bound to a single lifecycle phase \u2014 it can be invoked at any abstraction level, at any time (P5)."),
                        ("Living document", "The orchestrator updates .gse/plan.yaml after every activity transition: workflow state, budget consumption, coherence checks. No Markdown parsing \u2014 YAML only."),
                        ("Coherence alerts", "Non-blocking alerts surface when the plan drifts: budget_pressure (>80% consumed), significant_scope_drift (>50% tasks changed), velocity_risk. Inform-tier, never Hard guardrail."),
                        ("Re-planning", "Auto-triggered when: task exceeds 2x estimate, new dependency found, assumption invalidated, budget at risk (>80%), or user changes priorities."),
                        ("Advisor tickets (v0.93.4)", "The trainer, as an external advisor, leaves advice as GitHub issues labelled gse-advisor on the learner's repository and never writes in it. Once per sprint, /gse:plan --strategic (step 0.4) groups them in one question: accept into the sprint, keep in the pool, or decline with a reason. The decision is recorded (DEC-) and posted back on the issue; declined ones are closed."),
                        ("Planning debt", "If planning is skipped ('just do it'), the agent records planning debt \u2014 reviewed during /gse:compound."),
                    ],
                    position="left", width="50vw",
                )

        with st_zoom(90):
            with st_grid(cols="30% 40% 30%", gap="8px", cell_styles=_hdr_cell) as g:
                with g.cell():
                    st_write(bs.table_hdr, "Level")
                with g.cell():
                    st_write(bs.table_hdr, "Scope")
                with g.cell():
                    st_write(bs.table_hdr, "Approval")

            for level, scope, approval in _LEVELS:
                with st_grid(cols="30% 40% 30%", gap="8px", cell_styles=_normal_cell) as g:
                    with g.cell():
                        st_write(bs.table_lbl, level)
                    with g.cell():
                        st_write(bs.table_txt, scope)
                    with g.cell():
                        st_write(bs.table_txt, approval)

            st_space("v", "2vh")
            st_write(bs.accent, "Sprint plan = filtered view of the backlog + live workflow state \u2014 not a separate document.")
            st_space("v", "1.5vh")
            st_write(
                bs.body, (bs.keyword, "Advisor tickets: "),
                "once per sprint, the trainer's ", (bs.keyword, "gse-advisor"),
                " issues \u2014 accept, keep in the pool, or decline with a reason.",
            )
