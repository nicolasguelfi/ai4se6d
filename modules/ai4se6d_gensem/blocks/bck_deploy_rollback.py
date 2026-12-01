"""Slide — When it breaks: roll back to the last version that worked (CCSET16, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Rollback styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
    lesson = Style.create(s.project.titles.body + s.bold + s.center_txt, "deploy_rollback_lesson")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: plan the way back before you go live; "
     "restore the service first, look for the cause after."),
    ("Roll back", "Put the previous, working version back in production, as it was. The opposite of « fixing "
     "forward » (writing and deploying a fix in a hurry while users wait)."),
    ("Roll back first, debug after", "Users get a working service back in minutes; you then look for the cause "
     "calmly, on your machine."),
    ("Tagged releases", "Each deployed version has a git tag (e.g. v1.0, v1.1): you know exactly what to redeploy."),
    ("The previous image", "Images are frozen: if the last one is kept, going back is starting it again — no "
     "rebuild, no surprise."),
    ("One change per deployment", "When a deployment holds a single change and it breaks, you know which change "
     "broke it."),
    ("Data is the hard part", "If the new version changed the database (a new column, converted values — a "
     "migration), the old version may no longer read it. Database changes need their own way back."),
    ("Measured by teams", "Two of the four key measures of delivery performance in Forsgren, Humble & Kim (2018): "
     "the change failure rate (the share of deployments that cause a failure in production) and the time to "
     "restore service (how long until users have a working service again). The research behind them is known as "
     "DORA (DevOps Research and Assessment)."),
    ("Source", "Humble & Farley, Continuous Delivery (2010) — rollback; Forsgren, Humble & Kim, Accelerate (2018) — "
     "the four key metrics."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "When It Breaks: Roll Back", tag=t.div, toc_lvl="+1", label="Rollback")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — When It Breaks: Roll Back", entries=_NOTES,
                                     position="left", width="60vw")
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, (bs.label, "Roll back first, debug after"), ": redeploy the last "
                                        "version that worked")
                with l.item(): st_write(bs.body, "Only possible if you kept it: tagged releases, the previous image, "
                                        "one change per deployment")
                with l.item(): st_write(bs.body, "Data is the hard part: a changed database does not go back by itself")
                with l.item(): st_write(bs.body, "Measured by teams: how often a change fails, how long it takes "
                                        "to restore the service")
            with st_block(s.project.containers.callout):
                st_write(bs.lesson, "A deployment you cannot undo is a bet.", tag=t.div)
            st_write(bs.source, cite("humble-farley-cd2010"), " · ", cite("forsgren-accelerate2018"), tag=t.div)
