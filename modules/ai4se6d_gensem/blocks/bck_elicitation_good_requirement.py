"""Slide — What a good requirement is (ISO/IEC/IEEE 29148 characteristics) (CCSET10, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from row_grid import row_grid


class BlockStyles:
    """Good requirement styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "good_req_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "good_req_tl")
    bad = Style.create(s.project.titles.table_cell + s.project.colors.critical, "good_req_bad")
    good = Style.create(s.project.titles.table_cell + s.project.colors.success, "good_req_good")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

ROWS = [
    ("Unambiguous", "The list loads quickly", "The list of 1,000 expenses shows in under 200 ms"),
    ("Verifiable", "The app is easy to use", "A new user adds an expense in under 30 s, unaided"),
    ("Singular", "Add and edit expenses", "Add an expense · Edit an expense"),
    ("Necessary", "Export to 12 formats", "Export to CSV (the accountant asked for it)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. For each row, ask the room: how would you test the weak "
     "version? Nobody can — that is why the better version exists."),
    ("ISO/IEC/IEEE 29148", "The international standard for requirements engineering (2018 edition), published "
     "jointly by three standards bodies: ISO (International Organization for Standardization), IEC (International "
     "Electrotechnical Commission) and IEEE (Institute of Electrical and Electronics Engineers). It lists nine "
     "characteristics of a good requirement; the slide shows four, the footer names the other five."),
    ("Unambiguous", "The sentence has one reading only. « Quickly » means different things to different people; "
     "« 1,000 expenses in under 200 ms » does not."),
    ("ms", "Millisecond, a thousandth of a second: 200 ms is a fifth of a second."),
    ("Verifiable", "A test or a measure can answer yes or no. « Easy to use » cannot be checked; « a new user adds "
     "an expense in under 30 s, unaided » can, by watching a few new users."),
    ("Singular", "One requirement states one thing. « Add and edit » is two requirements: they can be built, "
     "tested and changed separately."),
    ("Necessary", "Someone needs it and can say why. An unneeded requirement costs building, testing and "
     "maintenance for nothing — the 12 export formats nobody asked for."),
    ("CSV", "Comma-Separated Values: a plain-text table that every spreadsheet opens."),
    ("The other five", "Appropriate: the level of detail fits. Complete: nothing is missing to understand it. "
     "Feasible: it can be built within the cost, time and technical limits. Correct: it says what the stakeholder "
     "really needs. Conforming: it follows the project's agreed template and style."),
    ("Source", "ISO/IEC/IEEE 29148:2018, Requirements engineering — characteristics of individual requirements."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(103):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "A Good Requirement", tag=t.div, toc_lvl="+1", label="Characteristics of a good requirement")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — A Good Requirement", entries=_NOTES,
                                     position="left", width="60vw")
            row_grid("22% 36% 38%", header=[(bs.hdr, "Characteristic"), (bs.hdr, "✗ Weak"), (bs.hdr, "✓ Better")],
                     rows=[[(bs.lbl, name), (bs.bad, weak), (bs.good, better)] for name, weak, better in ROWS])
            st_write(bs.source, "Also: appropriate, complete, feasible, correct, conforming — ",
                     cite("iso29148-2018"), tag=t.div)
