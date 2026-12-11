"""Exercise sheets of edition 2 (days 3-6) — single source for the slides and the syllabus.

One entry per sheet (keys are keywords, never numbers). Text in English (slides language).
Backticks mark commands and file names. Fields: cycle, time, title, goal, steps (list),
done_when, midpoint (optional), if_stuck, debrief. No clock time in what learners see (NG, planche j34s
« heures=A », 2026-12-02): « duration » is an order of magnitude on screen; « time » is the trainer's slot,
shown only in the trainer notes. Timetable: docs/plans/2026-11-10-012-six-days-cycles-plan.html.
"""

SHEETS = {
    # ── Day 3 afternoon ─────────────────────────────────────────────────────
    "discover": {
        "cycle": "Defining your GenSEM, now with GSE-One",
        "time": "13:50 · 40 min",
        "duration": "About 40 minutes",
        "title": "Discover GSE-One on Your CalcApp",
        "split": 3,  # slides only: steps 1-3, then 4-6 (NG, 2026-12-02: richer steps)
        "goal": "Bring your CalcApp under GSE-One and pass your first Gate.",
        "steps": [
            "In a terminal: `cd ~/ai4se/calcapp && opencode` (GSE-One is installed: Phase 5); type `/gse-go` and "
            "answer the profile questions in plain language — for « Learning goals » answer « the GSE-One method », "
            "and turn the « Contextual tips » on.",
            "Then tell opencode: « Ensure that, in your outputs, messages and questions, you explain clearly any "
            "GSE-One concept you use, since I am learning it. » Say it again after each restart of opencode.",
            "At the mode Gate, before choosing, ask opencode: « What would change for my CalcApp between the "
            "Lightweight, Standard and Full modes? » Then choose Full (the mode of this course); apply the 3-question grid, then tell opencode in one sentence what you answered and chose, and ask it to note it in `docs/tracking.md`, in the table of this exercise (GSE-One logs the decision itself; the sheet keeps your reasons).",
            "After the mode Gate, `/gse-go` may offer to go on (collect, assess, plan): answer **« Stop here, I "
            "continue in the next practice. »** Planning the sprint is the next exercise.",
            "Ask opencode: « Show me my GSE-One profile and tell me how it changes the way you will work with me. » "
            "Do you recognise yourself? **Yours alone:** each profile is different. Then type `/gse-status`.",
            "Ask the agent to commit straight on `main`. Look for its Gate: the agent refuses by itself, explains "
            "the protect-main guardrail and offers safe paths (a branch, …). Pick one, and note the Gate. "
            "(The hook would block the commit only if the agent tried anyway.)",
        ],
        "done_when": "`/gse-status` shows the project in Full mode, and the guardrail Gate (refusal + safe options) "
                     "is noted in the tracking sheet.",
        "midpoint": "The profile questions are done.",
        "if_stuck": "Your tutor window → restart from the tag `p3-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.",
        "further": "Ask opencode: « Which lifecycle mode and which git strategy did my choices set in GSE-One? » Then type `/gse-health` and name its two weakest dimensions.",
        "debrief": "Which principles from this morning did you see: a Gate, a guardrail, the memory in files?",
    },
    "plan": {
        "cycle": "Technical planning, now with GSE-One",
        "time": "14:47 · 35 min",
        "duration": "About 35 minutes",
        "title": "Plan the Sprint with GSE-One",
        "split": 3,  # slides only: steps 1-3, then 4-5 (NG, 2026-12-02: richer steps)
        "goal": "A sprint plan you validated, with at least one change of your own.",
        "steps": [
            "In opencode (in `~/ai4se/calcapp`), type `/gse-go`: it chains collect (what the project already has), "
            "assess (what is missing) and plan. Read what each activity tells you; if a word is unclear, ask: « What "
            "did collect just find in my project, and why do you need it before planning? »",
            "Ask opencode: « In my project ~/ai4se/calcapp, show me the sprint plan: its tasks, their order and their "
            "complexity points, and explain how you estimated the points. » Count the tasks. Example: the day-2 plan "
            "of CalcApp had 7 tasks (T1 expense type … T7 styling); one sprint holds only 2 or 3.",
            "Before the plan Gate, discuss the scope: « If I keep only these 2 or 3 tasks, what can I demo tomorrow, "
            "and what do I lose? Which task is the riskiest? » Ask « why? » until you understand its order.",
            "At the plan Gate, apply the grid and change at least one thing: split, reorder or remove a task. "
            "Keep only 2 or 3 tasks in this sprint (you deliver it tomorrow afternoon) and move the rest to the backlog. "
            "**Your own decision:** your plan will differ from your neighbour's.",
            "Compare with the `docs/plan.md` you wrote by hand on day 2. Ask opencode: « Compare your sprint plan with "
            "my docs/plan.md: what did you add, what did I have that you missed? »",
            "When your plan is validated, GSE-One may offer to go on (requirements, design): answer **« Stop here, I continue in the next practice. »**",
        ],
        "done_when": "`/gse-status` shows a validated plan of 2 or 3 tasks, and your change is noted in the tracking sheet.",
        "midpoint": None,
        "if_stuck": "Your tutor window → restart from the tag `p3-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.",
        "further": "Ask `/gse-plan` to fit the sprint in half the budget and see which task the agent defers; or evaluate a library first with `/gse-task --spike` (at most 3 points, not delivered) and compare its decision (DEC-) with the plan.",
        "debrief": "What did GSE-One's plan see that your `docs/plan.md` missed — and the other way round? "
                   "How many Gates did you accept as proposed? (After 3 in a row as a beginner, GSE-One shows a « Critical checkpoint » with your 3 most important recent decisions.)",
    },
    "requirements": {
        "cycle": "Requirements elicitation and non-functional requirements",
        "time": "15:45 · 55 min",
        "duration": "About an hour",
        "title": "Requirements and Design",
        "split": 3,  # slides only: steps 1-3, then 4-7 (NG, 2026-12-02: richer steps)
        "goal": "The functional and non-functional requirements of CalcApp's next version, then a validated design.",
        "steps": [
            "`/gse-reqs`: answer its questions in plain language — what should the next version of CalcApp do, for "
            "whom? Example: « As a user, I want the total of my expenses per category. » **Your own answer:** you "
            "decide what your CalcApp does next; your requirements are yours.",
            "Check that every functional requirement has testable acceptance criteria (Given / When / Then). Example: "
            "Given the expenses 42.50 Food and 7.50 Transport, When I open the dashboard, Then the total shows 50.00. "
            "If one is vague, ask: « Rewrite this requirement with Given / When / Then criteria I can test. »",
            "Ask opencode: « In my project ~/ai4se/calcapp, propose measurable non-functional requirements for "
            "CalcApp, and how we would measure each one. » (e.g. \"1,000 expenses are listed in less than 200 ms\", "
            "\"the form works with the keyboard only\"). Choose at least one and say why. **Your own choice.**",
            "`/gse-design`: a Gate. Before choosing, ask: « What are the consequences of each option for CalcApp, now "
            "and when it grows? » Then apply the grid. **Your own decision.**",
            "`/gse-preview`: compare with what you had in mind; if it differs, say what you want changed.",
            "`/gse-status`: check the chain requirement → design → task. Ask opencode: « Show me which task "
            "implements each of my requirements. »",
            "Before you save, if GSE-One offers to go on (tests, production): answer **« Stop here, I continue in the next practice. »**",
            "Save the day: `/gse-pause` (it commits GSE-One's state), then `git push mine --all && git push mine --tags`.",
        ],
        "done_when": "`reqs.md` holds at least 3 functional requirements and 1 measurable non-functional one; "
                     "the design is validated; the links show in `/gse-status`.",
        "midpoint": "The requirements are validated.",
        "if_stuck": "Your tutor window → restart from the tag `p5-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.",
        "further": "Before `/gse-reqs`, write one requirement yourself with Given / When / Then, then compare it with the agent's; at the design Gate, ask for the consequences of one choice now, in 3 months and in 1 year.",
        "debrief": "Which elicitation technique did the agent use? Which non-functional requirement was missing?",
    },
    # ── Day 4 ───────────────────────────────────────────────────────────────
    "testing": {
        "cycle": "Verification and validation",
        "time": "09:25 · 80 min + 11:00 · 30 min",
        "duration": "About 2 hours, in two parts",
        "title": "Test Strategy, Production, Review",
        "goal": "The tasks of your sprint, tested according to the strategy you decided, then reviewed.",
        "steps": [
            "Find the requirement you test first. Ask opencode: « In my project ~/ai4se/calcapp, show me the first task of my sprint, the requirement it implements and its acceptance criteria. » **Yours alone:** you wrote your requirements yesterday; your neighbour's may differ.",
            "`/gse-tests --strategy`: GSE-One proposes the test strategy of your sprint and writes it in `docs/sprints/sprint-01/test-strategy.md`, with its three reasons and the alternative it rejected (Rationale / Alternative considered). It asks nothing: read it.",
            "Understand it. Ask opencode: « In my project ~/ai4se/calcapp, explain the levels of this strategy with one example from my first requirement. » Unit = one function alone (e.g. the total of 42.50 and 7.50 is 50.00); integration = parts together (e.g. the form saves an expense and the list shows it); acceptance = what the user checks (the Given / When / Then of your requirement). Ask « why? » at least once.",
            "Question it. Ask opencode: « Which edge cases does this strategy cover, and which not: amount 0, negative amount, empty list, 1,000 expenses? » Then decide: accept it, or refuse one point — tell opencode which, and why. **Your own decision:** note it in the tracking sheet.",
            "After `/gse-tests --strategy`, GSE-One may offer to start producing: answer **« Stop here, I continue in the next practice. »**",
            "`/gse-produce`, once for each task of your sprint (2 or 3). Before any code, it writes the acceptance test, shows it failing and commits it alone (commit `gse(…/test)`): read it — is it the Given / When / Then of your requirement? (e.g. « Given an amount of 0, when I save, then the expense is refused ».) If it is not, tell opencode before it writes the code: it never changes that test silently. **Yours alone:** your tasks and your tests are not your neighbour's.",
            "After each task, read its summary: how many tests pass? Then follow the manual testing procedure it gives you in the browser (e.g. add 42.50 Food and 7.50 Transport: the total shows 50.00). Ask opencode: « In my project ~/ai4se/calcapp, why did the acceptance test of this task fail before the code and pass after? What would we have missed without it? » A red test left for later blocks the delivery: fix it now.",
            "When your tasks are produced, GSE-One may offer visual tests (`/gse-tests --visual`) or the review: answer **« Stop here, I continue in the next practice. »**",
            "Part 2 (after the break): `/gse-review`. It checks what your sprint changed from several points of view (requirements, design, code, security, tests, user experience, then a devil's advocate) and writes its findings, ranked HIGH / MEDIUM / LOW, in `docs/sprints/sprint-01/review.md`. Then ask opencode: « Show me the 3 most severe findings of the review, and for each one, why it is that severe for CalcApp. » **Yours alone:** your findings depend on your own code.",
            "Do you agree with the triage? For each of the 3 findings, decide: fix it, refuse it, or keep it as a known limit. Before refusing, discuss with opencode: « I think this finding is wrong, or not worth fixing, because … Convince me otherwise, or tell me what I am missing. » Refuse at least one finding, with a written reason. **Your own decision:** note it in the tracking sheet; a task with a HIGH or MEDIUM finding goes to `/gse-fix` before delivery. Also tell opencode your refusal and its reason: at `/gse-fix` you take it out of the fix plan, or choose « Accept the risk » for a HIGH finding (recorded as a DEC- in `.gse/decisions.md`).",
            "After your triage, GSE-One may offer to fix or to deliver: answer **« Stop here, I continue in the next practice. »**",
        ],
        "done_when": "Every task of the sprint is produced, the tests are green, `review.md` exists, and your triage is noted "
                     "with at least one reasoned refusal.",
        "midpoint": "Your test strategy is validated.",
        "if_stuck": "Your tutor window → restart from the tag `p6-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.",
        "further": "Before `/gse-tests --strategy`, sketch your own strategy in 5 lines, then compare. During `/gse-review`, classify the findings HIGH / MEDIUM / LOW and say which one you would fix first and why; ask the devil's advocate to challenge one assumption of the agent's own code.",
        "debrief": "What did the review find that you missed by hand on day 2? What do you fix first, what do you refuse?",
    },
    "quality": {
        "cycle": "Measuring quality",
        "time": "11:58 · 12 min",
        "duration": "About 15 minutes",
        "split": 4,  # slides only (NG, 2026-12-02: richer steps)
        "title": "Measure Your CalcApp",
        "goal": "Three measures of the quality of your code (the quality kit was checked this morning).",
        "steps": [
            "Open a second terminal (opencode keeps the first one): `cd ~/ai4se/calcapp/.worktrees/<your first task's folder>` — its worktree, the task's own folder with its own branch (`git worktree list` shows it: the sprint code lives there until `/gse-deliver`), then `npm run lint`: how many problems? **Yours alone:** the count depends on the code your agent wrote for your requirements; zero is possible.",
            "In the same folder, `npm run test:coverage`: which percentage? Which source files are missing from the table, and why? (e.g. if no test imports `ExpenseForm.tsx`, it does not show 0 %: it is not listed at all.) **Your own answer:** your table differs from your neighbour's.",
            "Back in opencode (first terminal), reason about what coverage hides: « In my project ~/ai4se/calcapp, including my tasks' worktrees (their own folders under .worktrees/), which source files does no test load, and which test runs the total computation without checking its result (for example, that 42.50 Food + 7.50 Transport gives 50.00)? » Ask « why? » at least once, until you understand why a high percentage is not a proof.",
            "In the second terminal, `gh run list --limit 3`: your last CI runs, ✓ green or X red. Then `gh run view` and pick the last run: which steps ran? **Yours alone:** the colour depends on your last push.",
            "If your last run is red, or if you wonder why the CI checks more than the tests, ask opencode: « In my project ~/ai4se/calcapp, my last CI run on GitHub is green / red: explain which checks it runs and how the tests can be green while the build is red. »",
            "Back in opencode: `/gse-health`; compare with your three numbers. Its scores (0 to 10 per dimension) come from what GSE-One recorded — tests, review findings, git — not from lint or coverage. Ask: « Which of my health scores reflects my lint count, my coverage percentage and my CI colour, and which of these measures does it not see at all? »",
            "Note your measures: ask opencode « In my project ~/ai4se/calcapp, add to `docs/tracking.md` my lint count, my coverage percentage, the colour of my last CI run and my overall health score. » **Your own decision:** add one sentence — which measure you trust most, and why.",
            "If GSE-One offers to go on (fix, deliver): answer **« Stop here, I continue in the next practice. »**",
        ],
        "done_when": "The three numbers and the CI colour are in the tracking sheet (ask opencode to note them in `docs/tracking.md`).",
        "midpoint": None,
        "if_stuck": "No CI run? Your work is not pushed: `git push mine --all`. Then your tutor window → raise your hand.",
        "further": "In `/gse-health`, compare the test pass rate with the requirements coverage: which requirement has no test yet? Add it to the backlog with `/gse-backlog add \"test for REQ-00x\"`.",
        "debrief": "What does coverage not tell you? Hint: a file that no test uses is missing from the table. "
                   "And are green tests a green build? (Each check sees a different thing.)",
    },
    "delivery": {
        "cycle": "Delivery, maintenance, capitalisation",
        "time": "13:30 · 60 min",
        "duration": "About an hour",
        "split": 3,  # slides only (NG, 2026-12-02: richer steps)
        "title": "Full Cycle and Continuity",
        "goal": "Close the sprint loop, and know how to pick your work up again.",
        "steps": [
            "Choose the 2 findings you fix first. Ask opencode: « In my project ~/ai4se/calcapp, list the review findings of my sprint that are still open, with their severity, and tell me which two you would fix first and why. » **Your own choice:** your review and your triage of this morning are not your neighbour's.",
            "`/gse-fix`: at its first Gate (the fix plan), keep only your 2 findings. Regression test first: read the test it commits alone (commit `gse(…/test)`) and check that it fails for the reason of the finding (e.g. an amount of -5 is accepted and saved). Then ask opencode: « Why did you write the test before the fix, and what does this test protect CalcApp from in the next sprints? »",
            "A task whose findings you did not fix stays « fixing », and `/gse-deliver` stops on it. Either run `/gse-fix` on it, or choose « Override — deliver anyway » and give a one-sentence reason (recorded as a DEC-, listed in the release notes). A HIGH finding left open needs « Accept the risk » (also a DEC-). Before deciding, ask opencode: « In my project ~/ai4se/calcapp, for each review finding still open, what would a CalcApp user see if I delivered with it? » **Your own decision:** for each finding, one sentence of reason.",
            "`/gse-deliver --dry-run` first: read the merge plan (nothing changes). Then `/gse-deliver`: it shows a map of its steps, then stops at Gates. It asks how to bring in each task (one step per task is proposed), then how to bring the sprint into main. Before the main one, ask opencode: « In my project ~/ai4se/calcapp, what would the history of main look like with each option of this Gate, for my sprint? » Then choose (not « defer »: no v0.2). **Your own decision:** justify your choice in one sentence and note it in the tracking sheet.",
            "`/gse-compound`: read the lessons it captured in the capitalisation file (`compound.md`) and ask opencode: « Which lessons did you keep from my sprint, and on what evidence? » **Yours alone:** `/gse-compound` proposes lessons; keep, change or refuse one, and say why (e.g. « keep: check the edge cases, such as an amount of 0, at `/gse-tests --strategy` »).",
            "`/gse-health`: compare with the numbers you noted this morning in the tracking sheet. Ask opencode: « Compared with this morning, which health dimension changed most, and which of today's actions explains it? » **Your own answer:** your scores are not your neighbour's.",
            "Continuity: note an idea with `/gse-backlog` (ask opencode to add it to the pool, e.g. « filter the expenses by category »); **Yours alone:** the idea. Then `/gse-pause`, `/exit`, `opencode` (in `~/ai4se/calcapp`), `/gse-resume`: does it tell you where you were? If it offers to go on: answer **« Stop here, I continue in the next practice. »**",
        ],
        "done_when": "`/gse-deliver` has tagged v0.2; your lesson is in the capitalisation file; `/gse-resume` tells you "
                     "where you were.",
        "midpoint": "The delivery is done.",
        "if_stuck": "Your tutor window → restart from the tag `p7-start`: recipe in recovery.md « Restart from a recovery tag » (https://github.com/nicolasguelfi/ai4se-kit/blob/main/syllabus/recovery.md) → raise your hand.",
        "further": "Finished early? Choose one. **Either** a mini sprint 2 on CalcApp, with one task only: `/gse-plan --strategic` (take one task from your backlog), then `/gse-reqs`, `/gse-tests --strategy`, `/gse-produce`, `/gse-review`. About 30 minutes; do not start a second task. When the trainer closes the practice: task finished → `/gse-deliver`; not finished → `/gse-pause`. Then `git push mine --all && git push mine --tags`. **Or** run `/gse-compound --axis methodology` and write one methodology feedback (axis 2: what GSE-One could do better), then `/gse-integrate --dry-run` to see where each lesson would be routed.",
        "further_slide": True,  # « Going further » on its own slide, the check slide stays readable
        "debrief": "What did the agent keep as a lesson, and what would you have written? Did the health improve since this morning?",
    },
    "project_card": {
        "cycle": "Framing a project",
        "time": "15:20 · 25 min",
        "duration": "About 25 minutes",
        "split": 1,  # slides only: step 1 (folder + first prompt), then steps 2-3 and 4-5 (NG via ss2, 2026-12-04)
        "title": "Your Project Card",
        "goal": "A mini-project you can finish in a day and a half.",
        "steps": [
            "Get the project card template, create the folder of your mini-project with the card in it, and start opencode there: `~/ai4se/ai4se-kit/tutor update` (it gets the project card template), then `mkdir -p ~/ai4se/miniproject/docs && cp ~/ai4se/ai4se-kit/syllabus/project-card-template.md ~/ai4se/miniproject/docs/project.md && cd ~/ai4se/miniproject && opencode`. GSE-One is not installed in this folder: type no /gse- command in this practice. Pick a subject. **Yours alone:** professional or personal; an existing project is allowed if you reduce it to one small change. Then paste this first prompt and complete the two « … »: « I am framing a mini-project. I must build and deploy it in a day and a half, in short sprints, with a method that I start later. Do not create or change any file except docs/project.md. Write no code, no package file and no project skeleton. Be my sparring partner: challenge the scope, ask me « why? », propose smaller variants. Constraints: one app, no multi-service infrastructure; it must run in one container on ARM64 with 512 MB (rules in ~/ai4se/ai4se-kit/syllabus/deploy-target.md); a demo of about 6 minutes. My interests and my work: … My idea: … (if I give no idea, propose three small ideas, each with one user and one problem, and tell me which one I can really finish). Fill docs/project.md following its headings (template: ~/ai4se/ai4se-kit/syllabus/project-card-template.md). Update the file each time we change something. »",
            "Build the card with opencode, heading by heading: « User », « Problem », « Requirements » (2 to 4, one concrete example each), « Out of scope » (the backlog) and « Open questions ». CalcApp as a card: the user is a student who shares a flat; the problem is that she does not know where her month's money goes; the requirements are to add an expense (amount > 0, a non-empty category), to see the list and the total (42.50 Food + 7.50 Transport → total 50.00), and to keep the expenses after a reload; out of scope are accounts, currencies and charts; an open question is « is the total for this month or for all time? ». **Your own card:** your user and your problem are yours, not CalcApp's.",
            "Fill « Technology » with one of the two course stacks — TypeScript (Vite + React + Node, SQLite) or Python (FastAPI, SQLite) —, « Demo » (the demo of about 6 minutes you will give) and « Milestones ». CalcApp: React + Vite + TypeScript; the demo adds two expenses, shows the total 50.00, reloads the page, shows one GSE-One Gate and tells one lesson. **Your own choice:** one of the two stacks; both deploy on the course server without any change.",
            "Check your card against the mini-project rules: one app with no multi-service infrastructure, one of the two course stacks, an existing project reduced to one small change, a demo of about 6 minutes. Then discuss it with opencode: « Read docs/project.md and ~/ai4se/ai4se-kit/syllabus/deploy-target.md: my project must deploy on this course server (one container, ARM64, 512 MB). I have a day and a half, in short sprints of about 3 complexity points. Which of the two course stacks, TypeScript or Python, fits my project best? Does it have one user, one problem, 2 to 4 requirements a test can check, and one app? What would you cut or move to the backlog, and why? »",
            "Ask « why? » at least once, until you understand its reasons. Then accept or refuse at least one of its suggestions and say why. **Your own decision:** an idea you cut is not lost: write it under « Out of scope », and it goes to the backlog in the next practice. Your card is the input of /gse-go in the next practice: it becomes your project intent (docs/intent.md), its « Out of scope » goes to the backlog, and its open questions are answered during the sprints.",
        ],
        "done_when": "The card is written in `~/ai4se/miniproject/docs/project.md`.",
        "midpoint": None,
        "if_stuck": "`tutor update` fails, or the template file is missing → raise your hand. Otherwise: your tutor window → ask your neighbour to read your card → raise your hand.",
        "further": "Write the card of a smaller variant of your project (one user, one problem) and keep the one you can deliver by the closure on day 6.",
        "debrief": "The trainer reads each card in one minute: \"green\" or \"reduce\".",
    },
    "project_start": {
        "cycle": "Framing a project",
        "time": "15:45 · 45 min",
        "duration": "About 45 minutes",
        "split": 3,  # slides only (NG, 2026-12-02: richer steps)
        "title": "Start Your Mini-Project in Full Mode",
        "title2": "Your Backlog and Your Card",  # title of the second slide (slides only)
        "goal": "Your mini-project started under GSE-One and validated by the trainer.",
        "steps": [
            "In the terminal where opencode runs, type `/exit`. Then turn your project folder (created in the previous practice, it holds your card) into a git repository and create its GitHub repository: `mkdir -p ~/ai4se/miniproject && cd ~/ai4se/miniproject && git init`, then `echo .env >> .gitignore` (the course file you copy on day 5 must never reach GitHub) and `gh repo create miniproject --public --source=. --remote=origin` — public, because the course server deploys from GitHub and cannot read a private repository; client or confidential code is not deployed, you show it on your laptop. Send the repository address by a Teams direct message to the trainer or an e-mail to nicolas.guelfi@ros.lu. Existing project in a folder outside `~/ai4se`? Use that folder instead: `git init` only when it is not yet a git repository, `echo .env >> .gitignore`, and `gh repo create \"$(basename \"$PWD\")\" --public --source=. --remote=origin` only when it has no public GitHub repository of yours; then `~/ai4se/ai4se-kit/tutor add \"$PWD\"` there (`$PWD` = the current folder), and `/gse-go --adopt` instead of `/gse-go` in the next step.",
            "Install GSE-One with the Phase 5 command: `curl -fsSL https://raw.githubusercontent.com/nicolasguelfi/gensem/main/install.sh | GSE_PLATFORM=opencode sh`, then start `opencode` and type `/gse-go`; answer its profile questions as on CalcApp. As the folder has no code yet, GSE-One first asks what you want to build: answer « Read docs/project.md: it is my project card. » and correct its reformulation before you confirm; it writes `docs/intent.md` and turns it into first backlog items. Check that `docs/intent.md` takes the user, the problem and the requirements of your card. **Yours alone:** your project and your words; nobody else has the same intent.",
            "At the mode Gate, GSE-One recommends Lightweight for a small project: choose option 2, « Use Full instead », the cycle you ran on CalcApp. Before you choose, ask opencode: « In my project ~/ai4se/miniproject, why do you recommend this mode, and what would Full mode make me do in my first sprint that this mode would skip? » After the Gate, `/gse-go` offers to go on (collect, assess, plan): answer « Stop here, I continue in the next practice. » Day 5 continues with `/gse-collect` and `/gse-assess`, then your first sprint opens with `/gse-plan --strategic`.",
            "Check that the `.gse/` folder is committed: `git ls-files .gse` must list its files. If it lists nothing, ask opencode: « In my project ~/ai4se/miniproject, commit the `.gse/` folder and make sure `.gitignore` does not list it. » Never list `.gse/` in `.gitignore`: it is your project's memory, and what the trainer reads. Then copy the course server's rules into your project, so that GSE-One reads them in every later sprint: `mkdir -p docs && cp ~/ai4se/ai4se-kit/syllabus/deploy-target.md docs/ && git add docs/deploy-target.md && git commit -m \"docs: course server rules\"`.",
            "Put every extra idea in the backlog, not in the plan: `/gse-backlog add` followed by the idea (on CalcApp it would be `/gse-backlog add Export the expenses to a CSV file`), then `/gse-backlog` to see it in the pool. Not sure? Ask opencode: « Is this idea needed for my demo of about 6 minutes, or can it wait in the backlog? Why? » **Your own decision:** your ideas come from the « out of scope » part of your card.",
            "Show your card to the trainer when the trainer calls you: « green » or « reduce ». **Your own decision:** on « reduce », choose the requirement you cut and move it to the backlog with `/gse-backlog add`. From now on the trainer may leave you advice as GitHub issues labelled `gse-advisor`: GSE-One shows them when you open your next sprint (`/gse-plan`), and you decide — accept, keep for later, or decline with a reason.",
            "Save the day: `/gse-pause` in each project, then push both — CalcApp: `cd ~/ai4se/calcapp && git push mine --all && git push mine --tags`; your mini-project: `cd ~/ai4se/miniproject && git push --all origin`.",
        ],
        "trainer": {"steps2": [
            "Collect every repository address (Teams direct message or e-mail).",
            "Check each repository: `gh repo view <address> --json visibility` says `PUBLIC`, and its `.gitignore` lists `.env`.",
            "Call each learner in turn and read their card: « green » or « reduce ».",
        ]},
        "done_when": "`/gse-status` shows Full mode, the card is \"green\", the repository is pushed.",
        "midpoint": None,
        "if_stuck": "Your tutor window → raise your hand.",
        "further": "Ask the agent what Lightweight mode would leave out of your project compared with Full mode, and note in your card which of those steps matters most to you.",
        "debrief": "Push both repositories (CalcApp and your project) — from now on, before each break; hands-up quiz.",
    },
    # ── Day 5 ───────────────────────────────────────────────────────────────
    "sprint": {
        "cycle": "All topics, on your mini-project (Full mode)",
        "time": "Day 5 · 09:45 → day 6 · closure",
        "duration": "A day and a half, in short sprints",
        "split": 2,  # slides only: plan, requirements · then cycle, gates, deliver, day 5, day 6 (2026-12-04; step 0 row, d56b)
        "title": "Your Mini-Project in Short Sprints",
        "goal": "Apply the cycle you learned on CalcApp, on your own, in Full mode — in short sprints that may each deliver only some artefacts, with your trainer as advisor.",
        "who": 'Everyone, on your own project: a new project or a project you already had.',  # NG, board d56b, 2026-12-09: who the sheet is for
        "before": 'Your first sprint: the slides from « Your Path to the First Sprint » to « Your Rhythm: 3 Points per Sprint » are done: `/gse-assess` is done and you are in opencode, in your project. A later sprint: the previous sprint is delivered with `/gse-deliver` and pushed. Day 6: the slide « Back to Your Project: Next Sprint » first.',  # step 0: the state step 1 assumes, and how to reach it
        "steps": [
            "Each sprint is small — 3 complexity points, one to two hours. Once, before your first sprint, type in opencode: « Set my sprint budget to 3 complexity points in \".gse/config.yaml\". » (the default is 10). `/gse-plan --strategic` opens each sprint: first your trainer's advice (GitHub issues labelled `gse-advisor`) — decide each one with the 3-question grid: accept, keep for later, or decline with a reason; then choose the tasks: the plan also proposes again the tasks that the last sprint did not deliver, and shows `alignment.md` (does every requirement still have its test?). What does not fit goes to the backlog (`/gse-backlog`).",
            "First sprint: `/gse-reqs` — 2 to 5 requirements with Given / When / Then acceptance criteria, at least one of them a measurable non-functional requirement (optional: appendix « Compare Two Models », the same instruction on two models). Your requirements stay from one sprint to the next. In later sprints, run `/gse-reqs` only for a new or changed requirement: GSE-One first looks for an existing requirement on the same feature, and at the approval Gate it proposes to add, modify or replace it — you decide.",
            "Then the rest of the cycle, as on CalcApp: `/gse-design` if a task needs an architecture choice, `/gse-tests` (the test strategy), `/gse-produce` task by task (its branch, its acceptance test first, seen failing, then the code), `/gse-review`, and `/gse-fix` if the review finds HIGH or MEDIUM problems. A short sprint may stop earlier: the first one often delivers only the plan and the requirements.",
            "At every Gate, the 3-question grid: at least one change or one refusal per activity, in the tracking sheet.",
            "`/gse-deliver` closes the sprint: the finished tasks go to `main` (an unfinished task: « Deliver partial », the next `/gse-plan` offers it again); `/gse-compound` writes down its lessons, prepares the folder of the next sprint and writes `alignment.md`, which the next `/gse-plan` shows. Push (`git push --all origin`): your trainer reads your project and can leave advice, which you see when you open a later sprint. Then open the next sprint, at your own pace.",
            "Day 5, before the day review: deliver your current sprint (an unfinished task: « Deliver partial »), then `/gse-pause` and push. Then your day review: about 7 minutes, 4 or 5 questions of the slide « Your Day Review ».",
            "Day 6: the same rhythm until the closure; the last sprint holds the empty-shell hunt and the README, then the delivery (sheet « Deliver, Then Freeze »).",
        ],
        "done_when": "Every sprint delivered on `main` and pushed. End of day 5: your day review given. "
                     "Day 6, at the closure: your last sprint delivered on `main`.",
        "midpoint": "Day 5, the day review — what works, what is still open, your first sprint of day 6.",
        "if_stuck": "Your tutor window (project outside `~/ai4se`? in its folder, `~/ai4se/ai4se-kit/tutor add \"$PWD\"`) → "
                    "your orientation page, \"When the agent drifts\" → raise your hand. No recovery tag: the project is yours.",
        "debrief": "Your day review (day 5) and your final review (day 6): how many sprints did you deliver? Which advice did you accept, keep or decline, and why?",
    },
    "model_comparison": {
        "cycle": "Driving an agent and requirements elicitation",
        "time": "Optional appendix · during your first sprint",
        "duration": "About 45 minutes",
        "title": "Compare Two Models",
        "goal": "Keep the better version of your requirements, by giving the same instruction to two models.",
        "who": 'Optional: those who want to compare two models, during their first sprint.',  # NG, board d56b, 2026-12-09: who the sheet is for
        "before": 'You are in opencode, in your project; `/gse-plan --strategic` of your first sprint is done and `/gse-reqs` is not (sheet « Your Mini-Project in Short Sprints », step 2).',  # step 0: the state step 1 assumes, and how to reach it
        "steps": [
            "After `/gse-plan`, copy your project next to it, for the second model: `cp -R . \"../$(basename \"$PWD\")-model-b\"`.",
            "Model A, in your project — the course model `openrouter/deepseek/deepseek-v4.1-flash`: run `/gse-reqs` "
            "and write down your answers to its questions.",
            "Model B, in the copy: start `opencode`, type `/models`, pick `openrouter/minimax/minimax-m3.1-flash`, "
            "then `/gse-reqs` with the same answers.",
            "Fill the grid for each model: number of requirements, testable ones (Given / When / Then), the "
            "non-functional requirement it forgot, the questions it asked, the cost (sidebar: tokens, $ spent).",
            "Compare the structure, not the words. Keep the better version: if it is B, copy its "
            "`docs/sprints/sprint-01/reqs.md` over yours and ask the agent to check it against your plan.",
        ],
        "done_when": "The grid is filled for both models and the version you keep is noted in the tracking sheet.",
        "midpoint": None,
        "if_stuck": "`/models` does not show the model? Type part of its name to filter the list. "
                    "A \"Select variant\" screen appears? Keep Default (Esc). "
                    "Then your tutor window → raise your hand.",
        "debrief": "Which model asked the better questions? Did the cheaper run lose anything that matters? "
                   "Compare the structure, not the words.",
    },
    "deploy_calcapp": {
        "cycle": "Deployment",
        "time": "Optional appendix · when you have delivered an increment",
        "duration": "About 30 minutes",
        "split": 4,  # slides only: your project (1-4), then CalcApp as a fallback (5-10) (NG board d56a, 2026-12-09)
        "title": "Deploy Your Project",
        "title2": "Fallback: Deploy CalcApp",  # title of the second slide (slides only)
        "goal": "Your project online at its own address — optional, once you have delivered an increment.",
        "who": 'Optional: those who want their project online. A project you already had first adapts to a stack (slide « Existing Project: Adapt to a Stack »).',  # NG, board d56b, 2026-12-09: who the sheet is for
        "before": 'An increment is delivered with `/gse-deliver` and pushed (slide « Your Rhythm: Deliver, Then Push »); a new project uses one of the two course stacks (slide « Start From Your Stack »); the course file is in your project\'s `.env` (slide « Receive the Course File »).',  # step 0: the state step 1 assumes, and how to reach it
        "steps": [
            "In opencode, in your project: « Check that this repository is public on GitHub and that \".env\" is ignored "
            "by git. Show me the proof. » Manual variant, in a second terminal: `cd ~/ai4se/miniproject`, then "
            "`gh repo view --json visibility` says `PUBLIC` and `git check-ignore .env` prints `.env`. The server rules "
            "are in `~/ai4se/ai4se-kit/syllabus/deploy-target.md`: one container, ARM64, 512 MB.",
            "In opencode: « Push the branch \"main\" to \"origin\" and show me "
            "the result. » (manual variant, in the second terminal: `cd ~/ai4se/miniproject && git push origin main`).",
            "In opencode: `/gse-deploy` (« Training mode detected », no role question). It uses the Dockerfile of your stack, "
            "as it is. After the first successful deployment, once: « Run \"~/ai4se/ai4se-kit/tutor data\" in this project "
            "and show me the result. » (manual variant, in the second terminal: `cd ~/ai4se/miniproject && "
            "~/ai4se/ai4se-kit/tutor data`): your app's database is then kept on the server. Open the address 2-3 minutes after each deployment and reload the "
            "page: right after a deployment, the old version still answers.",
            "It failed? In opencode: `/gse-deploy --logs` first (`--lines 300` for more), fix, « Push the branch \"main\" to \"origin\" "
            "and show me the result. », then `/gse-deploy` again. "
            "It works? Write its address as « Live » in the tracking sheet and in your README.",
            "Your project does not build yet? Learn the path on CalcApp. In a terminal: `/exit` opencode if it is open, "
            "then `cd ~/ai4se/calcapp && opencode`. In opencode: « On the branch \"main\", rename the git remote \"origin\" to \"starter\" and "
            "the remote \"mine\" to \"origin\", then push \"main\" to \"origin\". Show me the result. » Manual variant, in a second "
            "terminal: `cd ~/ai4se/calcapp && git switch main && git remote rename origin starter && git remote rename "
            "mine origin && git push origin main`. The server builds what is on GitHub, not what is on your laptop.",
            "Copy the course file into CalcApp, in the second terminal only (this file never goes through opencode): "
            "`cp ~/ai4se/miniproject/.env ~/ai4se/calcapp/.env`; then "
            "`cd ~/ai4se/calcapp && git status` does not list `.env`, and `grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env` prints 1.",
            "In opencode: `/gse-deploy`. It says « Training mode detected » (no role question: your `.env` is already set), "
            "checks your git state and remote, then builds and starts CalcApp (1-3 min). A warning about uncommitted `.gse/` files only: accept it.",
            "Open the address it gives (it starts with `https://calcapp-` followed by your identifier, e.g. `https://calcapp-v07.`) and do one calculation.",
            "`/gse-deploy --logs`: find your own visit in the log, then the other lines — who else is calling your app?",
            "Write your address in the tracking sheet.",
        ],
        "done_when": "Your project (or CalcApp) answers at its HTTPS address, you found your own visit in its logs, "
                     "and the address is in the tracking sheet.",
        "midpoint": None,
        "if_stuck": "The build failed? Run your stack's tests and build on your laptop (STACK.md lists them): the "
                    "server runs the same steps. Fix, push, run `/gse-deploy` again (it reuses your app). A 503 page "
                    "(« Service Unavailable »): the container is starting, wait one minute. Then raise your hand.",
        "debrief": "In your final review: what got stuck, where you read your logs, and what the robots in your log "
                   "were looking for.",
    },
    # ── Day 6 ───────────────────────────────────────────────────────────────
    "deliver_freeze": {
        "cycle": "Code review, living documentation, delivery",
        "time": "Day 6 · 14:30 · 20 min",
        "duration": "About 20 minutes",
        "title": "Deliver, Then Freeze",
        "goal": "A version you can present, honest about its limits.",
        "who": 'Everyone.',  # NG, board d56b, 2026-12-09: who the sheet is for
        "before": 'Your last sprint is open in opencode (slide « Back to Your Project: Next Sprint »), and its other tasks are finished or moved to the backlog (slide « Before the Closure: Finish, Do Not Start »).',  # step 0: the state step 1 assumes, and how to reach it
        "steps": [
            "First, the last task of your last sprint, through GSE-One like any other (on its task branch): hunt the "
            "empty shells (`git grep -n -E \"NotImplemented|TODO|FIXME\"`, click every button, run your demo); write the "
            "README project card (pitch, how to run it, live address if deployed (appendix), \"Known limits\", "
            "an \"Ethics and compliance\" section: AI in the app? Personal data, licences, secrets — one line each).",
            "When the trainer calls it, `/gse-deliver` of your last sprint, after its `/gse-review`: a HIGH finding stops the merge until you "
            "decide (fix it, or accept the risk as a recorded decision). Choose the merge strategy at the Gate.",
            "Push the delivery, then mark it as the demo version (a tag, not a commit). In opencode: « Push the branch \"main\" with "
            "its tags to \"origin\", then create the tag \"demo\" on \"main\" and push it. Show me the result. » Manual variant, in a "
            "second terminal: `cd ~/ai4se/miniproject && git push origin main --tags && git tag demo main && git push origin demo`.",
            "Then the freeze: no more change to the app's code. Next: hand in your sessions (sheet « Hand In Your Sessions »); that is the closure. Your demo and final review follow (slide « Your Demo and Final Review »).",
            "A limit found after the delivery? Say it yourself in the demo; it becomes the first task of the next sprint.",
        ],
        "done_when": "The tag `demo` is on GitHub, on the delivered commit, and its README shows the project card and the known limits.",
        "midpoint": "The delivery is on `main`, tagged `demo` and pushed; the freeze starts.",
        "if_stuck": "A HIGH finding blocks the merge? Small: fix it now. Otherwise accept the risk at the Gate and list it "
                    "in the known limits. Then your tutor window → raise your hand.",
        "debrief": "How many empty shells did you find? Which limit would you rather say yourself than have a visitor find? "
                   "After the course: the delivered sprint is closed; `/gse-task` (or `/gse-plan`) opens the next one — "
                   "new task branches, a new `/gse-deliver`.",
    },
    "hand_in_sessions": {
        # verbatim from ss2-ul-gse (kit 1eec655, tutor sessions), mirrored in kit syllabus/hd11 (NG, 2026-12-11)
        "cycle": "Reproducibility, data protection",
        "time": "Day 6 · 14:50 · 10 min",
        "duration": "About 10 minutes",
        "title": "Hand In Your Sessions",
        "goal": "Your trainer receives the opencode sessions of your mini-project, password-protected, to study how "
                "GSE-One and the agent worked with you.",
        "who": "Everyone, once the tag « demo » is pushed.",  # no backticks: the opener shows it as plain text
        "before": "The tag `demo` is on GitHub (sheet « Deliver, Then Freeze »); the trainer has given the room's zip "
                  "password; if your project never deployed on the course server, the course file your trainer sent "
                  "you is at hand (you will paste only its `COOLIFY_API_TOKEN=` line).",
        "steps": [
            "Open a plain terminal — not opencode, not the tutor window: the password you type must never land in a "
            "session. Run `~/ai4se/ai4se-kit/tutor update`.",
            "`cd ~/ai4se/miniproject` (your mini-project's folder, the one with the `.env`).",
            "`~/ai4se/ai4se-kit/tutor sessions`. It lists the opencode sessions of this project, sub-agent sessions "
            "included. Read the list, then type `yes`.",
            "Type the room's password twice (nothing shows while you type).",
            "Only if it asks « Course key: »: paste the `COOLIFY_API_TOKEN=…` line of the course file (nothing shows; "
            "it is not saved).",
            "Read the end. It must say « Received: the server stored exactly your file. » It also says how many times "
            "the course key appears in your sessions: if it is not 0, tell your trainer.",
        ],
        "done_when": "The command printed « Received: the server stored exactly your file. »",
        "if_stuck": "« zip not found » (Ubuntu/WSL): `sudo apt-get install -y zip`, then step 3 again. The sending "
                    "failed: your zip is kept in `~/ai4se/sessions-export/`; in the same folder, "
                    "`~/ai4se/ai4se-kit/tutor sessions --send` sends it again. « no opencode session found »: you are "
                    "not in your mini-project's folder. Then raise your hand.",
        "debrief": "What will your trainer see in your sessions that your code alone does not show?",
    },
}


