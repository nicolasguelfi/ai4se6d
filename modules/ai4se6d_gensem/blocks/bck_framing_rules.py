"""Slide — Mini-project rules (decision P17, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Rules styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    num = Style.create(s.project.titles.table_label + s.center_txt, "rules_num")
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "rules_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "rules_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "rules_foot")
bs = BlockStyles


_NOTES = [
    ('Trainer action',
     'Read and comment — nothing to type. Read the rules once; learners check their card against them in the '
     'exercise « Your Project Card », step 4.'),
    ('Judged on the process',
     'What counts is the method followed — plan, requirements, tests, delivery, all visible in the .gse/ folder that '
     'the trainer reads — not the number of features.'),
    ('About 3 complexity points per sprint',
     'GSE-One sizes work in complexity points: one point combines the code complexity added, the AI generation effort '
     'and your review effort; as a rough guide, 1 point ≈ 1 hour of AI work plus your review. /gse-plan checks the '
     'sprint against its budget. Short sprints of about 3 points (one to two hours) give several deliveries and '
     'several rounds of the trainer\'s advice before day 6, 11:30.'),
    ('Full mode',
     'The complete GSE-One cycle, the one used on CalcApp: plan, requirements, design if needed, tests, production, '
     'review, fix if needed, delivery, capitalisation. /gse-go proposes Lightweight (a shorter cycle) for a small '
     'project; in this course you choose Full at that Gate. A short sprint may deliver only some artefacts.'),
    ('Multi-service infrastructure',
     'Several programs that must run together (e.g. a web front-end, an API server, a database server, a message '
     'queue). Too much to deploy and debug in a day and a half: keep one app.'),
    ('Two course stacks',
     'Every mini-project uses one of two stacks, both ready to deploy on the course server (NG, 2026-12-09, as in '
     'the previous edition): TypeScript — Vite + React pages and a small Node server with its API, SQLite in /data; '
     'Python — FastAPI with its pages and API, SQLite in /data. Each comes as a starter with its Dockerfile (the '
     'recipe Docker uses to build the image), so the learner needs no deployment skill.'),
    ('Public repository',
     'The course server deploys from GitHub and cannot read a private repository, so the mini-project is public '
     '(gh repo create miniproject --public). Client or employer code: never in a public repository; keep it private, '
     'do not deploy it, and give the demo on the laptop. Server rules: syllabus/deploy-target.md.'),
    ('Demo on day 6',
     'Five to seven minutes: the problem, the product, one moment where GSE-One changed something (a Gate, a test '
     'that caught a bug, a finding), and one lesson learned.'),
    ('Command — /gse-go --adopt',
     'Starts GSE-One on a project that already exists: it collects what is there instead of starting from an empty folder.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(86):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Rules", tag=t.div, toc_lvl="+1", label="Mini-project rules")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — The Rules', entries=_NOTES,
                                     position="left", width="50vw")
            st_space("v", "1vh")
            rows = [
                ("Process", ["Judged on the process, not on the size"]),
                ("Size", ["Short sprints of about 3 complexity points, in Full mode"]),
                ("One app", ["No multi-service infrastructure: one app"]),
                ("Technology", ["One of the two course stacks: TypeScript (Vite + React + Node) or Python (FastAPI), with SQLite"]),
                ("Existing project", ["An existing project? One small change, with ", (bs.cmd, "/gse-go --adopt")]),
                ("Repository", ["Public, so the course server can deploy it; client or confidential code: not deployed, shown on your laptop"]),
            ]
            row_grid("6% 24% 70%", rows=[[(bs.num, str(i)), (bs.title, title), (bs.body, *desc)]
                                         for i, (title, desc) in enumerate(rows, 1)])
            st_space("v", "1vh")
            st_write(bs.foot, "Demo on day 6: problem, product, one GSE-One moment, then your review — about 11 minutes.", tag=t.div)
