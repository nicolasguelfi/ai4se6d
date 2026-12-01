"""Slide — Mini-project rules (decision P17, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Rules styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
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
    ('8-10 complexity points',
     'GSE-One sizes work in complexity points: one point combines the code complexity added, the AI generation effort '
     'and your review effort; as a rough guide, 1 point ≈ 1 hour of AI work plus your review. /gse-plan checks the '
     'sprint against its budget (10 by default).'),
    ('Lightweight mode',
     'The shorter GSE-One cycle for a simple project: plan → requirements → production → delivery, no review, fix or '
     'capitalisation step.'),
    ('Multi-service infrastructure',
     'Several programs that must run together (e.g. a web front-end, an API server, a database server, a message '
     'queue). Too much to deploy and debug in a day and a half: keep one app.'),
    ('Deployable technology · Dockerfile',
     'A technology that can run on a server, since day 5 is about deployment. Otherwise, bring your own Dockerfile: '
     'the recipe file that tells Docker how to build an image of your app (base system, dependencies, start command).'),
    ('Private repository',
     'On GitHub a private repository is visible only to the people you invite (here, also the trainer). Never put '
     'client or employer code in a public one.'),
    ('Demo on day 6',
     'Five to seven minutes: the problem, the product, one moment where GSE-One changed something (a Gate, a test '
     'that caught a bug, a finding), and one lesson learned.'),
    ('Command — /gse-go --adopt',
     'Starts GSE-One on a project that already exists: it collects what is there instead of starting from an empty folder.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(119):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Rules", tag=t.div, toc_lvl="+1", label="Mini-project rules")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — The Rules', entries=_NOTES,
                                     position="left", width="50vw")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "Judged on the process, not on the size")
                with l.item(): st_write(bs.body, "A first sprint of 8-10 complexity points, in Lightweight mode")
                with l.item(): st_write(bs.body, "No multi-service infrastructure: one app")
                with l.item(): st_write(bs.body, "A deployable technology, or your own Dockerfile")
                with l.item(): st_write(bs.body, "An existing project? One small change, with ", (bs.cmd, "/gse-go --adopt"))
                with l.item(): st_write(bs.body, "Private repository allowed: no client code on a public one")
            st_write(bs.foot, "Demo on day 6: problem, product, one GSE-One moment, one lesson — 5 to 7 minutes.", tag=t.div)