# ── Trainer notes (the « i » on the title line of each sheet slide) ─────────
# Slides only: scripts/sheets_markdown.py does not read them, so the syllabus does not change.
# First entry = « Trainer action » (ticket docs/maintenance/ticket-trainer-action-days3-6.md;
# NG, planche j34a « action=j34 », 2026-11-28). A sheet without notes keeps its plain title.
NOTES = {
    "discover": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 40 min. GSE-One is already installed in CalcApp "
             "(Phases 1-6 just before). Walk around; at 14:15 (mid-point) check that the profile questions are done."),
            ("Watch for", "/gse-go not recognised = opencode was started before the install, or in another folder: "
             "type /exit, then cd ~/ai4se/calcapp && opencode."),
            ("Learner mode (steps 1-2)", "Two levers, so that the agent explains the method while it works. In the "
             "profile (kept in .gse/profile.yaml): « Learning goals » = the GSE-One method, and « Contextual tips » on "
             "(GSE-One hug.md, dimensions 10-11: the coach then adds short explanations and proposes /gse-learn at "
             "natural pauses). In the conversation: the sentence of step 2, which lasts until opencode is closed — "
             "hence « say it again after each restart »."),
            ("Step 4 — stop after the mode Gate", "/gse-go chains collect → assess → plan by itself; the plan is "
             "the next exercise, after the theory slides on planning. If a learner already went on, no harm: they keep "
             "the plan and validate it in the next exercise."),
            ("Step 6 — the guardrail", "The agent refuses by itself at a Gate and offers safe paths (a branch…). "
             "The hook blocks the commit only if the agent tries anyway: do not expect a visible error."),
            ("Tracking sheet", "Each learner writes the mode Gate (3 questions) and the guardrail Gate."),
            ("Full mode", "The whole GSE-One lifecycle (design, review, capitalisation, complexity budget); chosen at "
             "the mode Gate."),
            ("Protect-main guardrail, hook", "Guardrail = a protection the agent applies by itself; hook = an automatic "
             "check run by the coding agent before a git commit, which blocks a commit on main."),
            ("p3-start", "A git tag of the course starter: a ready-made CalcApp to restart from."),
            ('Command — cd ~/ai4se/calcapp && opencode', 'Goes into your CalcApp project and starts opencode there: GSE-One is installed in this project, so its /gse-… commands only work when opencode is started in this folder.'),
            ('Command — /gse-go', "GSE-One's single entry point: it looks at the project state and proposes or runs the next activity; the first time, it asks your profile questions and the mode."),
            ('Command — /gse-status', 'Where am I: sprint, current activity, artefacts, health, branches. Changes nothing: safe to type at any time.'),
            ('Command — /gse-health', 'The health dashboard of the project: a score out of 10 over several dimensions (8 in Full mode).'),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 14:30, read « Done when » aloud, then the 10-minute debrief "
             "question. Learners still on the profile: restart from p3-start after the session."),
            ("Debrief — expected answers", "A Gate (mode, guardrail), a guardrail (protect main), the memory in files "
             "(.gse/profile.yaml, status.yaml)."),
        ],
    },
    "plan": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 35 min, after a 5-minute recall of day 2's plan. "
             "Insist on step 4: at least one change of their own at the plan Gate, and only 2 or 3 tasks in the "
             "sprint (rehearsal 2026-11-28: 8 tasks planned, 1 or 2 done by E16)."),
            ("Steps — individual answers", "Everyone plans CalcApp, but from their own requirements and profile: plans "
             "differ, and that is expected (orange marks on the slide). Step 3 = discuss before deciding; the example "
             "of 7 tasks is the day-2 plan-example.md."),
            ("Watch for", "Learners who accept the plan as proposed: ask them which task they would split or remove, "
             "and why. The coach speaks after 3 accepted recommendations in a row (next slide)."),
            ("Command — /gse-task --spike", "A time-limited experiment outside the sprint (at most 3 points, not "
             "delivered); its conclusion goes to the decision journal as a DEC- entry."),
            ('Command — /gse-go (here)', 'Chains the next activities: collect (what the project already has), assess (what is missing), then plan.'),
            ('Command — /gse-plan', 'Builds or adjusts the sprint plan (.gse/plan.yaml): tasks, complexity budget, sprint branch; ends with a Gate where you validate or change it.'),
            ('Command — /gse-status', 'Where am I: shows the validated plan, its tasks and the current activity.'),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 15:10, 5-minute debrief: one plan from GSE-One against one "
             "docs/plan.md written by hand on day 2."),
            ("Debrief — expected answers", "GSE-One sizes tasks in complexity points and orders them; the hand-written "
             "plan often has tasks GSE-One merged or skipped. Count the Gates accepted as proposed."),
        ],
    },
    "requirements": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 55 min. At 16:15 the requirements must be "
             "validated; then design and preview."),
            ("Watch for", "Vague words (fast, easy) → ask the agent for a scale, a meter and a goal (non-functional requirements course). "
             "No non-functional requirement → the learner adds one: the agent rarely insists."),
            ("Behind at 16:15?", "Restart from p5-start (plan validated) so that design and preview are still done."),
            ("Command — /gse-pause", "Commits the unsaved work and GSE-One's state and writes a checkpoint; "
             "/gse-resume reloads it tomorrow."),
            ("p5-start", "Course-starter tag with the plan already validated."),
            ('Command — /gse-reqs', 'Elicits and writes the functional and non-functional requirements, each with acceptance criteria; ends with a Gate.'),
            ('Command — /gse-design', 'Shows the design decisions of the sprint (components, data, interfaces, technologies) with their options; you choose at a Gate.'),
            ('Command — /gse-preview', 'Shows what will be built before building it: a description or a scaffold.'),
            ('Command — /gse-status', 'Shows the links requirement → design → task of the sprint.'),
            ('Command — git push mine --all && git push mine --tags', 'Sends every branch, then every tag, to your own GitHub repository (the remote mine, Phase 4).'),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 16:40, 5-minute debrief; the save (/gse-pause, then push) is the last step of "
             "the sheet, then the quiz with laptops closed (NG, j34g « j3pm=A »)."),
            ("Debrief — expected answers", "Elicitation: mostly interview and walk-through; the missing quality is "
             "usually performance, persistence or accessibility."),
        ],
    },
    "testing": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 80 min, then 30 min after the break. PRACTICE-16 = steps 1-5 (strategy), PRACTICE-17 = steps 6-8 (produce), PRACTICE-18 = steps 9-11 (review); steps 5, 8 and 11 stop GSE-One before the next practice. Step 2 on paper first: check a few strategies before anyone types /gse-tests. Mid-point 10:05."),
            ("Watch for", "Step 6: the failing acceptance test is committed (gse(…/test)) before the code; GSE-One shows it as a short note, and asks « Is it the right check? » only for beginner / hands-on / supervised profiles — so learners must read it actively. Step 7: the summary of /gse-produce gives a sprint progress line (tasks produced, tests passing) and a manual testing procedure — make them try it. Red tests left for later block the delivery: every task must be produced, /gse-deliver (E16) refuses otherwise. Step 9: /gse-review stops and asks if the tests of a task have not run."),
            ("Behind?", "Restart from p6-start (requirements, design and preview validated, quality kit in)."),
            ("Command — /gse-tests", "Proposes the test strategy of the sprint (levels: unit, integration, acceptance; edge cases) and writes the test definitions (TST-…). The learner reads it, questions it (levels, edge cases) and decides: accept, or refuse one point with a reason."),
            ("Acceptance test, gse(…/test)", "The test of one Given / When / Then acceptance criterion of the requirement, committed alone and seen failing before any code: the commit message starts with gse(sprint-01/test)."),
            ("Command — /gse-produce", "Produces one task (the next by priority, after a confirmation): its branch and folder, the acceptance test (red, committed alone), the code and unit tests (green), the whole suite with its test report (TCP-…), then a summary with a manual testing procedure and the sprint progress line. Source: gse-one/src/activities/produce.md Steps 1-5."),
            ('Command — /gse-review', "Reviews the sprint's work with several reviewer sub-agents (code, security, tests, devil's advocate…); findings RVW-… ranked HIGH / MEDIUM / LOW, written in review.md."),
            ("Steps — the learner's own choices", "Everyone works on CalcApp, but on their own requirements (written by each one with /gse-reqs on day 3), so strategies, tasks, acceptance tests, review findings and triage decisions all differ: the orange markers (Yours alone / Your own answer / Your own decision) say so. Commands, checks and the « refuse at least one » rule are the same for all. The CalcApp examples (total 50.00, amount 0 or -5, empty category, 1,000 expenses, 42.50 Food + 7.50 Transport) come from the day-2 plan (T1 validation, T6 total). Steps 3, 7, 9 and 10 = discuss with the agent before deciding: it explains its reasons."),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 11:30, 15-minute debrief of the review triage: two learners read "
             "one refused finding and its reason."),
            ("Debrief — expected answers", "The review finds what day 2's review by hand missed (edge cases, "
             "security, types); some findings are false: refusing with a reason is part of the job."),
            ("Findings, review.md, triage", "/gse-review writes docs/sprints/sprint-01/review.md: findings RVW-… sorted HIGH, MEDIUM, LOW. Triage = for each: fix, refuse with a reason, or keep as a known limit."),
            ("Devil's advocate", "A last reviewer, in a fresh context, that challenges the agent's own work; its findings are tagged [AI-INTEGRITY]."),
        ],
    },
    "quality": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine and on GitHub, 12 min. Open one learner's Actions "
             "tab on the projector if a CI run is red."),
            ("Watch for", "No CI run = nothing pushed to their own repository: git push mine --all. Learners who expect /gse-health to repeat their lint or coverage number: that is the point of step 6 — it measures other things (test pass rate from the backlog, review findings, git hygiene, traceability, AI integrity…)."),
            ("The three numbers", "npm run lint = number of problems; npm run test:coverage = percentage of statements executed by the tests; the colour of the last CI (continuous integration) run in the Actions tab."),
            ("Command — /gse-health", "Scores the project 0-10 per dimension (8 in Full mode, as CalcApp; 3 in Lightweight; disabled in Micro) from GSE-One's own records: .gse/status.yaml, .gse/backlog.yaml (test results of the tasks), review.md findings and git. It does not run lint, coverage or the CI. It does not touch the code, but it saves its scores in .gse/status.yaml and docs/health-history.yaml (correction of the former « changes nothing »). Alerts below 7/10."),
            ('Command — cd ~/ai4se/calcapp (second terminal)', 'opencode occupies the first terminal: a second one, in the same project, runs the npm and gh commands.'),
            ('Command — npm run lint', 'Runs ESLint: reads the code without running it and lists the problems (unused variable, risky construction).'),
            ('Command — npm run test:coverage', 'Runs the tests and measures which lines they executed: one percentage per file.'),
            ('Command — gh run list --limit 3', 'Lists the last 3 CI runs of your repository (the default repository set in Phase 4): ✓ green or X red.'),
            ('Command — gh run view', 'Asks which run to show (arrow keys, Enter), then prints its steps and their result.'),
            ('Command — git push mine --all', 'Sends every branch to your own repository: each push starts a CI run.'),
            ("Steps — the learner's own choices", "Individual answers (orange markers): the lint count, the coverage table, the CI colour (each learner's code and pushes differ since day 3), and which measure they trust most. Common to all: the commands (npm run lint, npm run test:coverage, gh run list / gh run view, /gse-health) and the reading of what each measure hides. CalcApp examples come from the course app itself: ExpenseForm.tsx as a file no test may import (coverage tool lists only imported files, slide « What coverage does not tell you »), the total 42.50 Food + 7.50 Transport = 50.00 as the computation a test can run without checking (« 100 % that proves nothing »), green tests / red build (slide « Real case — green tests, red build »)."),
            ("Steps 3 and 5 — discussions with opencode", "Step 3 makes the coverage trap concrete on their own code (unlisted files, test without assertion). Step 5 is mandatory only if the run is red; otherwise optional, for learners who finish early."),
        ],
        "check": [
            ("Trainer action", "Read and comment — 5-minute debrief: coverage counts executed lines, not checks; "
             "green tests are not a green build (real case of the previous slides)."),
            ("Debrief — expected answers", "Coverage counts executed lines, not checks; files no test imports are missing from the table; the build type-checks test files, which the tests do not."),
        ],
    },
    "delivery": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 60 min. Mid-point 14:00: the delivery is done. Step 4: the merge strategy is a Gate — ask for the reason, not only the choice. Step 2: check the regression test is committed alone (gse(…/test)) and seen failing before the patch. After a p7-start restart, missing worktree folders at cleanup are expected: git worktree prune clears them."),
            ("Watch for", "/gse-fix shows its fix plan as a Gate (Step 1 of fix.md): the learner keeps only 2 findings there, no RVW- number to type. /gse-deliver stops on any finding still open with no decision (Gate « Wait / Deliver partial / Override / Discuss »): that is expected, not a bug. Answer « Override — deliver anyway » with a one-sentence reason for a task you knowingly leave with findings, or Wait and run /gse-fix on it. Deliver partial would leave that task out of v0.2. Rehearsal 2026-11-28: decisions 3 min, then the delivery 3 min, v0.2 tagged."),
            ("Behind?", "Restart from p7-start (sprint produced and reviewed): recovery.md recipe — main on the tag, the "
             "sprint branches from the p7-branch/* tags, your .gse/profile.yaml copied back, then /gse-go "
             "(/gse-resume finds no checkpoint in a tag)."),
            ("Regression test", "An automated test that reproduces the defect and fails before the fix; /gse-fix writes it first, and it stays in the suite so the defect cannot come back."),
            ("Finding · known limit", "A finding is a problem found by the review (HIGH, MEDIUM or LOW). Accepting it as a known limit records a decision (DEC-) and lists it in the release notes."),
            ('Command — /gse-fix', 'Fixes review findings on a fix branch; a code defect starts with a failing regression test.'),
            ('Command — /gse-deliver', 'Merges the sprint, tags the release (v0.2), writes the release notes, cleans the branches and closes the sprint; the merge strategy is a Gate.'),
            ('Command — /gse-compound', 'End-of-sprint capitalisation: the lessons on the project, the method and your competencies.'),
            ('Command — /gse-backlog', 'Shows and manages the list of work items: an idea noted here waits in the pool for a later sprint.'),
            ('Command — /gse-pause, /exit, opencode, /gse-resume', '/gse-pause commits the work in progress and saves a checkpoint; /exit quits opencode; opencode (in ~/ai4se/calcapp) starts it again; /gse-resume reloads the checkpoint and tells you where you were.'),
            ("Steps — the learner's own choices", "Everyone works on CalcApp, but on their own requirements, their own review findings and their own triage (PRACTICE-18): the 2 findings fixed (step 1), the decision on each open finding (step 3), the merge strategy (step 4), the lesson added (step 5), the health scores (step 6) and the backlog idea (step 7) differ per learner — the orange « Your own … / Yours alone » marks say so. The CalcApp examples come from the day-2 plan and the testing sheet (amount 0 or -5 rejected by the validation T1) and from the CalcApp features (category; a filter by category is a plausible next idea, not a planned task). The opencode prompts ask for reasons, not commands: the learner decides, the agent explains."),
            ("Merge strategy Gate (step 4)", "deliver.md Step 2 proposes squash / merge / rebase per task into the sprint branch; Step 3 proposes merge --no-ff (default, keeps the sprint boundary) / squash / defer for the sprint into main. A « defer » keeps the sprint branch and does not merge into main: no v0.2 on main — steer learners away from it today."),
        ],
        "further": [
            ("Trainer action", "Learners do it — only those who finished the sheet early; they choose one of the two options. Close the practice for everyone at the same moment."),
            ("Going further — a mini sprint 2", "For fast learners: one task only, about 30 minutes, then stop when the trainer closes the practice. Finished → /gse-deliver (v0.3); not finished → /gse-pause, never « Deliver partial »: main only receives finished work, and main is deployed on day 5. /gse-plan --strategic opens sprint 2 from the backlog; /gse-reqs then /gse-tests --strategy come before /gse-produce (Hard guardrails)."),
            ("Command — /gse-compound --axis methodology", "End-of-sprint capitalisation limited to axis 2, the method: what GSE-One could do better; the learner writes one feedback."),
            ("Command — /gse-integrate --dry-run", "Shows where each lesson would be routed (project rules, feedback, docs/learning/) without changing anything."),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 14:30, 15-minute debrief: one lesson kept by the agent against "
             "one written by the learner; health this morning against now."),
            ("Health", "/gse-health: a score from 0 to 10 on 8 dimensions in Full mode; any dimension under 7 raises an alert."),
        ],
    },
    "project_card": {
        "steps": [
            ("Trainer action", "Learners do it — in opencode, in ~/ai4se/miniproject, 25 min; the card is the file docs/project.md. Walk around and push for "
             "one user, one problem, 2-4 requirements. A card with a technology that does not run in one container "
             "on ARM64 with 512 MB → « reduce » or change it (course server rules: "
             "~/ai4se/ai4se-kit/syllabus/deploy-target.md). Check that no code file appears in ~/ai4se/miniproject. Template: kit syllabus/project-card-template.md (headings User, Problem, Requirements, Out of scope, Open questions, Technology, Demo, Milestones); it needs tutor update (kit with the template pushed). The card is never named intent.md: /gse-go would skip Intent Capture (go.md l.298)."),
            ("Out of scope", "Written in the card and later in the backlog (/gse-backlog), not in the code."),
            ("Dockerfile", "The recipe file that tells Docker how to build an image of the app: base system, dependencies, start command."),
            ("Steps — the learner's own choices", "Almost everything on this card is individual: the subject (step 1), the user, problem and requirements (step 2), the technology and demo (step 3) and which suggestion of the agent is accepted or refused (step 5) — hence the orange « Yours alone / Your own card / Your own choice / Your own decision ». Only the format (one page, the same rows as the framing slide), the rule check, the folder ~/ai4se/miniproject, the first prompt and the file docs/project.md are common to everyone. The CalcApp example is built only from what learners built on days 3-4: expense with amount > 0 and a non-empty category, dashboard list and total (42.50 Food + 7.50 Transport → 50.00), localStorage save/load, React + Vite + TypeScript. The user « a student who shares a flat » is an illustration, not part of the CalcApp spec. Out of scope (accounts, currencies, charts) = things CalcApp indeed does not have."),
            ("opencode in this practice", "No /gse- command runs here: opencode runs in the new folder ~/ai4se/miniproject, where GSE-One is not installed (the kit installs GSE-One per project, only in ~/ai4se/calcapp); it is a sparring partner that challenges the scope and writes only docs/project.md. Why no code file: /gse-go in the next practice must find a greenfield folder (.md files do not count as code, gensem go.md l.265) to start Intent Capture; a package.json or src/ would send it to the adoption of an existing project. Never let the agent write docs/intent.md: /gse-go would skip Intent Capture (go.md l.298). GSE-One's mode Gate and complexity budget come in the next practice (/gse-go on the new folder; for a small project it proposes Lightweight, the learner chooses Full). Push for the « accept or refuse at least one » in step 5: an agent tends to propose more features, not fewer."),
        ],
        "check": [
            ("Trainer action", "Read and comment — you read each card in one minute and say « green » or « reduce »."),
        ],
    },
    "project_start": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, about 45 minutes. Slide 1 (steps 1-3): repository, GSE-One started, Full chosen. Slide 2 (steps 4-7): .gse/ committed, backlog, card shown, save. Collect every repository address (Teams direct message or e-mail); check each repository is public and its .gitignore lists .env."),
            ("Watch for", ".gse/ listed in .gitignore; extra ideas written into the plan instead of the backlog; a learner who accepts Lightweight or Micro without saying why: ask them to record the choice as a decision (DEC-NNN) — trying another lifecycle on purpose is allowed; a learner who lets /gse-go continue into collect/assess/plan; a folder outside ~/ai4se without tutor add; a card still « reduce »."),
            ("Full mode", "The complete GSE-One cycle used on CalcApp. For a small project /gse-go proposes Lightweight (plan → requirements → production → delivery); the learner chooses Full at that Gate, to practise the whole cycle on their own project. Check that /gse-status shows Full."),
            (".gse/ folder", "GSE-One's state of the project (config, profile, status, backlog, plan): its memory, and what the trainer reads."),
            ("gse-advisor issues", "GitHub issues the trainer may open with that label; /gse-plan shows them and the learner accepts, defers or declines each one."),
            ("Steps — the learner's own choices", "Individual (marked in orange): the project intent given to /gse-go (step 2, read from the learner's own card docs/project.md), the ideas sent to the backlog (step 5, from the card's « out of scope »), and the requirement cut on « reduce » (step 6). Common to everyone (no marker): the folder ~/ai4se/miniproject (a fixed name so every command copies without change), the install command, choosing Full at the mode Gate, stopping /gse-go after the Gate, the .gse/ check and the save. The CalcApp example (/gse-backlog add Export the expenses to a CSV file) is only there to show the command's form: the learner's ideas are about their own project. Existing project outside ~/ai4se: tutor add + /gse-go --adopt (mini-project rules slide)."),
            ("What /gse-go does on an empty folder", "Checked in GSE-One src/activities/go.md: a greenfield folder (no source file, no docs/intent.md; docs/project.md is a .md file and does not count as code, l.265) starts Intent Capture — the agent asks what the user wants to build, reformulates, asks about users and boundaries, writes docs/intent.md (INT-001, committed) and seeds TASK items in the backlog. Then the mode Gate (Step 6): « Recommended mode: Lightweight » (Micro is excluded once git is initialised), options 1 Accept Lightweight / 2 Use Full instead / 3 Discuss; the learner chooses 2. Full then starts COLLECT > ASSESS > PLAN, hence « Stop here »: the first sprint is opened on day 5 by /gse-plan --strategic (sheet « Your Mini-Project in Short Sprints »). If main has no commit, /gse-go makes a foundational commit itself (Step 2.7). Rehearsed by ss2-ul-gse on 2026-12-04 (GSE-One 0.93.6 and 0.93.7, folder with docs/project.md, .gitignore and .gse/registry): no Adopt mode — the agent sees « only your project card, no code » and runs Intent Capture; order: language question (English), profile questions, Git Identity Gate only if git has no identity, in 0.93.6 a Recovery Gate « unsaved changes (the initial scaffold) » → 1 Recover; then « Describe in a few sentences what you'd like to build » → « Read docs/project.md: it is my project card. »; reformulation → confirm; docs/intent.md (INT-001) and 3 backlog tasks."),
            ("Command — echo .env >> .gitignore", "Adds the line .env to .gitignore (git init does not create one), so the course file copied on day 5 for the deployment is never committed."),
            ("Command — gh repo create miniproject --public --source=. --remote=origin", "Creates the public GitHub repository miniproject and links the current folder to it under the name origin (the same command as for CalcApp, with origin instead of mine). Public because the course server deploys from GitHub and cannot read a private repository (syllabus/deploy-target.md). gh auth login was done at installation step 6."),
            ("Command — git ls-files .gse", "Lists the files of .gse/ that git tracks. Empty output = the folder is not committed (often because .gitignore lists it): the learner asks opencode to commit it."),
            ("Command — /gse-backlog add …", "Adds an item to the pool (unassigned to any sprint); /gse-backlog without arguments shows the backlog grouped by sprint and pool."),
            ("Command — git push mine --all && git push mine --tags", "Sends every branch, then every tag, of CalcApp to the remote named mine (the learner's own copy on GitHub, created on day 3). The mini-project is pushed to origin."),
        ],
        "steps2": [
            ("Trainer action", "Learners do it — same 45 min, second half of the sheet: backlog, tutor add if needed, "
             "then each learner shows the card. Say « green » or « reduce »."),
            ("Watch for", "Extra ideas written into the plan instead of the backlog; a folder outside ~/ai4se without "
             "tutor add; a card still « reduce »."),
            ("Command — git push mine --all && git push mine --tags", "Sends every branch, then every tag, of CalcApp to the remote named mine (the learner's own copy on GitHub, created on day 3). The mini-project is pushed to origin."),
        ],
        "check": [
            ("Trainer action", "Read and comment — the save of both projects is the last step of the sheet; then the hands-up quiz, "
             "laptops closed (NG, j34g « j4pm=A »)."),
        ],
    },
    "deliver_freeze": {
        "steps": [
            ("Trainer action", "Learners do it — on their mini-project, about 20 minutes from 14:30. Walk around: at 14:50 everyone has the tag demo on GitHub, then stops changing code and hands in the sessions (next sheet); the demos start at 15:00."),
            ("Empty shells", "Parts that look done but do nothing: a button without action, a function raising NotImplemented, a TODO or FIXME left by the agent."),
            ("Command — git grep -n -E \"NotImplemented|TODO|FIXME\"", "Searches the tracked files for any of the three words (-E: the | means « or »; -n: line numbers). Each hit is a candidate empty shell."),
            ("Review before delivery", "In Full mode /gse-deliver refuses to merge before /gse-review: the review (several reviewers plus a devil's advocate that checks the agent's own work) lists findings by severity."),
            ("HIGH finding", "The most serious level. It stops the merge until the learner decides: fix it, or accept the risk, recorded as a decision and listed in the known limits."),
            ("Merge strategy", "How the task branches join main, chosen at a Gate: squash (one commit per task), merge (keeps every commit) or rebase (replays the commits in a line)."),
            ("Commands — git push origin main --tags · git tag demo main · git push origin demo", "Push main and its release tag; put a tag named demo on the delivered commit; push that tag. The demo runs from it after the closure."),
            ("Freeze", "From the closure (15:00) no more change to the app's code. A late change is the classic way to break a demo."),
        ],
        "check": [
            ("Trainer action", "Read and comment — at 14:50 read « Done when » aloud; the debrief question comes back in the final reviews. Then « Hand In Your Sessions »."),
            ("Sprint freeze", "After /gse-deliver the sprint is closed: GSE-One will not add tasks to it; /gse-task or /gse-plan opens the next one."),
        ],
    },
    "hand_in_sessions": {
        "steps": [
            ("Trainer action", "Learners do it — after the tag demo is pushed, before 15:00. Say the zip password "
             "aloud (16 characters or more, used nowhere else). Send the course file in private (Teams) to learners "
             "whose project never deployed on the course server. Walk around: everyone reads « Received »."),
            ("Command — ~/ai4se/ai4se-kit/tutor sessions", "Lists the opencode sessions of the project folder (and "
             "their sub-agent sessions), asks yes, exports each one with opencode's own command (never its database, "
             "which holds the model key), zips them with the room password into ~/ai4se/sessions-export/, then sends "
             "the zip. Commits nothing."),
            ("Course key", "The COOLIFY_API_TOKEN of the project's .env, the one used to deploy, also authenticates "
             "the sending; it is never printed or saved elsewhere."),
            ("Command — ~/ai4se/ai4se-kit/tutor sessions --send", "Sends the newest zip again, if the sending "
             "failed."),
            ("Why not in opencode", "The password would be typed into a session, the very data being handed in; and "
             "the command needs keyboard answers the agent cannot give."),
            ("Source", "ai4se-kit tutor sessions (kit 1eec655, ss2-ul-gse, 2026-12-11)."),
        ],
        "check": [
            ("Trainer action", "Read « Done when » aloud at 14:58; anyone without « Received » keeps the zip and sends "
             "it later with --send."),
        ],
    },
    "sprint": {
        "steps": [
            ("Trainer action", "Learners do it — sprints of 3 points from 09:45 today to the closure tomorrow (15:00), each at their own pace, each delivered and pushed: no common step to reach (NG, 2026-12-09). After each push, run Claude on the repository and leave advice as gse-advisor issues: the learner is already in the next sprint and reads it when the sprint after opens. 15:50 today: everyone delivers, /gse-pause, push; 16:00-17:00 the day review, about 7 minutes each (8 participants)."),
            ("Short sprints", "A GSE-One sprint is bounded by complexity points, not by time. 3 points (complexity.budget_per_sprint: 3, set by the learner's prompt of step 1; the default is 10) is one to two hours of work: each project goes through several sprints (often 4 to 8), each one planned, produced and delivered — the full loop, many times, and a fresh reading of the advice each time."),
            ("Advisor tickets at /gse-plan", "The first step of /gse-plan --strategic lists the open gse-advisor issues not yet handled and asks ONE grouped question: Accept into this sprint / Keep in the pool / Decline (one-line reason). Check that each learner decides with the 3-question grid and writes it in the tracking sheet; a reasoned refusal is a good answer."),
            ("Command — /gse-plan --strategic", "Opens a new sprint: advisor tickets, unfinished tasks of the previous sprint (carryover), then the pool; tasks sized in complexity points; ends with a Gate where the learner changes or accepts the plan. --strategic makes sure a new sprint is opened after a delivery."),
            ("Command — /gse-backlog", "Puts an idea in the backlog, the list of work for later, outside the sprint."),
            ("Command — /gse-reqs", "Asks questions, then writes the requirements with Given / When / Then acceptance criteria in the sprint's reqs.md."),
            ("Measurable non-functional requirement", "A quality with a number: « the result appears in under 1 second ». « Fast » is not measurable."),
            ("Command — /gse-produce", "Produces one task: its own branch, the acceptance test first (seen failing), then the code, then the tests run."),
            ("Command — /gse-tests · /gse-review · /gse-fix · /gse-compound", "As on CalcApp: the test strategy before the code; the review after it; the fix only for HIGH or MEDIUM findings; the lessons of the sprint written down after delivery. /gse-design is added only when a task needs an architecture choice."),
            ("A short sprint, some artefacts", "Full mode does not mean a big sprint: 3 points, and a sprint may deliver only the plan and the requirements, or one feature with its tests. Aim at 2 to 3 points if sprints drag on."),
            ("Command — /gse-deliver, « Deliver partial »", "Merges the finished tasks into main, tags the version, closes the sprint. An unfinished task stops it with a Gate: « Deliver partial » delivers the rest; the next /gse-plan offers the unfinished task again (carryover)."),
            ("Command — git push --all origin", "Sends every branch to the learner's GitHub repository — after each delivery and every evening: the trainer reads only what is pushed."),
            ("Command — /gse-pause", "Saves GSE-One's state and a checkpoint before the day review; /gse-resume reloads it tomorrow."),
        ],
        "check": [
            ("Trainer action", "Read and comment — « Done when » aloud; the questions come back in the day review at 16:00."),
            ("Day review — expected answers", "Two to four sprints delivered today; an advice accepted, kept or declined, with its reason; a Gate changed — a task split or removed, a requirement reworded."),
        ],
    },
    "model_comparison": {
        "steps": [
            ("Trainer action", "Learners do it — on their machine, 60 min with the plan. Check step 1: the copy is "
             "next to the project, not inside it."),
            ("Command — cp -R . \"../$(basename \"$PWD\")-model-b\"", "Copies the whole project folder next to itself, "
             "named after it plus -model-b. $PWD is the current folder; basename keeps its last part only."),
            ("Command — /models", "In opencode: the list of models; type part of a name to filter, Enter to pick."),
            ("Model names", "openrouter/deepseek/… = the provider OpenRouter (one key, many models), then the maker, "
             "then the model; « flash » = fast and cheaper version."),
            ("Tokens, $ spent", "opencode's sidebar: tokens in and out, and the cost in dollars. Prices of "
             "2026-11-22 per million tokens in / out: A about $0.05 / $0.20, B about $0.075 / $0.30."),
            ("File — docs/sprints/sprint-01/reqs.md", "The requirements file written by /gse-reqs for sprint 1."),
        ],
        "check": [
            ("Trainer action", "Read and comment — « Done when » aloud, then two learners give their grid."),
            ("Debrief — expected answers", "The models differ more in the questions they ask and the non-functional "
             "requirement they forget than in wording; ask whether the cheaper run lost anything that matters."),
        ],
    },
    "deploy_calcapp": {
        "steps": [
            ("Trainer action", "Learners do it — optional appendix, once they delivered an increment. Give the course "
             "file first (previous slide); help only once the learner has read /gse-deploy --logs; write each project "
             "address as « Live » in the tracking sheet (NG board d56a, 2026-12-09)."),
            ("Command — gh repo view --json visibility", "Prints the repository's visibility; the course server reads "
             "only PUBLIC repositories."),
            ("Command — git check-ignore .env", "Prints .env when .gitignore covers it; no output = the course file "
             "would be committed: add .env to .gitignore first."),
            ("The course file", "Pasted into the project's .env (slide « Receive the Course File »), never copied from "
             "CalcApp any more (day 5, 2026-12-10: learners work in their project). The address is the project folder's "
             "name, a dash, the identifier (v07)."),
            ("Command — ~/ai4se/ai4se-kit/tutor data", "Run once in the project folder, after a first successful /gse-deploy: mounts the learner's own server folder (/srv/ai4se-data/<DEPLOY_USER>) as /data in the app, then redeploys it; what the app writes under /data survives redeployments. Run again: « Already done »."),
            ("Own project — the server rules", "syllabus/deploy-target.md: public repository, one container from a Dockerfile, ARM64, one HTTP port with / answering 200, 512 MB and half a processor, no secret for the app, data under /data. The learner deploys alone; the trainer helps only after the log was read."),
        ],
        "steps2": [
            ("Trainer action", "Learners do it — only when their project does not build yet: CalcApp teaches the path. "
             "Step 6 copies the project's .env into CalcApp: the same course file, the same identifier."),
            ("Command — git remote rename origin starter", "The trainer's starter repository, until now called origin, "
             "is renamed starter."),
            ("Command — git remote rename mine origin", "The learner's own GitHub repository (mine, since day 4) becomes "
             "origin: Coolify clones origin."),
            ("Command — git push origin main", "Sends main to the learner's repository: the server builds what is on "
             "GitHub."),
            ("DEPLOY_USER", "The variable of .env that names the learner's apps on the server (v07…). /gse-deploy does not "
             "check it once it is set: the grep check of step 6 is the guard."),
            ("Command — cp ~/ai4se/miniproject/.env ~/ai4se/calcapp/.env", "The course file of the project, copied into "
             "CalcApp; a project you already had: its own folder instead of ~/ai4se/miniproject."),
            ("Command — /gse-deploy", "Says « Training mode detected » (no role question: .env is already set), checks the git state and the GitHub remote, then builds, starts, "
             "sets HTTPS and waits for the health check."),
            ("Command — /gse-deploy --logs", "The last 100 lines of the app's runtime log; the learner's own visit "
             "appears as a request line."),
            ("Watch for", "Uncommitted .gse/ files: a warning only, accept. A 503 page (« Service Unavailable »): the "
             "container is starting, wait one minute."),
        ],
        "check": [
            ("Trainer action", "Read and comment — « Done when » aloud; the deployment debrief is at 16:40."),
            ("Debrief — expected answers", "Requests the learner did not make: automated scanners probing every public "
             "address for known weaknesses."),
        ],
    },
}


