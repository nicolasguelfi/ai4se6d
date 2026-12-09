# Your mini-project — every command, in order

Days 5 and 6. **T** = type it in a terminal. **O** = type it in opencode.
Copy one block at a time. Wait for the end of a command before the next one.
Your project is in another folder than @PROJECT@ (an existing project)? Use that folder wherever this file says @PROJECT@.

---

## 0. Everyone — day 5, first thing in the morning

**T**
```
@KIT@/tutor update
cd @CALCAPP@ && @KIT@/tutor gse
cd @PROJECT@ && @KIT@/tutor gse
```
Each project says « already at … » or shows a commit « chore: GSE-One … ».

## 1. Open your project — day 5, after the theory

**T**
```
cd @PROJECT@
opencode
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

**O** — ask for a comparison, then decide yourself and write your choice in the tracking sheet:
```
@CHOOSE_PROMPT@
```

**T** — open a second terminal (opencode uses the first one), then run the block of the stack you chose.

@INSTALL_BLOCKS@

**O**
```
Read STACK.md and follow it for every change.
```

### 2b. Existing project — keep your technology

**T** — in your project's folder, once, if it is outside ~/ai4se:
```
@KIT@/tutor add "$PWD"
```
At your first `/gse-reqs` (step 3), add the requirement of your project's language:

@REQUIREMENTS@

Your project is in another language (Java, PHP…)? You show it on your laptop in your demo.

---

## 3. Your sprints — until the day review (day 5), until the closure (day 6)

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

**Then T:**
```
cd @PROJECT@ && git push --all origin
```
Then open the next sprint. Go at your own pace.

## 4. Day 5, before the day review

**O**
```
/gse-deliver
/gse-pause
```
**T**
```
cd @PROJECT@ && git push --all origin
```

## 5. Day 6, first thing in the morning

**T**
```
@KIT@/tutor update
cd @PROJECT@
opencode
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
```
**T**
```
cd @PROJECT@
git push origin main --tags
git tag demo main
git push origin demo
```
From now on, no change to the code: your demo runs this version.

---

## Appendix — put your project online (optional)

For when you have delivered an increment. Not deploying? Nothing to type: your README says the app is shown on
your laptop.

### A. Receive the course file

Your trainer sends you `env-training.txt` in a private Teams message. Copy all its text. **T:**
```
nano @CALCAPP@/.env
```
Paste. On the line `DEPLOY_USER=`, write v + your number in the tracking sheet (e.g. `DEPLOY_USER=v07`).
Save: Ctrl+O, Enter, then Ctrl+X. Never paste this file into opencode or a chat, never commit it.

### B. Existing project only — adapt it to a stack first

**T** — in your project's folder, the line of your project's language:

@ADAPT_BLOCKS@

**O**
```
Read STACK.md and the Dockerfile. Adapt my project so that this Dockerfile builds and runs it; change a contract value only in the Dockerfile ARG lines. Explain each change.
```
**T** — run it again until it says « met »:

@CHECK_BLOCKS@

### C. Deploy

**T**
```
cd @PROJECT@
gh repo view --json visibility
git check-ignore .env
cp @CALCAPP@/.env .env && git push origin main
```
`gh repo view` must say `PUBLIC`; `git check-ignore` must print `.env`.

**O**
```
/gse-deploy
```
**T** — once, after the first successful deployment:
```
@KIT@/tutor data
```
- It failed? **O** `/gse-deploy --logs`, fix, push, `/gse-deploy` again.
- A new version: commit, `git push origin main`, `/gse-deploy`. Open the address 2-3 minutes later and reload
  the page.
- Write the address as « Live » in the tracking sheet and in your README.
