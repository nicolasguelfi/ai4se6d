"""Slide — A plan is a contract: a vague plan versus a good one, and what the agent watches during the sprint
(April p. 90-91, 99-100; checked against gse-one-spec.md §3.5, P10 and §14 note on PLAN; NG, j34e « plan=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# Grid design (NG, 2026-12-02): two empty 5% margins; one colour per column — blue = the aspect, red = the vague
# plan, green = the contract — header fill stronger, cell fill alternating by row, light text in the column's colour.
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "blue"), ("231, 76, 60", "#E74C3C", "#FFC9C2", "red"),
          ("39, 174, 96", "#27AE60", "#BFF0D2", "green")]


def _fill(rgb, hexa, alpha, border, key):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 14px; "
              "padding: 1vh 0.9vw; box-sizing: border-box; hyphens: none;", f"plan_fill_{key}")
        + s.container.layouts.vertical_center_layout + s.center_txt, f"plan_fill_{key}_c")


class BlockStyles:
    """Plan contract styles: a three-colour grid between two 5% margins."""
    heading = s.project.titles.heading
    hdr_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    row_cells = [[s.none] + [_fill(rgb, hexa, a, 2, f"r{i}_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
                 for i, a in enumerate((0.14, 0.26))]
    hdr = [Style.create(s.project.titles.table_header + s.center_txt + Style(f"color: {light};", f"plan_hfg_{k}"),
                        f"plan_hdr_{k}") for _, _, light, k in _TONES]
    txt = [Style.create(s.project.titles.table_cell + s.center_txt + Style(f"color: {light}; hyphens: none;",
                                                                             f"plan_tfg_{k}"), f"plan_txt_{k}")
           for _, _, light, k in _TONES]
    aspect = Style.create(s.project.titles.table_label + s.center_txt + Style("color: #CFE6FF;", "plan_aspect_fg"),
                          "plan_aspect")
    watch_cells = [s.none, _fill("243, 156, 18", "#F39C12", 0.45, 3, "watch_h"),
                   _fill("243, 156, 18", "#F39C12", 0.2, 2, "watch_t"), s.none]
    watch_lbl = Style.create(s.project.titles.table_header + s.center_txt + Style("color: #FFE2B0;", "plan_wl_fg"),
                             "plan_watch_lbl")
    watch = Style.create(s.project.titles.table_cell + s.center_txt + Style("color: #FFE2B0;", "plan_w_fg"),
                         "plan_watch")
bs = BlockStyles

_COLS = "5% 20% 35% 35% 5%"
_ROWS = [
    ("The plan", "« Make it work, fix the bugs, add tests »", "2 or 3 tasks, each linked to a requirement and a test"),
    ("Order and cost", "No order, no cost", "An order and a cost in points; the rest in the backlog"),
    ("Checking", "No files, no way to check", "Each task checked by its test"),
    ("The agent", "Wanders", "Follows the contract"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type yet. Before planning, /gse-go has already listed what "
     "exists (/gse-collect) and what is missing (/gse-assess). At the plan Gate the learners apply the grid: a task "
     "they cannot check is a vague task."),
    ("Linked to a requirement and a test", "Traceability: each task points to the requirement (REQ-…) it implements "
     "and to the test that checks it, so « done » can be verified, not just declared."),
    ("Their cost in points", "Complexity points: what a task adds in code complexity, agent work and human review "
     "(indicatively 1 point ≈ one focused hour of you + the agent)."),
    ("The rest in the backlog", "The backlog is the list of all tasks; what does not fit this sprint stays in its "
     "pool for a later sprint — nothing is lost."),
    ("The budget", "Each task costs complexity points. When planning, an overloaded sprint gives a Gate (continue, "
     "reduce, defer, discuss); during production the agent warns at 80% and asks at 100%."),
    ("Warning at 80%, Gate at 100%", "At 80% of the budget a soft guardrail: a warning, work goes on. At 100% a Gate: "
     "the agent stops and asks you whether to go over, cut or defer."),
    ("The scope drifts", "Scope = what the sprint promised to deliver. It drifts when tasks are added or grow along "
     "the way; the agent tells you (Inform), it does not block."),
    ("The living plan", "The agent re-reads the plan at every step and tells you (Inform) about budget pressure, "
     "scope drift or a velocity risk (velocity = complexity points actually consumed per sprint, against the estimate); it does not block."),
    ("Command — /gse-plan", "Moves tasks from the backlog pool into the sprint and writes .gse/plan.yaml (order, "
     "budget, sprint branch); called again during the sprint, it adjusts and reorders."),
    ("Source", "GSE-One spec §3.5 (collect, assess, plan), P10 (complexity budget), §14 note on PLAN; April edition "
     "p. 90-91, 99-100."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(115):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "A Plan Is a Contract", tag=t.div, toc_lvl="+1",
                             label="The plan as a contract")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — A Plan Is a Contract", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(88):  # content, tuned by measure (bottom <= 1000 px)
            with st_grid(cols=_COLS, gap="0.6vw", cell_styles=bs.hdr_cells) as g:
                for i, head in enumerate(("", "Vague plan", "A contract")):
                    if i == 0:
                        with g.cell():
                            pass
                    with g.cell():
                        st_write(bs.hdr[i], head or "Aspect", tag=t.div)
                with g.cell():
                    pass
            st_space("v", "1.2vh")
            cells = [c for i in range(len(_ROWS)) for c in bs.row_cells[i % 2]]
            with st_grid(cols=_COLS, gap="1.2vh 0.6vw", cell_styles=cells) as g:
                for aspect, vague, contract in _ROWS:
                    with g.cell():
                        pass
                    with g.cell():
                        st_write(bs.aspect, aspect, tag=t.div)
                    with g.cell():
                        st_write(bs.txt[1], vague, tag=t.div)
                    with g.cell():
                        st_write(bs.txt[2], contract, tag=t.div)
                    with g.cell():
                        pass
            st_space("v", "2vh")
            with st_grid(cols="5% 20% calc(70% + 0.6vw) 5%", gap="0.6vw", cell_styles=bs.watch_cells) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(bs.watch_lbl, "During the sprint", tag=t.div)
                with g.cell():
                    st_write(bs.watch, "The agent watches the budget (warning at 80%, Gate at 100%) and tells you "
                             "when the scope drifts.", tag=t.div)
                with g.cell():
                    pass
