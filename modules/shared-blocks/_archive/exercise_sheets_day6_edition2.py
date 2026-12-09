"""Archive — exercise sheets of the edition-2 day 6 that left the course on 2026-12-09 (NG: days 5-6 at each
learner's pace; the project audit, the gallery demo and the lessons learned became points of the final review).

Not imported anywhere. To reuse in a later edition: copy ARCHIVED_SHEETS into SHEETS and ARCHIVED_NOTES into NOTES
of modules/shared-blocks/exercise_sheets.py, add the PRACTICE numbers below, move the slides back from
modules/ai4se6d_gensem/_archive/days5-6-edition2/ into modules/ai4se6d_gensem/blocks/ (and their registry lines),
wire them in the sequences, then ask ss2-ul-gse to regenerate the syllabus.
"""

ARCHIVED_PRACTICE = {"project_audit": 27, "gallery_demo": 28, "lessons": 29}

ARCHIVED_SHEETS = {
    "project_audit": {
        "cycle": "The AI Act and practical rules, on your project",
        "time": "Day 6 · 12:15 · 30 min",
        "duration": "About 30 minutes",
        "title": "Audit Your Project",
        "goal": "Check your own project against the AI Act, licences, secrets and personal data.",
        "steps": [
            "AI Act: does your app use AI? If so, which risk level (day 1: unacceptable, high, low or minimal)? "
            "Does the user know they deal with an AI, or with AI-made content (transparency)?",
            "Licences: a `LICENSE` file in your repository? The licence of each direct dependency "
            "(e.g. `npm view react license`, `pip show requests`): does one forbid your use?",
            "Secrets: `git log --all --oneline -- .env` prints nothing; `git grep -n -i -E \"api.?key|secret|password|token\"` "
            "shows no real value. A leaked key is revoked, not just deleted.",
            "Personal data: which ones does your app keep (names, e-mails, health…), where, why, for how long? "
            "Keep the fewest; demo with made-up data.",
            "Write the four answers in the README section \"Ethics and compliance\", as the first task of a new sprint: "
            "`/gse-task` opens it, `/gse-deliver` delivers it; push.",
        ],
        "done_when": "The README of `main`, on GitHub, has a section \"Ethics and compliance\" with your four answers.",
        "midpoint": None,
        "if_stuck": "Not sure of a risk level or a licence? Write \"not sure, because…\": an honest doubt is a valid answer. "
                    "Then your tutor window → raise your hand.",
        "debrief": "Who found a secret in their history, or a licence they did not know? What would change for a real client?",
    },
    "gallery_demo": {
        "cycle": "All topics",
        "time": "Day 6 · 13:45 · 15 min + 14:00 · 90 min",
        "duration": "About 2 hours",
        "title": "Gallery Demo",
        "goal": "Show your approach in 5 to 7 minutes, and test the projects of the others.",
        "steps": [
            "Before the first rotation, prepare: launch your app from the `demo` tag (`git switch --detach demo`); open the files you will show.",
            "Your 5-7 minutes, in this order: the problem (who, what) · the product, live · one GSE moment (a Gate you "
            "changed, a finding, a refusal) · one lesson · questions.",
            "Two rotations: half of the room presents at their laptop, the other half visits; then swap.",
            "As a visitor: try the product yourself, ask the 3 questions of the visitor grid, write one line per project.",
        ],
        "done_when": "You presented during one rotation and visited during the other, with one line of notes per project visited.",
        "midpoint": "Swap roles.",
        "if_stuck": "The app breaks during the demo? Show the requirements, the tests and the release notes instead: "
                    "the process is what is judged.",
        "debrief": "Which GSE moment did you see most often? Which project would you use tomorrow? (Taken up in the lessons learned.)",
    },
    "lessons": {
        "cycle": "All topics",
        "time": "Day 6 · 15:45 · 50 min",
        "duration": "About 50 minutes",
        "title": "Lessons Learned and Monday Morning",
        "goal": "What you keep, change or drop, and one first concrete step at work.",
        "steps": [
            "Alone, 5 min: three notes — one thing to keep, one to change, one to drop (the agent, the method, your habits).",
            "At your table, 15 min: group the notes; choose the table's top keep, change and drop.",
            "One voice per table: 2 minutes for the room.",
            "Then, alone: your Monday-morning plan — the first thing you will do differently at work, when, "
            "and how you will know it worked.",
            "Tell it to your neighbour in one minute.",
        ],
        "done_when": "Your table's keep / change / drop is reported, and your Monday-morning plan is in the tracking sheet.",
        "midpoint": "The table lists are reported.",
        "if_stuck": "No idea for Monday? Pick one habit of this week: a plan before code, tests first, a branch per task, "
                    "the Gate grid, a README that states its limits.",
        "debrief": "The trainer collects the table lists: they feed the next edition, like your issues labelled `ai4se-ed2`.",
    },
}

ARCHIVED_NOTES = {
    "project_audit": {
        "steps": [
            ("Trainer action", "Learners do it — 12:15-12:45, on their own repository; answers go in the README."),
            ("AI Act risk levels", "EU Regulation 2024/1689: unacceptable (banned), high (hiring, credit, exams…), low or minimal (no obligation, or transparency: Art. 50)."),
            ("Transparency depends on the use (Art. 50)", "The transparency duty does not follow the risk level but the use: an AI that talks with people (a chatbot) must say it is an AI; AI-generated text, images, audio or video must be marked as such; a deepfake must be disclosed. Outside these uses, a low or minimal system has no obligation."),
            ("Commands — npm view react license · pip show requests", "Print the licence of one dependency (Node.js / Python); repeat for each direct dependency."),
            ("Command — git log --all --oneline -- .env", "Lists every commit, on any branch, that touched .env. Empty output = the file was never committed."),
            ("Command — git grep -n -i -E \"api.?key|secret|password|token\"", "Searches the code for those words, ignoring case (-i); .? allows api_key, api-key, apikey. Check that no hit holds a real value."),
            ("Personal data", "GDPR (EU General Data Protection Regulation, 2016), Art. 5: keep the fewest, with a purpose and a retention period."),
        ],
        "check": [
            ("Trainer action", "Read and comment — read « Done when », then the debrief: who found a secret or an unknown licence?"),
        ],
    },
    "gallery_demo": {
        "steps": [
            ("Trainer action", "Learners do it — 13:45 preparation, 14:00 and 14:45 rotations; call the swap at 14:45."),
            ("Command — git switch --detach demo", "Puts the working folder on the commit tagged demo without being on a branch (« detached »): exactly the delivered version."),
            ("GSE moment", "A Gate where the learner decided against the agent, a finding, a refusal."),
        ],
        "check": [
            ("Trainer action", "Read and comment — read « Done when », then the debrief question; keep the answers for the lessons learned."),
        ],
    },
    "lessons": {
        "steps": [
            ("Trainer action", "Learners do it — alone 5 min, table 15 min, one voice per table, then the Monday plan at 16:15."),
            ("Keep / change / drop", "Three short notes: one habit to keep, one to change, one to drop — about the agent, the method, oneself."),
        ],
        "check": [
            ("Trainer action", "Read and comment — collect the table lists: they feed the next edition, with the issues labelled ai4se-ed2."),
        ],
    },
}
