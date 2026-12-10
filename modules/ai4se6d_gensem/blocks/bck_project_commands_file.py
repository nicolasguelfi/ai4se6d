"""Slide — Day 5: download « every command, in order » for the two days of the mini-project, as one Markdown file
(NG, 2026-12-09: « un fichier markdown clair et opérationnel que tu dois rendre téléchargeable dans les slides »).

The file is built at run time from the template static/docs/mini-project-commands.md: every path, stack, command
and prompt comes from the variables of the stack and update slides (single source), so changing a variable there
changes the file too. Tokens: @KIT@ @PROJECT@ @CALCAPP@ @CHOOSE_PROMPT@ @INSTALL_BLOCKS@ @REQUIREMENTS@
@ADAPT_BLOCKS@ @CHECK_BLOCKS@ @INSTALL_PROMPTS@ @INSTALL_MANUAL@ @ADAPT_PROMPTS@ @CHECK_PROMPTS@
@UPDATE_PROMPT@ @UPDATE_MANUAL@ @OPEN@ @UPDATE_OPEN@ @TEST_PROMPT@ @SPARRING_PROMPT@ @INTENT_PROMPT@
@INTENT_MANUAL@ @DAY6_UPDATE_PROMPT@ @READY@ @NOT_READY@ @COLLECT@ @ASSESS@ (NG, board d56b: the path of day 5 with its step 0)."""
# @guideline: minimalist-visual + maximize-viewport
from pathlib import Path

import streamlit as st
from streamtex import *
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from blocks.bck_project_stack_start import KIT, PROJECT, STACKS, _PROMPT as _STACK_PROMPT, _install_prompt, _manual_lines
from blocks.bck_project_sprint_rule import _BUDGET, _PUSH_PROMPT
from blocks.bck_project_stack_choose import _PROMPT as _CHOOSE
from blocks.bck_project_card_ready import NOT_READY, READY, _CARD_MANUAL, _CARD_PROMPT, _TEST
from blocks.bck_project_card_finish import _INTENT, _MANUAL as _INTENT_MANUAL, _SPARRING
from blocks.bck_project_collect_assess import ASSESS, COLLECT
from blocks.bck_project_invite_trainer import _INVITE_MANUAL, _INVITE_PROMPT
from blocks.bck_project_check_project import CHECK, _CHECK_PROMPT
from blocks.bck_project_resume_sprint import _UPDATE_PROMPT as _DAY6_UPDATE_PROMPT
from blocks.bck_project_stack_existing import _PROMPT as _ADAPT_PROMPT, _adapt, _check, _requirement
from blocks.bck_project_update_day5 import CALCAPP, _CMD as _UPDATE_MANUAL, _OPEN, _PROMPT as _UPDATE_PROMPT, _UPDATE_OPEN

TEMPLATE = Path(__file__).resolve().parent.parent / "static" / "docs" / "mini-project-commands.md"
FILE_NAME = "mini-project-commands.md"


class BlockStyles:
    """Commands file styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "cmdfile_foot")
bs = BlockStyles


def _fence(code: str) -> str:
    return f"```\n{code}\n```"


def _per_stack(render) -> str:
    return "\n\n".join(f"**{label}**\n{_fence(render(name, label, check))}" for label, name, _folder, check in STACKS)


def markdown() -> str:
    """The downloadable file: the template with every token replaced by the slides' variables."""
    text = TEMPLATE.read_text(encoding="utf-8")
    tokens = {
        "@INSTALL_PROMPTS@": _per_stack(lambda name, label, check: _install_prompt((label, name, None, check))),
        "@INSTALL_MANUAL@": _per_stack(lambda name, label, check: _manual_lines((label, name, None, check))),
        "@REQUIREMENTS@": _per_stack(lambda name, label, _c: _requirement(name, label)),
        "@ADAPT_PROMPTS@": _per_stack(lambda name, _label, _c: f'Run "{_adapt(name)}" in this project and show me what it printed.'),
        "@CHECK_PROMPTS@": _per_stack(lambda name, _label, _c: f'Run "{_check(name)}" and show me the result.'),
        "@ADAPT_BLOCKS@": _per_stack(lambda name, _label, _c: _adapt(name)),
        "@CHECK_BLOCKS@": _per_stack(lambda name, _label, _c: _check(name)),
        "@DAY6_UPDATE_PROMPT@": _DAY6_UPDATE_PROMPT,
        "@UPDATE_PROMPT@": _UPDATE_PROMPT,
        "@STACK_PROMPT@": _STACK_PROMPT,
        "@ADAPT_PROMPT@": _ADAPT_PROMPT,
        "@PUSH_PROMPT@": _PUSH_PROMPT,
        "@BUDGET@": _BUDGET,
        "@UPDATE_MANUAL@": _UPDATE_MANUAL,
        "@CHOOSE_PROMPT@": _CHOOSE,
        "@CARD_PROMPT@": _CARD_PROMPT,
        "@CARD_MANUAL@": _CARD_MANUAL,
        "@TEST_PROMPT@": _TEST,
        "@SPARRING_PROMPT@": _SPARRING,
        "@INTENT_PROMPT@": _INTENT,
        "@INTENT_MANUAL@": _INTENT_MANUAL,
        "@NOT_READY@": NOT_READY,  # before @READY@: « NOT READY » holds « READY »
        "@READY@": READY,
        "@INVITE_PROMPT@": _INVITE_PROMPT,
        "@INVITE_MANUAL@": _INVITE_MANUAL,
        "@CHECK_PROMPT@": _CHECK_PROMPT,
        "@CHECK@": CHECK,
        "@COLLECT@": COLLECT,
        "@ASSESS@": ASSESS,
        "@UPDATE_OPEN@": _UPDATE_OPEN,
        "@OPEN@": _OPEN,
        "@CALCAPP@": CALCAPP,
        "@PROJECT@": PROJECT,
        "@KIT@": KIT,
    }
    for token, value in tokens.items():
        text = text.replace(token, value)
    return text


_NOTES = [
    ("Trainer action", "Learners do it — download the file now and keep it open next to opencode for two days. It "
     "lists every command and prompt in order: the update, the stack, the sprints, the end of day 5, day 6, the "
     "closure, and the optional deployment appendix (new and existing projects)."),
    ("Single source", "The file is built from a template (static/docs/mini-project-commands.md) and the variables of "
     "the stack slides: a path or a command changed there changes the file too."),
    ("Where it goes", "The browser saves it in the learner's Downloads folder; any Markdown viewer or the editor "
     "shows it (VS Code: Ctrl+Shift+V for the preview)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Commands, in One File", tag=t.div, toc_lvl="+1",
                             label="Commands file")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Commands, in One File", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(110):  # tuned by measure (bottom <= 1000 px)
            st_write(bs.body, "Every command and prompt of the two days, in order:", tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                for item in ("the update and your stack", "your sprints, the end of the day, the next morning",
                             "the closure before the demos", "the optional appendix: put your project online"):
                    with l.item():
                        st_write(bs.body, item)
            st_space("v", "2vh")
            st.download_button("Download mini-project-commands.md", data=markdown(), file_name=FILE_NAME,
                               mime="text/markdown", key="dl_mini_project_commands")
            st_space("v", "2vh")
            st_write(bs.foot, "Keep it open next to opencode for the two days.", tag=t.div)
