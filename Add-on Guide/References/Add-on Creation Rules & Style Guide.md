# ADD-ON CREATION RULES & STYLE GUIDE

Strict rules for all Lua code and text generation across all Gogo1951 add-ons.

**The rules here are authoritative — follow the rules, not any one file.** Snippets and named reference repos show the required *shape*; they are examples, not specs to reproduce byte-for-byte. Where a rule conflicts with a live file, the rule wins and the file is what gets fixed — in its own repo. The one exception is a difference the maintainer made: that is the new standard, and Guide Feedback proposes the guide change (README-NOTES). When that file is another add-on's (a named reference), the maintainer fixes it in a session launched in that add-on; a pass working on this add-on never touches it or files work against it.

**One check comes first: the rule's Live reference.** Before fixing an add-on to match a rule that changes what players see, read the add-on the rule names as its Live reference on GitHub `main`. If the reference does the opposite of the rule, the guide may be what's wrong. Ask the maintainer about the conflict (ASKING THE MAINTAINER), describing what the rule does and what the reference does in player words, and change nothing until they rule.

**A rule that changes what players see changes only on the maintainer's explicit yes to that change.** This covers anything they see or feel: chat output, UI, defaults, and when anything prints, shows or runs. Whoever proposes it states it as before → after in player terms, checks it against the section's Live reference, and says in the question when the change would put the reference out of compliance. It never rides along with a wording, consolidation or cleanup edit. Once it's approved, the maintainer brings the reference add-on into line in its own session, so the guide and its reference never disagree; no pass on another add-on does it.

An add-on's departures from this guide live in its `README-Notes.md` — see README-NOTES.

-----

## GLOSSARY — HOUSE SPELLINGS

The maintainer's spellings are deliberate. **Never "correct," flag, or normalize them anywhere** — strings, READMEs, comments, reports, or chat. This glossary governs enUS; interpret its intent best-effort in other locales and don't re-ask per locale.

| Use | Never | Scope note |
|---|---|---|
| Add-on / add-on | Addon, addon, AddOn | Prose and player-facing text. Code identifiers (`ADDON_NAME`, `AddonNameDB`), API names (`C_AddOns.GetAddOnMetadata`), the `Interface/AddOns` path, and external titles keep their technical spelling. |
| Mini-map / mini-map | Minimap, minimap | Prose and player-facing text. `Features/Minimap-Button.lua`, the `minimap` saved-variables key, LibDBIcon APIs, and existing section headers keep their technical spelling. |
| Options Interface | options interface, Options Panel, Settings menu | Player-facing text. Two phrasings stay sanctioned: "options panel" for the AceConfig surface (this guide's own prose), and "Blizzard Options/Settings interface" for the host window — never collapse that one into "Options Interface". Code identifiers, file names, and section headers keep their spelling. |
| Left-Click, Right-Click, Middle-Click / Shift + Left-Click | Left Click, Right click, Shift-Click, Shift+Click, Shift-Right-Click | A hyphen joins the words for one button: Right-Click is one press, so it's one word. A modifier plus a click is two buttons, so they're never hyphenated together: `Shift + Left-Click`, spaces around the `+`. |
| CurseForge | Curseforge, Curse Forge | — |
| GitHub | Github, github | — |
| Wago | wago, WAGO | Site addresses (`addons.wago.io`, `wago.tools`) stay lowercase. |
| WoW | Wow, WOW | — |
| Battleground, Arena, Dungeon, Raid | battleground, arena, dungeon, raid | Player-facing text, when it names the kind of place the player is in. Other locales follow their own language's capitals. |
| `(=` | =), :), 🙂 | The house smiley, used verbatim. |

-----

## REPOSITORY LAYOUT

```
Repo-Name/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── config.yml              The "New issue" page's links, this add-on's own — see COMMON-CORE
│   │   ├── defect.yml              Shared: the Defect form — see COMMON-CORE
│   │   └── request.yml             Shared: the Request form — see COMMON-CORE
│   └── workflows/
│       ├── ci.yml                  Shared: calls Common-Core's CI — see COMMON-CORE
│       ├── issue-labels.yml        Shared: calls Common-Core's issue labeling — see COMMON-CORE
│       └── package.yml             Shared: calls Common-Core's release — see COMMON-CORE
├── .gitattributes                  Shared — see COMMON-CORE
├── .gitignore                      Shared — see COMMON-CORE
├── .luacheckrc                     Lint config — see LINTING
├── .pkgmeta                        Externals and ignore list
├── AddonFolder_Vanilla.toc         Classic Era, Season of Discovery included
├── AddonFolder_TBC.toc             TBC Anniversary
├── AddonFolder_Camelot.toc         WoW Forever — one TOC per target, never an unsuffixed one; see TOC FILE FORMAT → Flavor TOCs
├── Bindings.xml                    Optional — only if the add-on ships a key binding
├── Data/
│   ├── Flavor.lua                  see COMPATIBILITY
│   ├── Data.lua
│   ├── Message-Languages.lua       Optional — only with an editable message (MESSAGES → Editable Messages)
│   ├── Default-Settings.lua
│   └── {Game}/{Table-Name}-{Game}.lua  Optional as a set — one folder per flavor; see DATA → Flavor Folders
├── Diagnostics/                    Diagnostic Tools: Diagnostics-Kit plus the add-on's manifests — see DIAGNOSTIC TOOLS
├── Features/
│   ├── Core.lua
│   ├── Utilities.lua
│   ├── Announcements.lua
│   ├── {Feature-Name}.lua          Optional — one per feature; a single-feature add-on may stay in Core.lua
│   ├── Minimap-Button.lua          Optional — only with a mini-map button (MINIMAP BUTTON)
│   ├── Menu-Kit.lua                With a mini-map menu, once the button's tooltip has moved — the menu renderer, copied unchanged (MINIMAP MENU)
│   ├── Chat-Kit.lua                Every print and sent message, copied unchanged (MESSAGES)
│   ├── Tooltip-Kit.lua             With tooltip lines of its own — the hooks and blocks, copied unchanged (TOOLTIPS)
│   ├── Handover-Kit.lua            Taking over a retired add-on, or in a retired add-on's final release — copied unchanged (SAVED VARIABLES → Retired Add-ons)
│   └── Minimap-Menu.lua            With a mini-map menu, once the button's tooltip has moved — what goes in the menu (MINIMAP MENU)
├── Includes/
│   ├── Images/                     The icon and other art
│   ├── Libraries/                  Vendored libraries — see REQUIRED LIBRARIES
│   └── Sounds/                     Optional — only if the add-on plays sound
├── Locales/
│   └── enUS.lua                    Source of truth; the full set ships beside it — see LOCALIZATION
├── Options/
│   ├── Options-Kit.lua             Once the add-on is on Options-Kit — copied unchanged from Common-Core (OPTIONS PANEL → Options-Kit)
│   ├── Options-Utilities.lua
│   ├── Options-General.lua
│   ├── Options-{Feature-Name}.lua  Optional — one file per feature panel
│   ├── Options-Profiles.lua
│   ├── Options-Feedback-Support.lua
│   └── Options.lua
├── Tests/                          Optional — offline tests; see LUA 5.1 → Offline Tests
├── LICENSE                         MIT
├── README.md                       End-user documentation
├── README-Notes.md                 The add-on's exceptions to this guide — see README-NOTES
├── README-Technical.md             Code map Claude reads first — step 10
└── README-Testing.md               Optional — manual test plan; never a finding either way
```

**Every entry in the tree is mandatory unless its annotation says otherwise.** FILE STRUCTURE says what each file is *for*. On required-versus-optional, the tree wins. An optional entry ships exactly when its annotation's trigger is met, never on preference.

Live reference: **Tracking Eye** — the folder layout, end to end, mini-map menu and offline tests included.

**Dev-only files are outside this tree's scope.** A file that exists only for development — an API/type stub, a maintainer backlog, a parity harness under `tools/` — may sit anywhere in the repo; offline tests are the exception and live in `Tests/`. Its presence is never a finding; it is never added to the TOC (stubs that define real API names would overwrite live globals at load); and it must be in the `.pkgmeta` ignore list — one that isn't is a finding. The tree's own entries stay mandatory even when the ignore list keeps them out of the zip.

-----

## FILE STRUCTURE

|File|Responsibility|
|---|---|
|`Data/Flavor.lua`|Flavor identity (`ns.FLAVOR`, `ns.EXPANSION`, `ns.IS_DISCOVERY`) and the loaded data folder (`ns.DATA_FOLDER`). Copied byte for byte from `References/Canonical Files/Flavor.lua` — see COMPATIBILITY.|
|`Data/Data.lua`|Locale initialization (`ns.L`), constants, enums, color tables, target marker, AceConfig registry names, URLs. No logic beyond `GetLocale`.|
|`Data/Default-Settings.lua`|`ns.DATABASE_DEFAULTS`, the AceDB-3.0 defaults table.|
|`Data/Message-Languages.lua`|With an editable message. Each message language's name and the default text of every editable message, one row per supported locale (MESSAGES → Editable Messages).|
|`Data/{Game}/{Table-Name}-{Game}.lua`|Static game data, one complete set per flavor — see DATA → Flavor Folders.|
|`Features/Core.lua`|Add-on identity, saved-variable lifecycle, central event dispatcher — every registered event routes through it (feature files never call `RegisterEvent` or create an event frame; a shared kit's own frame is the kit's), with the event list exported as `ns.EVENT_NAMES` so the dispatcher and Diagnostics can't drift. No shared utilities.|
|`Features/Utilities.lua`|Stateless functions used by multiple files: API shims, color accessors, tooltip helpers, parsing, small game-state predicates.|
|`Features/Chat-Kit.lua`|Every print and sent message, copied unchanged from Common-Core's `addon-kits/Chat-Kit/`; CI checks it byte for byte (MESSAGES).|
|`Features/Tooltip-Kit.lua`|With tooltip lines of its own. The tooltip hooks and blocks, copied unchanged from Common-Core's `addon-kits/Tooltip-Kit/`; CI checks it byte for byte (TOOLTIPS).|
|`Features/Handover-Kit.lua`|Taking over a retired add-on, or in a retired add-on's final release. The handover, copied unchanged from Common-Core's `addon-kits/Handover-Kit/`; CI checks it byte for byte (SAVED VARIABLES → Retired Add-ons).|
|`Features/Announcements.lua`|The add-on's own messages, built on Chat-Kit: an editable message's fill and build functions (MESSAGES → Editable Messages).|
|`Features/{Feature-Name}.lua`|Self-contained feature module. Owns its logic, timers, caches. Exposes only what other modules need via the namespace.|
|`Features/Minimap-Button.lua`|Optional. LDB object and button; a rest or a Left-Click on it opens the menu.|
|`Features/Menu-Kit.lua`|With a mini-map menu. The menu renderer, copied unchanged from Common-Core's `addon-kits/Menu-Kit/`; CI checks it byte for byte (MINIMAP MENU).|
|`Features/Minimap-Menu.lua`|With a mini-map menu. What goes in the menu: its feature blocks, flyouts and Options row.|
|`Diagnostics/Diagnostics-Kit.lua`|The Diagnostic Tools framework and panel, copied unchanged from Common-Core's `addon-kits/Diagnostics-Kit/`, first in the TOC's Diagnostics group; CI checks it byte for byte (DIAGNOSTIC TOOLS).|
|`Diagnostics/Manifests.lua`|The add-on's own manifests and context probe, read by Diagnostics-Kit. A feature's probe or Message Length report may sit in its own `Manifests-{Feature}.lua` or `Message-Length-{Feature}.lua` beside it. Self-contained English strings. No gameplay logic.|
|`Options/Options-Kit.lua`|Once the add-on is on Options-Kit. The shared options pieces, copied unchanged from Common-Core's `addon-kits/Options-Kit/`, first in the TOC's Options group; CI checks it byte for byte.|
|`Options/Options.lua`|AceConfig registration, Blizzard panel wiring, panel navigation, slash commands. Nothing else.|
|`Options/Options-Utilities.lua`|Shared options infrastructure: widget helpers, shared list builders, custom AceGUI widgets, item-cache warming.|
|`Options/Options-General.lua`|The root General panel. No reset controls (see SAVED VARIABLES → Reset).|
|`Options/Options-{Feature-Name}.lua`|One file per options panel, named for the panel's enUS tab name or a `Features/` file it configures. A panel may hold several features' settings.|
|`Options/Options-Profiles.lua`|Returns the stock AceDBOptions-3.0 table unmodified.|
|`Options/Options-Feedback-Support.lua`|The Feedback & Support panel: the mandated Level Up note, the four links and the version line — see OPTIONS PANEL → Feedback & Support Panel.|
|`Locales/{langCode}.lua`|AceLocale-3.0 strings, our own words only (GAME NAMES). `enUS.lua` is source of truth.|

- **Single-feature add-ons** may keep the feature's pipeline in `Core.lua` rather than splitting it into a one-file `Features/` module; both shapes are correct. Otherwise `Core.lua` holds no feature logic.
- A function belongs in `Utilities` only when multiple files use it. ("Utilities", never "Helpers.")
- Everything hangs off the namespace table (`local ADDON_NAME, ns = ...`). The only globals are the ones something outside the add-on's own Lua must reach — SavedVariables tables, slash registrations, named frames, a key binding's global handler and `BINDING_*` strings (declared in a `Bindings.xml` at the add-on root, auto-loaded by the client and never listed in the TOC), and the names a written macro body reaches through `/run`. Each carries the add-on's distinctive prefix.
- **Keep files small and single-purpose.** Actively look for splits rather than letting files grow. When a file does more than one job or has grown past holding in your head, flag it and recommend a concrete split — which functions move where, and what each resulting file owns. Split on responsibility, not line count. A split-out file stays in its parent's folder, or a subfolder named for its feature, and the rules that bound its code move with it.
- **Off means off.** A feature's switch in `ns.FEATURES` turns off everything the feature does: its windows, macros, messages, timers and tracking. While it's off, none of its code runs beyond reading the switch and drawing its options. Events only it needs are unregistered, a shared handler skips its part, and its tickers stop. Switching it off cleans up at once: windows close, macros it made are deleted, held state is cleared, and anything queued is dropped (in combat, protected changes wait for combat to end). A switch for one part of a feature (its window) works only while the feature is on, and never keeps running without it. A switch that names one direction of a feature (sharing your totals) turns off that direction only, when its tooltip says what stays on. Core applies this at login, on a profile change and on every switch. Live: `EVENT_NEEDS`, `ns.ApplyFeatureEvents` and `ns.SetFeatureOn` in Thanks for the Buff's `Features/Core.lua`.

-----

## COMPATIBILITY

Every add-on supports every current target, one TOC each (TOC FILE FORMAT → Flavor TOCs). **Forever is the Retail engine running Classic Era data, plus new content still being datamined** — expect Retail API behavior with Classic items and spells, and test every feature there before each release.

- **The TOC names the flavor; code never works it out.** `Data/Flavor.lua` reads the chosen TOC's `## X-Flavor` and is the only place flavor identity is decided. Never identify a client by `WOW_PROJECT_ID`, a build number, or an interface range — Forever's `WOW_PROJECT_ID` has already changed value once, from Retail's `WOW_PROJECT_MAINLINE` to its own `WOW_PROJECT_CAMELOT`. It sets `ns.FLAVOR` from that field, `ns.EXPANSION` (the game's major version, Forever counting as 1), `ns.IS_DISCOVERY` (Season of Discovery, which no TOC can name) and `ns.DATA_FOLDER` (the data folder this client built). The file is identical in every add-on: copy `References/Canonical Files/Flavor.lua` byte for byte.

- **Put each flavor difference in the first of these places that can hold it:**
    1. **Data** — the rows in each flavor folder (DATA → Flavor Folders).
    2. **The TOC** — a feature with no path on a flavor is left out of that flavor's TOC, never half-run behind scattered checks: its `Features/` file and options panel go together, and the events only it needs go unregistered there, since registering an event the client lacks throws. Shared code that reaches into it checks that it loaded.
    3. **One `ns` accessor** in `Features/Utilities.lua`, for an API the engines genuinely differ on: modern branch first, resolved once at load, never written into a Blizzard global.
    4. **A code gate**, for behavior only. It reads `ns.FLAVOR` or `ns.IS_DISCOVERY`; one meaning "this expansion or later" compares `ns.EXPANSION` with `>=` — never an equality chain, and never a default branch that files an unrecognized flavor as the newest.
- **Don't codify differences between clients on assumption.** A flavor gate or client-difference workaround needs a demonstrated difference behind it: a manual test for how something behaves, and for whether a client *has* an API, event, or template, its UI source (one branch per client at <https://github.com/Gethe/wow-ui-source>) or a Diagnostics API row. An existing gate is never a finding for lacking that evidence, only for breaking a rule here.
- **Call a namespaced API directly wherever all three clients ship it** (`C_AddOns`, `C_Container`, `C_Item`, `C_Minimap`, `C_Secrets`, `C_Spell`, `C_SpellBook`, `C_UnitAuras`), with no legacy fallback — the Retail engine has dropped the legacy globals (`GetItemInfo`, `GetSpellInfo`, `UnitBuff`), so a bare legacy call errors on Forever.
- **Pick compatibility APIs by availability, never by truthy result.** `(C_CVar.GetCVarBool(...)) or GetCVar(...)` silently falls through to the legacy read whenever the modern call returns `false`. Check the API exists, then call exactly one, and check the modern one first: other add-ons put legacy globals back on Forever (Questie restores dozens, `UnitAura` and `GetSkillLineInfo` among them), so a legacy global being present proves nothing about the client.
- **A name the client doesn't know throws, so check before naming it.** `HookScript` on a script type the widget lacks throws (`OnTooltipSetUnit` is gone on Forever), and so does `CreateFrame` with a template the client doesn't ship (Forever's tab template is `PanelTabButtonTemplate`, not `TabButtonTemplate`). Ask `frame:HasScript(name)` and `C_XMLUtil.GetTemplateInfo(name)` first; events follow the TOC rule above.
- **Wrap the risky call, never a block.** A `pcall` around setup code turns one missing API into a whole feature that silently never starts.
- **A frame parented to a Blizzard panel stays protected for good.** After `SetParent` onto one, `IsProtected()` stays true even back on `UIParent`, and in combat only `SetAlpha` still goes through. Parent to `UIParent`, anchor next to the panel, and write nothing to the panel itself. Never call `SetUIPanelAttribute` or `RegisterUIPanel`, which taint Blizzard's secure panel chain; a window that closes on Escape goes in `UISpecialFrames`.
- Never use `SetBackdrop` without `BackdropTemplateMixin` or `BackdropTemplate` inheritance.
- **Combat-calculation features don't work on Forever, same as Retail.** In-combat reads of auras, cooldowns, casting, and unit identity come back secret: an aura read throws, and a secret value can't be tested or compared. Ask `C_Secrets` before any read that can go secret, and never work around one — a feature that needs the real value has no Forever path. The combat log is restricted there too: registering `COMBAT_LOG_EVENT_UNFILTERED` raises `ADDON_ACTION_FORBIDDEN` against the add-on, which `pcall` can't catch, so a feature built on it stays out of the Camelot TOC.
- **Chat lines can arrive secret too.** Treat every `CHAT_MSG_*` payload as one that can be secret on Forever: each chat-line parser checks it with `issecretvalue`, where the client has it, before matching, and skips a secret line.

### Game Mechanics

- **Cooldown checks distinguish real cooldown from the GCD** — never with a magic threshold like `duration > 1.5`, which breaks under haste. `C_Spell.GetSpellCooldown` reports a spell on GCD as a short nonzero `duration`, so `duration > 0` alone misreads "on GCD" as "on cooldown." Compare ready times: a spell is on real cooldown when `duration > 0` and its `start + duration` exceeds the GCD's own (read the GCD from any known zero-cooldown spell). Where "ready within one GCD" is close enough, plain `duration > 0` is acceptable — say so in a comment at the call site.
- **Every spell rank has its own ID.** A lookup or cast by name resolves to the highest rank the player knows, and an aura carries the ID of the rank that was cast, so a check for a buff matches every rank's ID, never one. Read durations off the aura, never hard-code them: Forever changed some (Blessing of Might lasts an hour there).
- **The BoP master-loot trade window is instance-wide, not raid-only.** Gates check `instanceType == "raid" or instanceType == "party"`; never "correct" that to raid-only.
- **Arenas restrict consumables.** Ordinary food, drink, potions and scrolls are blocked there; conjured food/water and the arena-only drinks still work. Any feature that writes or rewrites a consumable macro must suppress those paths in an arena — detect live via `IsInInstance()`, never via zone-ID lists.

### Character Names

| Client | A player sees | `UnitName(unit)` | `GetUnitName(unit, true)` | AceDB character key |
|---|---|---|---|---|
| Classic Era, TBC Anniversary, Retail | `Gogohunter` (own realm), `Gogohunter-Mankrik` (other realm) | `"Gogohunter", nil` on your realm, `"Gogohunter", "Mankrik"` off it | `Gogohunter` or `Gogohunter-Mankrik` | `Gogohunter - Mankrik` |
| WoW Forever | `Gogohunter Gogo` (no realms) | `"Gogohunter", "Gogo"`, for `"player"` too: the surname sits where the realm would, so the first value alone is only the first name | `Gogohunter Gogo` | `Gogohunter Gogo` |

- **On Forever, the space is the name.** Any name going into a macro, a `/target` line or a saved list is written `First Last`. Read the realm slot as the surname, or change the joining hyphen back to a space. Never send `First-Last` to the game. A `CHAT_MSG_ADDON` sender already arrives as `First Last`, so names built from `UnitName` are joined with a space before they're compared with it.
- **On realm clients, a realm in a name has no spaces or punctuation.** `GetNormalizedRealmName()` gives `AzjolNerub` where a player types `Azjol-Nerub`, so compare realms with those characters stripped.
- **`Ambiguate(name, "short")` gives the first name on every client.** That is the form menus show (MENUS → Window-Menus, Buff Duty).

-----

## DATA

Prefer storing game data statically in `Data/` over fetching it at runtime: static data is deterministic and never fails on a cache miss. **Store statically** anything keyed off an ID that doesn't change between patches — prices, item-to-spell mappings, vendor and recipe data, faction IDs, currency values, and tooltip-derived item flags (conjured, unique-equipped: fixed per-ID constants taken from Validate Data's tooltip column; feature code never scans a tooltip for them). **Pull from the API** anything that changes during a session — player, target and group state, equipped items, buffs and debuffs, cooldowns — and every name the player sees, which the client supplies by ID (GAME NAMES).

### Flavor Folders

**Every flavor gets its own complete copy of the add-on's static game data, and each client loads exactly one copy.** No universal files and no exceptions: a row true on five flavors is written in five files. Duplication is the accepted price of every data file holding the whole truth for one client and nothing else.

- **Seven folders, one per flavor, each named by its code name (TOC FILE FORMAT → Flavor TOCs):** `Data/Vanilla/`, `Data/Discovery/`, `Data/TBC/`, `Data/Camelot/`, `Data/Wrath/`, `Data/Mists/`, `Data/Mainline/`. An add-on with any static game data keeps all seven in its repo, whichever TOCs it ships, so a flavor's data can be built before its TOC exists; an add-on with none has no folders.
- **Every folder holds the same table names, each suffixed with its folder's name, and each file declares the same tables.** A table with no rows on a flavor is declared empty there (`ns.FOOD_ITEMS = {}`), so feature code reads every table without checking which flavor built it.
- **A file declares its tables whole.** One table lives in one file, and no file adds rows to a table another file declared.
- **Game IDs live only in the flavor folders**, default item/spell lists included: they sit beside the tables they draw from, and `Default-Settings.lua` reads them from there.
- **A TOC lists its own folder and no other.** Camelot copies Vanilla's files rather than listing them. **The one pairing is Season of Discovery**, which runs on the Classic Era client, so no TOC can select it: the Vanilla TOC lists `Data/Vanilla/` then `Data/Discovery/`, and each file in the pair opens with its guard, so exactly one folder's tables are built.
- **No row carries an expansion tag, a flavor column, or a flavor check** — its folder says where it is true.
- **Row order never carries meaning.** A table that must be ranked carries the rank as a field and is sorted after load.
- **Copies drift, so every change says where it went.** A pass that changes a row looks up the same ID in the other six folders and reports which copies it changed, which it left, and why.
- **A table over 20 rows is never retyped or reproduced.** Edit only the rows at issue, in place; copy or move rows between folders with a script, never by retyping, and confirm each folder's row count.

`Data/Vanilla/Food-and-Water-Vanilla.lua`, then `Data/TBC/Food-and-Water-TBC.lua` declaring the same table whole with TBC's rows. Discovery's files open with the inverse guard; no other folder's files have one. Each file ends with its `How We Got the Data` block (Data File Layout).

```lua
local _, ns = ...

if ns.IS_DISCOVERY then
	return
end

-- { itemId, category }
ns.FOOD_ITEMS = {
	{ 159, "WATER" }, -- Refreshing Spring Water
}
```

