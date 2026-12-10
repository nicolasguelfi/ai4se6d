"""Slide — Day 5, start of the mini-project: the path from the state of day 4 to the first sprint, and what each
learner must have done before (NG, board d56b, 2026-12-09: « Les participants ne doivent jamais être perdus […]
déterminer à qui cela s'adresse, qu'est-ce qu'il doit faire pour pouvoir être concerné par ce qu'il voit »;
« parcours=P1 »). Information only: nothing to type on this slide."""
# @guideline: maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip
from two_ways import before, info, who
from exercise_sheets import PRACTICE, SHEETS

# the day-4 practices that leave the state this path starts from (single source: exercise_sheets.py)
CARD_PRACTICE = f"Day 4, Practice {PRACTICE['project_card']} « {SHEETS['project_card']['title']} »"
START_PRACTICE = f"Day 4, Practice {PRACTICE['project_start']} « {SHEETS['project_start']['title']} », steps 1 to 3"
UPDATE_SLIDE = "Slide « Update the Kit and GSE-One », start of today"
ORDER_TITLE = "Your Path: the Slides in Order"  # bck_project_day5_path_order (split, NG 2026-12-09)


class BlockStyles:
    """Path styles."""
    heading = s.project.titles.heading
    body = s.project.titles.body
    slide = Style.create(s.bold + s.project.colors.primary, "day5_path_slide")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "day5_path_foot")
bs = BlockStyles

# (slide title, who / what) — the titles of the next slides, in order
PATH = [
    ("Your Commands, in One File", "everyone: download it"),
    ("Back to Your Project", "everyone: /gse-resume"),
    ("Invite Your Trainer", "everyone, once"),
    ("Check Your Project", "everyone: until « All OK. »"),
    ("Your Card in Your Project", "everyone: copied when missing"),
    ("Is Your Card Ready?", "everyone: READY or NOT READY"),
    ("Finish Your Card", "only after NOT READY"),
    ("Choose Your Stack · Start From Your Stack", "READY, a new project"),
    ("Existing Project: Keep Your Technology", "READY, a project you already had"),
    ("Collect and Assess", "everyone"),
    ("Your Sprint · Your Rhythm (three slides)", "everyone: then your sprints"),
]

_NOTES = [
    ("Trainer action", "Read it with the room — nothing to type. Ask who is missing a precondition: those learners "
     "go to the practice named in step 0 first (day 4 slides), the others start « Back to Your Project »."),
    ("Why this slide", "Day 4 and day 5 are a week apart; some learners missed day 4 or did not finish Practice 22. "
     "Every slide of the path starts with its own step 0, so a learner who joins late knows what to do."),
    ("Day 4 state", "Practice 21: ~/ai4se/miniproject/docs/project.md (the card). Practice 22: GitHub repository, "
     "GSE-One installed, /gse-go read the card (docs/intent.md), Full mode, then « Stop here » before /gse-collect."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(80):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Your Path to the First Sprint", tag=t.div, toc_lvl="+1",
                             label="Path to the first sprint")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — Your Path to the First Sprint", entries=_NOTES,
                                     position="left", width="55vw")
        with st_zoom(93):  # tuned by measure (bottom <= 1000 px)
            info("read it now; nothing to type on this slide.")
            who("everyone, a new project or a project you already had.")
            st_space("v", "1vh")
            before([
                ("The kit and GSE-One are updated.", UPDATE_SLIDE + "."),
                ("Your project card « docs/project.md » exists.", CARD_PRACTICE + "."),
                ("Your project has its GitHub repository and GSE-One in Full mode.", START_PRACTICE + "."),
            ])
            st_space("v", "2vh")
            st_write(bs.foot, f"Then the slides of your path, in order: next slide « {ORDER_TITLE} ».", tag=t.div)
