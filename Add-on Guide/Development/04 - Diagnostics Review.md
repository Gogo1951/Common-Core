# WoW Add-on Diagnostics Review (Editing, Diagnostics Only)

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `the Diagnostics Review`. Write scope: **the `Diagnostics/` folder except the Diagnostics-Kit copy (`Diagnostics/Diagnostics-Kit.lua`, read-only like every kit; Pass Preamble), the TOC lines that load it, `ns.EVENT_NAMES` and the dispatcher's one logging call in `Features/Core.lua`, the add-on's offline Event Log tests, the Diagnostics panel's registration line in `Options/Options.lua` (it registers `ns.BuildDiagnosticsOptions` itself, not its result), moving the add-on onto Diagnostics-Kit (`References/Diagnostics-Kit.md` → Moving an add-on onto the kit), deleting the copied framework files and a legacy `Features/Diagnostics.lua` or `Options/Options-Diagnostics.lua` the kit replaces along with their TOC lines, plus a read-only `ns` accessor in a feature file when a probe needs state that file keeps local (one function returning the value, nothing else), plus the add-on's `.luacheckrc` `read_globals`, for the globals the kit reads.**

The Diagnostic Tools panel is what a player pastes into a defect report, so it should capture everything that could explain a defect, and nothing that changes the game. This pass makes it so: the add-on is on Diagnostics-Kit, every manifest covers the add-on's whole surface, and the context probe answers every "nothing happens" report the add-on could get.

**This pass asks nothing and hands back nothing to apply.** The code is the evidence: every change the checklist calls for, it makes, and it says what it did.

## Workflow — five phases (0–4), all required

0. **Permissions** — per the preamble.
1. **Review.** Read Style Guide → DIAGNOSTIC TOOLS, `References/Style Guide - Build Reference.md` → DIAGNOSTIC TOOLS and `References/Diagnostics-Kit.md`, then the add-on's `Diagnostics/` folder and everything it probes: the dispatcher in `Features/Core.lua`, every feature file, the data folders, the options, and the saved-variables defaults. Build a full picture of every way a feature can silently fail to fire.
2. **Apply.** Make every change the checklist below finds, one checklist area at a time. After each, run the checks `CLAUDE.local.md` lists on the changed files, fix what they flag, and give one status line, for example: `Manifests: added 3 events, 2 API checks and the Bags data row; probe now reads the combat and level gates.`
3. **Report.** One line: what the reports now cover, or that nothing needed changing. The status lines aren't repeated. Anything the kit itself gets wrong goes in Guide Feedback, naming `addon-kits/Diagnostics-Kit/`. Running its reports is never homework for the maintainer: they open it when a defect report needs it. Then give the Copy to Other Flavors command.
4. **Worth Running Data Review?** Last, just before the Next Pass prompt, one line: yes or no, and why. **Yes** when a file in a flavor folder under `Data/` or a TOC's data lines changed since the last release tag (`git describe --tags --abbrev=0`, then `git diff --stat {that tag} -- 'Data/*/*' '*.toc'`, as two plain calls), when this pass added a data-source row, when any data file a TOC loads has a Last Validated date over six months old or none (Style Guide → DATA → Data File Layout), or when the maintainer mentioned a new game patch or build. **No** when the release left the data alone, as a small fix or a settings change does. An add-on with no data files says no and gets no step 5 prompt. Either way, a Validate Data report that flags a bad or missing ID in the in-game test makes it worth running. On no, it offers no prompt, and step 5 is skipped.

## Checklist

**On the kit.** `Diagnostics/Diagnostics-Kit.lua` is the add-on's whole framework, matches Common-Core's copy (Local Setup syncs it), and loads first in the Diagnostics group. An add-on still on a copied framework moves onto the kit in this pass (`References/Diagnostics-Kit.md` → Moving an add-on onto the kit). Every file left in `Diagnostics/` is the add-on's own manifests, and none redefines what the kit does. Where the rules and the kit disagree, follow the rule as far as the manifests can, and put the kit fix in Guide Feedback.

**Every manifest covers the whole surface.** Find the surface with:

```
grep -rn "RegisterEvent\|RegisterUnitEvent\|GetCVar\|C_CVar\|IsPlayerSpell\|IsSpellKnown\|C_Spell\.\|C_Item\.\|C_Map\.\|C_TradeSkillUI\." --include="*.lua" . | grep -v "Includes/\|Diagnostics/\|-Kit\.lua"
```

- **Events** — every registered event is in `ns.EVENT_NAMES` and routes through the dispatcher. Events a shared kit registers on its own frame are the kit's and stay out of it.
- **API checks** — every API COMPATIBILITY routes, and every load-bearing API the core loop depends on, has a row in `ns.DIAGNOSTIC_API_CHECKS`. Validate Data's readers are the kit's and stay out of it.
- **Data sources** — every file in every flavor folder has a row in `ns.DIAGNOSTIC_DATA_SOURCES`.
- **Name lookups** — every game record the add-on names by ID has a row in `ns.DIAGNOSTIC_NAME_LOOKUPS`.
- **Spells and CVars** — every spell the add-on gates on and every CVar it reads or writes shows in a probe.
- **Saved Variables** — the dump reaches every table the add-on saves, and prints every row a player can edit.

Add what's missing, and drop any row for something the add-on no longer uses.

**The context probe answers "nothing happens."** For each feature, list every reason it could fail to fire: a setting off, a gate (combat, level, class, zone, instance), a spell not known, an API returning nil, an empty cache, an item not loaded. The probe prints each one's current value; add the read for any it can't show. This is the check that makes the panel worth having; spend the time here.

**All five tabs** (four without data files; Style Guide → DIAGNOSTIC TOOLS → Layout), each with every report it should hold, the Localization tab included (Build Reference → DIAGNOSTIC TOOLS → Localization Tab).

**Event Log** — the dispatcher's one guarded call, the buffer and argument caps, and firehose events handled per Build Reference → Event Log Noise, with its three tests where the add-on has offline tests. An add-on that registers any `CHAT_MSG_*` event carries the privacy hint.

**Hard rules** — read-only and side-effect free, nothing on load or on panel open, the enable gate runtime-only and off by default, off means off, strings plain English in `ns.DiagnosticsStrings`, in the house wording (Style Guide → TONE AND COPY → English), and every report opening on the full Report Header.
