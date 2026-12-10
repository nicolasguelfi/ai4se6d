"""Slide — From code to a service: build, image, container, address (CCSET16, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Code-to-service styles."""
    heading = s.project.titles.heading
    step = Style.create(s.project.titles.table_label + s.center_txt, "code_service_step")
    what = Style.create(s.project.titles.table_cell + s.center_txt, "code_service_what")
    body = s.project.titles.body
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

STEPS = [
    ("Code", "your repository, at a tag"),
    ("Build", "install, test, compile"),
    ("Image", "all it needs to run, frozen"),
    ("Container", "the image, running on a server"),
    ("Address", "a domain name and HTTPS (secure web)"),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Walk the five boxes from left to right. The message: a "
     "service is code that runs without you, and every step from your repository to the address must be "
     "repeatable."),
    ("Service", "The application running for its users: on a server, day and night, at an address, restarted when it "
     "crashes — nobody has to launch it by hand."),
    ("Tag", "A git name fixed on one commit (e.g. v1.0, seen on day 4 with the delivery): it says exactly which "
     "version of the code is deployed, and lets you come back to it."),
    ("Build", "The automatic steps that turn source code into something that runs: install the dependencies, run the "
     "tests, compile. TypeScript stack: npm ci, npm run test:run, npm run build; Python stack: uv sync, pytest (no "
     "compilation)."),
    ("Image", "A frozen package of everything the app needs to run — a minimal operating system, the runtime, the "
     "built app. Built once, it never changes; next slide."),
    ("Container", "One running copy of an image on a server, isolated from the other apps of that server. Several "
     "containers can run from the same image."),
    ("Domain name and HTTPS", "The domain is the readable name of the address (e.g. calcapp.example.org). HTTPS "
     "(HyperText Transfer Protocol Secure) is the encrypted version of HTTP, the web's protocol: the padlock in the "
     "browser, needed for the browser to trust the site."),
    ("« It works on my machine »", "The classic excuse: the code ran on the developer's laptop, with its versions, "
     "its files and its settings, but fails elsewhere. An image removes the difference."),
    ("Build once, deploy the same image", "The tested image is the one that runs in production: nothing is rebuilt "
     "between the test and the server, so nothing can change on the way."),
    ("Every step is a script", "A command file run by a machine, not a list of steps someone remembers: the same "
     "result each time, by anyone."),
    ("Source", "Humble & Farley, Continuous Delivery (2010): the deployment pipeline, build once and deploy the same "
     "artefact everywhere."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(100):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "From Code to a Service", tag=t.div, toc_lvl="+1",
                             label="From code to a service")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — From Code to a Service", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="repeat(5, 1fr)", gap="10px", cell_styles=s.project.containers.table_normal_cell) as g:
                for i, (step, what) in enumerate(STEPS):
                    with g.cell():
                        st_write(bs.step, step + ("  →" if i < len(STEPS) - 1 else ""), tag=t.div)
                        st_write(bs.what, what, tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "\"It works on my machine\" is not a service: another machine, other "
                                        "versions, and nobody there to restart it")
                with l.item(): st_write(bs.body, "Build once, deploy the same image everywhere: what you tested is what runs")
                with l.item(): st_write(bs.body, "Every step is a script, not a memory: the same result each time")
            st_write(bs.source, cite("humble-farley-cd2010"), tag=t.div)
