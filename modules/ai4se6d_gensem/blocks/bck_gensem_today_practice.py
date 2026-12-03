"""Slide — Day 4 agenda: test, measure, deliver, frame your project (edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Day 4 agenda styles."""
    heading = s.project.titles.heading
    hdr = Style.create(s.project.titles.table_header + s.center_txt, "today_practice_th")
    lbl = Style.create(s.project.titles.table_label + s.center_txt, "today_practice_tl")
    txt = s.project.titles.table_cell
bs = BlockStyles

ROWS = [
    ("09:15", "Exercise", "Your test strategy, then tests, production, review"),
    ("11:45", "Theory, exercise", "Measuring quality"),
    ("13:15", "Theory, exercise", "Delivery, maintenance, capitalisation"),
    ("15:00", "Theory, exercises", "Framing a project: your mini-project starts"),
]


_NOTES = [
    ('Trainer action',
     "Read and comment — nothing to type. One minute on the day's plan, then the welcome: tutor update, /gse-resume, the quality kit."),
    ('Start of the day',
     'Learners update GSE-One to v0.93.6 (slide « Update GSE-One (v0.93.6) »: tutor update and its fix: line, the install in CalcApp, check-learner.sh), open the tutor window in a second terminal, then cd ~/ai4se/calcapp && opencode and /gse-resume.'),
    ('Close the Loop',
     'Day 3 opened the sprint (requirements, design, plan). Day 4 closes it: test, measure, deliver, keep the '
     'lessons — then the same cycle starts again on each learner\'s own mini-project.'),
    ('09:15 — Test strategy, tests, production, review',
     'A test strategy says which levels of test (unit, integration, acceptance) and which edge cases the next '
     'requirement needs. Production = /gse-produce writes the code of each task, acceptance test first. Review = '
     '/gse-review reads what each task changed and lists findings (possible defects) that the learner triages.'),
    ('11:45 — Measuring quality',
     'Lint, tests, coverage and build: four signals you can check yourself, then the CI (continuous integration) '
     'that runs them on GitHub at every push, and /gse-health.'),
    ('13:15 — Delivery, maintenance, capitalisation',
     'Delivery = /gse-deliver merges the tasks into the sprint branch, then the sprint into main, with a version '
     'tag. Maintenance = changing the software after its release. Capitalisation = /gse-compound keeps the lessons '
     'of the sprint for the next one.'),
    ('15:00 — Framing a project',
     'Each learner chooses a small project of their own and frames it with GSE-One (goal, scope, first '
     'requirements): it is the subject of days 5 and 6.'),
    ('Command — /gse-resume',
     'Reloads the checkpoint GSE-One saved at the end of day 3 (/gse-pause) and briefs where the sprint stands.'),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(106):
            # title and « i » on the same line, Trainer action first (NG, planche j34a, 2026-11-28)
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, "Day 4 — Close the Loop", tag=t.div, toc_lvl="1", label="Day 4 agenda")
                with h.cell():
                    st_hover_tooltip(title='Trainer notes — Day 4 — Close the Loop', entries=_NOTES,
                                     position="left", width="50vw")
            row_grid("12% 26% 62%", header=[(bs.hdr, "Time"), (bs.hdr, "Part"), (bs.hdr, "Topic")],
                     rows=[[(bs.lbl, time), (bs.lbl, cycle), (bs.txt, topic)] for time, cycle, topic in ROWS])
