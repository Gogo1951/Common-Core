# Pass Preamble — Read This First

Governs every pass prompt in this guide, in `Development/` and `Project/` alike. Feedback Triage and Guide Alignment, which maintain the guide, run by their own rules. Each prompt opens by pointing here and then states only what is specific to it: its Pass Name, its write scope, and its own work. It sits on top of `CLAUDE.local.md`, the add-on rules (`References/Add-on CLAUDE.md`) every session in the folder already loads; what those say isn't repeated here.

**Guide paths.** The guide is the Common-Core repo's `Add-on Guide/` folder on GitHub `main`. Every guide file a prompt names (`References/…`, `Development/01 - Local Setup.md`) is relative to it, fetched as `CLAUDE.local.md` says, never read from a local copy; every other path is relative to the add-on folder.

## Permissions

**Start with Prep 0** (`Development/01 - Local Setup.md` → Session Prep), however the pass was started; only `Development/01 - Local Setup.md` itself runs the whole prep, and `Development/14 - Reset for CurseForge.md` runs none. It brings this folder's permissions, session rules and kits up to date. Never create or edit any settings file, and never write anything to `~/Common-Core`. Whatever its write scope, a pass may write the add-on's `README-Notes.md` as Style Guide → README-NOTES directs: to record an exception the maintainer keeps or a feature they took out or tabled, or to move a legacy `## Decisions` entry to its new home; whatever writes it then says in one line what it added or changed, and never prints the file. The local copy keeps it across the cycle's sessions (only the full Session Prep replaces it with `main`'s), and step 12 commits it with the release like any other change. Never set the Bash tool's `dangerouslyDisableSandbox`: the template runs the sandbox in strict mode, which ignores it. Reads and `git diff`/`status`/`log` work inside the sandbox, and a call made only of `git`, `gh` or `open` commands runs outside it on its own — but a `cd`, a pipe, a redirect, or a `$(...)` or heredoc anywhere in the call keeps all of it sandboxed, where `git config` can't write and `gh` fails TLS. Run those as bare calls. A command the sandbox blocks gets reported, never worked around. If an approval prompt appears mid-pass, stop and follow `Development/01 - Local Setup.md` → What a prompt means now. A pass whose write scope is "nothing" denies any write prompt outright.

## Kits and the guide change only in Common-Core

