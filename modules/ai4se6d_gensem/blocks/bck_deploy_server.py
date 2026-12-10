"""Slide — The server and the address: port, domain, HTTPS, a deployment platform (CCSET16, edition 2).

Coolify facts from gensem src/activities/deploy.md (Phase 4: self-hosted platform with the Traefik reverse
proxy; Phase 5: Let's Encrypt certificates; Phase 6: build, health check).
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Server styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "deploy_server_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "deploy_server_cmd")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "deploy_server_foot")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: a server, a port, a name and a certificate; "
     "a deployment platform does most of the chores, your part is the last box."),
    ("Server", "A computer in a data centre, rented by the month, always on and connected. The course uses one "
     "shared server for all learners."),
    ("Port", "A number that tells which program of a machine receives a network request: one machine, many programs, "
     "one port each. Web browsers use 443 for HTTPS; your container listens on 3000 (TypeScript stack) or 8000 "
     "(Python stack)."),
    ("Routes the address to it (reverse proxy)", "One program on the server receives every web request on port 443 "
     "and forwards it to the right container according to the domain name asked for. It is called a reverse proxy; "
     "Coolify uses one named Traefik."),
    ("Domain", "The readable name of the address (calcapp-v07 followed by the course domain, for example). A DNS "
     "(Domain Name System) record links the name to the server's numeric IP address."),
    ("HTTPS and certificate", "HTTPS is HTTP, the web's protocol, encrypted. The certificate proves to the browser that "
     "the server really owns the name; without it, the browser shows a warning. Coolify gets one for free, "
     "automatically, from Let's Encrypt."),
    ("Deployment platform", "Software installed on the server that does the deployment chores listed on the slide. "
     "Examples: Coolify (self-hosted, the one the course and GSE-One use), Heroku or Render (rented services)."),
    ("Coolify", "An open-source deployment platform installed on the course server. It fetches the repository from "
     "GitHub, builds the image with the Dockerfile, runs the container, sets the domain and the certificate, and "
     "checks the app answers. Learners never see its dashboard: /gse-deploy talks to it."),
    ("Configuration kept out of the code", "Values that change from one place to another (port, addresses, keys) are "
     "read from the environment, not written in the code — next slide."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Server and the Address", tag=t.div, toc_lvl="+1",
                             label="Server, port, domain")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Server and the Address", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(80):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            rows = [
                ("Server", ["A machine that runs your containers day and night — not your laptop"]),
                ("Port", ["Your container listens on one (TypeScript: ", (bs.cmd, "3000"), ", Python: ",
                          (bs.cmd, "8000"), "); the server routes the address to it"]),
                ("Domain and HTTPS", ["A name that points to the server, a certificate so the browser trusts it"]),
                ("Deployment platform", ["Does the chores — fetches your repository, builds the image, runs the "
                                         "container, routes the domain, restarts it when it crashes (the course "
                                         "uses Coolify)"]),
            ]
            row_grid("26% 74%", rows=[[(bs.title, title), (bs.body, *desc)] for title, desc in rows])
            st_space("v", "2vh")
            with st_block(s.project.containers.callout):
                st_write(bs.body, "Your part: a Dockerfile that builds, an app that listens on the expected port, "
                         "and a configuration kept out of the code.", tag=t.div)
            st_write(bs.foot, "The course set-up comes after the GSE-One slide.", tag=t.div)
