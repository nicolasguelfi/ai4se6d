"""Slide — After the course: the trainer clears the course server (last slide of day 6; NG via ss2-ul-gse,
2026-12-03: « the slides must contain everything: learner AND trainer actions »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Cleanup styles: one blue trainer box between two 5% margins."""
    heading = s.project.titles.heading
    cells = [s.none, Style.create(
        Style("background-color: rgba(122, 184, 245, 0.18); border: 3px solid #7AB8F5; border-radius: 14px; "
              "padding: 2vh 1.5vw; box-sizing: border-box; hyphens: none;", "cleanup_box")
        + s.container.layouts.vertical_center_layout, "cleanup_box_c"), s.none]
    hdr = Style.create(s.project.titles.table_header + s.center_txt + Style("color: #CFE6FF;", "cleanup_hfg"),
                       "cleanup_hdr")
    txt = Style.create(s.project.titles.table_cell + Style("color: #CFE6FF; hyphens: none;", "cleanup_tfg"),
                       "cleanup_txt")
    cmd = Style.create(s.text.fonts.font_monospace + s.bold + Style("color: #FFFFFF;", "cleanup_cmd_fg"),
                       "cleanup_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "cleanup_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Trainer only — after the learners have left: the course token can change every app on the "
     "server, so it must not outlive the course."),
    ("Command — /gse-deploy --training-reap", "Instructor role: lists every app of the course on the server and "
     "deletes the ones the trainer confirms (confirm all)."),
    ("The data folders", "/srv/ai4se-data/<DEPLOY_USER>, one per learner, created by ~/ai4se/ai4se-kit/tutor data; "
     "delete them on the server once the apps are gone."),
    ("The course token", "Revoke it in the course Coolify (Keys & Tokens): every copy of .env.training stops working."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(110):  # title on one line, its own zoom
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "After the Course: Clear the Server", tag=t.div, toc_lvl="+1",
                             label="After the course: clear the server")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — After the Course", entries=_NOTES,
                                     position="left", width="50vw")
        with st_zoom(100):  # content, tuned by measure (bottom <= 1000 px)
            st_space("v", "3vh")
            with st_grid(cols="5% 90% 5%", cell_styles=bs.cells) as g:
                with g.cell():
                    pass
                with g.cell():
                    st_write(bs.hdr, "Trainer, once the learners have left", tag=t.div)
                    with st_list(l_style=bs.txt, li_style=bs.txt, list_type=lt.ordered) as lst:
                        with lst.item():
                            st_write(bs.txt, "Delete every course app: ", (bs.cmd, "/gse-deploy --training-reap"),
                                     ", then confirm all.")
                        with lst.item():
                            st_write(bs.txt, "Delete the learners' data folders on the server: ",
                                     (bs.cmd, "/srv/ai4se-data/"), ".")
                        with lst.item():
                            st_write(bs.txt, "Revoke the course token in Coolify (Keys & Tokens).")
                with g.cell():
                    pass
            st_space("v", "3vh")
            st_write(bs.foot, "The learners keep their repositories on GitHub; only the server is cleared.", tag=t.div)
