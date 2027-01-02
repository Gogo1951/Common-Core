# Guide Alignment (Monthly Retro, Report Then Fix)

The guide's monthly retro. Feedback Triage folds feedback into the guide after every add-on; this pass checks what that left behind: rules that now contradict or repeat each other, references to text that is gone, and anything that lets a known failure happen again. It asks the maintainer what's working and what isn't, reviews every file, and reports each finding as a prompt. **It edits nothing until the maintainer says go.**

**Run it about once a month, between cycles and right after a Feedback Triage, on the most capable model available.** Sessions read the guide live from `main`, so a change mid-cycle moves the rules under running work. Launch the session in `~/Common-Core` as `Guide/02 - Feedback Triage.md` describes, on the computer the add-on sessions run on, never a cloud session: only there does it see the real tool names and the clone's own settings.

**Stability beats polish** (`Start Here.md` → Ground rules). A finding comes from one of the checks below and nothing else. Never propose rewording, reorganizing or shortening what works, never a length cap, and never a trim for size. `No findings.` is a good month.

## Workflow

0. **Start from the latest `main`.** `git pull -q --ff-only` before reading anything. If it refuses, stop and say why; never stash, reset or discard local changes.

1. **Hold the retro.** Find the last alignment, the newest commit whose message starts `Guide Alignment:` (`git log -1 --grep='^Guide Alignment:'`; with none, go back 30 days), and read what changed under `Add-on Guide/` since. Then ask both questions in one round, per Style Guide → ASKING THE MAINTAINER: multiple choice, your best guess first and marked `(Recommended)`, each option with an example of what the maintainer would have seen in a session. They can pick several, or type their own.
    - **What's working?** Options: what the last alignment and the month's changes fixed, said as what a session now does.
    - **What isn't?** Options: your suspects from the record, such as a rule that changed more than once this month, or a Never Again line (below) the month's feedback touched again. Last option: `Nothing this month`.

    Like this: *What isn't working?* `Sessions still ask before drawing a wireframe (Recommended)` — *Example: the UX Review stops for an approval before the page opens.* / `Reports are still too long` — *Example: a Code Review reply you had to scroll.* / `Nothing this month`.

    Answers that came with the prompt are the answers: don't ask again. Then stop and wait. After this round the pass asks nothing: where two rules disagree, the fix prompt takes the side you'd recommend and says so, and the maintainer changes the prompt if they disagree.

2. **Read everything.** Every file under `Add-on Guide/`, `References/` and its Design System included, in full. Judge only from the files: never trust a summary, a commit message or an earlier session's claims about them. Then read what the guide describes, to check the guide against it: `README.md`, `CLAUDE.md`, `.claude/settings.json`, `scripts/`, `.github/workflows/`, `addon-kits/` and `addon-files/`.

3. **Check**, in this order. Search with the Read and Grep tools and bare `git` calls, which the clone's settings grant; a script in another language stops for an approval.
    - **What isn't working.** For each thing the maintainer picked or typed, every place in the guide that causes it, allows it or fails to prevent it.
    - **Never Again** (below). For each line: could a session that follows the guide to the letter still break it?
    - **Contradictions.** Every pair of rules that disagree, wherever they sit.
    - **Drift.** A rule stated in more than one place whose copies now differ. Each rule lives in one place (`Start Here.md`), so the fix deletes the copy.
    - **Dead references.** Every `→ Section`, file name, step, phase or Prep number that points at something renamed or gone.
    - **The guide against the real thing.** What `Development/01 - Local Setup.md` says the template grants against `References/Permission Template.json`; what the guide says the clone pre-approves against `.claude/settings.json`; the commands and check names the guide quotes against `scripts/` and the workflow files; the order `Start Here.md` describes against `References/Pass Workflow.svg`; what `README.md` says about the guide against the guide.
    - **Expired.** A heading or rule with a date that has passed, such as a `remove after` date.
    - **Personal information** (`Start Here.md` → Ground rules).
    - **Fresh eyes.** For each prompt in `Development/` and `Project/`, give a separate reader only what that pass's session loads (`References/Add-on CLAUDE.md`, `References/Pass Preamble.md`, the prompt itself and the Style Guide sections it names) and one question: where do two instructions compete, and where would you have to guess? Use one subagent per prompt when the session has them; otherwise read each in that order yourself. Check everything a reader reports against the files before it becomes a finding.

    **What the maintainer said is working is protected.** No finding changes it; where it collides with another rule, the other rule gives.

