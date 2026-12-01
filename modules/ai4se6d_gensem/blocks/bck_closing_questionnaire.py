"""Slide — PLACEHOLDER: final questionnaire, link given in class (open point: DLH questionnaire, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Questionnaire styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "questionnaire_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "questionnaire_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — in the room, 15 minutes: give the link (written on the board or in the "
     "chat), wait until everyone has submitted before the certificates. Do not comment on the answers."),
    ("Final questionnaire", "The training organiser's evaluation form: answers on content, pace and trainers. The "
     "link is given in class (it is not in the slides)."),
    ("GitHub issue", "A message opened on the GitHub page of a repository (tab « Issues ») to report a problem or "
     "suggest a change; everyone can read and answer it."),
    ("nicolasguelfi/gensem · label ai4se-ed2", "The public repository of GSE-One (github.com/nicolasguelfi/gensem). "
     "The label ai4se-ed2 (AI4SE, edition 2) groups the remarks of this course so they feed the next edition."),
]


def build():
    with st_block(s.project.containers.page_fill_center):
        with st_zoom(72):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Final Questionnaire", tag=t.div, toc_lvl="1", label="Final questionnaire")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Final Questionnaire", entries=_NOTES,
                                     position="left", width="60vw")
            with st_block(s.project.containers.callout):
                st_write(bs.body, "Link given in class.", tag=t.div)
            st_write(bs.body, "15 minutes, in the room. It is the main way this course improves.", tag=t.div)
            st_write(bs.foot, "Anything else: a GitHub issue on nicolasguelfi/gensem, label ai4se-ed2.", tag=t.div)
