# Add-on Guide — Start Here

This folder is the guide for building and maintaining Gogo1951's WoW add-ons: the prompts Claude runs, and the rules they enforce. It lives in [Common-Core](https://github.com/Gogo1951/Common-Core) under `Add-on Guide/`, beside the shared CI and release logic every add-on is built on.

## The big picture

**One release of one add-on is one cycle through `Development/`, steps 01 to 14, in order.** Step 1 sets the folder up; you then ask for the cycle's work in plain words and test it in game; steps 2 to 8 review and polish it; you do the final testing; steps 9 to 11 write the READMEs; step 12 opens the release PR; step 13 closes the cycle out; step 14 hands the folder back to CurseForge. `Project/` prompts are jobs you run on an add-on whenever you want them, and `Guide/` prompts keep this guide itself in order.

- **`Development/`** — the release cycle, steps 01 to 14, run in the add-on's installed folder in the order the diagram shows.
- **`Project/`** — jobs for one add-on, run in its installed folder whenever wanted: setting up or checking its GitHub repo, drawing its windows for testers, fixing a defect.
- **`Guide/`** — the two prompts that maintain this guide, run in `~/Common-Core`: the monthly Guide Alignment and Guide Feedback Triage.
- **`References/`** — what the steps consult or invoke: the **Pass Preamble** (the shared contract every pass prompt opens with), the Style Guide and its Build Reference (the rules), the master list (per-add-on facts), the permission template, the canonical files (`Data/Flavor.lua`, the other-client prune for `Features/Core.lua` and a `LICENSE` template), `Add-on CLAUDE.md` (the rules every session in an add-on folder loads, which Session Prep copies in), and the Design System (the menus, options panels, chat lines and tooltips every add-on is built from, drawn and specced, and the kit that draws the README infographics).

**"Step N" always means a Development step.** Anywhere in this guide, a step number on its own (step 8, steps 4–7) is the `Development/` prompt with that number. `Project/` and `Guide/` prompts reuse those numbers but are never called steps: they are named with their folder (Project 02, Guide 01).

Every pass prompt, in `Development/` and `Project/` alike, starts by reading `References/Pass Preamble.md` and then states only what is specific to it. Feedback Triage and Guide Alignment, which maintain the guide, run by their own rules. Rules shared by all passes live there, in `References/Add-on CLAUDE.md` or in the Style Guide, each in one place, never restated in a prompt.

## Setup

Sessions read the guide straight from Common-Core `main` on GitHub (Pass Preamble → Guide paths), so it is always current and never needs pulling. The local clone at `~/Common-Core` is only for guide maintenance and the sync scripts. Clone it once:

```bash
git clone https://github.com/Gogo1951/Common-Core.git ~/Common-Core
```

Every guide path in these files (`References/…`, `Development/01 - Local Setup.md`) is relative to `Add-on Guide/`.

To run a pass, launch Claude Code in the add-on's installed folder and paste the prompt's contents, or point the session at the file: `Run the pass in Common-Core's Add-on Guide/Development/03 - Code Review.md on GitHub main: fetch it and treat it as the request.`

A `Guide/` prompt runs in a session launched in `~/Common-Core` instead, read from the clone: `Run the Guide Alignment in Add-on Guide/Guide/01 - Monthly Guide Alignment.md: read it and treat it as the request.`

## Supported clients

**Every add-on ships one TOC for each of the first three clients below.** MoP Classic and Retail are optional extras: an add-on ships one of those TOCs only when its master-list entry lists it (`Mists`, `Mainline`) under Extra TOCs (Style Guide → TOC FILE FORMAT → Flavor TOCs). Each TOC loads only its own flavor's complete data folder (Style Guide → DATA → Flavor Folders). Exact versions and interface numbers for the first three, and Retail, live in `Development/01 - Local Setup.md` → Session Prep.

