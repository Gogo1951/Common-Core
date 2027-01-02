# WoW Add-on Code Review (Review-Only, 4-Phase)

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Code Review`. Write scope: **nothing — report only.** Do not create, edit, or delete any files, including scratch or temp files, beyond the preamble's `README-Notes.md` record.

It runs after `Development/02 - UX Review.md` and its feature prompts, so it reviews the whole add-on as it will ship.

## Workflow — four phases (0–3), all required

0. **Permissions** — per the preamble.
1. **Review.** Read the preamble's read-first docs and `References/Style Guide - Build Reference.md`, then everything in scope (see Standards and Ignore): the add-on's code, which is the whole record (READMEs other than the `README-Technical.md` map are skipped; see Ignore). Build a full picture of what the add-on does and how. The reference implementations are named at each rule's own site in the Style Guide; fetch one only for the Reference check below or a detail the guide can't settle. No output yet.
2. **Clarify — only when needed, before any findings.** Usually nothing needs asking; skip the phase then. Ask per the preamble only what you can't settle from the code and the record. Ask about things that bear on the review, not trivia: whether a frame is ever shown in combat, which client a behavior targets. Never ask whether to keep a departure the maintainer made (Style Guide → README-NOTES): it stays, and Guide Feedback proposes the guide change. No findings until you're confident and any answers are in.
3. **Report.** Produce the report below.

## Standards

Apply two standards together:
1. **The Style Guide** (`References/Add-on Creation Rules & Style Guide.md`) — authoritative wherever it speaks.
2. **Your own judgment** on what it doesn't cover — correctness, taint and secure-frame usage, event-registration efficiency, combat-time performance, in-combat reads that go secret on WoW Forever's Retail engine (Style Guide → COMPATIBILITY), frame and memory leaks, SavedVariables hygiene, deprecated/removed API for the target client, and localization patterns — held to the bar below.

If your judgment conflicts with the guide on a style matter, follow the guide but flag the disagreement.

**The bar: every finding is one of two kinds.** A Style Guide rule the code breaks, named by its section; or a defect with a concrete failure: what the player does, on which flavor, and what goes wrong or quietly breaks. Nothing else is a finding: not working code that could be written another way, not an edge case no player can reach, not a worry with no failure to name.

**Same code, same report.** Run twice on unchanged code, this review lists the same issues; run after its fix prompts, it finds nothing new in what they wrote. Before reporting, reread each finding against the bar and drop any you wouldn't raise again on a second read. Zero issues is the expected result once the last review's fixes have run.

**Reference check — required before any finding that changes what players see** (Style Guide, opening rules). A Live reference that does the opposite of its rule is a Phase 2 question, never a finding.

Always run one explicit **asked-for sweep**. This is the last review before final testing, so anything the maintainer asked for this cycle that isn't in the code yet is a finding, with the prompt that finishes it. Read it from the cycle's sessions (`Development/12 - Create Release Notes & PR.md` → The cycle's sessions). Only what they asked for in their own words or picked counts: never a review's suggestion, and never anything turned down or tabled.

Always run one explicit sweep: search every reviewed file (including TOCs) for `MIGRATION` tags. A migration past its tagged remove-after date is deleted on sight: tag, migration branch, and legacy TOC entry. A migration still inside its 30-day window stays (Style Guide → SAVED VARIABLES → Migration Windows); one missing its remove-after tag gets the tag added, never deleted.

Always run one explicit **other-client character sweep**. Find the database setup with:

```
grep -rn 'AceDB-3.0"):New\|PruneOtherClientCharacters' --include="*.lua" . | grep -v Includes/
```

Check it against Style Guide → SAVED VARIABLES → Other-Client Characters, which is the full specification. Each of these is a finding:
- `PruneOtherClientCharacters` is missing, or isn't the next line after `AceDB:New`.
- Its code differs from the reference: it skips `profileKeys`, the character's own profile (Per-Character) or namespaces, it deletes a profile a staying character still uses, or it decides by realm names.
- It's tagged `MIGRATION` or prints anything.
- The add-on has `Tests/Run.lua` but no test for each direction.

Its fix prompt copies the reference code word for word and adds both tests where the add-on has offline tests.

Always run **luacheck** over the add-on in Phase 1 (`Includes/` excluded, per the repo's `.luacheckrc` — Style Guide → LINTING). Its warnings are ordinary findings; a missing `.luacheckrc` is one too.

Always run one explicit **comment-accuracy sweep**. Every comment must describe what the code actually does now; a comment that contradicts current behavior is a finding. The fix corrects or deletes the comment, never the code (Style Guide → COMMENTS). Also flag commented-out code and decorative banners, per Style Guide → COMMENTS. Sanctioned `TODO:` markers are exempt; leave them. The `Data/{Game}/` files' comments belong to the Data Review, so this sweep skips them. Flag only a comment the code has made untrue; never one that explains why, however it is worded.

Always run one explicit **game-name sweep** against Style Guide → GAME NAMES, which is the full specification. Two parts:

- **`enUS.lua` values that name a game record** — a spell, item, skill, zone, class or Blizzard UI label. Each is a finding: its fix stores the record's ID and asks the client for the name, and retires the key.
- **Every place code compares a name**, found with:

```
grep -rn "GetSpellName\|GetSpellSubtext\|GetItemInfo\|GetSkillLineInfo\|GetTradeSkillDisplayName\|GetMapInfo\|GetZoneText\|LOCALIZED_CLASS_NAMES\|_G\[" --include="*.lua" . | grep -v Includes/
```

For each hit that is matched against something the client shows, check that both sides are the same kind of record (a spell name searched in the skill list finds nothing in frFR — GAME NAMES → Match the Record Kind), and that no ID-returning API was available instead. A mismatch is a finding even when enUS works. Its fix prompt must include GAME NAMES → Checking a New Lookup, steps 1–3.

Always run one explicit **performance sweep** over the add-on's hot paths — `OnUpdate` handlers, `COMBAT_LOG_EVENT_UNFILTERED` and other high-frequency events, and anything that runs per-frame or in combat. Flag: table or closure allocation inside a hot path (hoist it out), `string.format`/string building done every frame when it could be cached or event-driven, polling where an event would do, repeated `C_Item.GetItemInfo`/API calls that static data could replace (see Style Guide → DATA; a name is never stored, so cache the looked-up one instead, per GAME NAMES), and unbounded growth in a cache or event buffer. Combat-time work that could be deferred to a dirty-flag replay is a finding. Report one only on a path hot enough for a player to feel it (every frame, every combat-log event, a loop in combat), naming that path; a cost that depends on how often an ordinary path might run is not a finding.

Always run one explicit **off-switch sweep**. For each `ns.FEATURES` row, follow every event, timer, hook, window and macro the feature owns, and check that each one stops when the switch goes off and stays stopped after a reload and a profile change (Style Guide → FILE STRUCTURE → Off means off). A part that still runs, or a second switch that keeps part of the feature going, is a finding.

Always run one explicit **Options-panel-open sweep**. Find the routing with:

```
grep -rn "OpenToCategory\|AddToBlizOptions\|SlashCmdList\|InCombatLockdown" --include="*.lua" . | grep -v Includes/
```

Then check it against Style Guide → OPTIONS PANEL → Opening the Panel, Combat Guard, and Slash Commands, which are the full specification. A missing opener or missing options command is itself a finding; the recurring defect is the name/title lookup that section forbids.

Always run one **mandated-copy sweep**, so the strings are in place before Copy Review and Localization run. Check `L["CHAT_LOADED"]` against Style Guide → WELCOME MESSAGE, and that the welcome message prints at every login while `showWelcome` is on, with no version or first-login gate, and check the Feedback & Support panel against OPTIONS PANEL → Feedback & Support Panel: the Help [Add-on Name] Level Up paragraphs, the link order, the copy caption and the version line. Old Help [Add-on Name] Grow copy and links still on the General panel count as a difference. Every difference is one finding, and its fix prompt writes the mandated `enUS.lua` values and the panel code, with the Full Name filled in.

## Ignore

- **`.pkgmeta`, `.github/` (workflows), and `LICENSE`** — packaging and release wiring are reviewed by the Prelaunch Review, not here. Don't review their contents and don't flag their absence.
- **The Spacing Scale** — `Development/02 - UX Review.md` moves sizes and gaps onto it through its picks, never a sweep (Style Guide → SPACING SCALE), so an off-scale value is never a finding here.
- **A mini-map tooltip not yet turned into a menu** — `Development/02 - UX Review.md` moves it through its picks (Menus, Not Tooltips), never a sweep, so a button still on a tooltip is never a finding here. A built menu's code is reviewed against Style Guide → MINIMAP MENU → One Refresh and Layout's Long on the left wraps, and its button against MINIMAP BUTTON → Building the Button; each miss is a finding. What the menu shows (its rows, clicks, colors, Features Mirror and Placement) is the UX Review's checklist, never a finding here.
- **An add-on not yet on Options-Kit** — its spec moves it (`Development/02 - UX Review.md` → Options Panels), never a sweep, so helpers it still defines itself, a missing `ns.FEATURES` or a missing `ns.RefreshSettings` are never findings here. Once it holds `Options/Options-Kit.lua` (CI checks the copy byte for byte), its code is reviewed against Style Guide → OPTIONS PANEL → Options-Kit and Panels and Registration, MINIMAP MENU → One Refresh and Features Mirror: a kit helper defined again in the add-on, a `set` that doesn't end in `ns.RefreshSettings()`, a hand `NotifyChange`, or a panel registered around `Kit.RegisterPanel` is a finding. What the panels show (layout, field sets, Examples, colors, Reset rows) is the UX Review's checklist, never a finding here.
- **An add-on not yet on Chat-Kit, Tooltip-Kit or Menu-Kit v2** — moving onto a kit is its own job, started by the maintainer, never a sweep, so its own print and send helpers, its own tooltip hooks, and menu code the v2 kit now does for it (`Kit.CreateMenu`, `Kit.FeatureBlock`, `Kit.MoreFeatures`, its own placement and close timer) are never findings here. Once it holds `Features/Chat-Kit.lua` or `Features/Tooltip-Kit.lua` (CI checks the copy byte for byte), a `print`, `SendChatMessage` or `UIErrorsFrame` call outside Chat-Kit, or a tooltip hook outside Tooltip-Kit, is a finding.
- **`Diagnostics/`** — `Development/04 - Diagnostics Review.md` owns it. Only its load-time wiring (TOC entries, the dispatcher's one logging call) is reviewed here.
- **Includes folder** — don't review its contents. Separately, do verify its files are correctly referenced (in every TOC and any XML), and that every file a TOC references exists.
- Any **.tga** files.
- **Locales folder** — except enUS.lua, which should be reviewed.
- **`README.md` and `README-Testing.md`** — skip entirely (Pass Preamble → Standing scope). `README-Technical.md` is read only as the map and `README-Notes.md` as the exceptions record, both as the preamble says.

## Report format

Open with a summary of what was reviewed and the result, then the skim list (Pass Preamble → Report format — skim list). Then list the issues, most worth fixing first — no severity labels except **Blocker** where the Pass Preamble names one (a missing target TOC), listed first. Keep the report tight: the description and the fix prompt are the whole issue; no padding, no restating the obvious.
Rank by what a player would feel, defects first. Every finding that clears the bar gets its own fix prompt; none is held back for a later run. Skip trivial style observations.

**Legacy decisions.** If `README-Notes.md` still has a `## Decisions` section, the report's last issue is one fix prompt that empties what it can. For each entry about code, it adds a comment at that code per Style Guide → COMMENTS, reads it back, and deletes the entry once the comment is confirmed. An entry that departs from a guide rule in a way a player notices moves under `## Exceptions` in its three-bullet shape (Style Guide → README-NOTES). It moves each `Declined:` entry under `## Rejected Ideas`, leaves UI copy and layout entries where they are, leaves entries about rows kept out of a data table for the Data Review, deletes the heading if nothing is left, and lists each comment it added as `file: comment`.

Fix-prompt block rules and the non-developer description rule are in the preamble. One addition here: if a fix must run after another issue's fix, say so in one clause inside that sentence — there is no separate field for it.

Use this block per issue:

### Issue N: short title
One plain sentence for a non-developer: what the player experiences and why it matters.
```markdown
Issue N: short title
A complete, self-contained, runnable fix prompt following the rules above.
```
