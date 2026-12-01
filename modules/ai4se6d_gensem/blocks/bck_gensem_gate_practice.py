"""Slide — At a Gate, from the learner's side: what you see, what you do, what GSE-One does by itself (NG via
ss2-ul-gse, 2026-12-01: split of bck_gensem_gate_grid; the coach does not ask you to pick Discuss, it shows a
« Critical checkpoint » — gse-one-spec.md P16, « Passive acceptance counter »)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.enums import Tags as t
from custom.styles import Styles as s
from row_grid import row_grid
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Gate practice styles."""
    heading = s.project.titles.heading
    title = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "gate_practice_title")
    body = s.project.titles.body
    em = Style.create(s.project.titles.body + s.italic, "gate_practice_em")
bs = BlockStyles


_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. Take the learner's point of view, row by row: what they "
     "will see on screen, what they must do, what GSE-One does without being asked."),
    ("Gate", "A decision GSE-One leaves to you: it shows the options with their consequences and waits for your "
     "choice. One option is marked (recommended); Discuss is always offered."),
    ("At least once per activity", "The course rule for the practice sessions: in each GSE-One activity (plan, "
     "requirements, design…), change a proposal or choose another option at least once, so you stay the one who "
     "decides."),
    ("Tracking sheet — what it is", "A course file copied into the project as docs/tracking.md (exercise « Discover "
     "GSE-One on Your CalcApp »): one table per exercise, with for each Gate what was proposed, the learner's "
     "answers to the 3 questions and the choice. The learner does not edit it by hand: after the Gate they tell "
     "opencode in one sentence what they answered and chose, and ask it to note it in docs/tracking.md, in the "
     "table of the exercise."),
    ("Tracking sheet — why", "GSE-One already writes every Gate decision by itself in its decision journal "
     "(.gse/decisions.md: the options, the choice, the agent's rationale). It does not keep the learner's own "
     "reading: whether they understood, what they would lose, what they would have chosen. The tracking sheet "
     "keeps that: it is the evidence that the learner supervised the agent rather than approved it, it is what the "
     "trainer reads in the repository, and it feeds the debriefs, the day-6 audit and the « GSE moment » of the "
     "gallery demo."),
    ("Taking the recommended option without reading", "Approving without reading protects you from nothing — the "
     "automation bias seen in the risks. « Looks good » is not a review."),
    ("The count", "GSE-One counts the Gates where you take the recommended option as it is, and the plans, "
     "requirements or designs you confirm with a single « yes » or « ok ». Simple « shall I continue? » questions "
     "do not count."),
    ("3 in a row", "The threshold depends on your profile: 3 for a beginner, 5 intermediate, 8 expert."),
    ("Critical checkpoint", "GSE-One stops and lists your 3 most important recent decisions (e.g. a database "
     "choice), each with the question worth asking, and asks whether you want to revisit one. It does not decide "
     "for you: answering it also resets the count."),
    ("What resets the count", "Choosing Discuss, asking « why? » or « what about…? », changing a proposed plan, "
     "requirement, design or test strategy, refusing an option or choosing one that is not recommended."),
    ("The coach may say it too", "A second, lighter mechanism: GSE-One's coach watches the same streaks and may "
     "add a one-line advice (an Inform, the work does not stop). In the day-3 rehearsal it said: « you've now taken "
     "the recommended option 4 times in a row … At the next checkpoint, pick 'Discuss' once ». The learner may "
     "follow it or not; the Critical checkpoint above is the one that stops and asks."),
    ("Source", "GSE-One spec P16 (« Passive acceptance counter »: what counts, the thresholds 3 / 5 / 8, the "
     "Critical checkpoint, what resets the counter); coach role, axis 6 « engagement_pattern » (Inform advice on "
     "engagement); kit hd06, real case « when the coach says \"Discuss once\" »."),
]

_ROWS = [
    ("What you see", ["GSE-One shows the options, one marked ", (bs.em, "(recommended)"),
                      ", with their consequences."]),
    ("What you do", ["Read them with the 3 questions. At least once per activity, change a proposal or choose "
                     "another option. Then ask opencode to note your answers in the tracking sheet: GSE-One logs "
                     "the decision, the sheet keeps your reasons. Taking the recommended option without reading is "
                     "not a decision."]),
    ("What GSE-One does by itself", ["It counts the recommended options you accept as they are. After 3 in a row "
                                     "(beginner profile), it stops and shows a « Critical checkpoint »: your 3 most "
                                     "important recent decisions, and whether you want to revisit one. Changing a "
                                     "proposal, asking « why? » or choosing ", (bs.em, "Discuss"),
                                     " resets the count."]),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
            with h.cell(), st_zoom(108):
                st_write(bs.heading, "At a Gate: You Decide", tag=t.div, toc_lvl="+1", label="The Gate in practice")
            with h.cell():
                st_hover_tooltip(title="Trainer notes — At a Gate: You Decide", entries=_NOTES,
                                 position="left", width="60vw")
        with st_zoom(78):  # tuned by measure (bottom <= 1000 px)
            st_space("v", "2vh")
            row_grid("26% 74%", rows=[[(bs.title, title), (bs.body, *desc)] for title, desc in _ROWS])