| Client | Install folder | TOC | What it is |
|---|---|---|---|
| Classic Era (1.15.x) | `_classic_era_` | `_Vanilla.toc` | Classic engine, Classic data. Season of Discovery runs on this client too, so its `Data/Discovery/` folder rides this TOC |
| TBC Anniversary (2.5.x) | `_anniversary_` | `_TBC.toc` | Classic engine, TBC data |
| WoW Forever (1.60.x) | `_forever_` | `_Camelot.toc` | **Retail engine, Classic Era data**, plus new content still being datamined: Retail for API behavior, Classic for items and spells (Style Guide → COMPATIBILITY) |
| MoP Classic (5.5.x) | `_classic_` | `_Mists.toc` | **Optional extra.** The Mists of Pandaria Classic client, loading `Data/Mists/` |
| Retail (12.x) | `_retail_` | `_Mainline.toc` | **Optional extra.** The current Retail client, loading `Data/Mainline/` |

## Development — the release cycle

Each step is one laser-focused job. Run them as the diagram shows, and skip an optional one when it has nothing to do.

![The pass workflow: the optional GitHub Alignment & Cleanup (Project 01), then 01, then three optional jobs side by side (Paste In GitHub Issues, Address Reported Defects, Create New Features), then Preliminary Manual Testing with its iterate loop, then 02 and 03, then 04 → the optional 05 beside 06 → 07, meeting at 08 with its fix loop, then Final Manual Testing with its iterate loop, then 09–11, 12, 13 and 14](References/Pass%20Workflow.svg)

### How the steps run

**The steps run in the diagram's order, forward only.** Once step 12 opens the release PR, its checks pass and its review bot's findings are settled, the release is closed: anything found after is a GitHub issue for the next cycle.

**Final testing comes after step 8, once every review and its fixes are done, and then the code is frozen.** From step 9 on only a Blocker changes it, and its fix names the one thing to retest. Anything else found is still reported, and waits for the next cycle unless you pick it.

**Reviews that only report: steps 2, 3 and 8** (and `Project/02 - Optional - Create UX Wireframes.md`). They never edit code; you get findings or feature prompts, each a self-contained prompt in a copy box, then a Batch prompt that runs them one at a time, checking each is clean before the next. Code changes only when you paste them or say go. **Reviews that fix their own area: steps 4–7**, each inside its prompt's write scope, and nowhere else.

**Steps 2–8 end with a copy-to-other-flavors Run button once the work is done** (Pass Preamble → Copy to Other Flavors): you mirror the working folder into the add-on's other installed clients, then test.

**Each finished pass offers the next pass's prompt**, in the order the diagram shows (Pass Preamble → Next Pass): a card with a Start button that opens it in a new session when you're ready. No pass ever starts the next one for you. Step 5 needs no in-game test first. Start step 8 once step 7, and step 5 if it ran, are done. Do your final testing once step 8 says Ready to Test, then start steps 9–11.

**After step 3 the work runs in two branches, side by side** in the same folder: 4 then 5, and 6 then 7, meeting at 8. **Steps 9–11 also run side by side**; each writes its own file.

**Every step ends with Guide Feedback** (Style Guide → GUIDE FEEDBACK): anything you asked for that the guide disagrees with, in a copy box you paste into a **session in `~/Common-Core`**, where `Guide/02 - Feedback Triage.md` applies it — **never the code session**, whose template denies guide writes.

### The steps

Each entry says what the step is for, then what it changes.

