# Diagnostics-Kit

The Diagnostic Tools panel every add-on ships, as one shared file: Common-Core's [`addon-kits/Diagnostics-Kit/`](https://github.com/Gogo1951/Common-Core/tree/main/addon-kits/Diagnostics-Kit) (`Diagnostics/Diagnostics-Kit.lua`). It holds everything that isn't about the add-on: the runner, the panel, the Event Log and its filters, the Taint Log, and every shared report. The add-on keeps only its own manifests. Rules: Style Guide → DIAGNOSTIC TOOLS. Tested by `scripts/test-diagnostics-kit.lua`.

Like every kit, it's copied in unchanged (`scripts/sync-addon-kits.sh`), CI's **Shared kits match Common-Core** check compares it byte for byte, and no pass ever edits a copy. A pass that needs the kit changed puts it in Guide Feedback.

## What the kit reads

What every add-on already defines: `ns.L["ADDON_TITLE"]`, `ns.Version`, `ns.FLAVOR`, `ns.IS_DISCOVERY`, `ns.DATA_FOLDER`, `ns.SAVED_VARIABLES_NAME`, `ns.EVENT_NAMES`, `ns.L`, `ns.GetColor`, `ns.OPTIONS_REGISTRY` (with a `Diagnostics` key) and, where it exists, `ns.OPTIONS_ROW_WIDTH`. It needs nothing from another kit. Only `ns.L["ADDON_TITLE"]` must exist when the kit loads, because the panel's copy names the add-on; the TOC's Locales load before Diagnostics, so it does. Everything else is read when a report runs or the panel draws.

Optional: `ns.IsListeningFor(event)`, for an add-on that unregisters events while a feature is off. It returns whether the add-on's own event frame has the event registered now, and Event Registration adds `, listening now: yes` or `no` to each row. Without it, the rows only say whether the client accepts the event.

## Files and TOC

```
# Diagnostics
Diagnostics/Diagnostics-Kit.lua
Diagnostics/Manifests.lua
Diagnostics/{More of the add-on's own}.lua
```

The kit comes first. `Manifests.lua` and any other file of the add-on's own follow in any order: `Manifests-{Feature}.lua` for a feature's probe, `Message-Length-{Feature}.lua` for a feature's Message Length report, or a live tool's file. `Options/Options.lua` registers the panel as before: `Kit.RegisterPanel("Diagnostics", ns.BuildDiagnosticsOptions, ns.DiagnosticsStrings.TAB)`. The dispatcher in `Features/Core.lua` keeps its one guarded call, `if ns.diagnostics.logging then ns:LogEvent(event, ...) end`.

## The manifests

Every table is optional except `ns.DIAGNOSTIC_REPORTS_OWN.settings`, which holds at least the add-on's context probe.

| Table | What it holds |
|---|---|
| `ns.DIAGNOSTIC_REPORTS_OWN` | The add-on's reports, by tab: `settings` (context probes and Display Context), `code` (code-health reports of its own), `localization` (Message Length). |
| `ns.DIAGNOSTIC_API_CHECKS` | `{ label, fn }` rows for API Endpoints. `fn` returns pass, then optionally what it found, which the row prints after ` -- `; a check that throws prints its error there. The kit adds its own rows after them (the APIs it calls in every add-on), then Validate Data's, when the add-on ships data files. |
| `ns.DIAGNOSTIC_DATA_SOURCES` | Validate Data's manifest (Build Reference → DIAGNOSTIC TOOLS → Validate Data). Kinds: `item`, `spell`, `quest`, `area`, `map`, `mapArt`, `other`, `value`. With no entries there's no Data tab. |
| `ns.DIAGNOSTIC_NAME_LOOKUPS` | Game Names' rows: `{ constant, kind, id, lookup, request }`. |
| `ns.DIAGNOSTIC_EVENT_EXCLUDE` | `{ [event] = true }`: firehoses the add-on registers that are never logged. Normally empty. |
| `ns.DIAGNOSTIC_MESSAGE_EVENTS` | `{ [event] = { id = position, correlates = fn(id, text, ...) } }`: events classified per firing by an id (Build Reference → Event Log Noise). |
| `ns.DIAGNOSTIC_GATED_EVENTS` | `{ [event] = { reason = "...", acts = fn(...) } }` or `{ reason = "...", decode = fn(...) }`: a firehose with no id, whose handler acts on some firings only. |
| `ns.DIAGNOSTIC_EVENT_EXAMPLES` | One sentence after the Event Log's intro: the reports it's best for. |
| `ns.DIAGNOSTIC_EVENT_PRIVACY` | One sentence: what the log holds that a player should check before pasting it. Replaces the kit's warning about chat messages, which shows only when the add-on registers a `CHAT_MSG_*` event. |
| `ns.DIAGNOSTIC_LIVE_TOOLS` | `{ { build = fn(order, ui), reset = fn } }`: the add-on's own boxes on Run Tests. |
| `ns.DIAGNOSTIC_SAVED_SUMMARIES` | `{ [key] = "noun" }`: data the add-on fills in itself. Saved Variables prints a table found under that key, at any depth, as `key = <N noun>`. A profile's own name never counts as a key, since a player types those. |

### Reports

A report is a table:

