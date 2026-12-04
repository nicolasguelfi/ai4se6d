"""Slide — end of PRACTICE-16, Your Test Strategy (NG, planche j34t « decoupe=A », 2026-12-02).
NG, 2026-12-04 (via ss2-ul-gse): visible pointer to the kit's test-strategy input document (fuel-alert exercise)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from try_it import practice_end


class BlockStyles:
    """Layout and styles come from the shared component; one centred line and a code block for the document."""
    doc = Style.create(s.project.titles.body + s.center_txt, "p16end_doc")
    link = Style.create(s.project.titles.caption + s.center_txt, "p16end_link")
bs = BlockStyles

_DOC = "~/ai4se/ai4se-kit/syllabus/test-pyramid-fuel-alert.md"
_URL = "https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/test-pyramid-fuel-alert.md"


def _doc():
    st_write(bs.doc, "Check the test strategy input document here:", tag=t.div)
    with st_zoom(150):  # readable in the room
        st_code(s.none, code=_DOC, language="bash", line_numbers=False)
    st_write(bs.link, "Online (click to open it on GitHub):", tag=t.div, link=_URL)
    with st_zoom(125):  # the whole address on one line
        st_code(s.none, code=_URL, language="bash", line_numbers=False)


def build():
    practice_end(16, 'Your Test Strategy', 'GSE-One proposed the test strategy of your sprint; you questioned it and decided.',
                 next_line='Next: how GSE-One produces a task, then you produce yours.', extra=_doc, zoom=110)  # tuned by measure (bottom <= 1000 px)
