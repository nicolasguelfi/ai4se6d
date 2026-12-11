# Your mini-project — every step, in order

Days 5 and 6. **Opencode first**: each step is a prompt you type in opencode; the GSE-One agent runs the
commands and shows you the result. The **manual variant** gives the same step in a terminal, in full.
**O** = type it in opencode. **T** = type it in a terminal.
Copy one block at a time. Wait for the answer before the next one.
Your project is in another folder than @PROJECT@ (an existing project)? Use that folder wherever this file
says @PROJECT@.

---

## 0. Update the kit and GSE-One — day 5, first thing, everyone

**Before you start:** you are in a terminal; opencode is not open yet.

**T**
```
@UPDATE_OPEN@
```
**O**
```
@UPDATE_PROMPT@
```
CalcApp says « already at … » or shows a commit « chore: GSE-One … ». Then **O** `/exit`. Your own project is
checked and updated in **0b**.

**Manual variant — T**, the whole step:
```
@UPDATE_MANUAL@
```

### 0b. Check your project — everyone, first thing of day 5 and of day 6, before opencode

**Before you start:** you are in a terminal; opencode is not open (in opencode, type `/exit`).

**T** — update the kit:
```
@CHECK_UPDATE@
```
**T** — your mini-project:
```
@CHECK_NEW@
```
**T** — a project you already had:
```
@CHECK_OWN@
```
Each line: « OK » fine; « TO DO » run the fix it gives, then check again; « LATER » is checked once the lines above
it are OK. Go on when the last line says « All OK. ». It checks git, GitHub (public repository), `.env`, your card,
GSE-One at the course version, the label `gse-advisor` and your trainer as collaborator, and that everything is
pushed.

**T** — day 5, once: invite your trainer to your repository (your trainer receives an e-mail), then check again:
```
@INVITE@
```
```
@CHECK@
```

## 1. Back to your project — everyone

**Before you start:** **0b** says « All OK. »; your project is in Full mode (day 4, Practice 22, steps 1 to 3).

**T** — your mini-project of day 4:
```
@OPEN@
```
**T** — a project you already had:
```
# first go to its folder: cd followed by its path
opencode
```
**O**
```
/gse-resume
```
It must say « Full mode ». It does not? Day 4, Practice 22, steps 1 to 3, then come back here.

## 2. Is your card ready? — everyone

**Before you start:** you are in opencode, in your project, and `/gse-resume` says « Full mode » (step 1).

**O** — your card in your project:
```
@CARD_PROMPT@
```
Manual variant — **T**, in a second terminal, in your project's folder (opencode stays open):
```
@CARD_MANUAL@
```
**O** — check your card:
```
@TEST_PROMPT@
```
- It says « @READY@ »: a new project → **4a**; a project you already had → **4b**.
- It says « @NOT_READY@ »: → **3**.

## 3. Finish your card — only after « @NOT_READY@ »

**Before you start:** you are in opencode, in your project, and the check of step 2 said « @NOT_READY@ ».

**O**
```
@SPARRING_PROMPT@
```
**O** — when every missing point is written:
```
@INTENT_PROMPT@
```
Manual variant of the commit — **T**, in a second terminal: `@INTENT_MANUAL@`

Then check your card again: step 2, until it says « @READY@ ».

## 4. Your stack

### 4a. New project — choose and install your stack

**Before you start:** you are in opencode, in your project, and the check of your card said « @READY@ ».

**O** — ask for a comparison, then decide yourself and write your choice in the tracking sheet:
```
@CHOOSE_PROMPT@
```

**O** — the prompt of the stack you chose:

@INSTALL_PROMPTS@

**O**
```
@STACK_PROMPT@
```

**Manual variant**, the whole path:
1. **O** `/exit` — you are back in the terminal.
2. **T** — the block of the stack you chose; its last line starts opencode again:

@INSTALL_MANUAL@

3. **O**
```
@STACK_PROMPT@
```

### 4b. A project you already had — keep your technology

**Before you start:** you are in opencode, in your project, and the check of your card said « @READY@ ».

Note the requirement of your project's language; you add it at your first `/gse-reqs`, in your first sprint:

@REQUIREMENTS@

Your project is in another language (Java, PHP…)? You show it on your laptop in your demo.

## 5. Collect and assess — everyone, once, before your first sprint

**Before you start:** a new project: your stack is installed, tested and pushed (4a); a project you already had:
you noted its requirement (4b).

**O**
```
@COLLECT@
@ASSESS@
```
Answer the questions of `@ASSESS@`. These are GSE-One commands: opencode only.

---

## 6. Your sprints — until the day review (day 5), until the closure (day 6)

