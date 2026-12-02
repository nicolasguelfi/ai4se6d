"""Slide — Testing in the GenAI Era (Wang et al.).

NG, 2026-12-01: « 102 studies » says what they study; « Pass@1 » (never introduced) becomes « on the first try » on
screen, defined in the trainer notes, as on bck_gensem_sdlc_evidence. Figures: 102 = wang-llm-testing2025 note;
15% = soen101-2024 abstract (Pass@1 on HumanEval, average over raw GPT-3.5); « not yet reliable » =
alomari-codequality2026 abstract."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


# NG, 2026-12-02: the content as a grid — two empty 5% outer margins, one colour per column (header fill, cell
# fill, text colour): blue = what was studied, amber = what they found, green = the source.
_COLS = "5% 27% 44% 18% 5%"
_TONES = [("122, 184, 245", "#7AB8F5", "#CFE6FF", "blue"),
          ("243, 156, 18", "#F39C12", "#FFE2B0", "amber"),
          ("39, 174, 96", "#27AE60", "#BFF0D2", "green")]


def _fill(rgb, hexa, alpha, border, key):
    return Style.create(
        Style(f"background-color: rgba({rgb}, {alpha}); border: {border}px solid {hexa}; border-radius: 12px; "
              "padding: 2.6vh 1vw; box-sizing: border-box;", f"gs_test_fill_{key}")
        + s.container.layouts.vertical_center_layout + s.center_txt,
        f"gs_test_fill_{key}_c",
    )


def _fg(hexa, key):
    return Style(f"color: {hexa};", f"gs_test_fg_{key}")


class BlockStyles:
    """Testing slide styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "gs_test_th")
    studied = Style.create(s.project.titles.table_label + _fg("#CFE6FF", "blue") + s.center_txt, "gs_test_studied")
    found = Style.create(s.project.titles.table_cell + s.center_txt, "gs_test_found")
    figure = Style.create(s.project.titles.table_label + _fg("#FFC861", "amber_fig"), "gs_test_figure")
    source = Style.create(s.project.citation + s.project.titles.table_cell + _fg("#BFF0D2", "green") + s.center_txt,
                          "gs_test_source")
    header_cells = [s.none] + [_fill(rgb, hexa, 0.45, 3, f"h_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
    row_cells = [[s.none] + [_fill(rgb, hexa, alpha, 2, f"r{i}_{k}") for rgb, hexa, _, k in _TONES] + [s.none]
                 for i, alpha in enumerate((0.16, 0.26))]

bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: language models are widely studied for "
     "testing, but their output still needs checking, and a process around the model makes it better."),
    ("102 studies", "Wang et al. (2024) surveyed 102 research studies that use large language models for software "
     "testing: writing tests, finding bugs, repairing them."),
    ("LLM", "Large language model, the « language models » of the slide: the kind of model behind ChatGPT and coding agents (day 1)."),
    ("Refactoring", "Changing the structure of code without changing what it does, to make it easier to read and "
     "change."),
    ("Not yet reliable", "Alomari et al. (2026) reviewed the research on using LLMs to improve code quality; their "
     "abstract concludes that code refactored by LLMs is not reliable: run the tests after every refactoring the "
     "agent proposes."),
    ("FlowGen", "The approach studied in SOEN-101 (Lin et al., ICSE 2025): several GPT-3.5 agents play the roles of "
     "a development process (Waterfall, test-driven development or Scrum) — requirements, design, code, test, "
     "review — instead of one model answering alone."),
    ("GPT-3.5", "A 2022 OpenAI language model, the one behind the first ChatGPT."),
    ("About 15% more problems on the first try", "Measured with Pass@1: the share of problems whose first generated "
     "solution passes all the hidden tests. The problems are HumanEval, a standard set of 164 small Python "
     "programming exercises. The Scrum variant (FlowGenScrum) solved 75.2% of them on the first try, about 15% "
     "better on average than plain GPT-3.5."),
    ("Code smells", "Signs of poorly written code that still works — duplicated code, very long functions, unclear "
     "names. The design and code-review steps reduced them."),
    ("Sources", "Wang, J. et al. (2024). Software Testing With Large Language Models: Survey, Landscape, and Vision. "
     "IEEE TSE 50(4). — Alomari, A. et al. (2026). Using LLMs to Enhance Code Quality: A Systematic Literature "
     "Review. Information and Software Technology 190. — Lin, F., Kim, D. J. and Chen, T.-H. (2025). SOEN-101: "
     "Code Generation by Emulating Software Process Models Using Large Language Model Agents. ICSE 2025."),
]


def _rows():
    """The three findings (built at render time: cite() needs the bibliography)."""
    return [
        ("Language models used for testing",
         ((bs.figure, "102"), " research studies surveyed: writing tests, finding and repairing bugs"),
         cite("wang-llm-testing2025")),
        ("Code refactored by an LLM",
         ((bs.figure, "Not yet reliable"), ": run the tests after each refactoring"),
         cite("alomari-codequality2026")),
        ("FlowGen: GPT-3.5 agents following a development process",
         ("About ", (bs.figure, "15%"), " more problems solved on the first try than GPT-3.5 alone; "
          "fewer code smells"),
         cite("soen101-2024")),
    ]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(90):  # the title keeps its size
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Testing in the GenAI Era", tag=t.div, toc_lvl="1")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Testing in the GenAI Era", entries=_NOTES,
                                     position="left", width="60vw")
        with st_zoom(102):  # content, tuned by measure (bottom <= 1000 px)
            with st_grid(cols=_COLS, gap="0.6vw", cell_styles=bs.header_cells) as g:
                with g.cell(): pass
                for title, (_, _, light, key) in zip(("What was studied", "What they found", "Source"), _TONES):
                    with g.cell():
                        st_write(bs.hdr + _fg(light, key), title, tag=t.div)
                with g.cell(): pass
            st_space("v", "1vh")
            rows = _rows()
            cells = [style for i in range(len(rows)) for style in bs.row_cells[i % 2]]
            with st_grid(cols=_COLS, gap="1.2vh 0.6vw", cell_styles=cells) as g:
                for studied, found, source in rows:
                    with g.cell(): pass
                    with g.cell():
                        st_write(bs.studied, studied, tag=t.div)
                    with g.cell():
                        st_write(bs.found, *found, tag=t.div)
                    with g.cell():
                        st_write(bs.source, source, tag=t.div)
                    with g.cell(): pass