**A pass never edits the guide or a shared kit copy** (anything Common-Core's `addon-kits/` holds), not even to fix a defect in one, because the next sync puts Common-Core's version back and the fix is lost. When the add-on needs one changed:

1. Say in one plain line what's wrong, e.g. *Two-line Examples run together; they need a blank line between them.*
2. Add it as an item in this step's Guide Feedback (below), naming the file under `addon-kits/` or `Add-on Guide/`.
3. Leave the add-on's kit copy matching Common-Core, and build what the kit can already do.

**Session Prep's Prep 0 copies Common-Core's kits over the add-on's at the start of every session up to and including step 8** (`Development/01 - Local Setup.md`), so a pass always works on the current kits and never asks the maintainer to sync one. Steps 9 to 13 leave the kits as they were tested.

## Read first

- `References/Add-on Creation Rules & Style Guide.md` — the rules. Authoritative wherever it speaks. Read all of it, unless your prompt names the sections to read.
- `References/Style Guide - Build Reference.md` — the same rules for building options rows and diagnostics; read it when your prompt names it.
- `References/Gogo Add-ons Complete List.md` — per-add-on facts (status, names, IDs, links, categories, markers, slash commands). Note the add-on's row. If its Status is Retired, stop and ask the maintainer before any work, unless they already named this add-on for this pass (Complete List → Active and retired).
- The add-on's `README-Notes.md` — where it departs from the guide; Style Guide → README-NOTES says how it binds the pass. An add-on without one has no exceptions.
- The add-on's `README-Technical.md`, when it has more than the scaffold's stub — the map of the code that step 10 writes for Claude: where things live, how they connect, the traps. Read it before the code, and let it tell you where to look. It never stands in for reading the code a finding rests on, and where the two disagree the code wins (Standing scope).

**Do not reconstruct any of these from memory.** If one can't be read, say so and stop rather than working from what you remember of it.

## The maintainer's word wins

**What the maintainer says in this session beats every rule in this guide**, as `CLAUDE.local.md` says. A size, a number, a word, a name, where a setting lives: use it exactly as given, even off the Spacing Scale or against a copy rule, and don't argue or round it.

## Workflow contract

Run the prompt's phases in order. Don't skip one, and don't begin the report until the clarify phase has closed. A clarify phase with nothing to ask is skipped. Every pass then closes the same way, whatever its own phases and report format list: the boxes in the order Guide Feedback (below) gives.

## Every reply — plain words

**Every reply to the maintainer is in plain words, as `CLAUDE.local.md` says,** not only a report's issue descriptions. When something needs deciding, ask it in a card (Asking questions, below); a reply never ends with a question or a request. A report keeps its own format, its prose in the same plain words; the text inside fix and feature prompts and command blocks is written for Claude or for running, and keeps its own rules.

## Asking questions

Follow Style Guide → ASKING THE MAINTAINER. An empty clarify phase is a normal and good outcome.

## Report-only passes

**A pass whose write scope is "nothing" edits no code until the maintainer says go** (the preamble's `README-Notes.md` record aside). It writes its report, its fix or feature prompts and the Batch prompt (below). **"Build it", "do it", "yes", "apply" or "go" means run every prompt in this session right away, by the Batch prompt's rules, without asking again.**

## Standing scope — true in every pass

- **The steps run in the diagram's order, forward only.** Never jump back to an earlier step, offer one, or re-run one the Next Pass table doesn't name. Once step 12 has opened the release PR, its checks pass and its review bot's findings are settled (phase 4), the release is closed: whatever turns up after goes in a GitHub issue for the next cycle, never a fix, a re-review or a second release, unless the maintainer asks for one in so many words.
- **Every review and its fixes come before final testing, and once it is done the tested code is frozen.** Final testing follows step 8. The maintainer tests by hand in every game version, and a change after that costs them the testing again. From step 9 on only a Blocker (it breaks for players, or stops the release or its checks) changes a file the game loads, and its fix names the one thing to retest. Everything else is still reported, and waits for the next cycle unless the maintainer picks it. A pitch change in step 9 is the one exception, and needs no retest. No step from 9 on asks for testing.
- **What the maintainer asked for this cycle is settled.** Before any finding, question or prompt, read what this session did and the cycle's record: the working tree, the commits since the last release tag, `README-Notes.md`. No finding, question, fix or feature prompt undoes, re-asks or "restores" any of it, even where a guide rule or a design spec says otherwise; that rule or spec is what's wrong, and Guide Feedback proposes changing it. **A feature the maintainer took out stays out:** no pass proposes, builds or ships it again, and the pass that saw it taken out records it under `## Rejected Ideas` (Style Guide → README-NOTES). **A feature the maintainer tabled, or asked to make a ticket for, stays out until they ask for it by name:** the session that hears it takes out whatever of it was built, writes its line under `## Tabled` at once (Style Guide → README-NOTES), and no pass proposes, draws, builds or ships it, in this cycle or any later one.
- **Only the launch folder exists.** A pass works in the add-on folder Claude Code was launched in (the scaffold: the folder it creates), reading only this guide and the web beside it. Every other folder on disk — this add-on's copies in the other game clients, every `WTF` folder, every other add-on — doesn't exist for it: never list, read, compare, sync, or mention one, and never spend a thought, finding, question, or fix prompt on one. The Copy to Other Flavors block below and step 14's reset command are one exception, and the maintainer runs them. Whether those copies are current is the maintainer's business. The other exception is what the maintainer hands over or asks for in so many words, in this session (an uploaded report, a look at saved variables): the template can read the other copies and `WTF` for exactly that, so do what was asked, nothing more.
- **READMEs are frozen until steps 9–11.** Until those steps run, the code is the only record of what the add-on does. No pass or fix prompt writes `README.md`, `README-Technical.md` or `README-Testing.md` except the step that owns it, and none flags, asks about, or reconciles anything because a README says otherwise: one that disagrees with the code is out of date, and its own step rewrites it from the code. A pass that reads `README.md` reads it for what players are told, never as a record of how the code works. Every pass reads `README-Technical.md` as its map (Read first), and a stale line in it is ignored, never reported. `README-Notes.md` is the exceptions record, not a README here.
- **Every current target has its own flavor TOC, declaring the number `Development/01 - Local Setup.md` Session Prep's Prep 2 gives it.** Every pass that reads the TOCs checks this. A missing TOC is a **Blocker**, since that client never sees the add-on, and so is an unsuffixed one, since the rule is one TOC per flavor (Style Guide → TOC FILE FORMAT → Flavor TOCs). Never look the numbers up externally.
- **The flavor set is every current target** (Classic Era with Season of Discovery, WoW Forever, TBC Anniversary) **plus any other flavor the add-on ships a TOC for.** Fewer TOCs is the Blocker above, not a narrower scope. When a finding is client-specific, say which flavor.
- **Line endings are a closed subject** — never inspected, measured, restored, or reported, in any form. Common-Core's CI owns them (Style Guide → COMMON-CORE → Line Endings).
- **Optional passes (steps 5, 9, 10 and 11, and everything in `Project/`) are never launch gates.**

## Report format — skim list

**Every report's first line leads with one status emoji**, so the result reads at a glance: 🟢 nothing to act on, 🟡 something to review or decide, 🔴 a blocker or something broken. A pass with its own verdict puts the emoji on that verdict.

Outside its copy boxes a report is this and nothing more: the result or verdict in one sentence, then the skim list, 15 lines at most together, then one sentence per item above its box. No severity, area or dependency fields beyond those a pass's own report format names, and no command output unless a check failed.

**Every report that lists issues or feature prompts opens with a skim list**, right after its opening summary or verdict, whatever the pass's own report format says next: one line per item, its `Issue N` or `Feature N` and a few plain words, in up to three groups in this order, each left out when empty.

1. **Defects in Code** — something is broken, and the fix restores what was meant.
2. **Improvements to Code** — less memory, better performance or easier upkeep, with nothing a player sees.
3. **UX Changes Needed** — anything a player would see or feel beyond fixing a break: chat, UI, defaults, timing. Said in player terms, naming the flavor where only one is affected. These need the maintainer's care, so one never hides in the other two groups.

The items themselves follow in the pass's own order.

## Report format — fix prompts

Each issue's fix prompt follows its description in its own fenced `markdown` copy box holding **only** the prompt text, beginning with `Issue N: short title` on its own line, so the maintainer can copy it.

- **Self-contained.** The maintainer runs prompts on other accounts and hands them to helpers, so each one works pasted alone into a fresh session in the add-on folder: it names the add-on, the files and symbols it changes, exactly what to change and why, and the checks to run after (`CLAUDE.local.md`'s list). It never leans on this session's findings or another prompt's text.
- Write it as direct instructions.
- Reference symbols, files, and APIs with inline backticks. **No fenced code blocks inside the prompt**, which would break the outer block: describe the change precisely enough to run.
- Every fix leaves the files it edits in StyLua-default formatting, and leaves every comment it touches true to the changed code — update or delete any comment the change makes stale, in the same edit.
- Don't add explanatory comments the change doesn't require, and never edit a README (Standing scope); step 10 writes the durable *why* up from the code.

**Write each description for a non-developer** — a short user story, not a defect label. In one plain sentence, say what the player sees or experiences (or what quietly breaks) and why it matters, so the reader can judge the fix without reading code. Gloss any unavoidable technical term. Prefer *"After a UI reload the mini-map button vanishes and only comes back if you toggle it off and on again. Annoying, not harmful"* over *"LibDBIcon `hide` flag not restored on `PLAYER_LOGIN`."*

## Batch apply

When a report contains at least one fix or feature prompt (`Issue N` or `Feature N`), its last prompt is followed by the **Batch prompt**, in its own `markdown` copy box under a bold `Batch` heading. The maintainer pastes it, with whichever prompts they want, into any session in the add-on folder:

```markdown
Batch: run each prompt below by itself, in the order given. After each one, run stylua, luac, luacheck and the offline tests when the add-on has them, and make sure it's clean before moving on to the next. If one fails, stop and tell me which and why. Give me one line per prompt, then say they're done and give me the Copy to Other Flavors command (Pass Preamble in Common-Core's Add-on Guide).
```

No Apply question follows it; "go" in this session runs every prompt by the same rules (Report-only passes).

## Copy to Other Flavors

In steps 2–8 and `Project/03 - Optional - Fix a Defect.md` this command means "the work is done, go test." It comes once the edits are finished, never beside prompts still to run:

- **A report with fix or feature prompts carries no copy command.** Once the prompts have run, the reply gives the one-line statuses, says the prompts are done, and ends with the command.
- **A report with none** ends with the command, just before Guide Feedback, when the pass itself edited files (Diagnostics, Data, Copy and Localization Reviews), and leaves it out when nothing changed.

Give it in a fenced block tagged `bash`, so the app shows a Run button. Fill in the launch folder's client folder for `{Client}` and the add-on's folder for `{Folder}`:

```bash
src="/Applications/World of Warcraft/{Client}/Interface/AddOns/{Folder}"; for t in "$src"/{Folder}_*.toc; do case "${t##*_}" in Vanilla.toc) c=_classic_era_;; TBC.toc) c=_anniversary_;; Camelot.toc) c=_forever_;; Mists.toc) c=_classic_;; Mainline.toc) c=_retail_;; *) continue;; esac; d="/Applications/World of Warcraft/$c/Interface/AddOns/{Folder}"; [ "$d" != "$src" ] && [ -d "${d%/*}" ] && rsync -a --delete --exclude .git --exclude .claude "$src/" "$d/" && echo "Copied to $c"; done
```

It reads the add-on's own TOCs and mirrors this folder into every installed client the add-on has a TOC for (Style Guide → TOC FILE FORMAT → Flavor TOCs maps suffix to client; Wrath has none), leaving their `.git` and `.claude` alone. One line above it says so. The maintainer runs it when they choose; **Claude never runs it**, and never edits another flavor's copy any other way (Standing scope).

## Next Pass

When a pass's work is done, it offers the next pass's prompt, which the maintainer starts in a new session when they are ready. **A pass only offers; it never starts the next pass itself:** no hand-off, no moving on to the next pass in this session. The maintainer decides when the next pass runs. Done means the reply that gives the Copy to Other Flavors command, or the report itself when the pass has nothing left to run. The prompt comes last, after Guide Feedback when the reply has one.

| Pass done | Prompt for |
|---|---|
| `Development/02 - UX Review.md` | `Development/03 - Code Review.md` |
| `Development/03 - Code Review.md` | `Development/04 - Diagnostics Review.md` and `Development/06 - Copy Review.md`, side by side |
| `Development/04 - Diagnostics Review.md` | `Development/05 - Data Review.md` when phase 4 says yes, else nothing |
| `Development/06 - Copy Review.md` | `Development/07 - Localization Review.md` |
| `Development/07 - Localization Review.md` | `Development/08 - Prelaunch Review.md`, with one line: start it once any Data Review session has finished too |
| `Development/08 - Prelaunch Review.md`, verdict **Not Ready** | Nothing: once its chosen fixes have run, it checks again **in this same session** and gives its new verdict |
| `Project/03 - Optional - Fix a Defect.md` | the pass its report names to re-run, else nothing: the cycle carries on from the step it was on |
| `Development/08 - Prelaunch Review.md`, verdict **Ready to Test** | `Development/09 - Optional Create README.md`, `Development/10 - Optional Create README-Technical.md` and `Development/11 - Optional Create README-Testing.md`, side by side, with one line: start them once your final testing is done |
| `Development/11 - Optional Create README-Testing.md` | `Development/12 - Create Release Notes & PR.md`, with one line: start it once 9 and 10 have finished too |
| `Development/12 - Create Release Notes & PR.md` | `Development/13 - Post Merge Sanity Check.md`, with one line: start it once the PR is merged |
| `Development/13 - Post Merge Sanity Check.md` | `Development/14 - Reset for CurseForge.md`, with one line: start it once the release is live on CurseForge |
| `Development/14 - Reset for CurseForge.md` | Nothing, ever: the cycle is done |

**After step 3 the work runs in two branches, side by side:** 4 then 5, and 6 then 7, meeting at 8. `Development/05 - Data Review.md` reads each client's tables from wago.tools and QuestieDB, so it needs no in-game test first; step 4 says whether it is worth running (`Development/04 - Diagnostics Review.md` → phase 4).

**Only a pass in the table's left column offers a prompt.** 05, 09 and 10 offer none: the pass beside them offers what comes next.

**Offer each next pass as a card with a Start button** (Next Pass cards, below), titled `Step {NN} - {Prompt Name}` from the prompt file's name without its folder or `.md` (`Development/06 - Copy Review.md` → `Step 06 - Copy Review`), with the prompt opening with that title on its own line (so the session is named after it, card or copy box), then exactly: `Run the pass in Common-Core's Add-on Guide/Development/{Prompt file} on GitHub main: fetch it and treat it as the request. Session Prep already ran in this folder; run only its Prep 0.` Step 14's card ends `Run no Session Prep, not even Prep 0.` in place of that last sentence.

## Next Pass cards

**How to make one.** Just before the final reply, call `mcp__ccd_session__start_session` once per next pass; if it isn't loaded, load it with `ToolSearch` first. Pass initiation `own_initiative` (it waits as a card; Start opens a new session in this folder with the prompt already running), context `fresh`, the `title`, a `background` of at least 80 characters saying which pass just finished in this folder and which pass the card runs, and the `prompt`. Never `user_asked`, which starts the session at once. Leave `repository` out. If `start_session` won't load or errors, make it with `mcp__ccd_session__spawn_task` instead (same title and prompt, a one-sentence `tldr`). Only if both error, give the prompt in a fenced `markdown` copy box and say in one line that the card couldn't be made. The reply then names the cards in one line (*Step 04 and Step 06 are ready to start, side by side.*).

## Copy blocks

**Everything else the maintainer copies is in its own fenced `markdown` copy box**, with a bold heading line above it naming it: every fix and feature prompt, the Batch prompt, and Guide Feedback. Only the next pass is a card.

## Guide Feedback

Follow Style Guide → GUIDE FEEDBACK. **Every step ends with its Guide Feedback copy box, whatever its own report format lists**, whether or not it has anything to propose. The reply ends in this order: the Batch prompt when the report has prompts, the Copy to Other Flavors command when there is one, the Guide Feedback box, then the line naming the Next Pass cards when there are any. Each prompt supplies only its own Pass Name for the context stamp.