**Before you start:** your first sprint: `@ASSESS@` is done (step 5); a later sprint: the previous sprint is
delivered and pushed.

**O** — once, before your first sprint:
```
@BUDGET@
```

**Each sprint — O**, in this order:
```
/gse-plan --strategic
/gse-reqs
/gse-tests
/gse-produce
/gse-review
/gse-deliver
/gse-compound
```
- `/gse-reqs`: in the first sprint; later only for a new or changed requirement.
- `/gse-design`: before `/gse-tests`, when GSE-One proposes it.
- `/gse-fix`: after `/gse-review`, when the review finds a HIGH or MEDIUM problem.

**Then push — O:**
```
@PUSH_PROMPT@
```
Manual variant — **T**, in a second terminal (opencode stays open in the first one):
```
cd @PROJECT@ && git push --all origin
```
Then open the next sprint. Go at your own pace.

## 7. Day 5, before the day review — everyone

**Before you start:** you are in opencode, in your project, and your sprint is delivered with `/gse-deliver`
(« Deliver partial » for an unfinished task).

**O**
```
/gse-pause
@PUSH_PROMPT@
```
Manual variant of the push — **T**, in a second terminal: `cd @PROJECT@ && git push --all origin`

## 8. Day 6, first thing in the morning — everyone

**Before you start:** **0b** says « All OK. » today (run it now); your project has had at least its first sprint
(otherwise: steps 1 to 6 first).

**T** — your mini-project (a project you already had: first go to its folder, then `opencode`):
```
@OPEN@
```
**O**, one line at a time:
```
/gse-resume
/gse-plan --strategic
```
Then your sprints (step 6).

## 9. The closure — day 6, before the demos — everyone

**Before you start:** your last sprint is open in opencode (step 8); its other tasks are finished or in the
backlog.

The last task of your last sprint: hunt the empty shells and write the README. Then your final demo
slides, and only then the delivery.

### Your final demo slides — 7 minutes: 1 min intro, 2 min delivered, 2 min numbers, 2 min GSE-One

**O**
```
Add a doc task to this sprint: write my final demo slides in docs/demo/slides.md, in Markdown, one slide per part, slides separated by a line ---, from this project's GSE-One files (.gse/, docs/) and its code. 7 minutes in all:
1. Intro (1 min): the domain, the user, the goals of the product.
2. Delivered (2 min): three tables. Features: requirement id, name, delivered or in the backlog. Qualities: non-functional requirement id, quality, target, met or not. Artefacts: code, tests, specification and design documents, with their path.
3. Numbers (2 min): lines of code, tests and docs, counted with git ls-files and wc -l; the test coverage table (TypeScript: install @vitest/coverage-v8 at the version of vitest, then npx vitest run --coverage; Python: uv run --with pytest-cov pytest --cov=app --cov-report=term-missing, then delete .coverage). Put the commands you ran and their output in a last slide « Appendix »; invent no number.
4. GSE-One (2 min): two empty lists, « Strengths » and « Weaknesses ». I write them myself.
Show me the file, then commit it with the files the coverage tool changed.
```
Then part 4 with your own words, and the check of the numbers — **O**, one prompt at a time:
```
Help me write part 4 « GSE-One » of docs/demo/slides.md: ask me one question at a time for 3 strengths and 3 weaknesses of GSE-One, each with a moment I lived in this project. Write my answers in my own words; change nothing else in the file.
```
```
Check the numbers of part 3 of docs/demo/slides.md: run again the commands of its « Appendix » slide, show me their raw output next to the numbers of part 3, and correct part 3 and « Appendix » where they differ. Then commit docs/demo/slides.md with the message « docs: final demo slides ».
```
Read the file in the Markdown preview (Ctrl+Shift+V; macOS: Cmd+Shift+V).

Manual variant — write part 4 in your editor, then check the numbers — **T**, in a second terminal, in your
project's folder (`cd @PROJECT@`):
```
# lines of code, tests and docs, in the files git keeps
echo "code:  $(git ls-files -- src server app | xargs cat | wc -l)"
echo "tests: $(git ls-files -- tests | xargs cat | wc -l)"
echo "docs:  $(git ls-files -- docs README.md | xargs cat | wc -l)"
```
TypeScript stack:
```
# installs the coverage tool at the version of vitest
npm install -D "@vitest/coverage-v8@$(node -p "require('vitest/package.json').version")"
npx vitest run --coverage --coverage.include="src/**" --coverage.include="server/**"
git add package.json package-lock.json && git commit -m "test: add the coverage tool"
```
Python stack:
```
uv run --with pytest-cov pytest --cov=app --cov-report=term-missing
# removes the coverage data file
rm -f .coverage
```
Compare with part 3 and « Appendix », correct the file where the numbers differ, read it in the Markdown preview
(Ctrl+Shift+V; macOS: Cmd+Shift+V), then save:
```
git add docs/demo/slides.md && git commit -m "docs: final demo slides"
```

