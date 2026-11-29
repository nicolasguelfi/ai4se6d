import setup  # noqa: F401 — configure sys.path for shared-blocks

import tomllib
import streamlit as st
import streamtex as stx
from streamtex import (
    st_book, TOCConfig, NumberingMode, MarkerConfig, MarkerRoles, BannerConfig,
    PresentationConfig, set_presentation_config,
    PdfConfig, ExportConfig, ExportMode,
    set_ai_image_config, AIImageConfig,
    SlideBreakConfig, SlideBreakMode, set_slide_break_config,
)
from streamtex.bib import BibConfig, BibFormat, CitationStyle, set_bib_config
from pathlib import Path

from custom.styles import Styles as s
from custom.themes import dark
from custom.config import IS_EXPORTABLE

import streamtex.styles as sts
import blocks
_doc_version = tomllib.loads(
    (Path(__file__).parent.parent.parent / "pyproject.toml").read_text()
).get("project", {}).get("version", "?")

# Configure static sources (module + shared-blocks)
_module_dir = Path(__file__).parent
_shared_static = _module_dir.parent / "shared-blocks" / "static"
stx.set_static_sources([
    str(_module_dir / "static"),
    str(_shared_static),
])

# Page configuration
st.set_page_config(
    page_title="GSE-One — Generative Software Engineering",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject dark theme
sts.theme = dark

# Reduce default top margin
st.html("""
<style>
    .stMainBlockContainer { padding-top: 1vh !important; }
</style>
""")

# AI Image Generation
set_ai_image_config(AIImageConfig(
    provider="openai",
    default_size="1536x1024",
    output_dir="static/images/ai",
    auto_generate=True,
))

# Presentation mode (fullscreen 16/9)
set_presentation_config(PresentationConfig(
    title="GSE-One — Generative Software Engineering",
    aspect_ratio="16/9",
    footer=True,
    center_content=False,
    hide_streamlit_header=False,
    enforce_ratio=False,
))

# Slide breaks
set_slide_break_config(SlideBreakConfig(
    mode=SlideBreakMode.MARKER_ONLY,  # a hidden stop per break, as days 1-2 (j34d « nav=A »)
    space="1vh",
    space_before="30vh",
    rule_margin_top="1vh",
    rule_margin_bottom="1vh",
    marker_hidden=False,
))

# Table of Contents
toc = TOCConfig(
    numbering=NumberingMode.SIDEBAR_ONLY,
    toc_position=None,
    title_style=s.project.titles.slide_title + s.center_txt,
    content_style=s.large + s.text.colors.reset,
    sidebar_max_level=2,
    search=True,
)

# Navigation
# Same navigation as days 1-2 (NG, planche j34d « nav=A », 2026-11-29): every level-2 title is a stop (one per
# slide), the listed sections stay the level-1 titles; slide breaks are hidden stops (MARKER_ONLY).
marker_config = MarkerConfig(
    auto_marker_on_toc=2,
    toc_marker_roles={1: MarkerRoles.NAMED, 2: MarkerRoles.HIDDEN},
    next_keys=["PageDown", "ArrowRight"],
    prev_keys=["PageUp", "ArrowLeft"],
    draggable=True,
    collapsible=True,
)

# Bibliography
set_bib_config(BibConfig(
    format=BibFormat.APA,
    citation_style=CitationStyle.AUTHOR_YEAR,
    hover_enabled=True,
    hover_show_abstract=True,
    sort_by="author",
))

from sequence_concepts import BLOCKS_CONCEPTS  # noqa: E402 — day 3 morning
from sequence_discovery import BLOCKS_DISCOVERY  # noqa: E402 — day 3 afternoon
from sequence_quality import BLOCKS_QUALITY  # noqa: E402 — day 4 morning
from sequence_delivery import BLOCKS_DELIVERY  # noqa: E402 — day 4 afternoon
from sequence_deployment import BLOCKS_DEPLOYMENT  # noqa: E402 — day 5 morning
from sequence_sprint import BLOCKS_SPRINT  # noqa: E402 — day 5 afternoon
from sequence_finish import BLOCKS_FINISH  # noqa: E402 — day 6 morning
from sequence_gallery import BLOCKS_GALLERY  # noqa: E402 — day 6 afternoon

# ── Orchestrate slides ──────────────────────────────────────────────
st_book(
    BLOCKS_CONCEPTS + BLOCKS_DISCOVERY + BLOCKS_QUALITY + BLOCKS_DELIVERY
    + BLOCKS_DEPLOYMENT + BLOCKS_SPRINT + BLOCKS_FINISH + BLOCKS_GALLERY + [
        # Edition-1 sequence (sessions 1-4) replaced on 2026-11-10 by the day 3 / day 4 sequences;
        # its blocks stay on disk (option A). See git tag edition1-final for the former list.
        blocks.bck_gensem_glossary,                 # 37+ terms glossary
        blocks.bck_gensem_references,               # Auto bibliography
    ],
    toc_config=toc,
    marker_config=marker_config,
    paginate=True,
    banner=BannerConfig.hidden(),
    page_width=100,
    zoom=90,
    bib_sources=[str(_shared_static / "references.bib")],
    exports=[
        ExportConfig(
            format="html",
            mode=ExportMode.MANUAL if IS_EXPORTABLE else ExportMode.NEVER,
            output_dir="./exports",
            filename="ai4se-gensem",
            timestamp=True,
        ),
        ExportConfig(
            format="pdf",
            mode=ExportMode.MANUAL if IS_EXPORTABLE else ExportMode.NEVER,
            output_dir="./exports",
            filename="ai4se-gensem",
            timestamp=True,
            pdf=PdfConfig(
                format="16:10",
                landscape=True,
                print_background=True,
                page_numbers=True,
                scale=0.8,
                content_width=90,
                margin_top="0mm", margin_bottom="0mm",
                margin_left="0mm", margin_right="0mm",
            ),
        ),
    ],
    doc_version=_doc_version,
)