```lua
local _, ns = ...

-- { itemId, category }
ns.FOOD_ITEMS = {
	{ 159, "WATER" }, -- Refreshing Spring Water
	{ 27860, "WATER" }, -- Purified Draenic Water
}
```

### Default-Settings.lua

One AceDB-3.0 defaults table per add-on: the scope subtables the model calls for, one key per setting. Which model and which scope are decided in SAVED VARIABLES.

```lua
-- Data/Default-Settings.lua — Per-Character model
ns.DATABASE_DEFAULTS = {
	global = { -- account-wide
		showWelcome = true,
		featureEnabled = false,
		minimap = {},
	},
	profile = { -- per-character
		knownAbilities = {},
	},
}
```

**A macro the add-on writes starts on, never off.**

Under Simple, the same keys live in the `profile` subtable, and `global` is absent unless the add-on keeps reset-proof state (SAVED VARIABLES).

Default **item/spell lists** live in the flavor folders (DATA → Flavor Folders) and seed the saved list once, tracked by a saved flag — or, with no flag, whenever the list is missing or empty — and again on Restore Defaults. New default entries reach a settings map (a spell-toggle map) wherever the user never saved that key, but never an existing seeded list; note them in release notes. A settings map is never refilled on empty: one turned entirely off must survive logins, as must a flagged list the player emptied.

### Data File Layout

**A data file opens with its data.** Above each table sit only its legend, one line naming every field, and the Season of Discovery guard where Flavor Folders calls for one. Group dividers inside a table (`-- Arrows`) and each row's trailing name stay. No path line, no notes, no source up top.

**How the data was made goes in one block comment at the end of the file**, titled `How We Got the Data`, under six headings that are always present, in this order. A heading with nothing under it reads `None.`, so a reader knows it was checked rather than forgotten. A file declaring more than one table keeps one block and names the table wherever its notes or query differ. **Only the Data Review lays these files out or edits their comments**; every other pass leaves them alone.

- **Last Validated** — the date the Data Review last checked the file against this client's own data, then the source (`wago.tools`, or `Validate Data` for an in-game report) and the client and build it read. Without one it reads `Never.`, or `Never. Copied from Data/TBC/.` for a file copied from another folder; a pass line that predates dates keeps its client and build after `Undated`. **In a folder a TOC lists, a date over six months old, or none, is a finding.**
- **Notes** — the most important part, so write it for a person, not a database. Plain-English bullets saying what belongs in the table and why: what the rows have in common, what's left out and why, and what each computed field means and which code reads it. "Quest items that drop in multiples, so the player can end up with a spare after the turn-in," never the flag bits that find them. Hand-picked IDs and the reason they're hand-picked go here too. Notes is never `None.`: a file that arrives without them gets them written from its rows and the code that reads them. A source outside the three URL headings (another add-on, a fan site) is named in the Notes bullet that uses it, with its URL or version and the date it was read; never as a heading of its own.
- **SQL (CMaNGOS)** — the real query that pulled the rows, written against the CMaNGOS schema, after a line naming the database it ran against (`classic-db`, `tbc-db`, `wotlk-db`), so the table stays regenerable. Never a reconstruction: a query nobody ran to build these rows is fiction. Without one, the heading holds `TODO: Add SQL Query`, a sanctioned marker that never blocks release.
- **Wowhead** — the URL of every Wowhead listing the rows came from or were checked against. A URL is a pointer, not a regenerable query, so it never stands in for the SQL.
- **wago.tools** — the URL of every wago.tools table the rows came from or were checked against, at the build used: `https://wago.tools/db2/{Table}?build={Client}.{Build}`.
- **QuestieDB** — the URL of every QuestieDB raw table the rows were checked against (Data Review → phase 3).

No source is trusted across flavors: the Anniversary client renumbered items and abilities that a CMaNGOS database still lists under their old IDs. So a query or URL from another flavor's source is a lead, and only this client's own tables at a named build, or its own Validate Data report, earn a Last Validated date.

```lua
local _, ns = ...

-- [itemId] = { Item Use Level, Next Tier Use Level }, -- Item Name
ns.ALLOWED_DELETE_AMMO = {
	-- Arrows
	[2512] = { 1, 10 }, -- Rough Arrow
	[2515] = { 10, 25 }, -- Sharp Arrow

	-- Bullets
	[2516] = { 1, 10 }, -- Light Shot
}

--[[
How We Got the Data

Last Validated
	2026-10-04, wago.tools, WoW Forever 1.60.1.70205

Notes
	- Every arrow and bullet on this client, leaving out test, monster, deprecated and placeholder items.
	- Item Use Level is the level a hunter can use it. Where the game lists none, it's the item level minus 5, where every other arrow and bullet sits.
	- Next Tier Use Level is the use level of the next vendor arrow or bullet, the level this ammo becomes junk (GetAmmoEraseLevel in Features/Junk-Rules.lua). Ammo with none is never outgrown on this client.
	- The vendor line is hand-listed, because the game data can't tell vendor ammo from crafted or dropped ammo, and only vendor ammo is a replacement every hunter can buy. Arrows: 2512 Rough, 2515 Sharp, 3030 Razor, 11285 Jagged. Bullets: 2516 Light, 2519 Heavy, 3033 Solid, 11284 Accurate.

SQL (CMaNGOS)
	TODO: Add SQL Query

Wowhead
	None.

wago.tools
	https://wago.tools/db2/Item?build=1.60.1.70205
	https://wago.tools/db2/ItemSparse?build=1.60.1.70205

QuestieDB
	None.
]]
```

Live reference: **Magic Eraser** — any file in `Data/Vanilla/`, `Data/TBC/` or `Data/Camelot/`.

-----

## SAVED VARIABLES

### The Two Models

**Every add-on uses one of exactly two models, and which one is decided by a rule, not a preference — so no pass ever asks.**

| | **Simple** | **Per-Character** |
|---|---|---|
| Profile | One shared `"Default"` profile for every character | One `"Name - Realm"` profile per character |
| Where settings live | `ns.db.profile` by default — settings, mini-map position, welcome toggle, all of it. `ns.db.global` holds only reset-proof state (below). | Presentation and account-wide settings in `ns.db.global`; per-character state in `ns.db.profile` |
| `AceDB:New` third argument | `true` | omitted |
| What Reset Profile clears | Everything on the profile, back to install defaults | That character's profile only; `ns.db.global` is untouched, so account-wide settings survive |
| Reference repo | Magic Eraser | Tracking Eye |

**The selection rule: an add-on uses Per-Character if and only if it stores something that genuinely differs from character to character** — which abilities that character knows, a per-character ignore list, that character's own tracked history. State that is *about the character*, not about how the player wants the add-on to behave. An add-on storing nothing of that kind uses Simple. Read the add-on's data and apply the rule; there is no judgment call and nothing to record.

**A setting never goes in `ns.db.profile` under Per-Character just because it could.** If it has no reason to differ per character, it is account-wide — with one coherence rule: a feature's settings live in one scope, so when a feature's state is genuinely per-character (which abilities rotate, class-exclusive toggles), the rest of that feature's settings ride the profile with it rather than splitting the feature across scopes. A key whose effect persists in something every character shares (which General-tab macros exist) stays account-wide regardless, because per-character copies would undo each other. Under Per-Character, presentation — how the add-on presents itself and what it does to the client — is always account-wide, the mini-map position included, so switching or resetting profiles never moves the button. **Under Simple, `ns.db.global` holds only reset-proof state — what a profile switch, copy, reset, or delete must not take from the player:** presentation as just defined, and data the player built or the add-on accumulated (a hand-built list, a lifetime tally). Either scope is correct for those, except the mini-map button's position, which MINIMAP BUTTON → Building the Button places; anything else in `ns.db.global` is a finding, because Reset Profile must be able to restore it.

### Mechanics

- **One account-wide table, managed by AceDB-3.0.** Every add-on declares exactly one SavedVariables global — `AddonNameDB` — and hands it to AceDB. There is no `AddonNameCharDB` and no `SavedVariablesPerCharacter` line: per-character state is an AceDB *profile*, not a second table.
- `Features/Core.lua` creates the database at the **SavedVariables init point** — a name-guarded `ADDON_LOADED` (`if arg1 ~= ADDON_NAME then return end`) or `PLAYER_LOGIN`, never file scope and never `PLAYER_ENTERING_WORLD`, which refires on every loading screen:

    ```lua
    ns.db = LibStub("AceDB-3.0"):New("AddonNameDB", ns.DATABASE_DEFAULTS)       -- Per-Character
    ns.db = LibStub("AceDB-3.0"):New("AddonNameDB", ns.DATABASE_DEFAULTS, true) -- Simple
    ```

- **Defaults come from `ns.DATABASE_DEFAULTS`.** AceDB applies them when a scope is first accessed and handles explicit-`false`-vs-nil correctly. Never hand-merge defaults, and never write `db.field = db.field or default` — the `or` overwrites an explicit `false`.
- **Profile refresh — resets and switches must apply live.** Switching or resetting changes `ns.db.profile` and fires AceDB's callbacks, but only settings read live from the database update on their own; anything applied imperatively (events registered off a toggle, frames shown or hidden, LibDBIcon, applied scales) stays stale until a `/reload`. Right after `AceDB:New`, wire the settings-apply path to the callbacks:

    ```lua
    for _, msg in ipairs({ "OnProfileChanged", "OnProfileReset", "OnProfileCopied" }) do
        ns.db.RegisterCallback(ns, msg, "ApplyProfile")
    end
    ```

    `ns:ApplyProfile` re-applies state from the active profile (and, under Per-Character, from `ns.db.global`) and calls `NotifyChange` for each registered panel so open options redraw.
- When the add-on has a mini-map button, its position lives in the `minimap` subtable, scoped as presentation. Pass that subtable directly to LibDBIcon.
- A retired key is nilled explicitly (`ns.db.profile.oldField = nil`) inside the change's migration, so the line is tagged and removed with it (Migration Windows).
- **Persisted derived caches:** when adding a field to a cache's schema, extend the stale-schema guard to nil-test the newest field. Version-stamp invalidation fires only on release bumps, never on same-version dev edits.

### Other-Client Characters

**Every add-on drops characters copied in from another game version, at every load, without a message.** Players copy a WTF folder from one client to another (Era to WoW Forever, say), and every character saved there comes along: other clients' characters show up in per-character lists, carry their settings, and fill the saved file. AceDB keys characters `"Name - Realm"` on realm clients and `"First Last"` on the realm-free ones (WoW Forever), so a saved character key shaped the other way from the one being played (`ns.db.keys.char`) can't belong to this client. Its `char` section and `profileKeys` entry go. Under Per-Character, its own profile (named after it) goes too, unless a character that stays still uses it. AceDB namespaces get the same treatment. Other profiles, `"Default"` included, are never touched.

- **It is not a migration.** A folder can be copied over again at any time, so the prune is permanent and carries no `MIGRATION` tag.
- **It runs right after `AceDB:New`**, before migrations, `ApplyProfile` wiring, or anything that reads `ns.db.sv`.
- **Realm clients can't tell each other apart.** Nothing on the client lists another version's realms, so a `"Name - Realm"` key copied from Era to Anniversary stays. Never guess from realm names.
- **Where the add-on has offline tests** (LUA 5.1 → Offline Tests), it has one test per direction: a Forever load drops a seeded `"Name - Realm"` character, and a realm load drops a seeded `"First Last"` one while keeping a character on another realm.

Copy `References/Canonical Files/Other-Client-Prune.lua` byte for byte into `Features/Core.lua`, and call it on the line after `AceDB:New`:

```lua
ns.db = LibStub("AceDB-3.0"):New("AddonNameDB", ns.DATABASE_DEFAULTS, true)
PruneOtherClientCharacters()
```

Live reference: **GogoLoot** — `Features/Core.lua`.

### Migration Windows

**Every change to the shape, name, or scope of saved data ships with its own migration for the data players already have, supported for 30 days.** Everything that exists only to carry what an earlier release saved into the current one — a repair of wrongly saved rows included — is tagged where it sits (code, TOC line, `.luacheckrc` name, test) with `MIGRATION (remove after YYYY-MM-DD)`, dated 30 days past the release that ships it and never re-dated. A migration never depends on code tagged with an earlier date — not an earlier migration's file, TOC line, call site, or version stamp; it carries its own tagged call and its own guard, so each tag deletes cleanly on its date. Code that stays never depends on tagged code either: anything both use sits outside the tag. Inside its window, tagged code may name what the old data names — a legacy `SavedVariables` global, retired keys, retired globals a written macro body still calls, the game IDs of rows to repair — and no other rule is read against those names. Once the date passes, the next pass that touches the add-on deletes everything so tagged. Data players built by hand is never dropped without a bridge.

**A remove-after date expires that one migration, never migrations as a class.** Every new data-structure change gets its own fresh 30-day bridge — no shared cutoff ever means "no migrations from here on."

### Retired Add-ons

**An add-on that carries a retired add-on's features takes it over with Handover-Kit,** Common-Core's `addon-kits/Handover-Kit/` (`Features/Handover-Kit.lua`), copied unchanged like every kit. The retired add-on's final release ships the same file. Its calls and its `HANDOVER_*` strings, which ship in every locale of both add-ons, are in the file's header.

- **The new add-on calls `Kit.TakeOver` once its database is open and on the character's own profile:** on the line after `PruneOtherClientCharacters()`, or after any later step that switches the profile (Good to Go's `UseOwnProfileWhenUnnamed()`). It copies the old saved-variables table into `global.handover[folder]` once, applies it once per account and once per profile (old values win, once), disables the old add-on for every character, and says so in a popup.
- **The new add-on's TOC lists the old folder in `## OptionalDeps`,** so the old table is loaded before it opens its own.
- **The final release calls `Kit.PointTo`** and keeps its `## SavedVariables` line and its features. While the new add-on isn't loaded, it shows a popup with the new add-on's link at every login; while it is, it stays silent.
- **The final release's `.pkgmeta` adds `required-dependencies:`** with the new add-on's CurseForge slug from the master list, so CurseForge installs it alongside.
- **The handover never expires.** It is not a migration (Migration Windows): no `MIGRATION` tag and no removal date, since a player can install the old add-on at any time.

### Reset

**Canonical rule. Profile reset lives on the Profiles panel and nowhere else:** the General panel carries no reset control, and the Profiles panel adds no separate account-wide reset button. **Reset Profile** is the stock AceDBOptions-3.0 control and resets only the active profile (`ns.db:ResetProfile()`) — what that clears follows from the model, per the table above. Don't hand-roll a profile reset, and don't nil the SavedVariables global directly. Beyond Reset Profile, a panel may carry a **Reset** for any setting that takes real effort to put back by hand — a text input's default, an emote or ability checklist, or an item list's defaults (**Restore Defaults**, Build Reference → Item Lists) — and for keys Reset Profile cannot reach. Each is an `execute` on the panel that owns the setting, writes that setting's `ns.DATABASE_DEFAULTS` values back and nothing else, and sets `confirm = true` when it discards more than one value. It is drawn as a Reset row (OPTIONS PANEL → Widget Conventions). Every player-editable text input carries its Reset on its own row; any other is added only when requested, and one already present was requested.

-----

## TOC FILE FORMAT

```
## Title: Full Name
## Notes: The add-on's standard tagline.
## Author: Gogo1951

## IconTexture: Interface/AddOns/AddonFolder/Includes/Images/Icon.tga
## X-License: MIT

## Category-enUS: Category Name
# ...one ## Category-* line per supported locale.

## Interface: #####
## X-Flavor: TBC
## Version: @project-version@
## X-Curse-Project-ID: ######
## X-Wago-ID: ########

## SavedVariables: AddonNameDB
```

- `Title` is the Full Name (ADD-ON NAMES), as the game's AddOns list shows it.
- **`Interface` and `X-Flavor`** — one number and one flavor name per TOC, shown here for the TBC Anniversary TOC; see Flavor TOCs and Interface Versions below.
- `Notes` is the add-on's standard tagline, matching the README/CurseForge blurb. Single- and multi-sentence taglines are both correct.
- `IconTexture` uses forward slashes and points into `Includes/Images/`. It is the add-on's avatar, the one place the avatar shows in game (MINIMAP BUTTON → Avatar, Icons and Markers).
- **Category** — one per add-on, values copied verbatim from the wiki's canonical list (<https://warcraft.wiki.gg/wiki/Addon_Categories>), as `## Category-enUS:` plus one line per supported locale. Never CurseForge's category names: they look similar but don't match. Which category an add-on gets is the master list's Category column.
- **Release IDs** — every TOC carries `## X-Curse-Project-ID:` (numeric) and `## X-Wago-ID:` (8-character alphanumeric); per-add-on values live in the master list. A missing or placeholder ID is a Prelaunch Blocker.

### File Group Order

```
# Includes
# Exact ordered list lives in REQUIRED LIBRARIES → TOC Include Paths.

# Localization
Locales/enUS.lua
# ...one line per supported locale.

# Data
Data/Flavor.lua
Data/Data.lua
Data/TBC/{Table-Name}-TBC.lua
Data/Message-Languages.lua
Data/Default-Settings.lua

# Add-on Name
Features/Core.lua
Features/Utilities.lua
Features/Chat-Kit.lua
Features/Tooltip-Kit.lua
Features/Handover-Kit.lua
Features/Announcements.lua
Features/{Feature-Name}.lua
Features/Menu-Kit.lua
Features/Minimap-Menu.lua
Features/Minimap-Button.lua

# Diagnostics
Diagnostics/Diagnostics-Kit.lua
Diagnostics/Manifests.lua

# Options
Options/Options-Kit.lua
Options/Options-Utilities.lua
Options/Options-General.lua
Options/Options-{Feature-Name}.lua
Options/Options-Profiles.lua
Options/Options-Feedback-Support.lua
Options/Options.lua
```

Group headers are single-hash `#` comments; `##` is reserved for metadata fields the client parses, never a section divider. Localization loads first after Includes — AceLocale must register locales before `Data/Data.lua` calls `GetLocale`. `Data/Flavor.lua` opens the Data block because everything after it may read the flavor. The TOC's own flavor folder follows `Data/Data.lua`, and `Data/Default-Settings.lua` closes the block, since its default lists come from that folder. The add-on section is dependency-first throughout: the kits follow `Features/Utilities.lua`, Chat-Kit, Tooltip-Kit, then Handover-Kit (none needs another; this is just one order everywhere), with Menu-Kit just before the menu it draws, unless a feature file reads the kit or the menu as it loads. Then both follow the other kits, ahead of the feature files. Diagnostics-Kit opens the Diagnostics block, ahead of the add-on's manifests, and `Options.lua` registers its panel.

**Merged fragments load dependency-first.** When feature options are composed into the General panel as builder fragments rather than registered as their own panels, those files load *before* `Options-General.lua`.

### Footer

Every TOC ends with the feedback block, same format and link order. CurseForge and Wago live in the README's Setup section, not here. File ends with a newline.

```
# Feedback Welcome! (=
# Add-on Name on GitHub // https://github.com/Gogo1951/Repo-Name
# Add-on Name on Discord // https://discord.gg/eh8hKq992Q
```

### Flavor TOCs

**One TOC per flavor, named by the suffix that client looks for, and never an unsuffixed TOC** — each client loads only its own data folder, and a client the add-on doesn't support never sees it. **A flavor's code name is its Blizzard TOC suffix** (<https://warcraft.wiki.gg/wiki/TOC_format>). Use it unchanged as the TOC suffix, the data folder, the data file suffix, the `## X-Flavor` value, and every `ns` value. Season of Discovery has no Blizzard name, so it is `Discovery`. One word per flavor, Blizzard's own, leaves nothing to translate between a TOC and the files and code it loads, and no two data files share a name.

| Flavor | Client | TOC |
|---|---|---|
| Classic Era | 1.15.x | `_Vanilla.toc` |
| Season of Discovery | the Classic Era client | rides `_Vanilla.toc` |
| TBC Anniversary | 2.5.x | `_TBC.toc` |
| WoW Forever | 1.60.x | `_Camelot.toc` |
| Wrath | no live client | `_Wrath.toc` |
| MoP Classic | 5.5.x | `_Mists.toc` |
| Retail | 12.x | `_Mainline.toc` |

- **Every add-on ships a TOC for every current target** — today Classic Era, **WoW Forever**, and TBC Anniversary. A missing one is a **Blocker** in every pass that reads the TOCs: with no unsuffixed TOC to fall back on, that client never sees the add-on. A Wrath TOC waits for a live Wrath client; a Mists or Mainline TOC ships only where the add-on's master-list entry lists it under **Extra TOCs**; an unlisted one is a finding in every pass that reads the TOCs.
- **The TOCs match line for line except `## Interface`, `## X-Flavor`, each one's data-folder lines (DATA → Flavor Folders), and any feature that flavor cannot run (COMPATIBILITY).**
- Forward-prep for a flavor the add-on ships no TOC for yet (API guards, class tables, its data folder per DATA → Flavor Folders) is deliberate — never flag it or ask about it.

### Interface Versions

**Each TOC declares its own client's current number, and the numbers live in `Development/01 - Local Setup.md` (Session Prep's Prep 2).** One number per TOC: the packager fails the build when a TOC's number doesn't belong to its suffix's client. Numbers in this guide's examples are illustrative snapshots. No pass looks the numbers up externally or asks whether they're stale, and automated interface-version tooling is never added.

-----

## SECTION HEADERS

80-character dashed dividers between logical sections. The section name is the only thing between the two divider lines; explanatory comments go in a separate block below, blank-line separated.

```lua
--------------------------------------------------------------------------------
-- Constants
--------------------------------------------------------------------------------

-- The event log keeps only the most recent events.

local EVENT_LOG_SIZE = 500
```

-----

## COMMENTS

Comments are documentation for the next session. **Never delete or shorten a comment that explains why**: a trap, a coupling, a constraint, a design or a maintainer's choice. Cut only what restates the code, commented-out code, and comments the code has made untrue.