4. **Report** (Report format, below), then stop.

5. **On go, fix.** `go` runs every prompt, issue numbers run only those, and a pasted Batch runs what was pasted with it. Follow the Batch, verify as `Guide/02 - Feedback Triage.md` → Workflow step 4 says, and commit and push as its step 5 says, with a message that starts `Guide Alignment:` so next month's run finds it.

## Report format

Outside its copy boxes the report is 15 lines at most: what was checked, how many findings of each kind, what the retro's answers led to, and the line counts of `References/Add-on CLAUDE.md` and `References/Pass Preamble.md` now and at the last alignment (numbers only, never a finding). Then the findings, most harmful first:

- **One finding per issue:** one plain sentence on what goes wrong for the maintainer, then its fix prompt in its own fenced `markdown` copy box, beginning `Issue N: short title` on its own line.
- **Each prompt stands alone,** pasted into a fresh session in `~/Common-Core`: it opens `In ~/Common-Core. Edit only the files named; don't commit.`, gives the why in one line, names each file, quotes the exact text to change and the exact text to put there, and ends with a `Check:` line. No fenced code blocks inside a prompt.
- **Delete or loosen before adding** (`Guide/02 - Feedback Triage.md` → Rules): the fix takes away the rule that caused the problem, and adds one only when nothing can be taken away.
- **A change to `.claude/settings.json` is never a prompt.** A session doesn't write its own permissions: give the whole file in a `json` copy box for the maintainer to paste into GitHub.
- **A real `What isn't` joins Never Again:** when the guide did cause or allow something the maintainer named, the last issue adds it below as one line saying what must hold, with no add-on named and no date.
- **Last, the Batch prompt,** in its own `markdown` copy box under a bold `Batch` heading:

```markdown
Batch: run each prompt below by itself, in order, in a session in ~/Common-Core. After each one, re-read the changed files and make sure they're clean (the change landed, nothing else moved, no cross-reference points at text that's gone) before moving on to the next. If one fails, stop and tell me which and why. When they're all done, give me one line per prompt, then commit to main as Gogo1951 with the Gogo1951 noreply address, no other name or email anywhere, with a message that starts "Guide Alignment:", and push to origin main.
```

## Never Again

Each line broke once in sessions that followed the guide. These are tests, not rules: the rules live where they live, and every run asks of each line whether a session that follows the guide to the letter could still break it.

- A review's findings each come out as a self-contained prompt in its own `markdown` copy box, followed by the Batch prompt.
- Every step ends with its plain Guide Feedback box.
- Steps run in the diagram's order, forward only, and once step 12's release PR has passed its checks and its review bot's findings are settled nothing is fixed or released again unless the maintainer asks.
- Every review and its fixes come before final testing. Once it is done, only a Blocker changes the code.
- Step 13 is the cycle's test. It reports everything it finds, each with its fix prompt, as an earlier step's miss. It finds less only because that step got fixed, never because step 13, or step 12's leftover look, was told to look at less or report less.
- A feature the maintainer took out, tabled or asked a ticket for stays out of every pass until they ask for it by name.
- No session's normal work stops for an approval, beyond the one seed command Prep 0 can ask for. Add-on sessions run in Auto mode; guide sessions in `~/Common-Core` don't.
- No pass deletes documentation or comments that still hold: no length cap, no cleanup, no rebuild over a doc that holds.
- Replies are short, every question or request to the maintainer is a multiple-choice card, and nothing the maintainer already said is asked again.