```lua
{
	id = "context",                  -- unique across the panel
	title = "Eraser Context",
	description = "Shows every switch that can stop an erase, ...",
	build = function()
		return ns:BuildEraserContextReport() -- text that opens with ns.GetDiagnosticClientHeader()
	end,
	count = { "OVER", ns.DiagnosticsStrings.MESSAGES_ALL_FIT, ns.DiagnosticsStrings.MESSAGES_SOME_OVER },
}
```

- `build` returns the report's text, which opens on the Report Header. A report that runs over several frames gives `start = fn(onFinish)` and `stop = fn` instead, and calls `onFinish(text, note)` when it's done, or `onFinish(nil, nil, problem)` if it fails.
- A report that takes a value from the player gives `input = { field, description }`. The kit draws an input between the row's label and its Run button (`description` is its tooltip), keeps the trimmed value in `ns.diagnostics[field]` (nil when empty), clears it when the panel is switched off, and hands it to `build(value)`, on Run All too. `build` handles nil.
- The status note comes from `count = { tag, none, some }`, which counts `[tag]` lines, or from `note = fn(text)`. Leave both out when a count would be misleading.
- Order on each tab: **Settings** shows the add-on's reports, then Saved Variables and Other Add-ons. **Code** shows Event Registration, API Endpoints, Options Tables, the add-on's reports, then Library Versions. **Data** has one Validate Data report per data file. **Localization** shows Locale Context, Game Names, then the add-on's reports.
- A Message Length report prints one `[OK]` or `[OVER]` line per message (`[SHORTENED]` where its builder cut it to fit), with the message on the next line through `ns.DiagnosticShownText`, and uses the count above. An add-on with several features may build one per feature, each in its own `Message-Length-{Feature}.lua`.

### Live tools

`build(order, ui)` returns a titled box, or nil where this client has nothing for it to watch. `ui` is `ns.DiagnosticsUI`, the panel's own pieces: `Box`, `Row`, `Desc`, `HelpDesc`, `Button`, `CopyRow`, `ReportOutput`, `Refresh`, `Color` and the row widths (`BOX_ROW_WIDTH`, `LOG_BUTTON_WIDTH`, `ROW_SLACK`), so its rows line up with the Event Log's. `reset` runs when the panel is switched off: it stops the tool and drops what it caught. Its strings live in the add-on's own file, in plain English.

### What the kit hands the manifests

`ns.GetDiagnosticClientHeader`, `ns.DiagnosticsStrings`, `ns.DiagnosticShownText` (line breaks as a literal `\n`, pipes escaped), `ns.DiagnosticTooltipLines(kind, id)` (protected; returns the lines and any error), `ns.IsDiagnosticPlain` (false for a WoW Forever secret value), `ns.CountDiagnosticKeys`, `ns.FormatDiagnosticNumber`, `ns.DiagnosticsUI`, and `ns:LogEventNow(event, ...)` for a handler writing back a firing the filters dropped.

## Moving an add-on onto the kit

The Diagnostics Review moves an add-on onto the kit the first time it runs on one that still has a copied framework. No other pass does.

1. `curl -fsSL "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/scripts/addon.sh" | bash -s -- adopt Diagnostics-Kit` from the add-on folder.
2. Delete the copied framework and its TOC lines: `Diagnostics-Core.lua`, `Event-Log.lua`, `Code-Reports.lua`, `Settings-Reports.lua`, `Validate-Data.lua`, `Localization-Reports.lua`, `Report-Runner.lua` and `Options-Diagnostics.lua`. Put `Diagnostics/Diagnostics-Kit.lua` first in the Diagnostics group, and remove the Options block's `Diagnostics/Options-Diagnostics.lua` line.
3. Move what described the add-on into its manifests:
   - Each probe's row in `Report-Runner.lua`, and its title and description in `Diagnostics-Core.lua`, become one `ns.DIAGNOSTIC_REPORTS_OWN.settings` row with the strings inline. Display Context, which `Settings-Reports.lua` built, becomes a Settings row too.
   - Message Length rows go into `localization`, using `count` instead of a hand-written note. Code-health rows go into `code`. An Options Tables report the add-on built itself is deleted, because the kit has one.
   - `D.EVENT_LOG_EXAMPLES` becomes `ns.DIAGNOSTIC_EVENT_EXAMPLES`.
   - `ns.MESSAGE_ID_FILTERED_EVENTS` and the correlation tests inside `ns:SuppressUncorrelatedMessage` become `ns.DIAGNOSTIC_MESSAGE_EVENTS` rows. A gated table becomes `ns.DIAGNOSTIC_GATED_EVENTS`.
   - A live tool's box in `Options-Diagnostics.lua` becomes a `ns.DIAGNOSTIC_LIVE_TOOLS` row, and its cleanup in `ns:SetDiagnosticsEnabled` becomes the row's `reset`.
   - Any key of the add-on's own in the old `ns.DiagnosticsStrings` (a string feature code reads) is added to the kit's table key by key in `Manifests.lua`, since the kit replaces the table.
   - A helper the probes borrowed from the old framework is replaced by the kit's under its `ns` name (`ns.FormatDiagnosticNumber` instead of `ns:FormatCommaNumber`, `ns.DiagnosticTooltipLines`).
4. Run the add-on's offline tests, `luac -p`, StyLua and luacheck, and add any global the kit reads to `.luacheckrc` `read_globals`.