- **`Development/01 - Local Setup.md`** — **Run it to start a cycle, before anything else; it always runs in full, without asking.** Every other session (a Next Pass prompt, a plain request, Fix a Defect, steps 12 and 13) runs only its Prep 0, and step 14 runs none, since the full prep would overwrite the cycle's changes; `Project/01 - GitHub Alignment & Cleanup.md` needs only Prep 0 too. Checks the session's permissions, pulls the latest `main` and libraries down, and opens the folder in Sublime Text. *Changes:* the add-on's TOCs' version and interface lines, its READMEs and scaffolding files, its libraries, and its git wiring (no commits).
- **Paste In GitHub Issues · Address Reported Defects · Create New Features** — Optional, side by side, no prompt files: the cycle's work, asked for in plain words in a session after step 1. Paste in GitHub issues, describe a defect, or ask for a new feature. Once it's done, step 2 onward checks it was all done right. *Changes:* whatever the work needs.
- **`Development/02 - UX Review.md`** — Reviews how the add-on looks and reads to a player. Draws every window as a clickable wireframe, Current beside Proposed. It opens by asking the scope: a Polish Pass (the usual), polish plus feature ideas, or a full competitive analysis. You approve each change on the page or in chat. *Changes:* nothing itself; approved changes come out as feature prompts, which you run before step 3.
- **`Development/03 - Code Review.md`** — A full review of the code, step 2's features included, against the Style Guide and good judgment. You get a report of findings, each with a fix prompt, then you pick which fixes run. *Changes:* nothing itself; the fix prompts edit the code.
- **`Development/04 - Diagnostics Review.md`** — Brings the Diagnostic Tools panel in line with the code, so it captures everything that could explain a defect report, without asking. *Changes:* `Diagnostics/`, plus its TOC lines, `ns.EVENT_NAMES` and the dispatcher's logging call.
- **`Development/05 - Data Review.md`** — Optional, once step 4 is finished. Checks the data against each client's own tables on wago.tools: strips IDs a client doesn't have, corrects values, and adds anything it missed, using QuestieDB to leave out items players can't get, all without asking. It asks you, in a card, for an in-game Validate Data run only when the tables can't settle something. *Changes:* the `Data/{Game}/` folders the TOCs list.
- **`Development/06 - Copy Review.md`** — Polishes the English in `enUS.lua`: typos, consistency, and strings to merge or split. Ends with a before-and-after table of every English string it changed. *Changes:* `Locales/enUS.lua`, plus code that uses a renamed key.
- **`Development/07 - Localization Review.md`** — Translates every other language to match the current English, without asking. *Changes:* every locale file, `enUS.lua` only to fix a plain English mistake it finds.
- **`Development/08 - Prelaunch Review.md`** — The last review before your final testing. Checks that nothing you asked for is still open, plus release metadata, packaging, translations and ship cleanliness, and gives a Ready to Test or Not Ready verdict. Its fixes run before you test. *Changes:* nothing; master-list updates are proposed in Guide Feedback.
- **`Development/09 - Optional Create README.md`** — Writes the marketing README players read before installing. A pitch change also rewrites the pitch in every TOC and every language. *Changes:* `README.md`, plus every copy of the pitch when it changes.
- **`Development/10 - Optional Create README-Technical.md`** — Writes the code map every later pass reads first: where things live, how they connect, the traps. Adds to it; never cuts what still holds. *Changes:* `README-Technical.md` only.
- **`Development/11 - Optional Create README-Testing.md`** — Writes a short, plain-English test plan for volunteer testers. A Ready to Test step 8 gives its prompt; run it again whenever testers need one. *Changes:* `README-Testing.md`.
- **`Development/12 - Create Release Notes & PR.md`** — Settles anything left unfinished, then drafts player-facing notes for everything since the last release, plus the PR title, for one approval. Then checks the GitHub identity, branches from the freshest upstream `main`, commits, pushes and opens the PR with the notes as its body. Tagging stays manual. *Changes:* git and GitHub only, as `Gogo1951`, and nothing is pushed before you approve.
- **`Development/13 - Post Merge Sanity Check.md`** — Run once step 12's PR is merged. The cycle's test. Checks that the release landed and the cycle left nothing open: the PR, its checks, the tag, the Fixed issues, and that everything you asked for or picked shipped. It should find little or nothing. Anything it does find is an earlier step's miss: it comes with its fix prompt, names the step that should have caught it, and that step gets fixed in the guide. It never finds less by looking at less. Offers step 14. *Changes:* closes the release's Fixed issues, and files what you pick for the next cycle, as `Gogo1951`. Never code, unless you pick a fix.
- **`Development/14 - Reset for CurseForge.md`** — Run once the release is live on CurseForge. Gives one command that strips the git and Claude files from every installed copy, so CurseForge stops calling it a Working Copy and overwrites it with the release every player has. It ends the cycle: no next pass. *Changes:* nothing itself; you run the command.

## Project — whenever wanted

