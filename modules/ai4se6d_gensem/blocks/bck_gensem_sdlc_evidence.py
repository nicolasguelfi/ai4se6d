"""Slide — Evidence: why process matters (Tool alone vs Tool + Process)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip

class BlockStyles:
    """Evidence comparison slide styles."""
    heading = s.project.titles.slide_title + s.center_txt
    col_title_warn = Style.create(
        s.Large + s.bold + s.project.colors.highlight + s.center_txt,
        "gs_ev_col_warn",
    )
    col_title_ok = Style.create(
        s.Large + s.bold + s.project.colors.success + s.center_txt,
        "gs_ev_col_ok",
    )
    body = s.project.titles.body
    stat_warn = s.bold + s.project.colors.highlight
    stat_ok = s.bold + s.project.colors.success
    takeaway = Style.create(
        s.project.titles.body_accent + s.center_txt,
        "gs_ev_takeaway",
    )
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Left: the tool alone. Right: the tool inside a process. "
     "The message: the method around the tool decides whether AI helps or slows you down."),
    ("+55.8% faster", "Peng et al. (2023), a controlled experiment with 95 professional developers: those with GitHub "
     "Copilot wrote a small HTTP web server 55.8% faster than those without. A simple task, written from scratch, "
     "alone."),
    ("−19% slower", "METR (2025), a controlled experiment with 16 experienced open-source developers on 246 real "
     "tasks of their own projects, with Cursor and Claude 3.5/3.7 Sonnet: the tasks took 19% longer with AI, although "
     "the developers believed they were 20% faster. METR's February 2026 follow-up: probably faster with today's "
     "tools, but its design can no longer measure it reliably. METR is an independent research lab that evaluates "
     "AI models."),
    ("7 h per week", "GitLab survey (2025) of 3,266 software professionals: each team member loses about 7 hours per "
     "week to inefficient processes — too many tools, waiting, hand-offs. Faster code alone does not remove them."),
    ("25–30% gains", "Bain & Company (2025): teams that only add an AI assistant gain about 10–15%; some companies "
     "report 25–30% when they change the whole way of working from idea to launch along with the tool (the « process "
     "transformation approach »). Figures reported by the companies themselves."),
    ("Agents that follow a process", "SOEN-101 (Lin et al., ICSE 2025) tested FlowGen: several GPT-3.5 agents that "
     "each play a role of a software process — Waterfall (phases one after the other), TDD (test first, then code) "
     "or Scrum (short iterations with planning and review). Compared with GPT-3.5 alone, they solve on average about "
     "15% more problems on the first try, and design and code review cut the code smells (signs of badly structured "
     "code) by 82 to 96% for errors."),
    ("Solved on the first try", "The papers call it Pass@1: the share of problems where the first answer of the AI "
     "passes all the tests, without a second attempt. Higher means correct code more often."),
    ("164 standard problems", "HumanEval, a set of 164 small programming problems with tests, published by OpenAI "
     "and used to compare code-generation models. The Scrum version of FlowGen solves 75.2% of them on the first "
     "try — 3 problems out of 4."),
    ("Key takeaway", "The methodology is the multiplier, not the tool: process discipline determines whether AI "
     "helps or hinders. This is why the next two days use GSE-One."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_block(s.center_txt):
            with st_grid(
                cols="95% 5%",
                gap="0px",
                cell_styles=s.project.containers.grid_cell_centered,
            ) as g:
                with g.cell():
                    with st_zoom(90):
                        st_write(bs.heading, "Evidence: Why Process Matters", tag=t.div, toc_lvl="+1")
                with g.cell():
                    st_hover_tooltip(
                        title="Trainer notes — Evidence: Why Process Matters",
                        entries=_NOTES,
                        width="60vw", position="left",
                    )
            st_space("v", "2vh")

        with st_zoom(80):
            with st_grid(
                cols=s.project.containers.responsive_2col,
                gap="32px",
                cell_styles=s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md,
            ) as g:
                # Left column — Tool alone (amber)
                with g.cell():
                    st_write(bs.col_title_warn, "Tool Alone", tag=t.div)
                    st_space("v", "2vh")
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item():
                            st_write(bs.body, (bs.stat_warn, "+55.8%"), " faster on a simple, isolated task (a small web server)")
                        with l.item():
                            st_write(bs.body, (bs.stat_warn, "\u221219%"), " slower for experienced developers on their real projects (early-2025 tools)")
                        with l.item():
                            st_write(bs.body, (bs.stat_warn, "7 h/week"), " per person lost to inefficient processes")
                    st_space("v", "2vh")
                    st_write(bs.source, cite("peng-copilot2023"))
                    st_write(bs.source, cite("metr2025"))
                    st_write(bs.source, cite("gitlab-devsecops2025"))

                # Right column — Tool + Process (teal)
                with g.cell():
                    st_write(bs.col_title_ok, "Tool + Process", tag=t.div)
                    st_space("v", "2vh")
                    with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                        with l.item():
                            st_write(bs.body, (bs.stat_ok, "25\u201330%"), " gains when the way of working changes too (process transformation approach)")
                        with l.item():
                            st_write(bs.body, (bs.stat_ok, "15%"), " more problems solved on the first try by AI agents that follow a process")
                        with l.item():
                            st_write(bs.body, (bs.stat_ok, "75.2%"), " of 164 standard problems solved on the first try (agents playing a Scrum team)")
                    st_space("v", "2vh")
                    st_write(bs.source, cite("bain2025"))
                    st_write(bs.source, cite("soen101-2024"))

            st_space("v", 2)
            st_write(bs.takeaway, "The methodology is the multiplier, not the tool.")