### The delivery

**O**
```
/gse-deliver
Push the branch "main" with its tags to "origin", then create the tag "demo" on "main" and push it. Show me the result.
```
Manual variant of the tags — **T**, in a second terminal:
```
cd @PROJECT@ && git push origin main --tags && git tag demo main && git push origin demo
```
From now on, no change to the code: your demo runs this version.

### Hand in your sessions — terminal only, never in opencode

**T**, a plain terminal (the password must never land in a session):
```
~/ai4se/ai4se-kit/tutor update
```
```
cd @PROJECT@ && ~/ai4se/ai4se-kit/tutor sessions
```
Type `yes`, then the room's password twice. Only if it asks « Course key: », paste the `COOLIFY_API_TOKEN=…` line
of the course file. The end must say « Received: the server stored exactly your file. »
If the sending failed, in the same folder:
```
~/ai4se/ai4se-kit/tutor sessions --send
```

---

## Appendix — put your project online (optional)

For those who want their project online, once an increment is delivered and pushed (step 6). Not deploying?
Nothing to type: your README says the app is shown on your laptop.

### A. Receive the course file — terminal only

**Before you start:** your trainer sent you the course file (`.env.training` or `env-training.txt`) in a private Teams message. Ask for it as soon as a
sprint plans a deployment: without it, `/gse-deploy` asks for your role and offers a paid server (« Solo »): stop
and ask your trainer. This file never goes through opencode.

Copy all its text; never save `.env.training` or `env-training.txt` in your project's folder. **T**, in a second terminal (opencode stays
open), go to the folder you deploy:

A.a Your project
```
# a project you already had: cd followed by its path
cd @PROJECT@
```
A.b CalcApp, to rehearse
```
cd @CALCAPP@
```
**T** — make git ignore `.env` and both names of the course file; the check prints the three names:
```
# adds each name to .gitignore when it is missing
for f in .env .env.training env-training.txt; do grep -qxF "$f" .gitignore 2>/dev/null || printf '\n%s\n' "$f" >> .gitignore; done
# check: prints the three names
git check-ignore .env .env.training env-training.txt
# says « nothing to commit » when they were already there
git add .gitignore && git commit -m "chore: ignore .env and the course file"
```
**T**
```
nano .env
```
Paste. On the line `DEPLOY_USER=`, write v + your two-digit number in the tracking sheet, and nothing else:
`DEPLOY_USER=v07`, not `learner07`. Save: Ctrl+O, Enter, then Ctrl+X. Never commit it.

**T** — the first command prints nothing, the second prints `1`:
```
git status --short .env
grep -c '^DEPLOY_USER=v[0-9][0-9]$' .env
```
Wrong identifier already deployed (e.g. `myapp-learner07`)? Fix the line, then `/gse-deploy` creates the right
app; tell your trainer, who removes the old one.

### B. A project you already had only — adapt it to a stack first

**Before you start:** you are in opencode, in the project you already had, and an increment is delivered and
pushed (step 6).

**O** — the line of your project's language:

@ADAPT_PROMPTS@

**O**
```
@ADAPT_PROMPT@
```
**O** — until it says « met »:

@CHECK_PROMPTS@

**Manual variant**, the whole path:
1. **T** — in a second terminal, in your project's folder (opencode stays open in the first one):

@ADAPT_BLOCKS@

2. **O** — the adapt prompt above.
3. **T** — in the second terminal, until it says « met »:

@CHECK_BLOCKS@

### C. Deploy

**Before you start:** you are in opencode, in your project; a new project uses a course stack (4a), a project you
already had says « met » (B); the course file is in your project's `.env` (A.a).

**O**
```
Check that this repository is public on GitHub and that ".env" is ignored by git. Show me the proof.
```
**O**
```
Push the branch "main" to "origin" and show me the result.
/gse-deploy
```
**O** — once, after the first successful deployment:
```
Run "@KIT@/tutor data" in this project and show me the result.
```
- It failed? **O** `/gse-deploy --logs`, fix, push, `/gse-deploy` again.
- A new version: push, `/gse-deploy`. Open the address 2-3 minutes later and reload the page.
- Write the address as « Live » in the tracking sheet and in your README.

**Manual variant of the commands — T**, in the second terminal:
```
cd @PROJECT@
gh repo view --json visibility
git check-ignore .env
git push origin main
@KIT@/tutor data
```
`gh repo view` says `PUBLIC`; `git check-ignore` prints `.env`; `tutor data` only after the first successful
`/gse-deploy` (typed in opencode).