Jobs for one add-on, run in its installed folder, outside the cycle's order. The diagram shows Project 01 first because a new add-on starts there; a new add-on then skips step 1 until its scaffold is on `main`, since step 1 deletes whatever `main` doesn't have.

- **`Project/01 - GitHub Alignment & Cleanup.md`** — Starts a new add-on, or checks an existing one. For a new add-on it builds a complete, loadable skeleton on Common-Core. For an existing one it checks GitHub for every scaffolding file and repo setting. *Changes:* the new add-on's folder; for an existing add-on nothing local, with missing settings given as Run-button commands and corrected files as blocks to paste into GitHub.
- **`Project/02 - Optional - Create UX Wireframes.md`** — Draws every window exactly as it is now, as a clickable private page to share with testers, at step 2's link. Nothing is proposed. *Changes:* nothing.
- **`Project/03 - Optional - Fix a Defect.md`** — Testing found something broken? Describe it in plain words (or paste the error) and it fixes it, then tells you which passes to re-run, usually none. *Changes:* whatever the fix needs, never the READMEs.
- **`Project/04 - Optional - Clean Up GitHub Issues.md`** — Works through a GitHub repo's whole backlog, ours or anyone's: finds duplicates and tickets already done, links related ones, and builds a private Google Sheet with links to act on them in bulk. Run it in an ordinary folder, not an add-on's. *Changes:* nothing on GitHub until you approve its plan; then comments and closes there, never an add-on file.

## Guide — maintaining this guide

Run in a session launched in `~/Common-Core`, never in an add-on folder.

- **`Guide/01 - Monthly Guide Alignment.md`** — The guide's monthly retro, in a session launched in `~/Common-Core`. Asks what's working and what isn't, checks every file for rules that contradict or repeat each other or point at text that's gone, and reports each finding as a prompt, then a Batch. *Changes:* nothing until you say go; then the guide docs, committed and pushed to Common-Core `main`.
- **`Guide/02 - Feedback Triage.md`** — Folds pasted Guide Feedback into these docs without asking, in a session launched in `~/Common-Core`. *Changes:* the guide docs, committed and pushed to Common-Core `main`.

## Ground rules

- **The guide is public, so nothing personal goes in it.** No real names, no email address other than the Gogo1951 noreply, no machine or host names, no other account handles except to credit a public author, and no local path that names a user: a home folder is always `~` or `$HOME`. The same holds for every commit message.
- **The guide is generic and read-only to code sessions.** Only guide-maintenance sessions write it (Feedback Triage, Guide Alignment, or the maintainer reworking the guide directly), launched in `~/Common-Core` and pushed to `main`, and the clone's checked-in `.claude/settings.json` sets Manual mode with Auto mode off, and pre-approves edits inside the clone and its git, gh and test commands. Naming an add-on is fine where that's the point (the master list's rows, the Style Guide's Live reference lines), but a real add-on's *values* — folder names, IDs, live slash commands, file contents — never appear in a rule or code example; snippets use placeholders. The Interface targets in `Development/01 - Local Setup.md`, and the matching version lines in `Development/09 - Optional Create README.md`'s Testing & Localization template, are the only sanctioned literals.
- **These documents set the rules; they never track how well any add-on follows them.** No file here records compliance, conversion progress, or pending work; that goes in a pass's report. The one exception is a Design System spec's State line, which tells the UX Review whether the spec is still a work order. Examples show only how things *should* be, never "don't do it like add-on X."
- **One folder per session.** A session works only in the folder **Claude Code was launched in**, reading this guide and the web beside it. Every other folder, this add-on's copies in the other clients and the `WTF` folders included, stays unread and unmentioned unless the maintainer asks (Pass Preamble → Standing scope). Switching flavors means a new session in that flavor's copy.
- **READMEs wait for steps 9–11.** Until then the code is the only record: no pass edits a README, or flags or asks about one that disagrees with the code (Pass Preamble → Standing scope). Passes still read `README-Technical.md` as their map; the code wins.
- **Stability beats polish.** The guide changes when the maintainer's work disagrees with it, when something breaks, or when copy or a reference goes stale, and not otherwise.
