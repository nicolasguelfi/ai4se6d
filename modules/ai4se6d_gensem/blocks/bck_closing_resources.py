"""Slide — Closing: certificates and what you keep after the course (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Resources styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "resources_title")
    cmd = Style.create(s.text.fonts.font_monospace + s.project.colors.accent + Style("white-space: nowrap;", "resources_nowrap"), "resources_cmd")
    thanks = Style.create(s.project.titles.subtitle + s.center_txt, "resources_thanks")
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Hand out the certificates while this slide is on; "
     "remind learners to push their mini-project before leaving."),
    ("~/ai4se", "The course folder in each learner's home directory (~ means the home folder). It stays on their "
     "machine after the course."),
    ("FreeSelfApp", "The app each learner built on day 1 afternoon by pure « vibe coding » (prompting without a "
     "method), the starting point of the comparison with CalcApp."),
    ("CalcApp with its tags", "The course app built on days 2-4; its git tags mark the restart points of each "
     "session, so any step can be replayed."),
    ("Course kit", "~/ai4se/ai4se-kit: the syllabus (one document per half-day, 12 for the 6 days), a glossary of "
     "the terms used, a FAQ (frequently asked questions) and the tutor. Updated with ~/ai4se/ai4se-kit/tutor update."),
    ("CC BY 4.0", "Creative Commons Attribution 4.0: anyone may copy, adapt and share the kit, also in a company, "
     "provided the authors are credited."),
    ("GSE-One, free for your own projects", "GSE-One is under the Business Source License 1.1: free to use for "
     "managing and developing one's own software projects, source code public on GitHub; offering it as a hosted "
     "service is not allowed. It becomes Apache 2.0 (open source) on 2030-11-29."),
    ("Codex CLI · Gemini CLI", "The command-line coding agents of OpenAI and Google. GSE-One supports them as "
     "experimental; opencode, Claude Code and Cursor are the main platforms."),
    ("Your own model key", "During the course the model access was provided. After it, the learner needs an API "
     "key (a secret access code) from a model provider, or a subscription, set in their coding agent — never "
     "committed to git."),
    ("Source", "gensem README and LICENSE file; course kit."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "What You Keep", tag=t.div, toc_lvl="+1",
                             label="Certificates and resources")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — What You Keep", entries=_NOTES,
                                     position="left", width="60vw")

        with st_zoom(84):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            rows = [
                ("Your work", ["In ", (bs.cmd, "~/ai4se"), ": FreeSelfApp, CalcApp with its tags, and your "
                               "mini-project on GitHub"]),
                ("Course kit", ["Syllabus of the 12 half-days, glossary, FAQ (CC BY 4.0: free to reuse with "
                                "credit) — ", (bs.cmd, "~/ai4se/ai4se-kit/syllabus")]),
                ("GSE-One", ["Free for your own projects, for opencode, Claude Code, Cursor, Codex CLI and Gemini "
                             "CLI — ", (bs.cmd, "github.com/nicolasguelfi/gensem")]),
                ("Model key", ["After the course you only need your own model key"]),
                ("Certificate", ["Your certificate of attendance: handed out now"]),
            ]
            row_grid("26% 74%", rows=[[(bs.title, title), (bs.body, *desc)] for title, desc in rows])
            st_space("v", "3vh")
            st_write(bs.thanks, "Thank you — build with discipline.", tag=t.div)