# ── Practice sessions: one global number over the 6 days (NG, planche j34t « numeros=A », 2026-12-02) ──
# Days 1-2 = PRACTICE-01..10. A session = a start slide (« Try it »), action slides only, an end slide.
# Sheets that span several sessions (testing) give the number of the session that ends with their check.
PRACTICE = {
    "discover": 12, "plan": 13, "requirements": 14, "testing": 18, "quality": 19, "delivery": 20,
    "project_card": 21, "project_start": 22, "sprint": 23, "deliver_freeze": 25,
    # 24 = the day-6 opener of the sheet « sprint » (try_it practice=24, bck_gensem_tryit_sprint_finish)
    # 26 = Hand In Your Sessions, the closure at 15:00 (NG, 2026-12-11: « practice 26 », via ss2-ul-gse)
    "hand_in_sessions": 26,
    # appendix (optional): 27 = Compare Two Models, 28 = Deploy Your Project (renumbered on 2026-12-11)
    "model_comparison": 27, "deploy_calcapp": 28,
    # former 27-29 archived on 2026-12-09: shared-blocks/_archive/exercise_sheets_day6_edition2.py
}

# ── « What to remember »: the lessons shown right after the end of each session (NG, planche j34w, 2026-12-02) ──
# Keyed by PRACTICE number; slides via try_it.remember(n), syllabus via sheets_markdown.py.
REMEMBER = {
    11: ("Set Up CalcApp", [
        "Your project lives in two places: your folder and your GitHub repository; push to keep them in step.",
        "GSE-One is installed per project: its commands work only where you installed it.",
        "The orientation page tells you where you are in the week, and what to do when the agent drifts.",
    ]),
    12: ("Discover GSE-One", [
        "At a Gate, you decide: read the options with the 3 questions before you choose.",
        "A guardrail protects main by itself: the agent refuses, explains, and offers a safe path.",
        "GSE-One remembers in files (.gse/profile.yaml, status.yaml), not in the conversation.",
    ]),
    13: ("Plan the Sprint", [
        "The plan is a contract you change at the Gate: split, reorder or remove.",
        "A sprint holds 2 or 3 tasks; everything else waits in the backlog.",
        "Accepting every proposal is not deciding: after 3 in a row, GSE-One stops you (Critical checkpoint).",
    ]),
    14: ("Requirements and Design", [
        "Every requirement has Given / When / Then criteria that a test can check.",
        "A non-functional requirement is measurable (200 ms, keyboard only), or it is a wish.",
        "Requirement → design → task is a chain you can read in /gse-status.",
    ]),
    15: ("Resume Your Work", [
        "/gse-pause and /gse-resume carry your work from one day to the next.",
        "Every push runs your CI on GitHub: gh run list shows each run, green or red.",
    ]),
    16: ("Your Test Strategy", [
        "GSE-One proposes the strategy; you question it (why? which edge cases?) and decide.",
        "Three levels: unit (one function), integration (parts together), acceptance (what the user checks).",
        "Edge cases (0, -5, empty, 1,000 items) are where bugs live.",
    ]),
    17: ("Produce Your Tasks", [
        "The acceptance test is written and seen red before any code.",
        "A red test left for later blocks the delivery: fix it now.",
        "Read what the agent produced; try it by hand in the browser.",
    ]),
    18: ("Review Your Sprint", [
        "A review finds what you missed by hand: edge cases, security, types.",
        "Some findings are wrong: refusing with a reason is part of the job.",
        "Each finding gets a decision: fix, refuse, or keep as a known limit.",
    ]),
    19: ("Measure Your CalcApp", [
        "Lint, coverage and CI are three different signals.",
        "A high coverage is not a proof: a test can run code without checking its result.",
        "Green tests can come with a red build: read the whole CI run.",
    ]),
    20: ("Deliver", [
        "No delivery over a serious (HIGH) finding, or an unfixed task, without your recorded decision.",
        "The merge strategy shapes the history of main: choose it and say why.",
        "/gse-compound turns the sprint into lessons for the next one.",
    ]),
    21: ("Your Project Card", [
        "One user, one problem, 2 to 4 requirements a test can check.",
        "What is out of scope is written down: it goes to the backlog, not to the bin.",
        "A demo of about 6 minutes sets the size of the project.",
    ]),
    22: ("Start Your Mini-Project", [
        "The same cycle as on CalcApp: Full mode, chosen at the Gate.",
        "The .gse/ folder is committed: it is your project's memory, and what the trainer reads.",
        "Save the day in both projects: /gse-pause, then push.",
    ]),
}
