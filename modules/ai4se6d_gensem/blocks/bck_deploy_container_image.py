"""Slide — Image and container; the Dockerfile of the TypeScript stack, simplified (CCSET16, edition 2).
The mini-project's Dockerfile, not CalcApp's (NG, 2026-12-10: « on est dans la journée mini-projet »); the Python
stack follows on bck_deploy_container_python. Source: ai4se-kit/starters/webapp-ts/Dockerfile + stack.json contract."""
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
    "FROM node:22-alpine\n"
    "ENV PORT=3000 DATA_DIR=/data\n"
    "WORKDIR /app\n"
    "COPY package.json package-lock.json ./\n"
    "RUN npm ci --omit=dev\n"
    "COPY --from=build /app/dist ./dist\n"
    "EXPOSE 3000\n"
    "HEALTHCHECK CMD wget -q -O /dev/null http://127.0.0.1:3000/\n"
    'CMD ["npm", "start"]'
)

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Left: the three words; right: read the Dockerfile of the "
     "TypeScript stack line by line, top to bottom. The message: the image is built by a recipe kept in git, so "
     "anyone gets the same image. The Python stack: next slide, the same two stages."),
    ("Image", "A frozen package: a minimal operating system, the runtime, and the built app. It does not change once "
     "built; to change it, you build a new one."),
    ("Container", "One running copy of an image, isolated from the rest of the server (its own files, its own "
     "processes). Restarted, it starts again from the image: whatever it wrote inside is lost, except the /data "
     "folder that the course server keeps."),
    ("Docker", "The most used tool to build images and run containers. A Dockerfile is Docker's recipe file; the "
     "course server runs Docker for every app."),
    ("Runtime", "The program that runs your code: Node.js for JavaScript and TypeScript on a server, Python for "
     "Python."),
    ("Node: build tool and server", "In the TypeScript stack, Node.js does two jobs. Stage 1: it installs, tests and "
     "builds (the React pages become plain HTML, JavaScript and CSS files; the server code becomes JavaScript). "
     "Stage 2: it runs the server (Express), which sends the pages and answers the API with the SQLite data. "
     "CalcApp, a site with no server of its own, uses Node only in stage 1 and nginx in stage 2."),
    ("FROM node:22-alpine AS build", "Starts from a ready-made image: Node.js 22 on Alpine, a very small Linux. "
     "« AS build » names this first stage so the second one can take files from it."),
    ("WORKDIR /app", "The folder inside the image where the next commands run."),
    ("COPY … then RUN npm ci", "Copies the dependency list first, then installs exactly the versions of "
     "package-lock.json (npm ci = clean install). Copied first so that Docker reuses this step when only the code "
     "changes."),
    ("COPY . .", "Copies the whole project folder into /app, except what .dockerignore lists (.git, node_modules, "
     ".env…). It is complete as written: nothing to fill in."),
    ("RUN npm run test:run && npm run build", "Runs the tests, then builds the app into the dist folder. If a test "
     "fails, the build stops: no image is produced, nothing is deployed."),
    ("FROM node:22-alpine (stage 2)", "A fresh, clean image. Stage 1, with its source code and its test tools, is "
     "thrown away: only what is copied from it with COPY --from=build reaches production."),
    ("ENV PORT=3000 DATA_DIR=/data", "The configuration the app reads at start-up (slide « Configuration and Secrets "
     "»): the port it listens on, and the folder of its SQLite database, the only folder kept across "
     "deployments."),
    ("RUN npm ci --omit=dev", "Installs only the libraries needed to run (Express…), not the build and test tools "
     "(Vite, Vitest, TypeScript)."),
    ("COPY --from=build /app/dist ./dist", "Takes the built app from stage 1: the pages and the compiled server."),
    ("EXPOSE 3000", "Documents the port the app listens on inside the container."),
    ("HEALTHCHECK", "A command Docker runs regularly: here it asks the app for its home page. If it does not answer, "
     "the container is marked unhealthy."),
    ("CMD [\"npm\", \"start\"]", "How the container starts: npm start runs node dist/server/index.js, the server."),
    ("Simplified", "The real file (Dockerfile at the root of the project, from the TypeScript starter) writes these "
     "values as build arguments (PORT, TEST_CMD…) so that /gse-deploy can read them; the steps are the same."),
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
                        with l.item(): st_write(bs.body, (bs.label, "Two stages"), ": stage 1 builds and "
                                                "tests your app; stage 2 keeps only what runs it — stage 1 is thrown "
                                                "away")
                with g.cell():
                    with st_zoom(150):  # tuned by measure: the longest line fits the column
                        st_code(s.none, code=_DOCKERFILE, language="dockerfile", line_numbers=False)
                    st_write(bs.caption, "The TypeScript stack's Dockerfile, simplified — your project has it. "
                             "Python stack: next slide.", tag=t.div)
            st_write(bs.source, cite("merkel-docker2014"), tag=t.div)
