"""Slide — The Methodological Landscape: visual overview of 3 framework categories."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Landscape overview styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    keyword = s.project.titles.keyword
    label = s.project.titles.label
    cat_label = Style.create(
        s.Large + s.bold + s.project.colors.highlight,
        "gs_fwl_cat_label",
    )
    message = Style.create(
        s.project.titles.body_accent + s.center_txt,
        "gs_fwl_message",
    )
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Three families of methods; name one example per row, "
     "do not detail them all. The comparison comes on the next slide."),
    ("Agile, DevOps", "Agile: short iterations, working software delivered often, feedback from users (Scrum is the "
     "best-known agile method). DevOps: development and operations work as one team, with automated build, test "
     "and deployment."),
    ("Adaptations", "Existing agile or DevOps methods extended with AI capabilities. Familiar, but limited in scope."),
    ("AgileGen", "Zhang et al. (XP 2025 workshop): agile development with generative AI; requirements written as "
     "Given–When–Then scenarios (the Gherkin format) keep the generated code consistent with the requirements."),
    ("Agentic DevOps", "Microsoft (2025): DevOps where AI agents (GitHub Copilot, Azure) take part in every stage, "
     "from code to operations. « Agentic » = done by agents that act on their own."),
    ("AI-Native", "Methods designed from scratch for development with AI. Ambitious, mostly theoretical so far."),
    ("SE 3.0", "Software Engineering 3.0, Hassan et al. (2024, 2025): a vision where developers state their intent "
     "in conversation with AI teammates (« agentic software engineering »)."),
    ("V-Bounce", "Hymel (2024): an AI-native development life cycle derived from the V-model (each design step "
     "paired with a test step), with the AI doing the implementation and humans validating."),
    ("Promptware Engineering", "Chen et al. (2025): software engineering applied to prompts — the instructions "
     "given to a model are treated as software, with requirements, tests and versions."),
    ("MAISTRO", "Described in the trainer's state of the art (§5.2) as a seven-phase agile method for AI systems. "
     "Not yet in the course bibliography: do not detail it."),
    ("Process Plugins", "A method packaged as a plugin for coding agents: commands and rules the agent follows inside "
     "your project, across several tools."),
    ("Compound Engineering", "Every Inc. (2025): a plugin with a six-phase workflow — brainstorm, plan, work, "
     "simplify, review, compound — where each cycle's lessons are written down to make the next one easier."),
    ("GSE-One", "Generative Software Engineering One, the method of this course; also a plugin, with a full "
     "lifecycle, risk-based decisions and AI-integrity checks. The trainer's own method: say so."),
    ("Source", "Bibliography: zhang-agilegen2025, microsoft-agenticdevops2025, hassan-se30vision2024, "
     "hassan-se30-2025, hymel-vbounce2025, chen-promptware2025, compound-engineering."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(
            cols="95% 5%",
            gap="0px",
            cell_styles=s.project.containers.grid_cell_centered,
        ) as g:
            with g.cell():
                with st_zoom(90):
                    st_write(bs.heading, "The Methodological Landscape", tag=t.div, toc_lvl="+1")
            with g.cell():
                st_hover_tooltip(title="Trainer notes — The Methodological Landscape", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(90):
            st_space("v", "2vh")

            # Row 1 — Adaptations (primary bg)
            with st_block(
                s.project.containers.cell_primary_bg
                + s.project.containers.cell_pad_md
                + Style("margin-bottom: 12px;", "gs_fwl_row_mb"),
            ):
                st_write(bs.label, "Adaptations", (bs.body, " — existing agile and DevOps methods, extended with AI"), tag=t.div)
                st_space("v", 0.5)
                with st_grid(
                    cols="repeat(auto-fit, minmax(280px, 1fr))",
                    gap="12px",
                    cell_styles=s.project.containers.cell_accent_bg + s.project.containers.cell_pad_sm,
                ) as g:
                    with g.cell():
                        st_write(bs.body, (bs.keyword, "AgileGen"))
                    with g.cell():
                        st_write(bs.body, (bs.keyword, "Agentic DevOps"))

            # Row 2 — AI-Native (accent bg)
            with st_block(
                s.project.containers.cell_accent_bg
                + s.project.containers.cell_pad_md
                + Style("margin-bottom: 12px;", "gs_fwl_row_mb2"),
            ):
                st_write(bs.cat_label, "AI-Native", (bs.body, " — new methods designed for AI agents from the start"), tag=t.div)
                st_space("v", 0.5)
                with st_grid(
                    cols="repeat(auto-fit, minmax(220px, 1fr))",
                    gap="12px",
                    cell_styles=s.project.containers.cell_primary_bg + s.project.containers.cell_pad_sm,
                ) as g:
                    for name in ("SE 3.0", "V-Bounce", "Promptware Engineering", "MAISTRO"):
                        with g.cell():
                            st_write(bs.body, (bs.keyword, name))

            # Row 3 — Process Plugins (active/highlight bg)
            with st_block(
                s.project.containers.cell_active_bg
                + s.project.containers.cell_pad_md,
            ):
                st_write(bs.cat_label, "Process Plugins", (bs.body, " — a method installed inside your coding agent"),
                         tag=t.div)
                st_space("v", 0.5)
                with st_grid(
                    cols="repeat(auto-fit, minmax(280px, 1fr))",
                    gap="12px",
                    cell_styles=s.project.containers.cell_primary_bg + s.project.containers.cell_pad_sm,
                ) as g:
                    with g.cell():
                        st_write(bs.body, (bs.keyword, "Compound Engineering"))
                    with g.cell():
                        st_write(bs.body, (bs.keyword, "GSE-One"))

            st_space("v", 2)
            st_write(
                bs.message,
                "We\u2019ll survey each, then deep-dive into GSE-One.",
            )
