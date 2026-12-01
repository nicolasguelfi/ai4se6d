"""Slide — Who decides? Auto, Inform, Gate, and the three guardrail levels (April p. 118-123, bck_gensem_t4_decisions;
checked against gse-one-spec.md P7 and §9.2; NG, j34e « decisions=A »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Decision tiers styles."""
    heading = s.project.titles.heading
    tier = Style.create(s.project.titles.table_header + s.center_txt, "tiers_tier")
    txt = Style.create(s.project.titles.table_cell + s.center_txt, "tiers_txt")
    rule = Style.create(s.project.titles.body_accent + s.center_txt, "tiers_rule")
    foot = Style.create(s.project.titles.caption + s.center_txt, "tiers_foot")
    card = Style.create(s.project.containers.cell_primary_bg + s.project.containers.cell_pad_md, "tiers_card")
bs = BlockStyles

TIERS = [
    ("Auto", "Low risk, easy to undo", "The agent decides and logs it silently."),
    ("Inform", "Moderate risk, undoable with effort", "The agent decides and tells you why in one line."),
    ("Gate", "High risk, costly to undo", "The agent shows the options and their consequences, then waits for you."),
]

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. This afternoon the learners meet their first Gate: say "
     "that a Gate is a high-risk decision, not a formality. Then the 3-question grid (next slide)."),
    ("How the risk is judged", "Before acting, the agent rates each decision on six dimensions: can it be undone, "
     "and the impact on quality, time, cost, security and scope (what the sprint delivers)."),
    ("Auto", "Low risk on every dimension, trivially undone — for example naming a component after the project's "
     "convention. The agent decides and writes it in a log; /gse-status --decisions shows it."),
    ("Inform", "Moderate risk, undoable with effort. The agent decides and explains why in one line; at the end of "
     "the activity it lists these decisions so you can accept them, promote one to a Gate, or discuss."),
    ("Gate", "High risk on any dimension, or costly to undo — for example the choice of database, or any "
     "merge. The agent presents the options with their consequences now, in 3 months and in 1 year, and "
     "waits for your choice."),
    ("Rules worth saying", "Three moderate risks together make a Gate; a dimension the agent cannot assess counts as "
     "high. Your profile moves the thresholds: a beginner gets more Gates, an expert more Auto and Inform."),
    ("Profile (HUG)", "HUG = Human User Grounding: the short interview at the start (/gse-hug) where GSE-One records "
     "your expertise, language and how much you want to decide yourself."),
    ("Decision journal (DEC-…)", "The file where every Gate decision is written: the question, the options, your "
     "choice and why. Each entry has an identifier DEC- followed by a number (DEC-005, …), so a commit or a design "
     "can point to the decision behind it."),
    ("Guardrails", "Protections against actions with serious consequences. Soft warns (« you skip the tests: I mark "
     "the feature untested »). Hard blocks until you give a reason; that « Override » is recorded as a decision. "
     "Emergency never yields."),
    ("Force push, secret in git, destroyed data", "Force push: overwriting the shared history of a branch, which can "
     "erase other people's commits. A secret in git: a password or API key committed, so readable by anyone with "
     "the repository, for ever. Destroyed data: deleting a database, files or infrastructure."),
    ("Source", "GSE-One spec P7 (risk-based decision classification), P8 (consequence horizons), §9 (guardrails), "
     "§11 (decision journal), §3.2.1 (HUG profile); April edition p. 118-123."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(96):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Who Decides? Auto, Inform, Gate", tag=t.div, toc_lvl="+1",
                             label="Auto, Inform, Gate")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Who Decides?", entries=_NOTES,
                                     position="left", width="60vw")
            st_space("v", "2vh")
            with st_grid(cols="repeat(3, 1fr)", gap="18px", cell_styles=bs.card) as g:
                for tier, risk, does in TIERS:
                    with g.cell():
                        st_write(bs.tier, tier, tag=t.div)
                        st_write(bs.txt, risk, tag=t.div)
                        st_space("v", "1vh")
                        st_write(bs.txt, does, tag=t.div)
            st_space("v", "3vh")
            st_write(bs.rule, "Every Gate decision is written in the decision journal (DEC-…).", tag=t.div)
            st_space("v", "2vh")
            st_write(bs.foot, "Guardrails: Soft warns · Hard blocks until you give a reason · Emergency never yields "
                     "(force push, a secret in git, destroyed data).", tag=t.div)
