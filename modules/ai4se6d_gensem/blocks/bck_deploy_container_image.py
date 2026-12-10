"""Slide — Image and container; a Dockerfile (CalcApp's, simplified) (CCSET16, edition 2)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Image and container styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
    caption = Style.create(s.project.titles.caption + s.center_txt, "container_caption")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_DOCKERFILE = (
    "# stage 1: build\n"
    "FROM node:22-alpine AS build\n"
    "WORKDIR /app\n"
    "COPY package.json package-lock.json ./\n"
    "RUN npm ci\n"
    "COPY . .\n"
    "RUN npm run test:run && npm run build\n"
    "# stage 2: run\n"
    "FROM nginx:1.28-alpine\n"
    "COPY docker/nginx.conf.template /etc/nginx/templates/default.conf.template\n"
    "COPY --from=build /app/dist /usr/share/nginx/html\n"
    "EXPOSE 3000\n"
    "HEALTHCHECK CMD wget -q -O /dev/null http://127.0.0.1:3000/"
)

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Left: the three words; right: read the Dockerfile line by "
     "line, top to bottom. The message: the image is built by a recipe kept in git, so anyone gets the same image."),
    ("Image", "A frozen package: a minimal operating system, the runtime (here a web server), and the built app. It "
     "does not change once built; to change it, you build a new one."),
    ("Container", "One running copy of an image, isolated from the rest of the server (its own files, its own "
     "processes). Restarted, it starts again from the image: whatever it wrote inside is lost."),
    ("Docker", "The most used tool to build images and run containers. A Dockerfile is Docker's recipe file; the "
     "course server runs Docker for every app."),
    ("Runtime", "The program that runs your code: Node.js for JavaScript on a server, a web server for a static "
     "site like the built CalcApp."),
    ("FROM node:22-alpine AS build", "Starts from a ready-made image: Node.js 22 on Alpine, a very small Linux. "
     "« AS build » names this first stage so the second one can take files from it."),
    ("WORKDIR /app", "The folder inside the image where the next commands run."),
    ("COPY … then RUN npm ci", "Copies the dependency list first, then installs exactly the versions of "
     "package-lock.json (npm ci = clean install). Copied first so that Docker reuses this step when only the code "
     "changes."),
    ("RUN npm run test:run && npm run build", "Runs the tests, then builds the app into the dist folder. If a test "
     "fails, the build stops: no image is produced."),
    ("COPY . .", "Copies the whole project folder into /app, except what .dockerignore lists (.git, node_modules, "
     ".env…). It is complete as written: nothing to fill in."),
    ("COPY docker/nginx.conf.template …", "nginx listens on port 80 by default; this file (in CalcApp's docker/ "
     "folder) makes it listen on $PORT, 3000. Without it the health check on 3000 fails."),
    ("FROM nginx:1.28-alpine", "Second stage: a small image with nginx, a widely used web server. Only the built "
     "files are copied into it (COPY --from=build): no source code and no Node.js in production — smaller and "
     "safer."),
    ("EXPOSE 3000", "Documents the port the app listens on inside the container (3000 for CalcApp, next slide)."),
    ("HEALTHCHECK", "A command Docker runs regularly: here it asks the app for its home page. If it does not answer, "
     "the container is marked unhealthy."),
    ("Two stages (multi-stage build)", "Build with the heavy tools, run with a light image: the final image only "
     "holds what is needed at run time."),
    ("Source", "Merkel (2014), Docker: Lightweight Linux Containers for Consistent Development and Deployment, "
     "Linux Journal."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Image and Container", tag=t.div, toc_lvl="+1",
                             label="Image, container, Dockerfile")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Image and Container", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="44% 54%", gap="24px") as g:
                with g.cell():
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered, item_gap="4vh") as l:
                        with l.item(): st_write(bs.body, (bs.label, "Image"), ": a frozen package — system, runtime, "
                                                "your built app")
                        with l.item(): st_write(bs.body, (bs.label, "Container"), ": one running copy of an image, "
                                                "isolated; restart it and it starts fresh")
                        with l.item(): st_write(bs.body, (bs.label, "Dockerfile"), ": the recipe of the image for "
                                                "Docker, the usual container tool — versioned with the code")
                        with l.item(): st_write(bs.body, "Two stages: build with Node, run with a small web server — "
                                                "no source code, no Node in production")
                with g.cell():
                    with st_zoom(160):  # tuned by measure: the longest line fits the column
                        st_code(s.none, code=_DOCKERFILE, language="dockerfile", line_numbers=False)
                    st_write(bs.caption, "CalcApp's Dockerfile, simplified — the starter ships it, tested.", tag=t.div)
            st_write(bs.source, cite("merkel-docker2014"), tag=t.div)
