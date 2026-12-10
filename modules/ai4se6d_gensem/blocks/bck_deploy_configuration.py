"""Slide — Configuration in environment variables; secrets out of git (CCSET16, edition 2).

Sources: Twelve-Factor App, factor III Config; Meli et al., NDSS 2019 (abstract: secret leakage
"affecting over 100,000 repositories", "thousands of new, unique secrets are leaked every day").
"""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Configuration styles."""
    heading = s.project.titles.heading
    label = s.project.titles.label
    body = s.project.titles.body
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "deploy_config_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent, "deploy_config_cmd")
    stat = Style.create(s.project.titles.body + s.bold + s.center_txt, "deploy_config_stat")
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: the same image runs everywhere, only its "
     "configuration changes; secrets never go into git, and a leaked one is revoked, not deleted."),
    ("Configuration", "Every value that changes between your laptop, a test server and production: a port, a "
     "database address, a key. The code stays the same."),
    ("Environment variable", "A named value given to a program by the system when it starts, outside the code. "
     "Example: PORT=3000; the app reads it (process.env.PORT in Node.js) instead of writing 3000 in the code."),
    ("PORT", "The usual environment variable that tells a web app on which port to listen (3000 for the TypeScript stack, 8000 for the "
     "Python stack)."),
    ("API key", "An API (Application Programming Interface) is a service other programs call, e.g. a payment or an "
     "AI model service. Its key is a secret string that identifies you and is billed to you — like the OpenRouter "
     "key of opencode."),
    ("Secret", "Any value that gives access: API key, password, token. Whoever has it can act in your name."),
    ("Token", "A secret string that a service gives you to prove who you are without a password. The course "
     "deployment token is one (next slides)."),
    (".env", "A text file, one NAME=value per line, read at start-up by many tools. It holds the real values, "
     "secrets included: it stays on your machine."),
    (".gitignore", "The git file listing what git must never track. Putting .env in it keeps the secrets out of "
     "every commit (seen on day 2)."),
    (".env.example", "A committed copy of .env with the names only and empty or fake values: it tells a new "
     "developer which variables to set."),
    ("Clones and forks keep it", "Every copy of the repository holds the whole history, and automated scanners search public "
     "repositories for keys. Deleting the commit later does not remove the copies."),
    ("Revoke the key", "Cancel it at the service that issued it, then create a new one: the leaked value no longer "
     "works."),
    ("Over 100,000 repositories", "Meli, McNiece and Reaves (NDSS 2019) scanned public GitHub: secret leakage "
     "affects over 100,000 repositories, and thousands of new, unique secrets leak every day."),
    ("Source", "Wiggins, The Twelve-Factor App (2011), factor III Config — configuration in the environment; "
     "Meli et al., How Bad Can It Git? (NDSS 2019)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(64):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Configuration and Secrets", tag=t.div, toc_lvl="+1",
                             label="Environment variables and secrets")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Configuration and Secrets", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(86):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            rows = [
                ("Configuration", ["Same image, different places: what changes is the configuration, read from ",
                                   (bs.label, "environment variables"), " (", (bs.cmd, "PORT"),
                                   ", a database address, an API key)"]),
                ("Secrets", ["Keys, passwords, tokens — never in the code: ", (bs.cmd, ".env"), " in ",
                             (bs.cmd, ".gitignore"), ", and a committed ", (bs.cmd, ".env.example"),
                             " with the names only"]),
                ("Pushed secret", ["A pushed secret is public: deleting the commit is not enough — clones and "
                                   "forks keep it. ", (bs.label, "Revoke the key.")]),
            ]
            row_grid("26% 74%", rows=[[(bs.title, title), (bs.body, *desc)] for title, desc in rows])
            st_space("v", "2vh")
            with st_block(s.project.containers.callout):
                st_write(bs.stat, "A 2019 study found secrets leaked in over 100,000 public GitHub repositories — "
                         "and thousands of new ones every day", tag=t.div)
            st_write(bs.source, cite("wiggins-twelvefactor2011"), " · ", cite("meli-secrets2019"), tag=t.div)