**What earns a comment:** something the code cannot say for itself — a constraint (combat lockdown, the 255-byte chat limit, a `C_Item.GetItemInfo` cold-call nil), a trap that would otherwise be reintroduced, a hidden coupling (a value, key or string another file depends on that a search for its name won't find; name the other file), the reason a surprising line is correct, or a maintainer's choice about that code that a review would otherwise undo.

- **Never restate the code.** `-- increment i`, `-- loop over items` — cut them.
- **Never leave commented-out code** or decorative banners. (The dashed dividers under SECTION HEADERS are a sanctioned structural format.)
- **The durable *why*** — a comment explaining the system rather than the line (architecture, data flow, subsystem pitfalls) — stays where it is, as written. Step 10 also writes it up in `README-Technical.md`; no pass moves or trims it. The one exception is a data file's `How We Got the Data` block (DATA → Data File Layout), which explains its table in place.

**Multi-line comments use `--[[ ... ]]`, never a `--` prefix on each line** (it breaks copy/paste, SQL especially). One-liners keep `--`, row legends and trailing notes included.

**Keep comments true.**

- **The code is the source of truth.** When you change code, update or delete every comment describing it in the same edit; when a comment and the code disagree, the comment is the defect — fix or delete it, never the code.
- **State current constraints and contracts, never history.** No "we used to", no "fixed a defect where", no references to code that no longer exists, no session narration. When a past defect must not recur, write the constraint that prevents it — lead with the trap, then the rule.

-----

## TABLE FORMATTING & STYLUA

Run StyLua in write mode, with its default configuration plus `--syntax lua51`, directly on every Lua file outside `Includes/` — the repos ship no `.stylua.toml`, and don't add one. CI checks the result with StyLua 2.5.2 (COMMON-CORE → What CI Enforces). **StyLua's default output is the house format and wins over everything**, including this guide's snippets and any repo file whose whitespace predates it. "Copy verbatim" means the *content*; the formatter owns the whitespace.

**Locally, never run `stylua --check` on the file itself.** It reports a whole-file diff for any file whose line endings differ from its output, so on a normal working copy it produces false failures that have nothing to do with formatting. Compare content only:

```sh
tr -d '\r' < FILE | stylua --syntax lua51 --check -
```

StyLua expands single-line guards and one-line function bodies to full blocks and strips manual alignment everywhere — **never hand-align columns**.

-----

## LINTING

Every repo ships a root `.luacheckrc`, identical in shape across add-ons and adjusted only in its name lists. **A clean `luacheck .` run accompanies `luac -p` wherever these docs require it**, and CI runs both on every PR (COMMON-CORE → What CI Enforces) — luacheck catches typo'd global reads, accidental global writes and shadowed locals. CI's `luac5.1` rejects what the client rejects; a newer local `luac` accepts `goto` and `//`, so StyLua's `--syntax lua51` flag is what refuses them on your machine.

```lua
-- .luacheckrc
std = "lua51"
max_line_length = false -- StyLua owns formatting
ignore = { "212/self", "611", "612", "613", "614", "621" } -- implicit self (house ns: methods) + whitespace — StyLua owns the latter
exclude_files = { "Includes/", ".claude/" } -- vendored or session-local, never linted
read_globals = {
	-- every WoW API the add-on reads, explicit
}
globals = {
	-- only what the add-on defines (FILE STRUCTURE's globals bullet): slash command names, binding globals
	SlashCmdList = { fields = { "ADDONNAME" } }, -- a field, so only the add-on's own slash entry is writable
}
```

`read_globals` is every WoW API the add-on reads and never writes; `globals` lists only what the add-on defines, with `SlashCmdList` declared as a field, never as a whole global. A luacheck warning is a finding, never a formatting nit: fix the code, or where one line is legitimately dynamic, annotate that line rather than widening the config.

-----

## LUA 5.1

WoW embeds Lua 5.1, and CI never uses a newer Lua: code or tests that only work on 5.2 or later pass on a newer interpreter and fail in game.

- No `table.unpack` (use `unpack`), `goto`, `//`, bitwise operators, or `io.read("a")` (use `"*a"`).
- `loadfile` has no environment argument; tests set one with `setfenv`.
- `-0` prints as `"-0"`; a test that compares formatted numbers normalizes with `+ 0`.
- `string.format("%s", nil)` raises an error, so test stubs supply every value the code formats.
- `and`/`or` keep only the first return value: `local a, b = X and X:f()` leaves `b` nil without an error. Test first, then call.

### Offline Tests

Optional. The entry point is `Tests/Run.lua`, run from the add-on root with `lua5.1 Tests/Run.lua`; it exits non-zero on any failure, and CI runs it whenever it exists. `.pkgmeta` ignores `Tests`, so it never ships.

**Where the add-on formats names or sends chat, the tests cover non-Latin text.** They send a Hangul, a Chinese and a Cyrillic name through every place that formats a name, and the `SendChatMessage` stub raises an error on invalid UTF-8 or more than 255 bytes, as the client does. The runner replaces `string.upper` and `string.lower` with versions that change bytes over 127 the way the game can. Don't use `os.setlocale` for this: under a UTF-8 locale, CI's Linux leaves those bytes alone, so the test passes on broken code.

```lua
local upper, lower = string.upper, string.lower
function string.upper(text)
	return (upper(text):gsub("[\224-\246\248-\254]", function(byte)
		return string.char(byte:byte() - 32)
	end))
end
function string.lower(text)
	return (lower(text):gsub("[\192-\214\216-\222]", function(byte)
		return string.char(byte:byte() + 32)
	end))
end
```

-----

## ADD-ON NAMES

**Every add-on has two names, both the maintainer's: a Full Name and a Short Name.** The Short Name may be the Full Name itself: Tracking Eye is both.

|Name|Where it goes|Example|
|---|---|---|
|**Full Name**|The TOC `## Title`; the Options category and root panel; the mini-map menu's header; anywhere the add-on is talked about: sentences, mandated copy, doc titles and prose|`# Good to Go`|
|**Short Name**|Window titles, shaped `Title // Short Name` (WINDOWS); the right side of every other menu's header and of a block it adds to someone else's tooltip (`Inventory Report … GtG`); every other tooltip or menu line that names the add-on; the front of every chat print and center-screen line (the end of a combat alert); the end of every message sent to another player|`Restock List // GtG`, `GtG // Some Message.`, `{rtN} Some Message // GtG`|
|**Both**|The README's H1, `Full Name (Short Name)`; the Full Name alone when the two are the same|`# Good to Go (GtG)`, `# Tracking Eye`|

**They live in two locale keys, and nowhere else in code:**

```lua
-- Locales/enUS.lua, and every other locale file, as written
L["ADDON_TITLE"] = "Good to Go" -- Full Name
L["ADDON_SHORT_NAME"] = "GtG" -- Short Name
```

- **Both keys ship in every locale, as written.** The names are proper nouns, never translated, and an add-on whose two names match still defines both.
- **A name used as a phrase keeps its capitals.** "Everyone's buffed. Good to Go!", never "Good to go!", in every locale, README and picture.
- **Code never types either name.** Window titles, prints, sent messages and tooltip headers read the key. A window title's key holds only the title part, and the code joins it to the Short Name in WINDOWS' colors: `title:SetText(Kit.WindowTitle(L["RESTOCK_LIST_TITLE"]))`. A locale string that names the add-on inside a sentence or label writes the name its slot calls for, as written in every locale: the welcome message's Options path carries the Full Name, the mini-map menu's `Short Name Options` row the Short Name.
- **Internal identifiers are not names.** The AceLocale name, `ADDON_NAME`, SavedVariables, registry names, the LibDBIcon key and global function and frame names follow NAMING, never either display name.
- **In this guide's templates, `Add-on Name` and `[Add-on Name]` stand for the Full Name.** The Short Name is spelled out wherever it goes.

-----

## NAMING

- **Casing, no abbreviations:** files `Title-Case-Hyphenated.lua` (`Default-Settings.lua`, `Minimap-Button.lua`); functions `PascalCase`; data fixed at load `UPPER_SNAKE_CASE`; runtime state `camelCase` (`ns.db`); names this guide spells itself keep that spelling. `spellId` not `sid`. Locale keys are `UPPER_SNAKE_CASE` matching the feature (`PERSISTENT_TRACKING`), abbreviation-free.
- The technical add-on name comes from the file vararg — `local ADDON_NAME, ns = ...` — never a hardcoded string outside the locale files' `NewLocale` literal. It is never localized; the display names are `L["ADDON_TITLE"]` and `L["ADDON_SHORT_NAME"]` (ADD-ON NAMES).
- **When the brand name differs from the installed folder name, pin one canonical in-Lua identity.** `ADDON_NAME` is the installed folder name (`.pkgmeta`'s `package-as`), which need not be the repo name or CurseForge slug. When the in-Lua identity (AceLocale name, LibDBIcon key, LDB object name) is a shorter brand name, define one constant in `Data/Data.lua` and use it everywhere that identity appears — every `NewLocale()` uses the same literal. APIs keyed off the *packaged* add-on (`C_AddOns.GetAddOnMetadata`, the TOC `Version` token) still take `ADDON_NAME`.

    ```lua
    -- Data/Data.lua — folder: Long-Folder-Name, brand: Brand
    ns.LOCALE_NAME = "Brand"
    ns.L = LibStub("AceLocale-3.0"):GetLocale(ns.LOCALE_NAME)
    ```

- AceConfig registry names live in `ns.OPTIONS_REGISTRY` in `Data/Data.lua`, derived from `ADDON_NAME` (`ADDON_NAME .. "_FeatureName"`). Never build them inline, never localize them. Keys are PascalCase matching the panel's file suffix — `ns.OPTIONS_REGISTRY.General`, `.Profiles`, `.Diagnostics`.
- Event handler functions are named for the event they handle (`BAG_UPDATE` → `OnBagUpdate`), never for what they do.

-----

## COLORS

**Color constants are plain 6-character hex strings** — never the `|cff` escape prefix, which is a display prefix prepended at point of use.

The raw palette is a namespace table so `Features/Utilities.lua` can read it. Every add-on uses this shape; loose `ns.C_*` scalars are not a second option. Elsewhere in this guide, `C_TITLE`, `C_INFO` and the like are role shorthand for the matching `ns.PALETTE` keys.

```lua
-- Data/Data.lua
ns.PALETTE = {
	TITLE = "FFD100", -- Gold: Titles, Headers, Section Names, Field Titles
	INFO = "00BBFF", -- Blue: Interactions, Toggles, Links, Keybinds, Slash Commands
	BODY = "FFFFFF", -- White: Descriptions, Options Body Text
	HELP = "CCCCCC", -- Silver: Pro Tips, Helper Text
	TEXT = "FFFFFF", -- White: Messages, Values, Spell Names
	ON = "33CC33", -- Green: On
	OFF = "CC3333", -- Red: Off (menus show Off in MUTED, never red)
	SEPARATOR = "AAAAAA", -- Gray: Separators, Dividers
	MUTED = "808080", -- Dark Gray: Meta-data, Version Numbers
	VALUE = "FFFF99", -- Light Yellow: What a Setting Is Set To, in a Menu
}
```

The derived prefixed table and the `ns.GetColor(key)` accessor live in `Features/Utilities.lua`. `GetColor` returns the prefixed escape string and falls back to `TEXT`; append `|r` at point of use. Every file that uses it and loads after `Features/Utilities.lua` aliases it once — `local GetColor = ns.GetColor`. When tooltip or texture APIs need numeric colors, derive a parallel `COLORS_RGB` table from the same palette rather than repeating literals.

**Class colors** are a separate table, covering classes through Mists so it stays identical across flavors:

```lua
local CLASS_COLORS = {
	DEATHKNIGHT = "C41E3A",
	DRUID = "FF7C0A",
	HUNTER = "AAD372",
	MAGE = "3FC7EB",
	MONK = "00FF98",
	PALADIN = "F48CBA",
	PRIEST = "FFFFFF",
	ROGUE = "FFF468",
	SHAMAN = "0070DD",
	WARLOCK = "8788EE",
	WARRIOR = "C69B6D",
}
```

Add later classes only if a supported flavor includes them. Item-quality colors (item-link purple is `A335EE`) go in one small table, never loose scalars.

-----

## SPACING SCALE

**Every size and gap the add-on sets in game points is a step on one scale: 2, 4, 8, 16, 32, 64, 128.** Padding, margins, the space between controls, `SetPoint` offsets, row heights, icon and texture sizes, and border insets all take a value from it. A width past 128, such as a window's, is a multiple of 16. A window's height is never rounded: it is what its rows and gaps add up to, and rounding it would only put filler between them (WINDOWS). Each choice is then a step up or down the scale, never a number tuned by eye, and every window spaces the same way.

Five things sit outside it:

- **A number the maintainer gives.** It is used exactly as given, never rounded onto the scale (Pass Preamble → The maintainer's word wins).
- **AceConfig `width` values.** They are fractions of the panel's column, not points; Build Reference → Label-Beside-Control Rows governs them.
- **Geometry fitted to Blizzard's art**, such as Icon Fit's 20-point icon and its offset inside LibDBIcon's ring.
- **A 1-point line or border.**
- **A control's own height,** which is AceGUI's (WINDOWS → Controls).

Existing add-ons move onto the scale through the UX Review's picks, never in a sweep.

-----

## LOCALIZATION

- **Among passes, locale files other than `enUS.lua` are written only by the Localization Review (`Development/07 - Localization Review.md`), the new-add-on scaffold (`Project/01 - GitHub Alignment & Cleanup.md`), Fix a Defect (`Project/03 - Optional - Fix a Defect.md`), and a pitch change in `Development/09 - Optional Create README.md`, which retranslates `OPTIONS_DESCRIPTION` alone, and read only by the Prelaunch Review for its own checks.** Every other pass edits and flags `enUS.lua` alone. A plain request translates the English it adds or changes into every locale in the same edit (`References/Add-on CLAUDE.md`).
- Always localize, even when the only language is English. All user-facing strings go through `L["KEY"]`, never hardcoded.
- **Only our own words are localized.** A game name (a spell, item, skill, zone, class or Blizzard UI label) comes from the client by ID and never enters `Locales/` — see GAME NAMES.
- **An editable message's default text lives in `Data/Message-Languages.lua`, not `Locales/`.** The player picks the language they send in, and AceLocale loads only the client's own file, so every language's default has to load everywhere (MESSAGES → Editable Messages).
- **Every add-on ships the full supported locale set**, one file per locale code — `esES.lua` and `esMX.lua` are separate files even though the strings are usually identical. The set and order are the master list's Shared constants (`References/Gogo Add-ons Complete List.md`).
- **Text from players and the client is UTF-8, and Lua 5.1 works on bytes.** Never run `string.upper`, `string.lower` or a letter or space class (`%a`, `%l`, `%u`, `%w`, `%s`, `%S`) on part of a name or other text: on a player's computer they can treat one byte of a Korean, Chinese, Cyrillic or accented letter as a letter or space of its own, and the client rejects a message holding the broken result. Never cut text at a byte count unless a character starts there. To capitalize, use a byte range: `string.gsub(text, "^[a-z]", string.upper)`. To split a name into words, use a plain space: `[^ ]+`. To trim text, name the bytes: space, tab, carriage return, newline. Tests: LUA 5.1 → Offline Tests.
- **Keep `enUS.lua` perfect:** every key it defines is referenced by code (except `ADDON_SHORT_NAME`, which ADD-ON NAMES requires even when no code reads it), every key code references is defined. Rename enUS and every call site together.
- **Never reuse a retired key name.** Other locales keep the old key until the next Localization Review, and AceLocale falls back to enUS only for keys a locale does not define, so the stale translation would silently win.
- Which values may stay English: `Development/07 - Localization Review.md` → When a value may stay English.

### Locale File Pattern

```lua
-- Locales/enUS.lua
local L = LibStub("AceLocale-3.0"):NewLocale("AddonName", "enUS", true)
if not L then
	return
end

L["FEATURE_NAME"] = "Feature Name"

-- Data/Data.lua, first lines; every other file reads ns.L
local ADDON_NAME, ns = ...
ns.L = LibStub("AceLocale-3.0"):GetLocale(ADDON_NAME)
```

`NewLocale` spells the identity as a string literal — the one place it is written out, since locale files load before anything that could supply it — and `GetLocale` must resolve to the same string: `ADDON_NAME`, or the NAMING constant when the brand differs.

### Reading Locale Files

A script that checks locale files parses whole assignments, never physical lines. StyLua wraps a long value onto its own line and writes a value in single quotes when that avoids escaping; both are authoritative output, never re-flowed or re-quoted. A line-by-line or double-quote-only script under-counts keys, reports false extra keys, and skips placeholder checks on exactly the wrapped strings. Match each assignment with a newline-spanning pattern: `L%["KEY"%]%s*=%s*` followed by a string literal in either delimiter.

-----

## GAME NAMES

**Never translate a game name. Store the ID of the exact record you need and ask the client for its name at load.** The client's name is right in every locale, on every client, with no upkeep. A translation we type in is a guess: it can be wrong on day one, go stale when Blizzard renames something, or differ between clients.

### Match the Record Kind

A spell, a skill line, an item, an aura, a zone and a faction are separate records, each with its own name, and two records that look like one thing can be named differently in some languages. **Before comparing a looked-up name with anything, ask what kind of record the other side shows, then look up that kind.**

> **Why it matters:** First Aid's *spell* (3273) is "Premiers soins" in frFR, but its *skill line* (129), which is what the skill list shows, is "Secourisme". Engineering differs the same way ("Ingénieur" vs "Ingénierie"). enUS, deDE and the rest happen to match, so a spell name searched in the skill list passes testing there and finds nothing in frFR.

|You're matching or showing…|Store|Look it up with|
|---|---|---|
|A spell to cast (`/cast`, spell buttons)|Spell ID|`C_Spell.GetSpellName(spellID)`|
|A spell's rank text|Spell ID|`C_Spell.GetSpellSubtext(spellID)`|
|A profession or skill in the skill list|**Skill line ID**|`C_TradeSkillUI.GetTradeSkillDisplayName(skillLineID)`|
|An item (`/use`, UI rows, chat)|Item ID|`C_Item.GetItemInfo(itemID)`, which can be nil until `GET_ITEM_INFO_RECEIVED`|
|A zone|uiMapID|`C_Map.GetMapInfo(uiMapID).name`|
|A class|Class token (`"MAGE"`)|`UnitClass` / `LOCALIZED_CLASS_NAMES_*`|
|A Blizzard UI label|The GlobalStrings constant|The global itself (`MAINHANDSLOT`, `ITEM_CONJURED`)|

All three clients ship every call in the table (wow-ui-source's API documentation on the `classic_era`, `classic_anniversary` and `forever` branches).

- **Prefer IDs over names when the client gives you IDs.** A name match is a fallback for APIs that return only names (Era's `GetSkillLineInfo`, pet food types, zone text). When an API returns an ID, compare the ID and never look at the name. When code matches text the client prints and the source record can't be established (the two candidate records differ in some locale), the locale may hold the client's names as match strings, one per candidate, semicolon-separated, with a comment saying so. That is not a finding.
- **Locale files hold only our own words:** option labels, tips, messages, and concepts that aren't one game record ("Bread", "Water", "Arrows"). A value that is itself the name of a spell, item, skill, zone, class or Blizzard UI label doesn't belong in `Locales/`; prose that mentions one is our own words.
- **The IDs live in the flavor folders** (DATA → Flavor Folders), usually `Data/{Game}/Game-IDs-{Game}.lua`, even an ID that is the same on every client, such as a skill line. Class tokens aren't IDs; they stay code constants. Name each constant after its record kind: `FIRST_AID_SKILL_LINE_ID`, never `FIRST_AID_ID`.
- **A name in a data row or a trailing comment is an English label for maintainers.** Code never shows it or matches against it. Shipped boss names (next) are the one exception.
- **Boss names may ship as data when a feature lists bosses the player hasn't met.** Keep them in the flavor folders, keyed by encounter ID, one name per language, copied from the client's `DungeonEncounter` table and never translated by hand.

### Checking a New Lookup

When code compares a looked-up name with something the client shows, check that the two names agree **in every locale on every client** before shipping:

1. Find both records' tables on wago.tools (for example `SpellName.Name_lang` and `SkillLine.DisplayName_lang`).
2. Fetch each client's build in all 11 supported locales (`&locale=frFR`, …). Era and TBC fall back to English for `itIT`, which is expected.
3. Compare byte for byte with a script, not by eye.
4. In game, `/dump` the lookup on at least one client and check it returns what the other side shows.

### Traps

- **Gendered and faction names.** Some class names change with gender in frFR and deDE (`LOCALIZED_CLASS_NAMES_MALE` / `_FEMALE`). Skill lines have a `HordeDisplayName_lang` column, so the Horde name can differ.
- **Macro length.** Translated names are often longer than English ones, so a macro that fits in enUS can pass 255 bytes in another locale. Test against the overflow canary (MESSAGES → Message Length).
- **Items load late.** An item name can be nil on first ask. Show a placeholder (an `L` key such as "Loading ID: %d") and repaint on `GET_ITEM_INFO_RECEIVED`. Never fall back to a translated string.
- **Look-alike records.** A profession's rank spells, its skill line and its trade-skill window can all carry different names. So can an item and the spell it casts.

-----

## TONE AND COPY

### Voice

- Concise, helpful, slightly RPG-flavored but clear. Active voice: "Cycles between…" not "This feature will cycle between…"
- Don't reword existing copy for voice unless specifically asked.
- **Name a feature for what the player gets, not how it works** (Magic Eraser's Skip Typing DELETE). A player reading the name should know what the switch does and what turning it off brings back.
- A mini-map menu's feature description leads with what the feature does; a control's `desc` leads with what the control changes. A further sentence or line is only for what the player cannot see for themselves, never a restatement; length alone is never a finding.
- **No colons in sentences.** Split them into two short sentences instead: "Zone reset. Objectives ignored here are back on the route." This covers the CJK full-width colon (：) and a leading `%s:` in any locale. Labels that are not sentences, like the README's **TL;DR:**, are exempt.

### English

- **EN-US, always.** Every English word we write is American English: in-game strings, READMEs, comments, reports and chat. Never British, Australian or Canadian spelling or usage: color, gray, center, favorite, organize, canceled, traveled, defense, armor, catalog, license. A checkbox is checked or unchecked, never ticked or unticked. A non-American spelling is a typo. The glossary's house spellings still win, and so do words the maintainer writes themselves ("Hey Mate" stays, capitalized, because "Mate" is used as a name, like "Hey Joe").
- **Titles and headers are Title Case.** Window titles, panel and tab names, section headers, column headers, tooltip titles and README headings. Capitalize every word except a, an, the, and, but, or, nor, for, so, yet, as, at, by, from, in, of, off, on, per, to, up, via and with, which stay lowercase unless they open or close the title. Glossary spellings keep their own case (Add-on, Mini-map). Title Case is English-only: other locales follow their own language's convention for headers.
- **A line that asks for something ends with "?",** never "!" or ".", "please" included ("Pretty please?", "Could someone give Aiek [Arcane Intellect], please?"). Sent messages too: the ` // Short Name` sign-off comes after the "?".

### Money

**Every amount of money is written one way, in every add-on:** `7c`, `77c`, `1s`, `12s 09c`, `99s 01c`, `1g`, `1g 72s 19c`, `1,123g`.

- **The largest coin comes first,** with no leading zero.
- **A whole amount of one coin stands alone:** `1s`, `40s`, `1g`, `1,123g`, never `1g 00s 00c`.
- **Otherwise every coin below the first follows in two digits:** `12s 09c`, `1g 05s 00c`, `5g 00s 07c`.
- **Gold of four digits or more groups its thousands with a comma:** `1,234g`.
- **Nothing is blank:** no money is `0c`, never empty or a dash.
- **In a window or menu,** each letter is the game's coin icon. **In a print,** each letter is colored gold, silver or copper (Chat-Kit's `Chat.Money`). Amounts line up on the right (WINDOWS → Tables).

### In-Game Rendering Rules

These are technical rendering constraints, not English style, so they bind **every string the client renders, in every locale** — the TOC `## Notes:` tagline included, and with it the README pitch paragraph that syncs into it. The no-em-dash and straight-quotes rules also bind the READMEs and pass reports; the rest stop at the client.

- **No em-dashes.** They render badly in the game client's fonts. Rewrite around them: comma, period, hyphen, or the house ` // ` separator. This covers the CJK full-width double dash (——) and the Russian copula dash («X — это Y»).
- **Straight quotes only** (`'` and `"`). Curly quotes render as boxes in some fonts and locales; this covers guillemets («») and CJK corner brackets used as quotes.
- **No bold, no italics, no markdown of any kind.** The client doesn't render it — the symbols leak through as literal characters. Emphasis comes from the color palette.
- **No emojis.** The only pictures in game text are target-marker tokens (`{rt7}`) and texture escapes (`|T...|t`).

-----

## VERSION DISPLAY

Every TOC's `Version` field is always `@project-version@` — never a hardcoded string, in the repo or any dev copy. The packager replaces the token at build time.

Read the version from TOC metadata via `C_AddOns.GetAddOnMetadata`, and store it once as `ns.Version`. **Return `Dev` when the value is missing *or* contains `@`** — `if not version or version:find("@") then return "Dev" end`.

-----

## MESSAGES

Two output contexts: prints to the player carry no target marker and use branded colors, and everything sent to other players shares one format. Every print leads with the Short Name (a combat alert trails it instead, below), and every sent message trails with it, `L["ADDON_SHORT_NAME"]` (ADD-ON NAMES), never the code identifier. Bodies come from `L["KEY"]`, or from the player's own saved text for an editable message (Editable Messages, below) — either way Chat-Kit adds the marker, name and separator, so the body stays clean.

| Context | Channel | Format | Example |
|---|---|---|---|
| Print to the player only | `print()` | `Short Name // Message.`, in branded colors | `GtG // Some Message.` |
| Combat alert to the player | `print()` | `Message // Short Name`, as the group sees it | `Taunt! Aiek used [Growl] on Hogger. // Control Freak` |
| Answering a press, center screen | `UIErrorsFrame` | `Short Name // Message.` in C_OFF (refusal) or C_TITLE (status) | `GtG // That macro is on 3 bars. Remove it from your bars first.`, `GtG // Everyone's buffed. Good to Go!` |
| Message to other players | `WHISPER`, `PARTY`, `RAID`, `INSTANCE_CHAT`, `SAY`, `YELL` | `{rtN} Message // Short Name` | `{rtN} Some Message // GtG` |

**Chat-Kit draws every line in this section.** The one kit is Common-Core's `addon-kits/Chat-Kit/` (`Features/Chat-Kit.lua`), copied unchanged into every add-on (`scripts/sync-addon-kits.sh --adopt Chat-Kit`), after `Features/Utilities.lua` in the TOC, and never edited in a copy, as MINIMAP MENU says of Menu-Kit. It keeps this section's names (`ns:PrintMessage`, `ns:BuildAnnounceMessage`, `ns:Announce`, `ns:GetGroupChatChannel`) as its public calls. Nothing else calls `print`, `SendChatMessage` or `UIErrorsFrame`. Its calls are in `References/Design System/Chat Lines/Chat-Kit.md`; drawn: `References/Design System/Chat Lines.html`.

### Target Marker

The target marker is one constant in `Data/Data.lua` (`ns.TARGET_MARKER = "{rtN}"`), used on every message sent to other players: `{rtN} Message // Short Name`, combat alerts included. Assigned markers are tracked in the master list's Target marker column — check it before choosing a new one. No two add-ons share one, except Good to Go and Thanks for the Buff, which share one by the maintainer's choice, so a buff ask looks the same whichever add-on sent it. **On WoW Forever, numbered channels (`/2`, `/4` and the rest) refuse marker tokens,** so a line sent to one carries none; the kit handles it. Every add-on that sends anything defines one. Player-only prints carry none, and a line drafted into the player's own chat box for them to send is the player's words — no marker, no add-on name, no ` // `.

### Print Outs (Player Only)

Local prints use branded colors: `C_INFO` for the Short Name, `C_SEPARATOR` for the `//`, `C_TEXT` for the body (`Chat.Print`). Inside a body, a player's name takes their class color, an item is its link, money is `Chat.Money`'s colored coin letters (TONE AND COPY → Money), numbers are white and slash commands `C_INFO`. No item icons in a print: the link already shows the item. A raid mark may show as its icon in a combat alert.

- **A combat alert trails the name:** `Message // Short Name`, the same line the group sees (Control Freak's Taunt, Interrupt and Tank Down).
- **A line that can fire in a burst prints once,** or not again within a quiet window (`Chat.PrintOnce`, `Chat.PrintQuiet`): bags full, a paused feature, a held loot.

**A report with a total prints the total first, then the per-item lines, and every line carries the name.** The same holds for a list or a command help: its title line, then one branded line each. Hold the detail lines until the total is known (Magic Eraser's Auto-Vend holds each sale line until the merchant closes, then prints the summary and the sales under it). Its Example follows the same order.

### Center Screen

**The middle of the screen is only for answering a click or key press right where the player is looking, when the press did nothing.** A refusal (a macro that can't be deleted) is `Short Name // Message.` in C_OFF through `Chat.Notice`; a status that explains the empty press (all done, waiting on range) is the same line in C_TITLE through `Chat.NoticeStatus`. Everything else goes to chat, a refusal in combat included: that is an ordinary print (OPTIONS PANEL → Combat Guard).

### Sent Messages (Other Players)

All cross-player chat goes through Chat-Kit, so the marker, name and separator are handled in one place. Roll calls, button whispers and announce macros too: an announce macro's body is built by the kit, and nothing sends around it. How the kit builds, measures, queues and packs each line is in `Chat-Kit.md`.

- **A raid warning that calls for rolls is the exception to the ` // Short Name` sign-off:** marker, item link, ` // `, then the call in the maintainer's words, with no Short Name, and it may end with an exclamation mark.
- **A sent whisper is never echoed back in chat.** The game already shows the player what they whispered; the add-on prints nothing about it.
- **A group message goes to the group the player is in:** instance chat, then raid, then party. Solo, nothing is sent, so a message that must still land falls back (for example, whispering the relevant player).
- **`SAY`, `YELL` and numbered channels need a click or key press behind the send** outside instances. From an event, a timer or login the send is blocked as `ADDON_ACTION_BLOCKED`, which `pcall` doesn't see, so these sends only ever run from the player's own input.

### Editable Messages

**A message sent straight to one player, or an announce macro's body, is the player's to word.** A whisper gets a box the player types in, a default they can Reset to, and the add-on sends whatever is saved. It stays fixed text only when its body is data the add-on assembles, such as links packed across several messages, which no template can hold.

- **The wire format doesn't change.** It is still `{rtN} Message // Short Name`. The marker and sign-off are added to whatever the player typed and are never part of the saved text, so they can't be deleted.
- **Tokens are `{word}` placeholders**, replaced with `gsub`, never format codes, so a player can't crash the send with a stray `%`. An add-on fills only the tokens it lists on the panel. `{name}` is always the recipient's short name (`Ambiguate(name, "short")`); a spell or item token becomes its link.
- **Empty saved text sends nothing.** When the filled message runs past `ns.CHAT_MESSAGE_MAX_LENGTH`, the add-on sends the default text in the player's chosen language instead of being rejected, and keeps what they typed.
- **A mailed letter is not chat.** It carries no marker or sign-off, an item token becomes the item's plain name, and a filled subject or body past the mail limit is cut with `...`, never replaced by the default.
- **Two builders, both in `Features/Announcements.lua`.** A fill function builds the message as typed, however long, for measuring. A build function is what sends: nil for empty text, and the default text when it's too long. The Example line, the Too Long check, Send Test to Me and the real send all go through them.
- **An announce macro built around a list the add-on assembles keeps that list sentence as fixed text in each message language** (`Data/Message-Languages.lua`), and the player words only a closing line after it: a label row (Closing Line) in place of the message row, with no tokens line. Live: Water Dispenser's `Options/Options-Announcements.lua`.

**Send Messages In** is the language other players read, separate from the UI's locale.

- **One profile-wide setting**, `messageLanguage`, holding a locale code. It defaults to `enUS` on every client. Read it through `ns.GetMessageLanguage()`, which treats a code the add-on no longer lists as English.
- **`Data.MESSAGE_LANGUAGES`** in `Data/Message-Languages.lua` has one row per supported locale, in the master list's order. Each row has the locale code, the language's name written in that language (`Deutsch`, `Русский`; these are never translated), and the default text of every editable message. Defaults keep their tokens verbatim.
- **Changing the language swaps the text only while it still equals the old language's default.** Text the player wrote is never replaced. Reset writes the current language's default.
- **Spell and item names in links come from the sender's client.** No add-on can translate them, so nothing tries.
- **Players who were already whispering keep their language.** An add-on that adds this to an existing whisper migrates (SAVED VARIABLES → Migration Windows): each profile that had the whisper on gets the client's locale, when the add-on lists it, plus that language's default where no text was saved. It reads the raw saved table before `AceDB:New` and runs once per account, so a later pick of English sticks.

**On the panel, the composer** sits under the toggle that sends the message, hidden with it, in this order:

1. **Send Messages In**: a label row (Build Reference → Label-Beside-Control Rows) with a `select` of the native names, and its own tooltip.
2. **The message row**: the label, the marker drawn as its texture, the box, `// Short Name` in `C_SEPARATOR`. The cells total `ns.OPTIONS_ROW_WIDTH`. Each of the two captions is a row label whose tooltip says it's added to every message the add-on sends.
3. **The tokens line**, under the message row, starting under the box (a blank cell holds the label column). It lists each token in `C_INFO` with what it becomes. **No live count of room left:** AceConfig redraws only after the box is saved, so a count lags the typing and reads wrong.
4. **A Too Long line**, in `C_OFF`, shown only while the filled message is over `ns.CHAT_MESSAGE_MAX_LENGTH`, saying the default text goes out instead. Fill it with the Example's own sample parts and measure bytes, not letters, because ruRU and the CJK locales spend two or three per letter. A macro's Too Long counts only once the item list is cut to one item; a longer list is cut at item boundaries as before.
5. **Reset**, a Reset row under them (Widget Conventions → Reset rows), writing the current language's default.
6. **The Example line** (OPTIONS PANEL → Example Lines), drawn from the build function.
7. **Send Test to Me**, an `execute` that sends the built message as a real whisper to the current character, so the player sees the marker and links drawn by real chat. An announce macro has no Send Test to Me: the player fires it, and the Example shows the result.

Live reference: **Thanks for the Buff** — `DefineWhisperComposer` in `Options/Options-Give-Thanks.lua`, `ns.FillThanksWhisper` and `ns:BuildThanksWhisper` in `Features/Announcements.lua`, `Data/Message-Languages.lua`, and `MigrateMessageLanguage` in `Features/Core.lua`.

### Pipe Escapes in Sent Chat

Color codes and textures (`|cff`, `|T`) never survive sent chat; item links (`|Hitem...`) do, so sent bodies keep their pipes (Chat-Kit keeps them).

### Message Length

- **Chat: 255 bytes.** `SendChatMessage` rejects anything longer. Define it once as `ns.CHAT_MESSAGE_MAX_LENGTH` in `Data/Data.lua`.
- **Add-on messages: 255 bytes, cut silently.** `C_ChatInfo.SendAddonMessage` reports success and delivers only the first 255 bytes, so anything that can grow is split before sending. Its prefix doesn't survive the session: register it again at every login.
- **Macro: 255, unit unconfirmed — measure with `#body` (bytes).** Byte length is never smaller than character length, so a `#body` guard cannot overflow either unit. Never convert an existing `#body` check to a character count.

Because the ceiling is in bytes, **the overflow canary is whichever supported locale encodes widest — usually ruRU.** Test overflow against that locale, not English.

Any message that can carry several item links goes out as Chat-Kit's parts: as many messages as it needs, each a complete announcement, split only between links, since a link broken mid-escape is rejected (`Chat-Kit.md` → Sent Messages).

-----

## WELCOME MESSAGE

Every add-on prints a welcome message on every login (Chat-Kit's `Chat.Welcome`), on by default. The player who wants it gone turns it off with the toggle the message itself points to. Its copy is **mandated, identical in every add-on** apart from the Full Name:

```lua
L["CHAT_LOADED"] =
	"Version %s. Settings (including the option to disable this message) are under Options > AddOns > [Add-on Name]. Enjoying this add-on? Tell a friend, Favorite it on CurseForge, or Star it on GitHub. (="
```

The `%s` is `ns.Version`. Replace `[Add-on Name]` with the Full Name when copying into a new add-on — it is baked in literally rather than composed from `L["ADDON_TITLE"]` so it sits inline naturally across translations. Printed, it reads: `GtG // Version 2026.10.23.A. Settings (including the option to disable this message) are under Options > AddOns > Good to Go. ...`

`showWelcome` (default `true`) ships in `ns.DATABASE_DEFAULTS` as a presentation key, scoped per SAVED VARIABLES → The Two Models. The welcome prints only while it's on; the General panel's Enable Welcome Message toggle (OPTIONS PANEL → Main Page Layout) binds the same key. **Never gate it on anything else:** no stored version, no first-login or once-per-update check, no saved "already shown" flag. While the toggle is on, it prints at every login.

**A login warning is the one other line allowed at login:** a conflict (an add-on it replaces is also turned on) or a missing add-on it needs, through `Chat.PrintWarning`. The welcome switch doesn't silence it; it stops once the problem is fixed. Pretty Wide Quest Log's Wide Quest Log Plus and Questie warnings are the live reference.

Live reference: **Magic Eraser** — `L["CHAT_LOADED"]` in `Locales/enUS.lua`.

-----

## MINIMAP BUTTON

Live reference: [Tracking-Eye/Features/Minimap-Button.lua](https://github.com/Gogo1951/Tracking-Eye/blob/main/Features/Minimap-Button.lua).

**The button opens a menu, never a tooltip** (MINIMAP MENU, below).

### Avatar, Icons and Markers

Three kinds of picture, never mixed up.

| Kind | What it is | Where it goes | Never |
|---|---|---|---|
| **Avatar** | The add-on's own painting | CurseForge, the GitHub README, and the TOC `IconTexture` (the AddOns list), its one place in game | Anywhere else in game: menus, windows, tooltips, options, the mini-map button, chat. It doesn't sit with the game's art. |
| **Icon** | A stock game icon, by path (`Interface\Icons\…`) or file ID | Everything in game, the mini-map button included | A custom painting. Custom art only for chrome the game lacks (the plate, side tabs). |
| **Target marker** | One of the eight raid markers, `{rt1}`–`{rt8}` | Lines sent to other players (MESSAGES → Target Marker) | Prints to the player, titles, buttons |

- **Icon sizes:** 12 in a menu row, 16 inline in text and options labels, 20 in window rows, tables and the mini-map button, 32 on a side tab.
- **Crop the frame stock icons carry:** texture coordinates 0.08 to 0.92.
- **States use the game's own color variant** where one exists (`_green` active, `_black` paused, `_red` off); otherwise `SetDesaturated(true)` for disabled.
- **A live icon** shows what the button will act on (the food, the next item) and falls back to one fixed stock icon.

### Building the Button

One recipe in every add-on's `Features/Minimap-Button.lua`, so every button behaves the same in LibDBIcon and every LDB display (Titan Panel, ChocolateBar):

- **A launcher.** `LibDataBroker:NewDataObject(key, { type = "launcher", label = L["ADDON_TITLE"], icon = … })`, never `"data source"`: the object carries no text, only the icon and the clicks.
- **One key.** The LDB object and `LibDBIcon:Register` both take `ADDON_NAME`, or NAMING's pinned `ns.LOCALE_NAME` when the brand differs from the folder, and so does every later `GetMinimapButton` and `Refresh`.
- **Its position in the save model's presentation scope** (SAVED VARIABLES → The Two Models): `ns.db.profile.minimap` under Simple, `ns.db.global.minimap` under Per-Character, passed straight to LibDBIcon. Moving it from the wrong scope copies the old table over once, inside a migration (Migration Windows), so nobody's button jumps.
- **Registered once, at the SavedVariables init point**, after `ns.db` exists, then fitted (Icon Fit, below).
- **Shown or hidden in one place.** `ns:ApplyMinimapButton()` calls `LibDBIcon:Refresh(key, subtable)` with the current subtable, which applies `hide` and re-points the button after Reset Profile replaces the table. The Enable Mini-map Button toggle and `ns:ApplyProfile` both call it; nothing calls `Show` or `Hide`.
- **A live icon** (GogoLoot's Automated Rolls, Magic Eraser's next item, Good to Go's food) is set by assigning the LDB object's `icon` field in `ns.UpdateMinimapIcon()`; LibDBIcon and every display redraw from it. Never `SetTexture` on the button, never `SetButtonIcon`. `ns.RefreshSettings()` calls it (MINIMAP MENU → One Refresh).
- **Three handlers, all the kit's:** `OnEnter` opens the menu, `OnLeave` does nothing, `OnClick` goes to the click table (MINIMAP MENU → Button Clicks). No `OnTooltipShow`.

### Icon Fit

On Camelot and Mainline, LibDBIcon leaves the square icon off-center in its ring; fit it right after `LibDBIcon:Register`, passing `GetMinimapButton` the same key `Register` took (NAMING's pinned constant when the brand differs from the folder):

```lua
if ns.FLAVOR == "Camelot" or ns.FLAVOR == "Mainline" then
	local button = LibDBIcon:GetMinimapButton(ADDON_NAME)
	if button and button.icon then
		button.icon:SetSize(20, 20)
		button.icon:ClearAllPoints()
		button.icon:SetPoint("CENTER", 1, -0.35)
		local mask = button:CreateMaskTexture()
		mask:SetTexture(130924, "CLAMPTOBLACKADDITIVE", "CLAMPTOBLACKADDITIVE") -- Interface\CharacterFrame\TempPortraitAlphaMask
		mask:SetAllPoints(button.icon)
		button.icon:AddMaskTexture(mask)
	end
end
```

Never call `SetButtonIcon` here: its `ResetButtonIcon` calls `icon:UpdateCoord()`, which errors when another add-on has replaced the button's icon.

-----

## WINDOWS

**Every window's title reads `Title // Short Name`:** the title in C_TEXT white, the slashes C_SEPARATOR, the Short Name C_INFO blue, with the game's close button at the title bar's right end. It holds for the add-on's own windows (the Restock List, the quest log, the Distribution window) and for a window drawn on the menu plate (Buff Duty: MENUS → Window-Menus). The title is Title Case, and its key holds the title part only (ADD-ON NAMES). Menu-Kit's `Kit.WindowTitle(title)` builds the string.

- **A list of consumables shows only what the player carries.**
- **It moves by its title bar only,** clamped to the screen, and reopens where the player left it: its position saved in the save model's presentation scope (SAVED VARIABLES → The Two Models), as the mini-map button's is, with a Reset Position that puts it back where it first appears. A window with no options page of its own shares another window's Reset Position (TFTB's Get Good to Go window resets with Drive-By Buffs'). A Reset Position the maintainer took out stays out; the window is still clamped to the screen.
- **The close button and Escape close it** (its frame named and in `UISpecialFrames`). A window with buttons the game blocks in combat closes when combat starts and stays closed; any other window stays open.
- **A question popup on the menu plate** has the window title and close X, closes on Escape, and stays where it opens: it doesn't move or save a position.
- **A window-menu of secure buttons (Good to Go's Buff Duty, TFTB's Drive-By Buffs) drags from anywhere on its plate,** closes by its close button only (no Escape: it holds secure buttons), and hides when combat starts, coming back when combat ends if it still has something to show.
- **Its lines answer hover only while it's active.** A window that stays on screen starts inactive and becomes active on a rest or a click, as a menu opens (MENUS → Opening and Closing). Inactive, hovering it opens nothing and lights no row. Active, the plate's own border turns C_TITLE gold, its slanted corners and all, and it works as a menu; nothing is drawn over the plate, never a square outline. A click on an inactive window's row makes it active and does that row's job, so a click mid-fight never takes two. It goes inactive on everything that closes a menu; the window itself stays.
- **A marker the add-on draws looks the same on every map it draws it on:** one disc, one color code, one icon set.

### Large Windows

A list or editor with panes (the Restock List, the Enhanced Spellbook) sits on the menu plate like every other window (Window-Menus and Side Panels): the title at the left, a toolbar line under it, then the panes, and along the bottom any status at the left and the buttons at the right. No portrait, inset borders or resize grip.

- **A content header opens the main pane:** what is picked in the side list, in `GameFontNormalLarge` C_TITLE gold, a C_HELP line under it with what it holds (`6 items · 1 short`), then one divider, white at 8%. It is the one line in a window drawn larger than the rest, and the one divider.

### Window-Menus and Side Panels

A window-menu (Buff Duty: MENUS → Window-Menus) and a map or info panel docked to a large window sit on the menu plate, the title at the left of the title bar.

- **Laid out by the menus' numbers,** so every window spaces alike. Menu-Kit lays it out (below); a window never picks its own row height, gaps or margins.
- **16 points from the plate's edge to the text on all four sides,** as in a menu. The title's text starts 16 down and 16 in. The game's close button is 16 points square (`Kit.WINDOW_HEADER_HEIGHT`, never the template's own size), its right edge 16 from the plate's right, centered on the title's line, as `Kit.AddWindowHeader` places it. On a window or panel drawn on the menu plate (the slanted corners), it is always the game's own boxed X, as on Good to Go's Buff Duty: never handed to a skin add-on's close-button handler (ElvUI's `HandleCloseButton`). A standard window (portrait frame, dialog) takes the skin's X like the game's own windows do, and the two kinds don't need to match. This holds for every window and every panel drawn on the menu plate, whatever its header shows. The button is never tucked into the plate's corner. A row holds 8 above and below its text, so rows sit 8 in from the plate, and the window ends 8 under its last row: 16 under that row's text, or 16 under bare text when that comes last. The bottom margin never changes with what the window shows.
- **The body starts 36 points down,** right under the title's line and the 8 every row holds under its text, so the title reads as the window's first row. A body that opens with buttons starts a group's gap (16) under the title's line, 44 down (`Kit.WINDOW_BUTTON_BODY_TOP`), since a button holds no space above its text as a row does.
- **No lines, no gaps.** Groups sit edge to edge, with no divider under the title or between groups; a gold heading opens each group, and every line under it sits 8 in from it (`Kit.WINDOW_LINE_INDENT`, `SPACE.NEAR`), so the window stays short.
- **The Options line follows the body directly,** with no spacer or separator above it.
- **One type size.** Title, headings, rows and notes are the same size; they differ by color only.
- **Every line is a 28-point row,** as in every menu (MENUS → Rows). A line that opens a flyout lights across the whole window, 8 in from each side, never only behind its arrow or its name, and hovering anywhere on it opens the flyout once the window is active. A line with icons on it (Buff Duty's party rows) is the same row, its icons centered on it. A line that opens a flyout keeps its icons on a plain row under it, starting where its name starts (MENUS → Sub-menus).
- **Height is never rounded; width is a multiple of 16** (SPACING SCALE).
- **Icons are 20 points, and a window is at least 200 wide.** These two are the maintainer's numbers (SPACING SCALE → A number the maintainer gives): never moved onto the scale.
- **A small action window docks to a Blizzard window** when the player needs one button there and then (Magic Eraser's Erase Lowest on the loot window). It sits on the menu plate with the standard title and close X, its top left on the host's top right, or on the host's left when the right has no room. It is parented to UIParent, holds its button and nothing else, and comes and goes with the host. It doesn't move on its own, saves no position and isn't in `UISpecialFrames`. Its X puts it away until the host next opens.

Drawn: `References/Design System/Windows and Tooltips.html`. Built: Menu-Kit's `Kit.WindowTitle`, `Kit.AddWindowHeader`, `Kit.AddWindowRow`, `Kit.PlaceWindowRow`, `Kit.AddOptionsLine`, `Kit.PlaceOptionsLine`, `Kit.WindowHeight` and `Kit.WindowWidth` in Common-Core's [`addon-kits/Menu-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Menu-Kit).

### Side Tabs

A button that opens an add-on's window from a Blizzard window's right edge (Play It Forward's gift on the mail window, Good to Go's Currency Replenish on the mail window, Good to Go's Enhanced Spellbook on the spellbook) looks and works the same in every add-on.

- **A 40-point square with a 32-point icon centered,** on a black backdrop at 90% (`Interface\Buttons\WHITE8X8`) with the tooltip border (`Interface\Tooltips\UI-Tooltip-Border`, edge 16, insets 4), so the rounded border floats round the icon. 40, 32 and 48 are the maintainer's numbers (SPACING SCALE → A number the maintainer gives).
- **The border is C_TITLE gold:** at 55% at rest, full while its window is open. The hover light is `ButtonHilight-Square` and the lit state `CheckButtonHilight`, both additive over the icon only.
- **Anchored TOPLEFT to the host's TOPRIGHT, 48 down,** parented to UIParent, never to the Blizzard window. It stacks under any tab already in that column with 4 between, rechecked while the host is up, and never moves back up until the host closes.
- **A count, when it has one,** is `NumberFontNormal` in C_TEXT at the icon's bottom-right, 2 in, hidden at 0.
- **Click toggles its window; hover opens its menu** (header, Open or Close, then Options: MENUS).

Live reference: **Good to Go** — `Features/Currency-Replenish/Currency-Replenish-Tab.lua`. Built: Menu-Kit's `Kit.CreateSideTab` and `Kit.MailboxHost` in Common-Core's [`addon-kits/Menu-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Menu-Kit); a side tab is never built by hand.

### Tables

A table of rows in a window (a list of characters, items or amounts in columns) reads the same in every add-on.

- **Every line is a 28-point row:** the setting lines above the table, the column heads, each row and the Options line alike. No row is shorter or taller than the rest, except a row holding a text field or dropdown (MENUS → Rows).
- **The table follows the window's body rules:** it starts 36 down when it opens the body, and the table sits right under any setting lines above it.
- **Columns sit 32 points apart.**
- **The name column opens with a check column:** 16 points for the check, then 4 points of room. The check marks the player's own row; every other row keeps the same room empty, so the names line up. The column's head starts where the names start, not at the check. The column is at least 208 points wide and grows to fit the longest name.
- **Names are in class color, sorted A to Z,** with no row pinned to the top. A picker listing the same characters uses the same order.
- **Number columns hold still.** Each is as wide as the widest value it can be expected to hold (Good to Go's Currency Replenish: `10,000g 99s 99c`), so the window never changes width as values change. Values sit at the column's right edge, and the head sits right-aligned over the values, not over any arrow after them.
- **A column of text fields is sized to the values players usually type,** not the most it accepts (a longer value scrolls inside the field). Its head is left-aligned with the fields' front edge, and it sits 16 from the next column, not 32, because its border already marks it off. The room it doesn't need goes to the name column.
- **A table whose columns fall into named groups may tint each group:** a bright label over softer captions, one hue per group, kept as the add-on's own window colors. Never INFO, ON or OFF, or an item-quality color.
- **Words line up on the left, numbers on the right,** in every column, list and menu: names, items and text values at the left; amounts, counts and money at the right, so the digits stack.
- **Money follows TONE AND COPY → Money,** with the coin icons.
- **Hovering anywhere on a row opens its flyout** once the window is active, not just its arrow, and the whole row lights, as a menu row's does.
- **A list of three or more rows stripes,** in a window: every second row white at 4.5%, the striping starting over under each heading. Hover lights the whole row C_TITLE gold at 16%. The picked row, where a list has one (a large window's side list), is C_TITLE gold at 18% with a 1-point gold edge at 85%. Square corners on all three. Menus and options panels don't stripe.
- **The button line:** the buttons at the right, the one players use most farthest right (Pretty Wide Quest Log's quest log: Track, Abandon Quest, Share Quest); any status at the left, where the names start, on the same line. A status is a sentence with a period in C_MUTED, except that one meaning all is done is C_ON (`Everyone is full.`) and one meaning it can't be done is C_OFF (`Not enough gold.`). The window gives the status no other line.

### Controls

A window's text field, dropdown, button and checkbox are the options panel's: AceGUI's sizes (field 20, dropdown 26 with no label, button 24, checkbox 24), and a window's dropdown is AceGUI's own closed box opening the kit's list (Menu-Kit's `Kit.CreateWindowDropdown`). A list with a dropdown on every row, and the toolbar above it, use plain value fields instead: the value, the kit's arrow and no box, 20 high, opening the same list. A band or row that holds controls is its tallest control plus 8 above and 8 below. Controls that do different jobs sit 16 apart; a field and its own button sit 8 apart. A text field's text sits 8 in from its border on both sides (`SetTextInsets`), and a field sized to its content counts that inset.

-----

## MENUS

**Every menu and sub-menu looks and works the same, in every add-on.** A mini-map menu, a right-click menu, a flyout off a window's line and a dropdown's list are one thing to a player, so they wear one dress: Pretty Wide Quest Log's plate, with one set of row kinds, colors, type, spacing and behavior. MINIMAP MENU → Layout's type and color rules, Row Kinds, Behavior and The Look bind every menu; this section is what holds for all of them, and MINIMAP MENU adds what only a mini-map menu needs.

Live reference: **Pretty Wide Quest Log's Quest Arrow menu** for the plate and rows ([`Features/Routes/Routes-Arrow-Menu-Panel.lua`](https://github.com/Gogo1951/Pretty-Wide-Quest-Log/blob/main/Features/Routes/Routes-Arrow-Menu-Panel.lua)), and **Menu-Kit v2** in Common-Core's [`addon-kits/Menu-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Menu-Kit) for every kind of menu: a mini-map menu, a window's flyout, a right-click menu with sub-menus three deep, the game's menus in the kit's dress, and dropdown lists. Drawn: `References/Design System/Mini-map Menus.html`.

### One Look, Three Ways to Draw It

| Menu | Drawn with | Rule |
|---|---|---|
| Any menu the add-on lays out itself: the mini-map menu, a flyout off a window's line, a short menu off a button, a right-click menu with nested sub-menus, switches and choices | The kit's own panels (`Kit.CreatePanel` and kit entries) | Every menu is drawn here. |
| A right-click menu written on the game's menus | Moves onto the kit's own panels | Never open `MenuUtil.CreateContextMenu`, `UIDropDownMenu` or `EasyMenu` bare. Until it moves, `Kit.OpenContextMenu` and `Kit.AddMenuHeader` dress it: the kit lays its plate after any skin add-on (ElvUI) has had its turn, restyles every row to the kinds below, and hands the frame back when the menu closes. |
| An AceGUI dropdown's list in the add-on's own window | The plate in place of its border (`Kit.PlatePullout`) | The border goes back on release, since AceGUI pools that frame. The options panel's AceConfig dropdowns belong to the Settings window and stay as they are (OPTIONS PANEL). |

- **One opacity.** Every plate is the same art at the same 80% (`PLATE_ALPHA`), and nothing sits under it: a skin's backdrop goes clear, so no menu reads darker than another and a sub-menu never reads darker than the menu it came from.

### The Header

- **It names what was clicked.** The first row is the thing's name in C_TITLE on the left and the add-on's Short Name in C_MUTED on the right (`Quest Arrow … PWQL`, `Attack … GtG`, `Settings … GtG`), then a spacer. A thing the game colors keeps its own color there instead of C_TITLE: a quest its level color, an item its quality color, a player their class color.
- **A mini-map menu's header** stays the Full Name and version (MINIMAP MENU → Layout).
- **A window-menu's header is a window title** (WINDOWS): `Buff Duty // GtG`, with the close button.
- **A flyout or a dropdown's list needs none.** It opens from a row, a window's line or a field that already names it, so it starts with its first row or section (Buff Duty's Options flyout opens on Show in Window).

### Groups

- **Spacers group, never lines.** Groups of rows sit apart by a spacer (16 points). When a menu holds more than one kind of thing, a gold `section` heading opens each group (`Show in Window`, `Consumables`, `Weapon Buffs`).
- **One line closes.** The actions at the foot (Duplicate and Delete, All Buff Duty Settings, Options) sit under a spacer and one separator. That is the menu's only line; a sub-menu may set a few unrelated extras apart with one too (MINIMAP MENU → Flyouts).

### Rows

- **No tooltips on menu rows.** Hovering a row in any menu, sub-menu or dropdown list never opens a tooltip, item rows included, except an item picker's rows, which show the game's own item tooltip: a tooltip popping up beside a menu covers it and its flyouts. What a player needs to know is on the row or in a `description` or `note` under it. A dropdown's list holds its choices and nothing else: no `note` or `description` rows between them. A mini-map menu flyout opened from a `value` row may follow its choices with a spacer and a gold `section` of related switches; a dropdown's list does so only when it is a filter, whose switch changes the same list.
- **Every row is 28 points tall:** a 12-point line with 8 above and 8 below (`Kit.ROW_HEIGHT`), so rows read apart and a controller's cursor lands on the row it aims for. This covers menu rows, sub-menus, dropdown lists, and a window's own lines and table rows, except a row holding a text field or dropdown: that row is the control's height plus 8 above and 8 below (WINDOWS → Controls), so a 20-point field makes a 36-point row. 28 is the maintainer's number (SPACING SCALE → A number the maintainer gives); the 8s are on the scale.
- **The right side says a state or a value, never a button click.** On is C_ON. Off, Paused and any other word for not acting are C_MUTED. What a setting is set to is C_VALUE: a picked choice, a number, a count, a language or a ratio (`English`, `30 Seconds`, `12 Checked`, `68 / 255`). A number is C_VALUE even at 0; only the word Off is gray. **Light yellow is only for values with no color of their own:** anything the game colors keeps that color, never C_VALUE, on its row and in its picker alike: an item quality in its item-quality color (COLORS; Uncommon & Lower in Uncommon green), a class or player name in its class color, an item in its quality color. Facts about the menu itself, such as the version or the Short Name, are C_MUTED. So gold is a heading, white a name, blue a button, light yellow a value, green On, and gray Off or meta.
- **A row that opens a picker** has the setting's name in C_BODY and, on its right in C_VALUE, what it's set to (`Stop Attack`, `Character`), then the arrow. When the picked value is Off, it's C_MUTED. A row that opens a group of rows rather than one setting's choices (a feature title, More Features) is a heading, in C_TITLE. With nothing set inside, the right side is the arrow alone.
- **In a picker, the pick matches its row.** The picked choice is C_VALUE with the check, the same color as the value on the row that opened it. The other choices are C_BODY, not gray: an option not yet picked isn't unavailable. An Off choice stays C_MUTED, picked or not.
- **The check sits on the left, and every row keeps its room.** The picked row shows the check; every other row carries an empty texture the same size (Menu-Kit's `Kit.CHECK_BLANK`, `|TInterface\Common\spacer:0|t`) in its place, so no row is laid out differently from the rest. That holds whether the names are on the left (a character picker: the check, a space, then the class-colored name) or the values are on the right.
- **Words line up on the left, numbers on the right.** A list of names or text values lines up on the left. **A list of values lines up on the right,** most to least (`1,000g` at the top, `1g` at the bottom), then a spacer, then Other Amount, then Off, last.
- **A switch with options of its own keeps its switch look:** name white, On in C_ON, then the arrow (Off in C_MUTED while it's off). A click flips it; hovering opens its sub-menu (Buff Duty's Your Target opens Include NPCs, Buff Food the buff food in your bags).
- **The arrow has its own column.** In a menu where any row has an arrow, every row's right side ends where the arrow's room begins, so an On without an arrow lines up with an On beside one.
- **An action row** is C_INFO and does one thing: opens a window or panel, or acts. What a player should know before clicking sits on its right in C_VALUE, never in brackets in the label: what it touches (`Delete … Used on 1 Bar`). Otherwise its right side is empty.
- **A destructive action comes last, in C_OFF red,** under the menu's one separator (`Remove Character`, a Delete). It asks first when it clears something the player built by hand or can't get back, such as Remove Character. Any other acts at once. It isn't offered on a row the add-on would only add back, such as the player's own. It's the one row that's red; Off stays C_MUTED, and clearing a whole list still asks first (MINIMAP MENU → Blocks Beyond Features).
- **Icons at line height.** An item or spell row puts its icon before its name, one space, the icon, then the name (`|T…:0|t`).
- **A row you can't use right now is gray, not hidden,** where the game's own menu would gray it (Share Quest on a quest that can't be shared): both sides C_MUTED, no highlight, no click (`disabled`). A row this character can never use still hides (MINIMAP MENU → Two Homes for Every Setting).
- **A gesture is named like a click.** An action done by dragging names it on the right in C_MUTED (`Move Quest Arrow … Drag`).

### Sub-menus

- **A row that opens a sub-menu holds nothing else to click.** A button that belongs to it (Buff Duty's icons) goes on a row of its own under it, where hovering opens nothing, so reaching for the button never opens the sub-menu over it.
- **They overlap their menu, as the game's own sub-menus do.** A sub-menu's edge sits 8 points inside its menu's (`Kit.FLYOUT_OVERLAP`, `ROW_INSET`, where a row's highlight ends), drawn over it but never over the row's arrow, its first row level with the row that opened it (`Kit.FLYOUT_RISE`, 8). Never a gap and never flush: a sub-menu set apart reads as a second menu.
- **Resting on the row opens it,** for 0.09 seconds (`FLYOUT_DELAY`), so sweeping down a menu doesn't flash sub-menus open; a click opens it at once, unless the row is a switch, whose click flips it. Hovering any other clickable row closes it, unless the cursor is on its way into it (next). The row keeps its highlight while its sub-menu is open.
- **A safe triangle into every sub-menu.** While the cursor moves inside the triangle from its last point on the row to the sub-menu's two near corners, 4 points past each (`AIM_PAD`), the rows it crosses neither light nor close the sub-menu. It ends when the cursor rests for 0.25 seconds (`AIM_REST`) or leaves the triangle. It is read from `GetCursorPosition` in `OnUpdate`, so a controller's cursor gets it too.
- **The side away from the screen edge**, decided once when the menu opens; a sub-menu of a sub-menu goes the same way.
- **Off a window's line** (Buff Duty's Options), the line is the row: the flyout overlaps the window by the same 8 points, measured from the window's edge, level with the line. It opens to the right, where the arrow is, whenever the menu fits between the window and the screen's edge, and to the left only when it doesn't. Its own sub-menus go the same way, and the other way only when they don't fit.
- **A change keeps it open.** A switch or a setting's choice redraws in place, so the player sees the new value (Macro Storage). A pick that acts, casting, opening a window or going somewhere, closes it.

### Opening and Closing

Live example: `References/Design System/Menu Feel.html`, a mock screen where every rule here can be felt beside the old behavior, with replays.

- **Nothing opens on a passing cursor.** A menu off a button opens, and a window becomes active, only on a rest or a click: the cursor still on it for 0.3 seconds (`REST_OPEN`; still is under 7 points of travel in 0.1 seconds) or a Left-Click. Nothing shows while it waits: no tooltip.
- **Once one is open, hover works,** as in the Finder's menu bar: rows light, sub-menus open, and moving onto another Gogo button swaps to its menu at once.
- **One at a time, across every add-on.** Opening a Gogo menu or making a window active closes the menu, or deactivates the window, before it, whichever add-on owns it. Every add-on's copy of the kit shares one owner.
- **A right-click menu** opens where the game opens its own, at the cursor. **A menu off a button** opens beside it, on the side away from the screen edge (MINIMAP MENU → Placement for the mini-map button); one off a window's line follows Sub-menus. Both are clamped to the screen at strata `DIALOG`.
- **It closes** 0.4 seconds after the cursor leaves it, its sub-menus, the frame that opened it and the path between that frame and the menu (`CLOSE_DELAY`); 0.2 seconds when a rest opened it and the cursor never moved onto it; at once on a click anywhere else; at once when the frame that opened it hides, unless the cursor is on the menu; on Escape (its frame named and in `UISpecialFrames`); on a pick that acts; and as combat starts.
- **Combat closes, never blocks.** As combat starts, every menu closes and every window goes inactive, once. A rest or a click opens them again mid-fight.
- **Off a button, 2 points off its corner** (`MENU_GAP`), in every menu.
- **It grows to fit its rows and scrolls only past the screen.** Every menu, sub-menu and dropdown list is as tall as its rows, with no scroll thumb and no mouse wheel. Only one that would run off the screen stops at the screen's height less a margin and scrolls, the wheel moving 3 rows at a time and a thin gray thumb showing where the view sits (Menu-Kit.md).

### Window-Menus

A small window drawn on the plate that stays open (Good to Go's Buff Duty) is one of the menus. Its header is the window title with the close button (WINDOWS, `Kit.AddWindowHeader`), then its body of window rows (`Kit.AddWindowRow`), then, right under them, a blue Options line in the rows' own font with the sub-menu arrow (`Kit.AddOptionsLine`, placed by `Kit.PlaceOptionsLine`), laid out as WINDOWS sets out. The Options line shows only while the window is active (WINDOWS); inactive, the window ends at the row above it, its height changing out of combat only. Once the window is active (WINDOWS), hovering or clicking the line opens its flyout, overlapping the window by 8 points as any sub-menu does. Nothing on it is in a smaller font.

- **Buff Duty shows first names only, on WoW Forever too.** Forever's names are `First Last` with no realm, and every Buff Duty row that names a player (Your Target, the Ask lines, Return the Favor, Party) still shows only the first name, the same as the short name on a realm client.

**Menu-Kit v2 draws all of these**; its calls are in `References/Design System/Mini-map Menus/Menu-Kit.md` → API.

## MINIMAP MENU

Live reference: **Tracking Eye** — [`Features/Menu-Kit.lua`](https://github.com/Gogo1951/Tracking-Eye/blob/main/Features/Menu-Kit.lua) (the renderer), [`Features/Minimap-Menu.lua`](https://github.com/Gogo1951/Tracking-Eye/blob/main/Features/Minimap-Menu.lua) (what goes in it: the kept click, feature blocks, flyouts and More Features), [`Features/Minimap-Button.lua`](https://github.com/Gogo1951/Tracking-Eye/blob/main/Features/Minimap-Button.lua) (the button handing its clicks to the menu), [`Options/Options-Utilities.lua`](https://github.com/Gogo1951/Tracking-Eye/blob/main/Options/Options-Utilities.lua) (`ns.FEATURES`) and Options-Kit's [`Options/Options-Kit.lua`](https://github.com/Gogo1951/Common-Core/blob/main/addon-kits/Options-Kit/Options/Options-Kit.lua) (`ns.RefreshSettings`). **Magic Eraser** shows what Tracking Eye doesn't: click-to-remove list rows, and a Clear that asks first ([`Features/Minimap-Menu.lua`](https://github.com/Gogo1951/Magic-Eraser/blob/main/Features/Minimap-Menu.lua)). The menu machinery is Menu-Kit v2 (MENUS). Where a reference's own code differs from v2, v2 and this section win; that is not a conflict to ask about. Each section below names the live code that shows it.

Drawn: `References/Design System/Mini-map Menus.html`, every row kind and pattern below, with each add-on's tooltip beside its menu. **An add-on with a conversion spec** has it in `References/Design System/Mini-map Menus/{Add-on Name}.md`, row by row with its clicks and strings, tracked by a GitHub issue in that add-on's repo. **The specs are the maintainer's work orders:** the UX Review draws one as the add-on's Proposed menu (Menus, Not Tooltips) and its feature prompt builds to it; no other pass acts on one. Once a spec's State opens with `live`, the order is done and the add-on's code is the record. Where a spec and this section disagree, this section wins.

**Never edit a copy of the kit.** The one kit is Common-Core's `addon-kits/Menu-Kit/` (`Features/Menu-Kit.lua`, `Includes/Images/Menu-Plate.tga` and `Includes/Images/Menu-Arrow.tga`): a kit change is a Common-Core commit the maintainer runs, never a pass's, then `scripts/sync-addon-kits.sh` copies it unchanged into every add-on that holds the kit, and CI's **Shared kits match Common-Core** check fails a copy that differs. Every conversion copies the kit from there (Moving a Tooltip to a Menu, step 1); a v1 copy takes v2 unchanged (`Menu-Kit.md`). A pass whose menu needs a kit change puts it in Guide Feedback (Pass Preamble → Kits and the guide change only in Common-Core), builds what the kit can already draw, and leaves the rest of that row to land after the kit change.

**Every action is a row the player clicks, and the button keeps at most one other click.** A controller's virtual cursor reaches every row, so nothing in the menu needs a modifier key or a right or middle button (Button Clicks, below). Existing add-ons move from a tooltip to the menu through the UX Review's picks (Menus, Not Tooltips), never in a sweep.

### Two Homes for Every Setting

- **The options panel is complete.** It shows every setting for every class, race and profession. Profiles are shared across characters, so nothing ever hides there for being the wrong class.
- **The menu is smart.** It shows only what this character can use, for what a player changes mid-session. A hunter sees what a hunter sees; a druid sees what a druid sees.

**Gate on the character, never the moment.** Class, race, known spells and professions decide what shows. The current form, mount, zone, combat state or equipped gear never do: a menu that shifts while you play reads as broken. Test with `IsPlayerSpell(spellId)` for the spell the row acts on, through small helpers (`IsKnown`, `ns.KnowsMovementState`, `ns.KnowsHuntAbility` in the reference).

- **Hiding a row never changes its saved value.** A hidden switch keeps working as set.
- **A whole feature can hide.** Tracking Eye drops the Target Tracking block on a character with no ability a hunt can cast.
- **The add-on's own state may hide rows.** A feature switched off may hide its settings, as the options panel does, or keep them in place. Either is fine, so no review raises it.
- **Set-and-forget features get a compact row, not a block.** Tracking Eye's Free Placement Mode and Come & Get It aren't changed mid-session, so each is one On/Off row in the More Features flyout (Features Mirror, below). A feature's sub-menu may carry any of its settings the maintainer wants players to tune from the menu; the options panel still carries all of them.

### Button Clicks

**Left-Click toggles the menu, and a button has at most one other click.** The six clicks the old tooltips listed were kept only for habit.

- **Left-Click opens the menu at once, in every add-on,** and a Left-Click while it's open closes it. No add-on gives Left-Click another job: Magic Eraser's Erase moves to Right-Click.
- **At most one other click: Right-Click,** for one action a player repeats many times a session, where opening the menu each time would slow them down (Magic Eraser's Erase). Most add-ons keep none. No Middle-Click, no Shift, no Ctrl or Alt. Options is the menu's last row and the slash command, with no click of its own.
- **The kept click is named on its row.** If it does it, the menu says so: the row that does the same job names the click on its right in C_MUTED (`Clear Tracking … Right-Click`, `MENU_CLICK_RIGHT`). No other row names a click.
- **A row answers any mouse button.** Right-clicking a row does what left-clicking it does, so an old habit can't miss.
- **One table.** In `Features/Minimap-Menu.lua`, one table names the kept click and its function; the row and the button's `OnClick` both run it, so they can't drift apart.
- **A removed click does nothing.** It never falls through to another job, and the add-on's changelog says which clicks went and where their jobs live now. A click never moves to a different job without the maintainer's say-so: players have it in their hands.
- **A spec that redraws a menu lists every click the button has today**, Shift variants and fall-throughs included (a Left-Click branch that ignores Shift answers Shift + Left-Click too), and says what each becomes: kept, or removed with the row that now does its job. A click the spec leaves out still changes when the code moves to the click table, with no one having decided it.
- **A click redraws the open menu,** as a row's click does.

The table's mechanism: Tracking Eye's Clear Tracking row (`click = "RightButton"` beside its `onClick`) and `ns.HandleMenuClick`, which hands the button's clicks to the kit's `menu:HandleClick`, in `Features/Minimap-Menu.lua`, and `ns.HandleLauncherClick` in `Features/Minimap-Button.lua`.

### Layout

**Top to bottom:** the header (Full Name in C_TITLE, version in C_MUTED) and a spacer; then each feature block: its title, its description, its pick list (only if it has one), its Toggle row, a follow-up action (only while it applies), and the kit's spacer; after the last block, More Features (only with set-and-forget features), a spacer, a separator, and `[Short Name] Options`. Each row's colors are in Row Kinds; drawn in `References/Design System/Mini-map Menus.html`.

- **One type size.** Every row is the same font size; kinds differ by color only, never by a smaller font.
- **Short on the right.** A title row's right side is a state word: On, Off, Active or Paused. Any other row's right side is a number, money, a have/wanted ratio or a game slot name. A count, a list or a sentence goes in a `note`, which wraps. Measured across all 11 locales, a title with a phrase beside it ran to 465 points.
- **Long on the left wraps.** No row widens the menu or a flyout past 320 points (`MAX_WIDTH`). A label too long for its row wraps onto a second line, and the right side stays level with its first line.
- **Headings are gold** (a feature title, a section label inside a flyout, a plain status line), except a heading that names a window, which takes the three-color window title (WINDOWS: Buff Duty's `Buff Duty // GtG`).
- **A spacer above every heading.** The kit inserts it, unless the heading opens the panel or already follows a spacer. Never add one by hand before a heading.
- **State on the right.** On is C_ON. Off is C_MUTED, never red: an off feature sits back, it isn't an error. The words are the add-on's `MENU_ON` and `MENU_OFF`, On and Off in every add-on, never Enabled and Disabled. A feature with more than two states uses Active (C_ON) or Paused (C_MUTED) for the third, never SEPARATOR gray. Why it's paused, or what it's waiting for, goes in a `note` at the top of its flyout and nowhere else (Tracking Eye's Farm Mode). A feature with no flyout puts that `note` under its description (Good to Go's `Waiting for: Party, Raid`). It never goes on the title row.
- **The description is the old tooltip line.** One short C_BODY sentence on what the feature does, so a player reads it without hovering.
- **The Toggle row** is blue, says only Toggle, flips the feature's Enable switch, and has nothing on its right but the button's kept click, if it keeps one for it (Button Clicks).
- **The arrow.** The kit's thin white chevron (`Menu-Arrow.tga`) sits after the state only when the feature's flyout has something to show. An empty flyout means no arrow, and the title is a plain status heading.
- **Options last.** A spacer, a separator, then the `[Short Name] Options` action row, with nothing on its right. The header is the Full Name; every other line naming the add-on uses the Short Name (ADD-ON NAMES).

### Features Mirror

**The menu and the options panel's Features section are one list.** Every switch in the root panel's Features section (OPTIONS PANEL → Main Page Layout) is in the menu, under the same name, and every feature in the menu has a switch there. One table in the add-on (`ns.FEATURES`, in `Options/Options-Utilities.lua`) names each feature's setting, switch caption and description, whether it's a block, and its click; the Features section and the menu both build from it, so they can't drift. Every add-on with a Features section keeps it, menu or not, in Options-Kit's record shape (`References/Design System/Options Panels/Options-Kit.md` → Features); the kit's `Kit.FeatureSwitch` draws each switch on the root page and atop its panel from the same record.

- **A block or a compact row.** A feature players turn on and off mid-session is a full block. Every other feature is a compact `toggle` row in the **More Features** flyout: the feature's name on the left, On or Off on the right.
- **More Features is one `submenu` row**, last before Options, its switches in a flyout beside it. Its right side counts them, then the arrow: `3 Off | 4 On`, the Off count C_MUTED, one space, a bar in C_TEXT (written `||` in the string), one space, the On count C_ON. With every switch on it shows only the On count (`7 On`); with every switch off, only the Off count (`7 Off`). Every counted `submenu` row takes the same form (Tracking Eye's Movement Conditionals and Safety Conditionals). Two strings, `MENU_FEATURE_COUNT_ON` (`%d On`) and `MENU_FEATURE_COUNT_OFF` (`%d Off`), so each color wraps its count alone. Only the flyout's switches count; a block feature (Magic Eraser's Auto-Vend) doesn't. The count tells a player where things stand without a screen of rows for switches they rarely flip.
- **Same order.** The Features section lists the block features first, in the menu's order, then the More Features ones, in the menu's order. Two to a line, left to right.
- **Same name.** The menu's title or row label is the feature's name, the switch's caption without its leading Enable (Enable Auto-Vend → Auto-Vend). A feature with its own panel uses the panel's name.
- **A feature's tools are its flyout,** the tool switches the root panel draws under it (`[Feature Name]` rows in Main Page Layout), the same switches in the same order. **A feature with only a few tools and settings, and one that ships off, lists them inline instead**, as `toggle` rows between its description and Toggle like a pick list, so a player sees what comes with it before switching it on (Control Freak's Tanking Tools). Inline rows are drawn C_MUTED while the block is off, as the options panel draws them, and still switch.
- **Gated the same way.** A More Features switch for a class, race or profession feature shows only to a character who can use it, like a block; the options panel still lists it.
- **A confirm is kept.** A switch that asks before turning off on the options panel asks the same from its menu row.
- **Not everything in the menu is a feature.** Item highlights, live reports, and a setting inside a feature that players flip mid-session (Good to Go's Buff Food & Scrolls) can be blocks with no Features switch of their own. A master switch (Blocks Beyond Features) mirrors whatever the root panel draws for it.

Live: Tracking Eye's `ns.FEATURES` in `Options/Options-Utilities.lua` feeds the root panel's Features section (`Kit.FeatureSwitches`), each feature panel's Enable switch (`Kit.FeatureSwitch`) and the menu's More Features flyout and its count (`Kit.MoreFeatures`, from `BuildMainEntries` in `Features/Minimap-Menu.lua`).

### One Refresh

**Every change shows everywhere at once.** One function, `ns.RefreshSettings()`, defined by Options-Kit (in `Features/Utilities.lua` in an add-on not yet on the kit), calls `AceConfigRegistry:NotifyChange` for every panel in `ns.OPTIONS_REGISTRY`, redraws the open menu (`ns.RefreshMenu()`, a no-op while it's closed) and updates the button's icon (`ns.UpdateMinimapIcon()`, where the add-on has a live one). It binds every add-on with a mini-map menu, and every add-on on Options-Kit, menu or not, since the kit brings it; an add-on with neither keeps notifying its own panels until its spec moves it. Every writer ends in it, and none notifies a single panel by hand:

- every options `set`, through the shared option helpers;
- every menu row and every button click (the kit's `afterChange`);
- slash commands and key bindings that change a setting;
- `ns:ApplyProfile`, after a profile switch, reset or copy.

A change that also has side effects (registering events, a chat line) does them first, then refreshes.

Live: Tracking Eye's menu reaches `ns.RefreshSettings` through `afterChange` in `Features/Minimap-Menu.lua`. It has no live icon, so it defines no `ns.UpdateMinimapIcon`.

### Placement

**The menu hangs off the button's corner.** Its corner meets the button's opposite corner, 2 points apart:

| Button on the screen | Menu opens | Menu point → button point |
|---|---|---|
| Top right | Below, to the left | `TOPRIGHT` → `BOTTOMLEFT` |
| Top left | Below, to the right | `TOPLEFT` → `BOTTOMRIGHT` |
| Bottom right | Above, to the left | `BOTTOMRIGHT` → `TOPLEFT` |
| Bottom left | Above, to the right | `BOTTOMLEFT` → `TOPRIGHT` |

- **Halves decide it**, measured from the button's center against `UIParent` at its effective scale, once when the menu opens; it doesn't jump while open.
- **The flyout opens on the same side** the menu opened toward, overlapping it by 8 points (`Kit.FLYOUT_OVERLAP`; MENUS → Sub-menus), rising 8 (`Kit.FLYOUT_RISE`) so its first row is level with the row that opened it.
- **Clamped to the screen**, strata `DIALOG`, top-level. Any LDB display's frame is a button for this: a Titan Panel plugin along the top opens below it.

Live: Menu-Kit's `Menu:Place` and `PlaceFlyout` in `Features/Menu-Kit.lua`.

### Flyouts

A flyout holds a feature's secondary settings and opens beside its title, on the side away from the screen edge, its first row level with the title: a live status section first, then gold sections over their switches, then a separator before a few unrelated extras (drawn in `Mini-map Menus.html`).

- **No switch row for the feature itself.** The block's Toggle row already does that.
- **Empty while the feature is off.** The flyout's settings mean nothing then, as on the options panel, so the arrow goes too.
- **A live status goes at the top, as a section.** Farm Mode's flyout opens with a gold Farm Mode Status heading, Active or Paused on the right, and while paused, a gray note saying why. The main block only carries the short state word.
- **Sections group, separators set apart.** A gold section label over a list; a thin line before a few unrelated extras.

Live: Tracking Eye's `FLYOUTS.farm` (status first, then sections, then a separator before the extras) and `FLYOUTS.persistent` (empty on most characters) in `Features/Minimap-Menu.lua`.

### Row Kinds

| Kind | Left | Right | Use |
|------|------|-------|-----|
| `header` | Full Name, C_TITLE | Version, C_MUTED | First row, always |
| `submenu` | Title, C_TITLE | State, then the arrow | A feature title whose flyout has settings |
| `status` | Title, C_TITLE | State | A feature title with no flyout, or a heading with nothing to click |
| `section` | Label, C_TITLE | Optional state | A group's heading inside a flyout |
| `description` | C_BODY, wraps at 320 | — | What a feature does |
| `note` | C_MUTED, wraps at 256 | — | A short reason or helper line |
| `toggle` | Name, white whether On or Off | On in C_ON, Off in C_MUTED | A setting's switch |
| `choice` | Check mark when picked, its empty room otherwise; then the name, C_VALUE when picked, C_BODY otherwise; an Off choice C_MUTED | Nothing, or the value in a list of values | One of a set |
| `action` | Label, set `leftColor = "INFO"` | Nothing, or what it touches in C_VALUE | Toggle, Clear, Options, and other one-shot clicks |
| `item` | Icon at line height, the name in its quality color without brackets, then the count (`x4`) | A value, count, have/wanted, or a slot in C_VALUE; money as coins | An item the add-on acts on or lists. Menu-Kit v2. |
| `value` | Label, C_BODY | Value, C_VALUE (Off in C_MUTED); with a sub-menu, then the arrow | A setting that opens a picker, or a read-out with nothing to click: a total, a setting's read-back. Menu-Kit v2. |
| `separator` | — | — | A thin line |
| `spacer` | — | — | A line's room |

**Every row listed under a heading sits 8 in** (`OPTION_INDENT`, `SPACE.NEAR`), a level further 16, so a list under a heading reads as one. Never indent a menu row with spaces; tooltips on the game's own frames keep Tooltip-Kit's two-space step (`Tip.INDENT`). Any row can carry a sub-menu its hover opens (keeping the row's own look, the arrow after its right side: MENUS → Rows), and a right side shown only while hovered, still measured so the menu's width never changes on hover. The entry fields (`itemID`, `submenu`, `rightOnHover` and the rest) are in `Menu-Kit.md` → API.

### Blocks Beyond Features

A tooltip carries more than feature blocks. Each kind has one shape in the menu (`References/Design System/README.md` → Patterns):

- **Item highlight.** The item the add-on will act on next: a gold `status` heading, its `item` row, then an `action` row for each thing you can do to it (Magic Eraser's Lowest-Value Item: Erase, Protect).
- **Live report.** What changes with the bags or the group, such as a total or a list of items: a gold `status` heading over `item` or `value` rows. A report that belongs to one feature sits inside that feature's block, between its description and Toggle, and the title still reads On or Off: no count beside it (Good to Go's orders in its Restocker block). A report the player can grow without limit goes last before Options, so nothing above it moves.
- **Long lists.** A list may stop at a number of rows the add-on picks, then a `note` saying `%d more` (`MENU_MORE`).
- **Editable list.** A list the player builds (Magic Eraser's Protect List) gets one click-to-remove `item` row per entry. Its right side is a delete icon, shown only while the row is hovered (`rightOnHover`). A Clear row after the list, and any button click doing the same job, asks Yes or No before wiping it, in the same words as the options page's Clear List; with nothing listed, it doesn't ask.
- **Every list edit says so in chat.** The menu row, the button click and the key binding print the same sentence for the same outcome (added, moved, already there, removed). A removal reads like the line printed when the item was added. However the player asked for it, a list edit is never silent.
- **Message line.** One wrapping line in place of a report with nothing to show: a `description` in C_ON when the news is good (bags clean, fully stocked), a `note` when it's just empty.
- **Master switch.** A switch that silences the whole add-on gets the first block, with no description. While it's off, the blocks it silences hide and a `note` says why (Control Freak's All Alerts).
- **Reference flyout.** Notes about another thing's clicks, such as a macro's, go in a flyout of `section` and `value` rows behind a `submenu` title in the class color (`[Class] Macros`), so the menu holds only rows you click here. Each value row names what the macro does on the left and its click on the right in C_MUTED (`Conjure … Right-Click`). It's the one place a menu names a click that isn't the button's: the click is the macro's, not the row's. The job is a verb, never a label: `Conjure Lower Rank … Right-Click Again`, not `Lower-Rank Backup`. The class's live items stay in the menu as `item` rows with their slot on the right.

### The Pick-List Exception

When picking from a set is the feature's main job, the list lives in the block, between the description and the Toggle row, so the first pick is one click, not two menus deep. Tracking Eye's Persistent Tracking lists the abilities this character knows as choice rows, with a blue Clear Tracking row after Toggle only while something is picked. The list shows even while the feature is off, since a pick still casts the ability now; the feature only decides whether it comes back. Its flyout keeps only the class-gated overrides, so on most characters it's empty and the title has no arrow. Live: `PersistentPickRows` and `PersistentClearRows` in Tracking Eye's `Features/Minimap-Menu.lua`.

### Behavior

- **A rest or a Left-Click opens it; a Left-Click while it's open closes it** (Button Clicks). A cursor passing over the button opens nothing, and no tooltip shows while it rests. Roll-over to another button, one menu at a time, closing and combat are MENUS → Opening and Closing.
- **Escape, flyouts and picks work as in every menu** (MENUS → Sub-menus, Opening and Closing): Escape closes it; hovering or clicking a title opens its flyout and hovering any other clickable row closes it; a pick that acts closes the menu, while a switch or a setting's choice keeps it open and redraws in place (One Refresh).
- **Read the cursor from `GetCursorPosition`**, not `IsMouseOver`, so a controller's virtual cursor counts (`Kit.IsCursorOver`).

### The Look

- **The plate is Pretty Wide Quest Log's Quest Arrow menu:** `Menu-Plate.tga`, nine-sliced at half size so the angled corners stay sharp, at 80% alpha.
- **No boxes.** Blocks are separated by spacing and gold headings, never borders, backgrounds or `common-dropdown-bg`.
- **The kit's art, and the game's.** The plate and the sub-menu arrow are the kit's own (`Menu-Plate.tga`, and `Menu-Arrow.tga`, a thin white chevron like a Mac menu's, not a solid triangle). The check is `Interface\Buttons\UI-CheckBox-Check`, a click-to-remove row's delete icon is `Interface\Buttons\UI-GroupLoot-Pass-Up`.
- **Spacing is on the scale** (SPACING SCALE): rows are a line plus 8 above and below (`Kit.ROW_HEIGHT`), a spacer is 16, a separator is 8, and the text sits 16 points from the plate's edge on every side, as in Good to Go's Buff Duty window.
- **The row highlight is gold** at 16%, shown only on rows you can click.

### Moving a Tooltip to a Menu

0. **Where the add-on has a spec** in `References/Design System/Mini-map Menus/`, read it and its GitHub issue. The spec says every row, click and string; the steps below say how.
1. **Copy the kit from Common-Core** with `scripts/sync-addon-kits.sh --adopt Menu-Kit ../{Add-on}` (or by hand, unchanged, from [`addon-kits/Menu-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Menu-Kit) on GitHub `main`): `Features/Menu-Kit.lua`, just before `Features/Minimap-Menu.lua` in the TOC (TOC FILE FORMAT → File Group Order), `Includes/Images/Menu-Plate.tga` and `Includes/Images/Menu-Arrow.tga`. Never from another add-on's folder on disk (Pass Preamble → Standing scope). The kit knows nothing about the add-on; it reads only `ns.PALETTE`, `ns.L`, `ns.db`, `ns.FEATURES` and `ns:OpenOptionsPanel`.
2. **Write `Features/Minimap-Menu.lua`** on the kit, per `Menu-Kit.md` → API, with `afterChange = function() ns.RefreshSettings() end` (wrapped, since `ns.RefreshSettings` is defined later, in the Options group): the rows in Layout's order (one `Kit.FeatureBlock` per feature a player turns on and off mid-session, its Toggle row with nothing on its right; `Kit.MoreFeatures` for the rest of `ns.FEATURES`; `Kit.OptionsRow` last), and a flyout builder for each feature with settings. [Tracking Eye's](https://github.com/Gogo1951/Tracking-Eye/blob/main/Features/Minimap-Menu.lua) is a live example on the kit.
3. **Map the old tooltip lines:**

   | Old tooltip | Menu |
   |-------------|------|
   | Title / Version | `header` row |
   | Feature name + state | `submenu` or `status` title; Enabled / Disabled become On / Off, a third state keeps its word |
   | Description line | `description` row, same string |
   | Keybind / action hint ("Left-Click … Toggle") | Toggle `action` row, nothing on its right; Left-Click now toggles the menu |
   | Other click hints (Right-Click, Shift + Left-Click) | An `action` row each, nothing on its right; the click is removed, unless Button Clicks keeps it, and then it's named on the row's right in C_MUTED |
   | `[Short Name] Options` + Shift + Middle-Click | `[Short Name] Options` `action` row, nothing on its right; the click is removed |

4. **Keep the translations.** The strings the kit reads take one set of names in every add-on: `MENU_ON`, `MENU_OFF`, `MENU_TOGGLE`, `MENU_OPEN`, `MENU_MORE` (`%d more`), `MENU_MORE_FEATURES` (`More Features`), `MENU_FEATURE_COUNT_ON` (`%d On`), `MENU_FEATURE_COUNT_OFF` (`%d Off`), `MENU_PAUSED` (`Paused`), `MENU_OPTIONS` (`[Short Name] Options`) and, only where the button keeps a click, `MENU_CLICK_RIGHT` (`Right-Click`). The conversion renames and adds them in `enUS.lua` only, and its prompt lists each old → new key. The Localization Review then carries every locale across: a renamed key keeps its text, and a key new to the add-on takes Tracking Eye's translations from its [`Locales/`](https://github.com/Gogo1951/Tracking-Eye/tree/main/Locales) on GitHub, and `MENU_MORE` takes GogoLoot's from [its `Locales/`](https://github.com/Gogo1951/GogoLoot/tree/main/Locales), and `MENU_FEATURE_COUNT_ON` / `MENU_FEATURE_COUNT_OFF` take Magic Eraser's from [its `Locales/`](https://github.com/Gogo1951/Magic-Eraser/tree/main/Locales). Every other tooltip string keeps its key rather than being written fresh. Option rows reuse the options' own keys.
5. **Point the button at the menu.** The LDB object's `OnEnter` (not `OnTooltipShow`) hands the hover to the kit, which opens the menu on a rest, `OnLeave` does nothing, since the menu closes itself, and `OnClick` hands the click to the kit (`Menu-Kit.md` → API), which runs the matching row as Button Clicks says. Remove the tooltip code, and keep only the click Button Clicks keeps.
6. **Gate the rows.** For each class, race or profession row, add an `IsPlayerSpell` check in the menu only. Leave the options panel alone.
7. **Check it in game** on at least three classes, one of which can't use any gated row, and with a controller:
   - Each class sees only its own rows; the options panel still shows all of them.
   - Every feature can be turned on and off from its Toggle row, and the state word follows.
   - A title with nothing to show has no arrow.
   - The menu opens left of the button on the right half of the screen and below it on the top half.
   - Escape closes it; a pick closes it; a switch doesn't.
   - The controller's cursor opens, hovers and clicks every row.
   - A cursor passing over the button opens nothing; a 0.3-second rest or a Left-Click does. Entering combat closes it, and it opens again in combat.
   - The click Button Clicks keeps still does its job on the button, and its row names it; a removed click does nothing.

-----

## TOOLTIPS

**Tooltip-Kit draws every line an add-on puts in a tooltip.** The one kit is Common-Core's `addon-kits/Tooltip-Kit/` (`Features/Tooltip-Kit.lua`), copied unchanged (`scripts/sync-addon-kits.sh --adopt Tooltip-Kit`), after `Features/Utilities.lua` in the TOC, and never edited in a copy. **The kit owns the hooks:** no add-on hooks a tooltip itself, so a block is added once per tooltip, installed at login, and the tooltip resizes after it. Its calls and the block shapes are in `References/Design System/Tooltips/Tooltip-Kit.md`. The mini-map button opens a menu, never a tooltip (MINIMAP BUTTON), and an options control's tooltip is its AceConfig `desc` (OPTIONS PANEL).

### Blocks in the Game's Tooltips

Lines an add-on adds to an item's, a player's or a spell's tooltip.

- **A spacer, a header, then the rows.** The header reads like a menu header: the title in C_TITLE on the left, the Short Name in C_MUTED on the right (`Inventory Report … GtG`). The kit's header adds the spacer itself. The block goes after every game line, so the game's own lines never move.
- **The title is Title Case, never a sentence** (`Spares`, not `Open trade!`).
- **Rows sit one step in.** Labels are C_BODY, or the thing's own color: quality for an item, class for a player. Values are C_TEXT on the right. A word beside a number on the right is C_MUTED, number first (`7 Bag, 18 Bank`).
- **A roster of characters** sets its parts apart with a blank line and shows its counts in columns, zeros included (`3 Mail    12 Bag     0 Bank`).
- **States read like a menu's:** On in C_ON, Off in C_MUTED. **Red only for a requirement the player doesn't meet** (`Requires Lockpicking … 175`), as the game's own lines are red.
- **A total or a state goes in a row at the bottom, like a sum** (`Total … 25`), never beside the title.
- **Nothing to report, no block.** Not even the spacer and header.
- **A long list may stop** at a number of rows the add-on picks, then a C_MUTED `%d more` (`MENU_MORE`).
- **Two add-ons, two blocks,** each under its own header, never merged.
- **No modifier keys.** The block is the same with Shift held or not.

### Tooltips on the Add-on's Own Widgets

- **Help is a title, then the body under it:** the title C_TITLE, the body C_BODY with no blank line between, and an optional C_HELP helper line. Every one has a title, even a one-sentence hint.
- **A spacer above every new section.** A helper line, a footer or a block of click hints is a new section, so one blank line sits above it, never right under the lines before it. The kits add it (Tooltip-Kit's `Tip.Helper`, `Tip.Thing` and `Tip.Hints`); never add one by hand.
- **A game thing keeps its own tooltip.** An item or spell shows the game's tooltip unchanged, then a spacer, a C_TITLE section, then the add-on's lines (Good to Go's macro tiles).
- **Click hints read `Action … Click`,** the action C_INFO, the click C_MUTED, after one spacer and with no blank lines between, the same as a menu's action row.
- **It opens on the side away from the screen edge,** as a menu does.
- **Palette colors only,** never the client's `NORMAL_FONT_COLOR` or `GameTooltip_AddNormalLine`.

-----

## OPTIONS PANEL

Row, sub-row and item-list construction: `References/Style Guide - Build Reference.md` → OPTIONS PANEL.

Drawn: `References/Design System/Options Panels.html`, every add-on's tree and pages, Today beside Proposed, and every kit piece. **An add-on with an options spec** has it in `References/Design System/Options Panels/{Add-on Name}.md`. The specs are the maintainer's work orders, as the mini-map menu specs are: the UX Review draws one as the add-on's Proposed panels, its feature prompt builds to it, and no other pass acts on one. Once a spec's State opens with `live`, the order is done and the add-on's code is the record. Where a spec and this section disagree, this section wins.

### Options-Kit

**Every add-on's panels are built from one shared kit**, `Options/Options-Kit.lua`, copied unchanged from Common-Core's [`addon-kits/Options-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Options-Kit) and checked byte for byte by CI (COMMON-CORE → Shared kits). It loads first in the TOC's Options group and reads only names every add-on already defines (`ns.PALETTE`, `ns.L`, `ns.db`, `ns.OPTIONS_REGISTRY`, `ns.FEATURES`, `ns:PrintMessage`). Its spec, with the whole API, is `References/Design System/Options Panels/Options-Kit.md`.

- **It owns the grid** and publishes it as `ns.OPTIONS_*` (Build Reference → Label-Beside-Control Rows), so `Data/Data.lua` no longer defines it.
- **It owns the helpers** this section and the Build Reference name: headers, descriptions, spacers, labels, rows and sub-rows, switch rows, pairs, feature switches, status, warning and Example lines, Reset rows, the item list and its ItemLink widget.
- **It owns the plumbing:** `ns.RefreshSettings` (MINIMAP MENU → One Refresh), panel registration (`Kit.RegisterPanel`), `ns:OpenOptionsPanel(key)` with the Combat Guard, and `ns.IsOptionsPanelOpen()`.
- **Never edit a copy.** A change is a Common-Core commit, then `scripts/sync-addon-kits.sh` into each add-on.
- **What only one add-on has stays in it,** built from kit pieces: Control Freak's alert section, Thanks for the Buff's emote grid and whisper composer, Play It Forward's mail editor, GogoLoot's filter grid and item-list extras.
- **The kit's strings take one key in every add-on,** handed over once through `Kit.SetText`: `SAMPLE_EXAMPLE`, `LOADING_ITEM`, `OPTIONS_SOUND_PREVIEW_DESCRIPTION`, `OPTIONS_RESET`, `CHAT_OPTIONS_IN_COMBAT`. An add-on moving onto the kit renames its keys in `enUS.lua` only and lists each old → new key in its prompt; the Localization Review carries every locale across. New option keys take `_DESCRIPTION` for a tooltip; existing keys keep their names.

Existing add-ons move onto the kit through their spec, in the Design System's order of work, never in a sweep. Until an add-on has, the Standard Helpers below are its own copies, and they match the kit's bodies.

### Standard Helpers

The kit's `Kit.Header`, `Kit.Desc`, `Kit.Spacer` and `Kit.Label`. An add-on not yet on the kit defines them once in `Options/Options-Utilities.lua` as `ns.OptionsHeader`, `ns.OptionsDesc`, `ns.OptionsSpacer` and `ns.OptionsRowLabel`, dot-defined (no `self`) like the panel builders, shared with every panel file, and with the kit's bodies in [`addon-kits/Options-Kit/Options/Options-Kit.lua`](https://github.com/Gogo1951/Common-Core/blob/main/addon-kits/Options-Kit/Options/Options-Kit.lua): a gold header, a `"medium"` description, a one-space description, and a `"medium"` caption at `ns.OPTIONS_LABEL_WIDTH` unless given a width.

Every section header is a real AceConfig `header` — no panel draws its own from a colored description. `ns.OptionsHeader` and `ns.OptionsSpacer` take an optional last `hidden` argument, so a gated section collapses whole.

### Panels and Registration

- Each panel file exposes one builder (`ns.Build{FeatureName}Options`) returning an AceConfig group. Its `name` is `L["ADDON_TITLE"]`, the Full Name (ADD-ON NAMES), for the root panel and a `TAB_*` locale key for a feature panel, or the GlobalStrings constant when the panel is named for a Blizzard UI label (GAME NAMES); the Profiles panel's arrives already localized from AceDBOptions-3.0, and the Diagnostics panel's comes from its strings table.
- `Options/Options.lua` registers every builder against its `ns.OPTIONS_REGISTRY` name and wires `AddToBlizOptions(registryName, name, L["ADDON_TITLE"])` — the third argument must match the root panel's display name exactly.
- **On the kit, each panel registers through `Kit.RegisterPanel(key, builder, displayName, parentKey)`:** its builder function (never a built table, so every repaint rebuilds it), nested under the root, or under `parentKey`'s captured category ID for a sub-panel. Every panel's frame and category ID are kept, so `ns:OpenOptionsPanel(key)` opens any panel. Nothing reaches around `AddToBlizOptions` to build a canvas or write into `AceConfigDialog.BlizOptions` by hand.
- **Registration is deferred, never file-scope.** The Profiles builder calls `AceDBOptions:GetOptionsTable(ns.db)`, and `ns.db` doesn't exist until the SavedVariables init point, so file-scope registration crashes on load. Wrap all registration in `ns.RegisterOptionsPanels()` and call it from `Features/Core.lua` immediately after `AceDB:New`.
- **Lists and separate tools get sub-panels.** A list of abilities or items moves off its feature's panel onto a sub-panel of its own, registered with that panel's category ID (the second value its own `AddToBlizOptions` returned) as the parent, since only the root panel resolves by display name; the feature panel keeps the feature's own settings, such as its sound and Example line. A panel holding several separate tools gives each tool a sub-panel, leaving only the settings the tools share on the parent.
- **A sub-panel's page title names its parent:** `Kit.SubPanelTitle(parentName, name)`, "Farm Mode > Abilities", so it's always clear where you are. The tree shows the plain name it was registered with; only the page title carries the parent.
- **A sub-panel stays in the tree while its feature is off, and opens with a silver status line naming the switch** (`Kit.StatusLine`): the feature's name in C_TITLE, the rest in C_HELP, saying its settings aren't being used and which page holds the switch ("Automated Rolls is off, so these settings aren't being used. Its switch is on the GogoLoot page."). The line shows only while the feature is off. A spacer sits between the page's intro and the status line, and leaves with it (`Kit.StatusLine`'s `spaced` argument). The sub-panel's own settings stay visible and editable, so a player can set them up before switching it on.
- **Child-panel order is fixed:** General (root) → feature panels, each followed by its sub-panels → Profiles → Feedback & Support → Diagnostic Tools last. That order is the order of `AddToBlizOptions` calls.

### Opening the Panel

One entry point opens the add-on's settings **inside the Blizzard Options/Settings interface**, backing both the slash command and the mini-map menu's Options row.

**Route by captured handles, never by name.** `AddToBlizOptions` returns `(frame, categoryID)`. Capture **both** at the root panel's registration and route with captured handles end-to-end: combat gate first, then `Settings.OpenToCategory(<captured categoryID>)`, then `AceConfigDialog:Open` as a genuine last resort that a correctly-routed add-on never reaches. A title lookup — `Settings.GetCategory(<title>)`, or the title passed to `Settings.OpenToCategory` — fails wherever the category ID is a number assigned at registration: execution falls through to `AceConfigDialog:Open` and the panel opens as a standalone floating window instead of docking. It breaks on TBC Anniversary while still working on Classic Era, so it survives testing on one flavor.

On the kit this is the kit's `ns:OpenOptionsPanel(key)` (`Options-Kit.md` → Panels). An add-on not yet on the kit captures both at the root panel's registration inside `ns.RegisterOptionsPanels()`, as `ns.optionsFrames = { main = frame, categoryID = categoryID }`, and its `ns:OpenOptionsPanel()` runs the same chain as the kit's on `ns.optionsFrames.categoryID`, with `AceConfigDialog:Open(ns.OPTIONS_REGISTRY.General)` last.

Live reference: Options-Kit — `ns:OpenOptionsPanel` in [`Options/Options-Kit.lua`](https://github.com/Gogo1951/Common-Core/blob/main/addon-kits/Options-Kit/Options/Options-Kit.lua).

### Combat Guard

**`ns:OpenOptionsPanel` refuses to open during combat and tells the player why.** `InCombatLockdown()` is the function's first statement — one gate in front of the whole routing chain, never inside a single route and never at a call site (the slash handler, the menu's Options row). Blizzard's Settings panel is protected in combat; without the gate the player gets an `ADDON_ACTION_BLOCKED` error naming the add-on. The gate prints and returns every time the player asks: it never queues, retries, or registers `PLAYER_REGEN_ENABLED`, because a silent refusal reads as a broken command.

The refusal is a player-only print whose copy is **mandated, identical in every add-on**, used here and nowhere else:

```lua
L["CHAT_OPTIONS_IN_COMBAT"] = "As a safety precaution, the Options Interface cannot be opened during combat."
```

Live reference: Options-Kit — the first statement of `ns:OpenOptionsPanel` in [`Options/Options-Kit.lua`](https://github.com/Gogo1951/Common-Core/blob/main/addon-kits/Options-Kit/Options/Options-Kit.lua).

### Slash Commands

**Every add-on ships exactly one slash command that opens the Options Interface, and it takes no arguments.** A missing one is an ordinary finding.

The literal is the maintainer's, assigned once per add-on and recorded in the master list's Slash command column — check it before assigning so two add-ons never collide. An add-on may answer to more than one literal for this same command (initials and full-name forms) as `SLASH_ADDONNAME2`, `SLASH_ADDONNAME3`, and so on; every literal is recorded, and `OPTIONS_COMMAND` shows them all, comma-separated in registration order.

**The command's description is mandated copy, identical in every add-on** — `/cmd  Opens the Options Interface for this add-on.` Both halves are locale keys, and the key names carry no add-on abbreviation so every locale file reads the same:

```lua
L["OPTIONS_COMMANDS_HEADER"] = "/Commands"
L["OPTIONS_COMMAND"] = "/cmd"
L["OPTIONS_COMMAND_DESCRIPTION"] = "Opens the Options Interface for this add-on."
```

Registration is one function in `Options/Options.lua` that does nothing but call the opener.

```lua
SLASH_ADDONNAME1 = "/cmd"
SlashCmdList["ADDONNAME"] = function()
	ns:OpenOptionsPanel()
end
```

The /Commands section sits last on the root panel, unless the maintainer took it off (the command itself always works): spacer, `L["OPTIONS_COMMANDS_HEADER"]` header, spacer (`Kit.Section`), then the options command as its first line, `L["OPTIONS_COMMAND"]` in C_INFO, two spaces, and `L["OPTIONS_COMMAND_DESCRIPTION"]`, as one description.

**Any other slash command exists only by maintainer request** — never generate one, and never verify, flag, or ask about one already present: it was requested. Feature commands stay deliberately untracked (only the options command is recorded); their wiring is still checked, and a broken wire is an ordinary finding. Each one a player types gets its own `ns.OptionsDesc` on its own `L["KEY"]` pair in the /Commands section, separated by an `ns.OptionsSpacer` — never joined into one description with `"\n"`, which renders with no separation. A command that exists for a macro to run is never listed there: players aren't meant to type it.

### Widget Conventions

- **Section layout** (`Kit.Section`, `Kit.FieldSets`):

  ```
  Section Header
  Summary copy
  -- spacer
  Question Label                      Field
                                      Helper text (only where needed)
  -- spacer
  Question Label                      Field
      Sub-option rows, if any
  -- spacer
  Example
      Message

      Message, line 2
  ```

  A **field set** is one control and what belongs to it: its sub-rows, its helper line, its Example. A spacer separates every field set from the next, and an Example from the controls above it, so nothing reads as crowding a dropdown. Inside a field set, the control, its helper line and its sub-rows sit tight. Adjacent sections share the spacer between them.
- Primary toggles: `toggle` with `width = "full"`, except the root panel's Features switches, two to a line.
- Dropdowns: `select` on a label row (Build Reference → Label-Beside-Control Rows).
- Multi-select groups: `group` with `inline = true` containing toggle children.
- Read-only URLs: a label row — `ns.OptionsRowLabel` for the service name, then an `input` with `name = ""`, the remaining row width, and a no-op `set`.
- Destructive actions: `execute`, with `confirm = true` and `confirmText` when what it destroys takes real effort to rebuild (Build Reference → Item Lists has the worked cases).
- **Reset rows** (`Kit.ResetRow`): a Reset sits on a row of its own under the controls it resets, its caption in the label column and the button, reading Reset, in the control column. It is grayed while there is nothing to reset and asks first when it discards more than one value. One shape everywhere: never a right-aligned button of its own width, a lone button at its default width, or a double-width one. Whether a panel has a Reset at all is SAVED VARIABLES → Reset.
- **Sound previews** (`Kit.SoundPreview`): the client's voice-chat speaker at 16 points, past the row's end after the sound's setting, playing whether or not the sound is switched on. Its tooltip is `OPTIONS_SOUND_PREVIEW_DESCRIPTION`, "Play this sound now, whether or not the sound is turned on."
- **Number fields** (`Kit.NUMBER_BOX_WIDGET`, at `Kit.NUMBER_WIDTH`):
  - The number is right-aligned, 8 points in from the border on both sides (`SetTextInsets(8, 8, 3, 3)`), the same inset as a window's text field.
  - AceGUI's OKAY button is replaced by a 16-point check mark, 4 points in from the right edge, shown only while typing. The right inset grows to 28 while it shows.
  - Enter or the check mark saves.
  - The field is 0.4 wide (68 points), room for three digits and the check mark. A field never stretches to fill its column; in a grid it sits under its heading, with a blank cell after it.
  - AceGUI resets the insets whenever it shows or hides its button, so the widget puts them back after typing, Enter, a drop, SetText and DisableButton.
- **Tree groups:** a 176-point sidebar (`Kit.PrepareTree`, SPACING SCALE: past 128, a multiple of 16), rows at `ns.OPTIONS_TREE_ROW_WIDTH`, the description above the tree, and the pane reopening on the current character (or the scope's home) every time the panel closes. Tree rows are 32 points, the body's own row pitch (a 26-point control, 3 in its row group, 3 between rows), with name and icon centered. A list too long to fit at 32 keeps AceGUI's 18, since AceGUI's scroll math assumes 18. The kit builds this, never a library patch: it post-hooks `AceConfigDialog:FeedGroup` and wraps only the panel's own TreeGroup `RefreshTree`, checking `appName` on every call, because AceGUI pools its widgets across add-ons; any other add-on's tree gets its stock height back. Each add-on's copy of the kit lists its trees on the widget under one shared key, so a pooled tree wrapped by two copies keeps both add-ons' rows tall.
- **Hidden or disabled.** A setting that belongs to a switch that's off is hidden, never grayed. `disabled` is only for a control the player can't change here and now: not the group leader, a reload pending, nothing to pick, already the default. A control on the same row as the switch it belongs to (a sub-row's toggle with its dropdown beside it) stays on the row, grayed while that switch is off, so the row keeps its shape.
- **Lines on a panel take one color each.** A status line, shown only while something elsewhere changes what the page does, is C_HELP (`Kit.StatusLine`). So is the one line a set of controls may have under it saying what they add up to ("At level 12, that's quests from level 6 to 15."), which always shows. A warning line, shown only while the settings mean nothing will happen (every box in a must-pick set unchecked, a message too long to send), is C_OFF (`Kit.WarningLine`). Nothing else on a panel is red.
- Player-managed item lists: the shared builder — see Build Reference → Item Lists.
- Spell rows with icons: toggle, `name = "|T" .. texture .. ":16|t " .. name`.
- Text descriptions: `fontSize = "medium"`; spacers carry none, as `ns.OptionsSpacer` shows. Never `"small"`. Never `SetFont()`.
- **List every class's spells, grouped by class.** One profile can serve every character, so a panel of spells never hides a row behind `IsPlayerSpell`.
- **When every gated section on a panel hides on the same condition, define a local builder that bakes the condition in** rather than repeating the predicate on each widget.
- **A switch that gates tab or tree children leaves them out of the table while off, never hidden.** AceConfigDialog decides whether to draw the frame from `hidden` as inherited off the parent, not each child's own, so hidden children leave an empty bordered box. Register the panel as its builder function, which adds the children only while the switch is on, so every repaint rebuilds it.

Live reference: **Control Freak** — dropdowns and toggles throughout its panels.

### Helper Text Lives in the Tooltip

**A control explains itself in its mouseover tooltip, or on the panel only where the hover already shows an item or spell.** Every toggle and control carries its label and that one explanation, normally `desc`, which AceConfig renders as the tooltip. **A helper line under the field is allowed where the player needs it before they'd hover:** a limit or a consequence ("General reaches only your current layer."), one short silver line in the control column (`Kit.Helper`, or the `helper` argument of `Kit.LabelRow` and `Kit.ToggleRow`). It adds to the tooltip, never restates it, and most controls have none: each one is another string every locale carries. Section-level `Desc` blocks (Widget Conventions) and row captions (Build Reference → Label-Beside-Control Rows, Sub-Option Rows) are layout, not helper text. Four kinds of on-panel line aren't helper text either: a key binding row's line saying what the key does (its only control opens the game's Key Bindings list), an Example line showing what a chat-printing feature prints (Example Lines, below), a status line (Widget Conventions), and an editable message's tokens line and Too Long line (MESSAGES → Editable Messages).

Live reference: **Water Dispenser** — the Dispense panel's toggles; **Thanks for the Buff** — the Thank You Button panel's on-panel lines; **Magic Eraser** — its Key Bindings and status lines (`Kit.StatusLine`).

### Example Lines

**Every feature that prints or sends a chat line shows one Example line on its panel, drawn exactly as the line will arrive with the settings the player has chosen.** An Example shows the line the player will see most often, such as a typical line from the body of a longer report, never its title or header; a feature that prints a short block together (a two-line report) may show those lines, one under the other. The player should see the finished line, colors, links and marks included, before it happens.

- **As long as the line really is.** An Example may run past two rendered lines; never cut a line short to fit. Two messages that are the same message with a different reason (Magic Eraser's "can now be erased" for a completed quest and for a quest you can never take) show as one. Show several only when how they look together matters, such as a total over its detail line (MESSAGES → Print Outs).
- **It closes the field set of the control it shows** (`Kit.Example`): a spacer, then the silver `Example` label on a line of its own, no colon, then the message line or lines under it, indented like a sub-option and aligned with each other, a blank line apart so each reads as its own chat line and a wrapped line never runs into the next. The kit draws the gap; never add it by hand. A tooltip Example keeps the tooltip's own rows tight. It comes after the control's helper line and sub-rows, and **leaves while that control is off**, as every setting under a switch does. When nothing would be printed or sent (Print unchecked and Announce on Never), no Example shows. The label is `SAMPLE_EXAMPLE`.
- **The Example follows the selected option.** It is drawn in the form the current setting picks: a Print setting shows the print, an Announce setting shows party chat, and nothing shows a destination the player hasn't chosen. Give it a function `name` so it redraws the moment the dropdown changes. When a feature has several rows with their own dropdowns, the Example follows the row its line belongs to: a line about the player's own cast follows the player's row, a line about someone else's follows the others' row.
- **The label is silver, the lines are not.** `L["SAMPLE_EXAMPLE"] = "Example"`, the bare word in every locale, drawn as its own `C_HELP` line; the kit trims a trailing colon from a locale that still has one. The lines under it carry their own colors.
- **Draw the line in the colors of where it goes:**

  |Where the line goes|Drawn as|Color|
  |---|---|---|
  |The player's own window (`print()`)|The exact string the print helper builds: Short Name, separator and body in their branded colors, player names in class colors|Body `C_TEXT`|
  |`PARTY`, `RAID` or `INSTANCE_CHAT`|`[Party] [Name]: message`, from the client's `CHAT_PARTY_GET`|`ChatTypeInfo.PARTY`, fallback `AAAAFF`|
  |`WHISPER`|`[Name] whispers: message`, from `CHAT_WHISPER_GET`: the line as the person receiving it sees it|`ChatTypeInfo.WHISPER`, fallback `FF80FF`|
  |`SAY`|`[Name] says: message`, from `CHAT_SAY_GET`|`ChatTypeInfo.SAY`, fallback `FFFFFF`|
  |`YELL`|`[Name] yells: message`, from `CHAT_YELL_GET`|`ChatTypeInfo.YELL`, fallback `FF4040`|
  |`GUILD`|`[Guild] [Name]: message`, from `CHAT_GUILD_GET`|`ChatTypeInfo.GUILD`, fallback `40FF40`|
  |A numbered channel (`/1` and the rest)|`[N. Channel Name] [Name]: message`|`ChatTypeInfo.CHANNELN`, fallback `FFC0C0`|

  Every group channel is drawn as party chat: party is the one every group has. Read the color from `ChatTypeInfo` so a player who recolored a channel sees their own color.
- **"You" is the character the player is on.** The sender of a party line or whisper, and every place the line names the player, is the current character (`GetUnitName("player")`) in its class color, read when the line is drawn rather than when the panel is built.
- **Everyone else comes from the house roster**, in the class color that goes with the name: **Aero**, **Moondragoon** and **Ramel** (Druid); **Spek** and **Mahmba** (Hunter); **Portalrico** (Mage); **Aiek**, **Plateglass** and **Holybobby** (Paladin); **Katz** and **Aevala** (Priest); **Fathom** and **Luca** (Rogue); **Xoya** (Shaman); **Rodlock** (Warlock); **Prima** and **Greasin** (Warrior). A class with no name of its own borrows one. Pick the class whose ability the line names, so the name, its color and the spell agree. They are proper names, the same in every locale: keep them in `Data/Data.lua` (`ns.SAMPLE_NAMES`, keyed by class token), never in `Locales/`.
- **Bosses come from Molten Core and Blackwing Lair.** Every raider knows them, and a real boss reads as a real alert where "Boss Name" reads as unfinished UI. Their names differ by client, so they live in the locale (`L["SAMPLE_BOSS_*"]`, with a TRANSLATORS note to use the client's exact name).
- **A spell or item is a real link, never a placeholder.** Build it from an ID in the flavor's data: a spell in the client's spell-link blue (`ns.SPELL_LINK_COLOR`, `71D5FF`), an item in its quality color (COLORS). The ID is something the feature really handles, such as a quest item for an eraser or a tank's own taunt for a taunt alert. Words like "Item Link", "Example Item" or "Some Spell" never appear. An item's link can be nil on first ask; the function `name` fills it in on the next redraw, the way GAME NAMES → Traps describes for items that load late.
- **A target marker is drawn as the mark.** A sent line carries `{rtN}`, which the receiving client turns into the icon, so the Example swaps the token for its `|T...|t` texture. A line about a mob puts the skull on it, since that is what a real raid does.
- **Re-open the line's color only where it would fall back to white** (`Kit.Tint`, which `Kit.PrintedLine` and `Kit.SentLine` use). A panel falls back to white, not the channel's color, when a `|r` closes more than the line opened; a link or coin color the line opens and closes itself returns to the line's color on its own. Never re-open after every `|r`: the game keeps open colors on a short stack, and on a two-line Example the extra opens push the second line's coins to white.
- **Render it through the feature's own builder**, the call that prints or sends the real line (`ns:BuildAnnounceMessage`, the print helper), with the same parts the feature passes. Never hand-copy the text: rewording a message must change its Example too. Game names come from the client by ID.
- **A whisper gets its own Example**, under the toggle that sends it, drawn as the whisper the other player receives.

Live reference: **Control Freak** — `RenderSample` and `AddSample` in `Options/Options-Alert-Section.lua` (all three forms, following each row's dropdown), with `ns.BuildAlertLine` in `Features/Announcements.lua` for the print form.

### Main Page Layout

Page order of the root General panel, drawn for every add-on in `References/Design System/Options Panels.html`:

1. **Full Name**, the group name `L["ADDON_TITLE"]`.
2. **Brief Description**, `L["OPTIONS_DESCRIPTION"]`: the pitch-synced string; the key name is house-standard, never abbreviated.
3. **Enable Welcome Message** (default on) and **Enable Mini-map Button** (default on, only when the add-on has a mini-map button).
4. **Features**, if any: every feature's switch from `ns.FEATURES`, two to a line at 1.6, in the mini-map menu's order (blocks first, then More Features; MINIMAP MENU → Features Mirror).
5. **[Feature Name]**, one per feature split into tool sub-panels: each tool's switch, two to a line, hidden while the feature is off.
6. **Key Bindings**, if any: one row per binding (its caption in C_INFO at 2.1, the bound key at 0.75 in C_TEXT or Not Bound in C_MUTED, a Set Key button at 0.55), then one C_HELP line saying what the key does, unless the maintainer took that line off.
7. **/Commands**, unless the maintainer took it off.

**Features holds the switches** (`Kit.FeatureSwitches`): each caption is the feature's name alone (Speedy Loot), its own panel's switch keeping Enable, in the order above, two to a line, with an icon where it helps. What a switch does is in its tooltip, so no description line sits under it; no status line, colored or gold switch, group heading or blank line sits inside it either, and a line about one feature goes on that feature's panel.

**Features never holds a switch for the whole add-on**, such as Enable [Add-on Name]: the game's AddOns list already turns it off. A tool's switch on the root panel binds the same key as the enable toggle on its sub-panel.

Nothing comes after these. The links, the version line and the note asking players to help live on their own panel (Feedback & Support Panel, below).

The **Enable Mini-map Button** toggle reads/writes the `hide` field on the mini-map subtable (inverted for the "Enable" label), calling `ns:ApplyMinimapButton()` (MINIMAP BUTTON → Building the Button), whose `LibDBIcon:Refresh` also re-points the button after Reset Profile replaces the subtable.

Live reference: **Magic Eraser** — [`Options/Options-General.lua`](https://github.com/Gogo1951/Magic-Eraser/blob/main/Options/Options-General.lua), the whole page.

### Feedback & Support Panel

Every add-on registers a **Feedback & Support** child panel, between Profiles and Diagnostic Tools (Panels and Registration). The tree lists it under `L["OPTIONS_FEEDBACK"]`, the name passed to `AddToBlizOptions`; the page's own title, the group's `name`, is `L["OPTIONS_LEVEL_UP_TITLE"]`. Page order:

```
Help [Add-on Name] Level Up (the group name, drawn as the page title)
Seven paragraphs: intro, ways, four bullets (Share Feedback, Tell a Friend, Favorite on CurseForge, Star on GitHub), thanks
Spacer
Feedback & Support Links (header)
Spacer, then Discord; spacer, then CurseForge; spacer, then Wago; spacer, then GitHub (TITLE-colored caption 0.6 wide beside a read-only URL box filling the rest of ROW_WIDTH, in that order)
Spacer
Copy caption (C_HELP)
Version (C_INFO, order 999, after a full-width blank spacer)
```

Every link row and the copy caption has an `ns.OptionsSpacer` before it. Without them the four URL boxes sit flush against each other and the caption touches the GitHub box. The spacer before the first row is also the one under the header, so the header doesn't get a second one.

**Its copy is mandated, identical in every add-on** apart from the Full Name, baked in literally as in WELCOME MESSAGE. Each paragraph is its own `ns.OptionsDesc` on its own key, separated by an `ns.OptionsSpacer`, never joined with `"\n"`; the bullets are part of the strings:

```lua
L["OPTIONS_LEVEL_UP_TITLE"] = "Help [Add-on Name] Level Up"
L["OPTIONS_LEVEL_UP_INTRO"] =
	"This add-on was built by players who love this game and want to make it as fun as possible for everyone. We'll never ask for donations. The real satisfaction comes from knowing our work makes the game a little better for you. If it does, we'd love to hear about it!"
L["OPTIONS_LEVEL_UP_WAYS"] = "Here are a few ways you can help us reach more players."
L["OPTIONS_LEVEL_UP_FEEDBACK"] =
	"• Share Feedback: Found a bug or have an idea? Let us know on Discord. Your feedback helps us improve the add-on, and pull requests are always welcome."
L["OPTIONS_LEVEL_UP_FRIEND"] =
	"• Tell a Friend: Know someone who might enjoy this add-on? Tell them about it. Word of mouth helps more players discover great add-ons."
L["OPTIONS_LEVEL_UP_CURSEFORGE"] =
	"• Favorite on CurseForge: Open the CurseForge link below, sign in, and click the star beneath the Download button. Favorites help more players discover the add-on."
L["OPTIONS_LEVEL_UP_GITHUB"] =
	"• Star on GitHub: Open the GitHub link below, sign in, and click Star in the top right. Stars help the project qualify for more free developer tools."
L["OPTIONS_LEVEL_UP_THANKS"] = "Thanks for choosing [Add-on Name]!"

L["OPTIONS_FEEDBACK"] = "Feedback & Support"
L["OPTIONS_FEEDBACK_LINKS_HEADER"] = "Feedback & Support Links"
L["OPTIONS_CURSEFORGE"] = "CurseForge"
L["OPTIONS_GITHUB"] = "GitHub"
L["OPTIONS_DISCORD"] = "Discord"
L["OPTIONS_WAGO"] = "Wago"
L["OPTIONS_COPY_LINK"] = "To copy a link, click its box, then press Ctrl+A and Ctrl+C."
L["OPTIONS_VERSION"] = "Version %s"
```

Translations keep "Star" as GitHub's English button label (the site isn't localized), and Discord, CurseForge, Wago and GitHub stay as written.

The URLs live in `Data/Data.lua` as `ns.LINKS`, values from the add-on's master-list row; the panel file lists the rows and paragraphs as tables and builds from them:

```lua
-- Data/Data.lua
ns.LINKS = {
	CURSEFORGE = "https://www.curseforge.com/wow/addons/add-on-slug",
	GITHUB = "https://github.com/Gogo1951/Repo-Name",
	DISCORD = "https://discord.gg/eh8hKq992Q",
	WAGO = "https://addons.wago.io/addons/add-on-slug",
}

-- Options/Options-Feedback-Support.lua: { captionKey, linkKey }, in display order
local LINKS = {
	{ "OPTIONS_DISCORD", "DISCORD" },
	{ "OPTIONS_CURSEFORGE", "CURSEFORGE" },
	{ "OPTIONS_WAGO", "WAGO" },
	{ "OPTIONS_GITHUB", "GITHUB" },
}
```

Each link row is `ns.OptionsRowLabel(GetColor("TITLE") .. L[captionKey] .. "|r", order, 0.6)` beside an `input` with `name = ""`, `width = ns.OPTIONS_ROW_WIDTH - 0.6`, a `get` returning `ns.LINKS[linkKey]` and a no-op `set`: the label is one short word and the box holds a full URL, so the row still ends where every other row does.

Live reference: **Magic Eraser** — [`Options/Options-Feedback-Support.lua`](https://github.com/Gogo1951/Magic-Eraser/blob/main/Options/Options-Feedback-Support.lua), its registration in `Options/Options.lua`, `ns.LINKS` in `Data/Data.lua`, and the strings under `-- Options: Feedback & Support Panel` in `Locales/enUS.lua`.

### Profiles Panel

`Options/Options-Profiles.lua` **returns the stock AceDBOptions-3.0 table unmodified** — no additions, no confirm, no extra buttons, no `PROFILES_*` locale keys:

```lua
function ns.BuildProfilesOptions()
	return LibStub("AceDBOptions-3.0"):GetOptionsTable(ns.db)
end
```

The stock table already carries the profile picker, **Copy From**, **Delete a Profile**, and **Reset Profile**, wired to `ns.db` and translated in every locale. Switching stays stock: we don't detect context, auto-swap, or add a quick-toggle. Live refresh comes from `ns:ApplyProfile` (SAVED VARIABLES → Mechanics), not from the panel; what a profile holds, what Reset Profile clears, and which scope a setting belongs in are defined in SAVED VARIABLES.

**Shared-table trap — never mutate the returned `args`.** `GetOptionsTable` does not return a private copy; the table is shared by every database and every Ace add-on in the session, so writing to it changes other add-ons' Profiles panels.

-----

## DIAGNOSTIC TOOLS

A standard `Options > [Add-on Name] > Diagnostic Tools` panel **ships in every add-on**. The framework — the runner, the panel, the event buffer, every shared report — is Diagnostics-Kit (Kit below), the same file in every add-on. What changes per add-on is the *contents* of the manifests the kit reads, scoped strictly to the add-on's real surface:

- **Events** — driven off `ns.EVENT_NAMES`, so the diagnostic set can never drift from what the add-on registers. Events a shared kit registers on its own frame are the kit's and stay out of it.
- **API calls** — every API COMPATIBILITY routes — called directly as a namespaced API, or reached through a guard or an `ns` accessor — gets a row in `ns.DIAGNOSTIC_API_CHECKS`, plus the load-bearing APIs the core loop depends on. Incidental globals (`print`, `UnitClass`) don't get rows, and an add-on never probes an API it doesn't use. Tests are existence or shape checks only. A check may return what it found as a second value, which the row prints after its `[PASS]` or `[FAIL]`.
- **Saved variables** — the dump targets the add-on's own tables by name and nothing else.
- **Data sources** — every file in the flavor folders gets a row in `ns.DIAGNOSTIC_DATA_SOURCES`, and the Data tab builds one report row per file. The folders share their table names, and each manifest row is labeled by table name, so one manifest serves every flavor, and adding a file to the folders adds its row — the validator can never drift from what the add-on ships.
- **Name lookups** — every game record the add-on names by ID (GAME NAMES) gets a row in `ns.DIAGNOSTIC_NAME_LOOKUPS`, so the Localization tab checks every name a player sees.
- **Plus** whatever spells, CVars, and bespoke context the add-on actually depends on.

These are environment probes and state capture for defect reports, not tests; logic tests live in `Tests/` (LUA 5.1 → Offline Tests).

Report sections, Event Log and Validate Data: `References/Style Guide - Build Reference.md` → DIAGNOSTIC TOOLS. The kit's manifest tables and its calls: `References/Diagnostics-Kit.md`.

### Layout

Five tabs (`childGroups = "tab"`) sit under the warning and the enable toggle, four where the add-on ships no data files:

- **Run Tests** holds the live tools, none of which is a report: the Event Log, the Taint Log, an **In-Game Tools** box and an **External Tools** box, each a titled inline group, plus any live tool of the add-on's own (a watch it starts and stops, `ns.DIAGNOSTIC_LIVE_TOOLS`), as a titled box between the Event Log and the Taint Log.
- **Settings** holds the add-on's context probes and Display Context where it applies, then Saved Variables and Other Add-ons. **Code** holds Event Registration, API Endpoints, Options Tables (AceConfig's validator over every options panel), any code-health report of the add-on's own, and Library Versions. **Data** holds one Validate Data report per data file. **Localization** holds Locale Context, Game Names and, where the add-on sends chat or writes macros, Message Length (Build Reference → DIAGNOSTIC TOOLS → Localization Tab). Each of these tabs has a **Run All** and one row per report, with the report's name and last state on the left, what it covers in silver beneath, and its button on the right. Each has **one** output box showing whatever ran last on that tab: the Report Header once, then a `---- [Report Title] ----` block per report with each report's own header stripped. The copy line is the only text beneath the box: no tab adds a hint or legend under it, the Data tab included.

The kit builds the tabs from its own reports and the add-on's `ns.DIAGNOSTIC_REPORTS_OWN`, so a new report is a manifest row, not panel code. The runner runs one report at a time, a frame apart, and one run at a time. It disables every run button while a run is going, and **Stop** keeps what finished. A report that throws is written into the box as an error, and the run goes on. Run All is the bulk path; there is no combined all-tabs report.

Rows sit label-left, controls-right, each in an unnamed inline group. A tab's pane is 60px narrower than a plain panel, and a titled box takes another 20px, so rows spend `ns.OPTIONS_ROW_WIDTH` less those insets, with slack.

### Kit

**Every add-on's framework is Diagnostics-Kit**, Common-Core's `addon-kits/Diagnostics-Kit/` (`Diagnostics/Diagnostics-Kit.lua`). Like every kit, it's copied in unchanged and never edited in a copy, and CI's **Shared kits match Common-Core** check compares it byte for byte. Its spec, `References/Diagnostics-Kit.md`, lists what it reads and how an add-on still on a copied framework moves onto it. No add-on is the reference: the kit is.

The add-on writes only what describes it, in `Diagnostics/Manifests.lua` and any `Manifests-{Feature}.lua` or `Message-Length-{Feature}.lua` beside it:
- its reports by tab (context probes and Display Context, code-health reports, Message Length)
- the API, data, name-lookup and event-filter manifests
- the Event Log's examples line
- any live tool

Saved Variables reads the table name from `ns.SAVED_VARIABLES_NAME` in `Data/Data.lua`. A context probe reports the state behind this add-on's own "nothing happens" reports. An add-on with no data files leaves `ns.DIAGNOSTIC_DATA_SOURCES` empty and gets no Data tab. An add-on that sends chat or writes macros adds a Message Length report per Build Reference → Localization Tab. The kit needs nothing from the rest of the add-on beyond the names its spec lists. Its helpers (tooltip lines, comma-formatted numbers, shown text, the secret-value check) are under `ns` names of its own, so they never collide with the add-on's.

### Strings (Not Localized)

Diagnostics strings stay in the diagnostics files as plain English — developer-facing troubleshooting text is never added to `Locales/` or translated. Define them once in `ns.DiagnosticsStrings`. The one localized string diagnostics reads is `ns.L["ADDON_TITLE"]`.

**The panel's copy is the kit's**: the warning, the enable toggle, every tab intro, every shared report's title and description, and the copy line. The add-on writes only its own reports' titles and descriptions, inline in their manifest rows, plus its live tools' strings. For example:

```lua
WARNING = "These tools help diagnose problems and are meant for developers. They won't change how the add-on works, but their output includes technical details about your client and installed add-ons. Leave this off unless you're troubleshooting with someone.",
ENABLE = "Enable Diagnostic Tools",
COPY_HINT = "Click in the box, press Ctrl+A to select it all, then Ctrl+C to copy.",
```

Built: the `ns.DiagnosticsStrings` table in Diagnostics-Kit's [`Diagnostics/Diagnostics-Kit.lua`](https://github.com/Gogo1951/Common-Core/blob/main/addon-kits/Diagnostics-Kit/Diagnostics/Diagnostics-Kit.lua).

### Enable Gate

A single toggle gates the whole panel, and it is **runtime-only**. It lives in an in-memory `ns.diagnostics` table, never in SavedVariables, so it starts `false` at every login and nothing persists between sessions. File-scope init is correct for this table; the SavedVariables init rule applies only to SavedVariables.

**Off means off.** When disabled, no event log is allocated, and the dispatcher's logging branch is skipped behind a single boolean check before any allocation or string work. `ns:SetDiagnosticsEnabled(false)` stops logging, stops any run, and clears every report.

When off, only the warning text and the enable toggle show, and the tabs are left out of the table (OPTIONS PANEL → Widget Conventions).

### Hard Rules

- **Read-only and side-effect free.** Probes never cast, never send chat, and never take a gameplay action; a cache-load request counts as a read. The only writes are the in-memory event log and the `taintLog` CVar via its explicit button.
- **Nothing runs on load or on panel open.** Reports build only on an explicit button press, and results are never saved.

-----

## WRITING USER CVARS

Reading CVars is unrestricted. Writing one changes a game-wide setting the user may not know the add-on owns, so:

- Feature code may write a user CVar only when the CVar is core to the add-on's function (a loot add-on enforcing `autoLootDefault`), or momentarily to silence its own automated action: written around that action and restored within a second to the exact value read. Never as a convenience side effect.
- Write only on an actual change: read the current value first and skip the write when it already matches.
- **No chat notices for settings the add-on changes.** A lasting write prints nothing: the description of the option that drives it says what it changes, and step 9 discloses it in `README.md`. A momentary one gets no README line either. Only the welcome message, and a login warning WELCOME MESSAGE allows, print at login.
- Every write has an options toggle so the user can opt out, unless the feature it serves cannot work with the CVar left alone.
- Diagnostics' `taintLog` button is user-initiated, not an enforcement, and follows Build Reference → DIAGNOSTIC TOOLS → Taint Log.

-----

## REQUIRED LIBRARIES

**Every add-on ships the TOC Include Paths block down to AceDBOptions-3.0**, wired identically everywhere: same `.pkgmeta` external, same include path, same slot. AceConfig-3.0 is one external; its Registry, Cmd and Dialog sub-libraries ride inside it as subdirectories and are never declared separately.

**Anything else ships only with the capability that needs it**, appended after AceDBOptions-3.0 in this order: a mini-map button takes LibDataBroker-1.1 and LibDBIcon-1.0; a font or sound picker takes LibSharedMedia-3.0. Without the capability, none of it ships: no external, no TOC line, no folder.

- Never use `LibStub("LibName", true)` (the silent flag) for bundled libraries. If it's in Includes, it loads; the silent flag masks load-order defects.
- `Includes/Libraries/` is vendored third-party code: never edited by hand, never linted, never reviewed. Passes check only its wiring — the TOC include lines, and at Prelaunch the `.pkgmeta` externals.
- Never use WowAce URLs (`repos.wowace.com`, `svn.wowace.com`) — use CurseForge (`repos.curseforge.com`) or GitHub.

### TOC Include Paths

The single source of truth for the `# Includes` block. **The order is fixed and must not be reordered** — `AceConfig-3.0.lua` opens with non-silent requires for AceConfigRegistry-3.0 and AceConfigCmd-3.0, and AceConfigDialog-3.0 needs AceGUI-3.0 already loaded. A wrong order is often masked on a machine running other Ace3 add-ons, so it ships silently and only breaks for users with a minimal add-on set.

```
# Includes
Includes/Libraries/LibStub/LibStub.lua
Includes/Libraries/CallbackHandler-1.0/CallbackHandler-1.0.lua
Includes/Libraries/AceLocale-3.0/AceLocale-3.0.lua
Includes/Libraries/AceDB-3.0/AceDB-3.0.lua
Includes/Libraries/AceGUI-3.0/AceGUI-3.0.xml
Includes/Libraries/AceConfig-3.0/AceConfigRegistry-3.0/AceConfigRegistry-3.0.lua
Includes/Libraries/AceConfig-3.0/AceConfigCmd-3.0/AceConfigCmd-3.0.lua
Includes/Libraries/AceConfig-3.0/AceConfigDialog-3.0/AceConfigDialog-3.0.lua
Includes/Libraries/AceConfig-3.0/AceConfig-3.0.lua
Includes/Libraries/AceDBOptions-3.0/AceDBOptions-3.0.lua
Includes/Libraries/LibDataBroker-1.1/LibDataBroker-1.1.lua
Includes/Libraries/LibDBIcon-1.0/LibDBIcon-1.0.lua
```

AceGUI-3.0 loads through its `.xml`. The last two lines ship only with a mini-map button.

### .pkgmeta

**Start from [Thanks-for-the-Buff/.pkgmeta](https://github.com/Gogo1951/Thanks-for-the-Buff/blob/main/.pkgmeta):** set `package-as` and make the externals mirror the TOC Includes block exactly, capability libraries included — a mini-map add-on copies its two externals from [Magic-Eraser/.pkgmeta](https://github.com/Gogo1951/Magic-Eraser/blob/main/.pkgmeta). Everything else is copied verbatim, except a retired add-on's final release, which adds `required-dependencies` (SAVED VARIABLES → Retired Add-ons).

- `package-as` is the **installed folder name** inside the published zip — the master list's Folder column and the Lua `ADDON_NAME` vararg. It is not the repo name and not the CurseForge slug.
- `enable-nolib-creation: no` and no `enable-toc-creation`: every add-on ships its libraries in-tree, and the flavor TOCs are hand-written and ship as-is.
- Every folder in `Includes/Libraries/` has an externals entry, and every external is committed; CI fails either gap (COMMON-CORE → What CI Enforces).
- The `ignore:` list keeps dev-repo files out of the player zip: `.DS_Store`, `.git`, `.gitattributes`, `.github`, `.gitignore`, `.idea`, `.luacheckrc`, `.pkgmeta`, `.vscode`, `LICENSE`, `README-Notes.md`, `README-Technical.md`, `README-Testing.md`, `Tests`, and every other dev-only file the repo carries (see REPOSITORY LAYOUT → Dev-only files), plus exactly the `Data/{Game}` folders no TOC lists. A new flavor TOC takes its folder off the list in the same change, or that client installs a TOC whose data never shipped.

-----

## COMMON-CORE

**Every add-on is built on [Common-Core](https://github.com/Gogo1951/Common-Core), which holds the shared CI and release logic for all Gogo add-ons; its README is the source of truth wherever this section and it differ.** Nothing in it ships to players. Its `.github/workflows/package.yml` and `ci.yml` are reusable workflows: add-ons call them and never copy their logic.

- **Shared files.** `addon-files/` holds the files every add-on carries an exact copy of: `.github/workflows/package.yml`, `ci.yml` and `issue-labels.yml` (thin callers), the Defect and Request issue forms in `.github/ISSUE_TEMPLATE/`, `.gitignore` and `.gitattributes`. `scripts/sync-addon-files.sh <add-on folder>` copies them in, and CI fails an add-on whose copy differs. They change only in Common-Core, then get synced to every add-on: never edit one inside an add-on.
- **Shared kits.** `addon-kits/<Kit>/` holds code an add-on adopts whole: `Options-Kit` (OPTIONS PANEL), `Menu-Kit` (MINIMAP MENU), `Chat-Kit` (MESSAGES), `Tooltip-Kit` (TOOLTIPS), `Handover-Kit` (SAVED VARIABLES → Retired Add-ons) and `Diagnostics-Kit` (DIAGNOSTIC TOOLS). A kit's folders mirror the add-on's own paths. `scripts/sync-addon-kits.sh --adopt <Kit> <add-on folder>` copies one in the first time; a plain run refreshes every kit each add-on has adopted. An add-on holding any of a kit's Lua files has adopted it, and CI fails it if any of the kit's files differs. They change only in Common-Core.
- **Per add-on, written by hand:** `.pkgmeta`, `.luacheckrc`, the TOCs, `LICENSE`, the README files and `.github/ISSUE_TEMPLATE/config.yml` (started from Common-Core's `addon-starters/`).

### What CI Enforces

On every PR and every push to `main`, Common-Core's CI checks that:

1. The shared files match `addon-files/`, and every kit the add-on has adopted matches `addon-kits/`.
2. Git stores every file with LF line endings.
3. Every folder in `Includes/Libraries/` is listed under `.pkgmeta` externals, and every external is committed.
4. `luac5.1 -p` passes on every Lua file outside `Includes/`.
5. `luacheck .` is clean using the add-on's own `.luacheckrc` (LINTING).
6. `stylua --check --syntax lua51` passes: default config, `Includes/` skipped, StyLua pinned to 2.5.2, no `.stylua.toml`.
7. If `Tests/Run.lua` exists, `lua5.1 Tests/Run.lua` passes (LUA 5.1 → Offline Tests).

### Releases

Push a tag. Common-Core's workflow refreshes `Includes/Libraries/` from `.pkgmeta`, commits that to `main`, moves the tag onto the commit, then uploads to CurseForge and Wago with the `CF_API_KEY` and `WAGO_API_TOKEN` secrets. Never add `GITHUB_OAUTH` or `GITHUB_API_TOKEN`; Common-Core's `package.yml` explains why. The GitHub release's notes are the ones `Development/12 - Create Release Notes & PR.md` drafted, pasted in by hand when tagging. A manual **Run workflow** on "Package and release" in the Actions tab is always a dry run: it builds the zip and uploads nothing.

### Line Endings

**Settled by `.gitattributes` and enforced by CI.** Git normalizes every text file to LF at commit no matter how it arrives, so working-copy line endings carry no information — CRLF, LF, or mixed on disk all commit as LF, and a Mac checkout and a Windows checkout are *supposed* to differ.

**No pass ever inspects, measures, converts, restores, or reports line endings** — not as a finding, not as an observation, not as an aside, not in Guide Feedback. CI's shared-file and LF checks own `.gitattributes` and what git stores. A tool that rewrites line endings as a side effect needs no correction and no mention; run it normally and move on. Never touch a file solely to change its line endings, and never route around a tool to avoid changing them.

-----

## README-NOTES

Each add-on's `README-Notes.md` lists its **exceptions**: the places it departs from a rule in this guide, and nothing else but the features the maintainer took out or tabled. Every pass reads it before flagging or asking anything. What it lists is settled — don't flag it, re-verify it, propose changing it, or ask about it. A departure it doesn't list is a finding, unless it is the maintainer's: **a departure the working tree or recent commits show the maintainer made is the new standard.** Never revert it, flag it, or ask whether to keep or undo it; propose the guide change that matches it in Guide Feedback. If it will break something, say what in one line and leave it.

- **Layout.** H1 `# Add-on Name // Notes`, then this line with the name substituted: `> Where Add-on Name departs from the Gogo1951 add-on Style Guide, kept so no review raises it again.` Then `## Exceptions`, holding `None.` until its first entry.
- **Only what matters.** A departure matters when a player would notice the difference, or when following the rule would break something or fight a game constraint. One that doesn't (a name, an order, a helper's shape, a comment's form) is never asked about and never recorded: the Code Review's fix prompt brings it in line with the guide, unless the maintainer made it (above).
- **An exception** is `### Short label`, then three one-sentence bullets. **Departs from:** the guide section plus the fewest words that pick out the rule, never a paraphrase of it. **Instead:** what the add-on does, scoped by the reason rather than by the symptoms seen. **Why:** the reason, stated categorically. It names nothing the add-on's code could rename.
- **Nothing else goes here.** A choice the guide leaves open is not an exception: one about code is a comment at that code (COMMENTS), and any other isn't recorded. A feature the maintainer took out or turned down goes under `## Rejected Ideas` (the idea, the answer, why); when the idea would change something the add-on already does, name the change ("Stop Cast Next Buff from resurrecting first"), never the behavior it would change. It is written by the pass that saw it, without asking; every pass reads it, and no pass raises, proposes, builds, trims or deletes what it lists. A feature the maintainer tabled or asked a ticket for goes under `## Tabled`, one line each: the idea, plus its GitHub issue link once it has one, written at once by the session that heard it, without asking. That session files the ticket when `gh api user --jq .login` prints `Gogo1951` (`Development/12 - Create Release Notes & PR.md` → Identity binds it); otherwise step 12 files it. No pass raises, proposes, draws, builds, ships, trims or deletes what `## Tabled` lists, in any cycle; the session that builds it later, when the maintainer asks for it by name, deletes its line.
- **Legacy `## Decisions`.** A file may still end with a `## Decisions` section from before this rule. Passes treat its entries as settled, and nothing is ever added to it. It empties as each entry finds its home: the Code Review's last fix prompt moves each choice about code into a comment at that code, and the Data Review moves every row left out of a table on purpose into that data file's How We Got the Data Notes. An entry is deleted only once its comment is confirmed in place; a `Declined:` entry moves under `## Rejected Ideas`; UI copy and layout entries stay until the maintainer says to drop them. The heading goes when the section is empty.
- **Every entry stays true.** No status, no removal steps, and no date except an exception's remove-after date in its heading, after which the entry no longer applies. An edit that renames or removes something an entry names updates the entry in the same edit. An entry leaves by deletion, with no tombstone; one the guide has since adopted is no longer a departure and is deleted the same way.

-----

## ASKING THE MAINTAINER

The single definition of how a pass talks to the maintainer. **The maintainer is not a developer and is short on time: every question is quick to read, quick to answer, and needs no research.** The Diagnostics, Data and Localization Reviews never ask: they decide from their evidence and say what they decided. The one exception is the Data Review's request for an in-game Validate Data run when the tables can't settle something.

- **Never ask permission to do the job.** What the prompt or the maintainer already asked for gets done and reported, never confirmed first, within the pass's write scope; in a pass whose write scope is nothing, done means the fix or feature prompt, never the edit (Pass Preamble → Report-only passes): no "shall I apply these?", "want me to run it?", "want me to commit?" or "ready to continue?", and never one tacked on at the end of a reply. A question is only for a genuine choice the record can't settle.
- **Small calls aren't questions.** When a choice is minor or easy to change later, make the sensible call and mention it in one line of the report. Example: a new feature generally starts on, so just ship it on and say so; don't ask.
- **Look it up first.** Check the record before asking: this guide, the add-on's `README-Notes.md`, its master-list entry, and the code. A README is never the record (Pass Preamble → Standing scope). A question one of those answers is a lookup you skipped.
- **Always multiple choice.** Use the surface's question tool (a short numbered list only if it has none). 2–4 options, one decision per question, **at most 4 questions per round and one round per pass**. The UX Review's change cards, picked on its wireframe page, don't count toward either. Questions and requests, an upload included, go only in these cards, never in a report's text. Never a free-text question: when you need a name, a tagline or a link, offer your best 2–3 drafts as options; the maintainer can still type their own.
- **Best option first.** End its label with `(Recommended)`. When leaving things alone is a real choice, the last option is `Keep as is`. Flag a weak option honestly rather than rubber-stamping it.
- **Every option has an example of what a player would see.** One plain line, then the example. Like this:
    - `Print after each vendor visit (Recommended)` — *Example: "GtG // Sold 3 items for 12g."*
    - `Stay quiet` — *Example: nothing in chat; the sale still happens.*
    - When the choice is between versions of a long text, each option's preview holds that version's full text, and the reply prints the recommended version in a fenced block before the question.
- **Short and plain.** The question itself is at most two sentences: what a player notices if it's left alone. No code, function, file, path or line names, and no quoted code, even when a Live reference disagrees with a rule: describe both behaviors in player words instead. Don't explain how you checked.
- **Show visual choices, don't describe them.** A choice about layout, colors, menus, tooltips, windows or chat lines is asked on a page where every option is drawn as the player would see it: the options on the left, and beside them the example of whichever option is hovered or clicked, the recommended one shown first (`Development/02 - UX Review.md` → Wireframe Build → Change cards). A single rendered line in chat is enough only when the choice is about that one line.
- **Never ask the maintainer anything they already answered this cycle, in any session.** Read the cycle's record first. A ruling given in plain words is final: never ask to confirm it, re-scope it, or say whether it holds for every add-on.
- **Every question box stands on its own:** each option names the item and what the player sees.
- **A modification is an approval.** When the maintainer answers with a modification instead of picking an option, use their version; in a report-only pass, it goes into the prompt.
- **Any answer that doesn't pick an offered feature is a no.** An annoyed or off-topic reply still turns it down. Write it under `## Rejected Ideas` right then (README-NOTES), so no later prompt, list or step brings it back.
- **Stop and wait.** Nothing proceeds until the answers are in.
- **Record only what a pass would otherwise undo.** An answer that keeps this add-on off a rule, in a way that matters (README-NOTES), is an **exception** and goes straight into its `README-Notes.md`, written by the pass that asked (README-NOTES); a choice about code the guide leaves open goes in a comment at that code, if anywhere; anything else isn't recorded; a feature the maintainer took out or turned down goes under `## Rejected Ideas` (README-NOTES). One the maintainer says in so many words applies to every add-on is a **rule** (this guide), and a per-add-on fact such as a link or ID is **data** (the master list); propose those as exact edits in Guide Feedback. Never record the current state of an add-on. If an answer fits none of these, it wasn't durable.

-----

## GUIDE FEEDBACK

How a pass proposes a change to these documents.

**Every pass ends with this section, and so does a plain request the guide disagrees with.** When a pass has nothing that clears the bar, the box holds no items: its status line is `🟢 No Changes Suggested`.

**What clears the bar.** First and always: **anything the maintainer asked for or changed this session that the guide or a kit disagrees with.** Spot it and propose the guide change, so it gets locked in and the next session doesn't undo it. Beyond that, an item clears the bar only if leaving it unfixed will break the add-on, break the build or release, or make a future pass produce a genuinely wrong result, or if a copy line or reference the guide quotes has gone stale (a moved link, a renamed file). That is the entire bar. Cuts, wording tweaks, clarity improvements, style preferences, and nice-to-have gaps do not clear it. No pass is rewarded for volume.

**Keep the guide simple.**

- **Prefer the simpler fix.** Rewriting a closed list as a principle beats appending a member to it. Deleting a rule that keeps getting misread beats adding a clause explaining it. An addition is fine when it is the simplest fix; never move or trim other text just to offset it.
- **Two items, maximum**, counting doc feedback only and never the maintainer's changes, which always all go in. If a pass believes it has more, it ranks them and reports the top two. The rest are dropped — not deferred, not listed as "also noted."

**Never report the current state of an add-on as a doc change** — not partially converted, mid-migration, or pending anything. An add-on behind a rule is a code fix in the pass's own report.

**Routine data items ride here too, exempt from the bar and the cap**, because they record a durable per-add-on *fact* rather than criticize the docs: the Prelaunch's row reconciliation, a scaffold's new row, a permission the template lacks (`Development/01 - Local Setup.md` → What a prompt means now), and the like. Give each as its exact proposed edit, ready to apply. A maintainer's rule-change ruling from the pass is doc feedback, exempt from the cap.

**Format.** One `markdown` copy box under a bold **Guide Feedback** heading, holding: the context stamp `Guide Feedback // {Full Name} // {Pass Name}`, then the status line, `🟢 No Changes Suggested` or `🟡 N Changes Suggested`, then one numbered item per change: the file, what it says now, what happened, and the suggested edit. The maintainer pastes it into a session in `~/Common-Core`.
