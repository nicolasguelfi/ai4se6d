"""Slide — the Dockerfile of the Python stack, simplified: the same two stages as the TypeScript stack (previous
slide), with Python and uv (NG, 2026-12-10: the mini-project's Dockerfiles, one slide per stack).
Source: ai4se-kit/starters/webapp-py/Dockerfile + stack.json contract (PORT 8000, pytest, python -m app)."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Python stack Dockerfile styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
    caption = Style.create(s.project.titles.caption + s.center_txt, "container_python_caption")
bs = BlockStyles

_DOCKERFILE = (
    "# stage 1: build\n"
    "FROM python:3.12-slim AS build\n"
    "COPY --from=ghcr.io/astral-sh/uv:0.9.8 /uv /bin/uv\n"
    "WORKDIR /app\n"
    "COPY pyproject.toml uv.lock ./\n"
    "RUN uv sync --frozen\n"
    "COPY . .\n"
    "RUN uv run --frozen pytest -q && uv sync --frozen --no-dev\n"
    "# stage 2: run\n"
    "FROM python:3.12-slim\n"
    'ENV PORT=8000 DATA_DIR=/data PATH="/app/.venv/bin:$PATH"\n'
    "WORKDIR /app\n"
    "COPY --from=build /app /app\n"
    "EXPOSE 8000\n"
    "HEALTHCHECK CMD python -c \\\n"
    "  \"import urllib.request as u; u.urlopen('http://127.0.0.1:8000/')\"\n"
    'CMD ["python", "-m", "app"]'
)

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Compare with the previous slide: the same two stages, "
     "other tools. The message: whatever the language, the image is built by a recipe kept in git, and a failing "
     "test stops the deployment."),
    ("FROM python:3.12-slim AS build", "Starts from a ready-made image: Python 3.12 on a small Debian Linux. "
     "« AS build » names this first stage."),
    ("COPY --from=ghcr.io/astral-sh/uv…", "Takes the uv program from its official image: uv installs the Python "
     "libraries, as on the learner's laptop."),
    ("COPY pyproject.toml uv.lock, then RUN uv sync --frozen", "Installs exactly the versions written in uv.lock, "
     "test tools included. Copied before the code so that Docker reuses this step when only the code changes."),
    ("RUN uv run --frozen pytest -q && uv sync --frozen --no-dev", "Runs the tests; if one fails, the build stops: "
     "no image, nothing deployed. Then removes the test tools (pytest), keeping only what the app needs to run."),
    ("FROM python:3.12-slim (stage 2)", "A fresh, clean image: the uv program and the test tools of stage 1 do not "
     "reach production."),
    ("ENV PORT=8000 DATA_DIR=/data PATH=…", "The port the app listens on (8000 for the Python stack), the folder of "
     "its SQLite database (the only folder the course server keeps across deployments), and PATH so that « python » "
     "finds the installed libraries in /app/.venv."),
    ("COPY --from=build /app /app", "Takes the app and its installed libraries from stage 1. Python has no build "
     "step: the code runs as written."),
    ("HEALTHCHECK", "Docker asks the home page regularly; the slim image has no wget or curl, so Python asks it "
     "itself. No answer: the container is marked unhealthy."),
    ("CMD [\"python\", \"-m\", \"app\"]", "How the container starts: Python runs the package « app » (its "
     "__main__.py starts the FastAPI server)."),
    ("A project you already had", "Its own technology needs its own Dockerfile, with the same two stages: /gse-deploy "
     "or opencode writes it from the stack's contract (port, tests, start command, /data)."),
    ("Simplified", "The real file (Dockerfile at the root of the project, from the Python starter) writes these "
     "values as build arguments (PORT, TEST_CMD, APP_MODULE…) so that /gse-deploy can read them; the steps are the "
     "same."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "The Python Stack: Same Two Stages", tag=t.div, toc_lvl="+1",
                             label="Python stack Dockerfile")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — The Python Stack: Same Two Stages", entries=_NOTES,
                                     position="left", width="60vw")
            with st_grid(cols="36% 62%", gap="24px") as g:
                with g.cell():
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered, item_gap="4vh") as l:
                        with l.item(): st_write(bs.body, (bs.label, "Stage 1"), ": uv installs the libraries, "
                                                "pytest runs the tests, then the test tools are removed")
                        with l.item(): st_write(bs.body, (bs.label, "Stage 2"), ": a fresh Python image gets your "
                                                "app and its libraries; Python runs your server on port 8000")
                        with l.item(): st_write(bs.body, (bs.label, "A test fails"), ": no image, nothing "
                                                "deployed")
                with g.cell():
                    with st_zoom(145):  # tuned by measure: the longest line fits the column
                        st_code(s.none, code=_DOCKERFILE, language="dockerfile", line_numbers=False)
                    st_write(bs.caption, "The Python stack's Dockerfile, simplified — your project has it.",
                             tag=t.div)
