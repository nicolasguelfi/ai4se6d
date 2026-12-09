"""Slide — final questionnaire of the training organiser (DLH): QR code + clickable link (NG, 2026-12-09).

Asset: static/images/questionnaire/questionnaire_qr.png = QR of SURVEY_URL (qrcode, error correction M, decoded back
to the URL with zxing-cpp). A new URL: change SURVEY_URL, then regenerate the image:
uvx --from "qrcode[pil]" python -c "import qrcode; q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,
box_size=16, border=2); q.add_data('<SURVEY_URL>'); q.make(fit=True); q.make_image().save('<QR_IMAGE path>')"
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


SURVEY_URL = "https://www.dlh.lu/survey/start/cd539ce4-dceb-4c86-bc09-2518e38ac650"
QR_IMAGE = "images/questionnaire/questionnaire_qr.png"


class BlockStyles:
    """Questionnaire styles."""
    heading = s.project.titles.heading
    body = Style.create(s.project.titles.body + s.center_txt, "questionnaire_body")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "questionnaire_foot")
    url = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + s.center_txt, "questionnaire_url")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Learners do it — in the room, 15 minutes: they scan the QR code with their phone or click the "
     "link; wait until everyone has submitted before the certificates. Do not comment on the answers."),
    ("Final questionnaire", "The training organiser's (DLH) evaluation form: answers on content, pace and trainers."),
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
            st_write(bs.body, "Scan the QR code with your phone, or click the link:", tag=t.div)
            st_image(uri=QR_IMAGE, width="100%", max_vh=48, align="center", link=SURVEY_URL)
            with st_zoom(170):
                st_write(bs.url, SURVEY_URL, link=SURVEY_URL, tag=t.div)
            st_write(bs.body, "15 minutes, in the room. It is the main way this course improves.", tag=t.div)
            st_write(bs.foot, "Anything else: a GitHub issue on nicolasguelfi/gensem, label ai4se-ed2.", tag=t.div)
