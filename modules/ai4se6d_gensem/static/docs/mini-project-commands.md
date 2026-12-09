# Your mini-project — every step, in order

Days 5 and 6. **Opencode first**: each step is a prompt you type in opencode; the GSE-One agent runs the
commands and shows you the result. The **manual variant** gives the same step in a terminal, in full.
**O** = type it in opencode. **T** = type it in a terminal.
Copy one block at a time. Wait for the answer before the next one.
Your project is in another folder than @PROJECT@ (an existing project)? Use that folder wherever this file
says @PROJECT@.

---

## 0. Update the kit and GSE-One — day 5, first thing

You are in a terminal; opencode is not open yet.

**T**
```
@OPEN@
```
**O**
```
@UPDATE_PROMPT@
```
Each project says « already at … » or shows a commit « chore: GSE-One … ». Then **O** `/exit`.

**Manual variant — T**, the whole step:
```
@UPDATE_MANUAL@
```

## 1. Open your project — day 5, after the theory

**T**
```
@OPEN@
```
**O**
```
/gse-resume
```

---

## 2. Choose your path

- **New project** (most of you): go to **2a**.
- **A project you already had before the course**: go to **2b**.

### 2a. New project — choose and install your stack

You are in opencode, in your project.

**O** — ask for a comparison, then decide yourself and write your choice in the tracking sheet:
```
@CHOOSE_PROMPT@
```

**O** — the prompt of the stack you chose:

@INSTALL_PROMPTS@

**O**
```
Read STACK.md and follow it for every change.
```

**Manual variant**, the whole path:
1. **O** `/exit` — you are back in the terminal.
2. **T** — the block of the stack you chose; its last line starts opencode again:

@INSTALL_MANUAL@

3. **O**
```
Read STACK.md and follow it for every change.
```

### 2b. Existing project — keep your technology

You are in opencode, in your existing project. Project outside ~/ai4se? Once, in a second terminal, in your
project's folder: **T** `@KIT@/tutor add "$PWD"`.

At your first `/gse-reqs` (step 3), add the requirement of your project's language:

@REQUIREMENTS@

Your project is in another language (Java, PHP…)? You show it on your laptop in your demo.

---

## 3. Your sprints — until the day review (day 5), until the closure (day 6)

You are in opencode, in your project.

**O** — once, before your first sprint:
```
Set my sprint budget to 3 complexity points in .gse/config.yaml.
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
Push every branch of this project to origin and show me the result.
```
Manual variant — **T**, in a second terminal (opencode stays open in the first one):
```
cd @PROJECT@ && git push --all origin
```
Then open the next sprint. Go at your own pace.

## 4. Day 5, before the day review

**O**
```
/gse-deliver
/gse-pause
Push every branch of this project to origin and show me the result.
```
Manual variant of the push — **T**, in a second terminal: `cd @PROJECT@ && git push --all origin`

## 5. Day 6, first thing in the morning

You are in a terminal.

**T**
```
@KIT@/tutor update
@OPEN@
```
**O**
```
/gse-resume
/gse-plan --strategic
```
Then your sprints (step 3).

## 6. The closure — day 6, before the demos

The last task of your last sprint: hunt the empty shells and write the README. Then:

**O**
```
/gse-deliver
Push main with its tags to origin, then create the tag demo on main and push it. Show me the result.
```
Manual variant of the tags — **T**, in a second terminal:
```
cd @PROJECT@ && git push origin main --tags && git tag demo main && git push origin demo
```
From now on, no change to the code: your demo runs this version.

---

## Appendix — put your project online (optional)

For when you have delivered an increment. Not deploying? Nothing to type: your README says the app is shown
on your laptop.

### A. Receive the course file — terminal only

This file never goes through opencode. Your trainer sends you `env-training.txt` in a private Teams message.
Copy all its text. **T**, in a second terminal (opencode stays open):
```
nano @CALCAPP@/.env
```
Paste. On the line `DEPLOY_USER=`, write v + your number in the tracking sheet (e.g. `DEPLOY_USER=v07`).
Save: Ctrl+O, Enter, then Ctrl+X. Never commit it.

### B. Existing project only — adapt it to a stack first

You are in opencode, in your existing project.

**O** — the line of your project's language:

@ADAPT_PROMPTS@

**O**
```
Read STACK.md and the Dockerfile. Adapt my project so that this Dockerfile builds and runs it; change a contract value only in the Dockerfile ARG lines. Explain each change.
```
**O** — until it says « met »:

@CHECK_PROMPTS@

**Manual variant**, the whole path:
1. **T** — in a second terminal, in your project's folder (opencode stays open in the first one):

@ADAPT_BLOCKS@

2. **O** — the prompt « Read STACK.md and the Dockerfile… » above.
3. **T** — in the second terminal, until it says « met »:

@CHECK_BLOCKS@

### C. Deploy

You are in opencode, in your project.

**O**
```
Check that this repository is public on GitHub and that .env is ignored by git. Show me the proof.
```
**T** — the course file, in a second terminal only:
```
cp @CALCAPP@/.env @PROJECT@/.env
```
**O**
```
Push main to origin and show me the result.
/gse-deploy
```
**O** — once, after the first successful deployment:
```
Run @KIT@/tutor data in this project and show me the result.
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
