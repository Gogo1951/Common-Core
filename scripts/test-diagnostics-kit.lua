-- Offline smoke test for addon-kits/Diagnostics-Kit: stubs the WoW and Ace APIs the kit touches, loads
-- the kit and then a sample add-on manifest after it (the TOC order), and runs every tab, the Event Log
-- filters and the panel. Run from Common-Core: lua5.1 scripts/test-diagnostics-kit.lua
local KIT = "addon-kits/Diagnostics-Kit/Diagnostics/Diagnostics-Kit.lua"

local failures, checks = 0, 0
local function check(ok, label)
	checks = checks + 1
	if not ok then
		failures = failures + 1
		print("FAIL: " .. label)
	end
end
local function has(text, part)
	return type(text) == "string" and text:find(part, 1, true) ~= nil
end

--------------------------------------------------------------------------------
-- WoW and Ace stubs
--------------------------------------------------------------------------------

local timers = {}
C_Timer = {
	After = function(_, fn)
		timers[#timers + 1] = fn
	end,
}
local function drain()
	local guard = 0
	while #timers > 0 do
		guard = guard + 1
		assert(guard < 10000, "timers never settled")
		table.remove(timers, 1)()
	end
end

local now = 100
function GetTime()
	now = now + 0.001
	return now
end
function GetBuildInfo()
	return "1.15.8", "65000", "Jan 1 2026", 11508
end
function GetLocale()
	return "enUS"
end
local cvars = { taintLog = "0", textLocale = "enUS", audioLocale = "enUS" }
function GetCVar(name)
	return cvars[name]
end
function SetCVar(name, value)
	cvars[name] = tostring(value)
end
local VALID_EVENTS = { PLAYER_LOGIN = true, BAG_UPDATE_DELAYED = true, UI_ERROR_MESSAGE = true, UNIT_AURA = true }
WorldFrame = {}
function CreateFrame()
	return {
		RegisterEvent = function(_, event)
			if not VALID_EVENTS[event] then
				error("unknown event " .. event)
			end
		end,
		UnregisterEvent = function() end,
	}
end
C_EventUtils = {
	IsEventValid = function(event)
		return VALID_EVENTS[event] == true
	end,
}
C_AddOns = {
	GetNumAddOns = function()
		return 2
	end,
	GetAddOnInfo = function(index)
		return index == 1 and "TestAddon" or "OtherAddon", nil, nil, index == 1
	end,
	GetAddOnMetadata = function(index)
		return index == 1 and "1.0.0" or nil
	end,
}
local ITEMS = { [6948] = "Hearthstone" }
C_Item = {
	GetItemInfo = function(id)
		return ITEMS[id]
	end,
	DoesItemExistByID = function(id)
		return ITEMS[id] ~= nil
	end,
	RequestLoadItemDataByID = function() end,
}
C_Spell = {}
C_QuestLog = {}
C_Map = {}
C_TooltipInfo = {
	GetItemByID = function(id)
		return ITEMS[id] and { lines = { { leftText = "|cffffffff" .. ITEMS[id] .. "|r", rightText = "Soulbound" } } }
	end,
	GetSpellByID = function()
		return nil
	end,
}

local notified, optionsTables = 0, {}
local registry = {
	NotifyChange = function()
		notified = notified + 1
	end,
	GetOptionsTable = function(_, appName)
		return optionsTables[appName]
	end,
	ValidateOptionsTable = function(_, options, appName)
		if options.broken then
			error("AceConfigRegistry-3.0:ValidateOptionsTable(): " .. appName .. ".select: missing values", 0)
		end
	end,
}
LibStub = setmetatable({ minors = { ["AceConfigRegistry-3.0"] = 21 } }, {
	__call = function(_, name)
		assert(name == "AceConfigRegistry-3.0", "unexpected library " .. tostring(name))
		return registry
	end,
})
function LibStub:IterateLibraries()
	return pairs({ ["AceConfigRegistry-3.0"] = true })
end

TestAddonDB = {
	profiles = {
		Default = { enabled = true, list = { [6948] = true }, note = "|cffff0000red|r" },
		bags = { scale = 7, bags = { Carol = { 4 } } }, -- A profile named like a summarized key
	},
	global = { bags = { Alice = { 1, 2 }, Bob = { 3 } } },
}

--------------------------------------------------------------------------------
-- The add-on: its globals, then the kit, then its manifest (the TOC order)
--------------------------------------------------------------------------------

local ns = {
	Version = "1.2.3",
	FLAVOR = "Classic",
	DATA_FOLDER = "Classic",
	SAVED_VARIABLES_NAME = "TestAddonDB",
	EVENT_NAMES = { "PLAYER_LOGIN", "BAG_UPDATE_DELAYED", "UI_ERROR_MESSAGE", "UNIT_AURA", "CHAT_MSG_WHISPER" },
	L = { ADDON_TITLE = "Test Add-on", HELLO = "Hello" },
	OPTIONS_REGISTRY = { General = "TestAddon", Diagnostics = "TestAddon_Diagnostics" },
	OPTIONS_ROW_WIDTH = 3.4,
	GetColor = function(key)
		return "|c" .. key .. "|"
	end,
}
local validatingSeen
optionsTables.TestAddon = function()
	validatingSeen = ns.validatingOptions
	return { broken = ns.brokenOptions }
end

assert(loadfile(KIT))("TestAddon", ns)

check(ns.DiagnosticsStrings.TAB == "Diagnostic Tools", "strings load")
check(ns.diagnostics.enabled == false, "starts off")
check(ns.DIAGNOSTIC_SECTIONS == nil, "nothing is built at load")

-- Diagnostics/Manifests.lua
local resetCalls = 0
ns.DIAGNOSTIC_REPORTS_OWN = {
	settings = {
		{
			id = "context",
			title = "Test Context",
			description = "Every switch.",
			build = function()
				return ns.GetDiagnosticClientHeader() .. "\n\nenabled: true"
			end,
		},
		{
			id = "broken",
			title = "Broken Probe",
			description = "Throws.",
			build = function()
				error("probe exploded", 0)
			end,
		},
	},
	code = {
		{
			id = "health",
			title = "Code Health",
			description = "Own check.",
			build = function()
				return "[PASS] one\n[FAIL] two"
			end,
			count = { "FAIL", "all pass", "%d failed" },
		},
		{
			id = "lookup",
			title = "Item Lookup",
			description = "Looks up a typed item.",
			input = { field = "lookupItem", description = "An item link or ID." },
			build = function(value)
				return "looked up: " .. tostring(value)
			end,
		},
	},
	localization = {
		{
			id = "messagesWhispers",
			title = "Message Length: Whispers",
			description = "Builds every whisper.",
			build = function()
				return "[OK] SHORT: 10 bytes\n    " .. ns.DiagnosticShownText("a|b\nc") .. "\n[OVER] LONG: 300 bytes"
			end,
			count = { "OVER", ns.DiagnosticsStrings.MESSAGES_ALL_FIT, ns.DiagnosticsStrings.MESSAGES_SOME_OVER },
		},
	},
}
ns.DIAGNOSTIC_API_CHECKS = {
	{
		"C_Item.GetItemInfo",
		function()
			return type(C_Item.GetItemInfo) == "function"
		end,
	},
	{
		"C_Missing.Function",
		function()
			return C_Missing ~= nil -- luacheck: ignore 113
		end,
	},
	{
		"C_Detail.Found",
		function()
			return true, "found 3"
		end,
	},
	{
		"C_Throws.Call",
		function()
			error("call exploded", 0)
		end,
	},
}
ns.DIAGNOSTIC_NAME_LOOKUPS = {
	{
		constant = "YES",
		kind = "uiLabel",
		id = "YES",
		lookup = function()
			return "Yes"
		end,
	},
	{
		constant = "GONE",
		kind = "uiLabel",
		id = "GONE",
		lookup = function()
			return nil
		end,
	},
}
ns.DIAGNOSTIC_SAVED_SUMMARIES = { bags = "characters" }
ns.DIAGNOSTIC_LIVE_TOOLS = {
	{
		build = function(order, ui)
			return ui.Box("Own Watch", order, { descIntro = ui.HelpDesc("Watches.", 1) })
		end,
		reset = function()
			resetCalls = resetCalls + 1
		end,
	},
}

--------------------------------------------------------------------------------
-- Tabs
--------------------------------------------------------------------------------

local function keys(section)
	return table.concat(section.reports, ",")
end
local sections = ns:GetDiagnosticSections()
check(#sections == 3, "no data files, no Data tab")
check(keys(ns:GetDiagnosticSection("settings")) == "context,broken,saved,addons", "Settings order")
check(keys(ns:GetDiagnosticSection("code")) == "events,api,optionsTables,health,lookup,libs", "Code order")
check(keys(ns:GetDiagnosticSection("localization")) == "locale,names,messagesWhispers", "Localization order")

local function run(key)
	ns:RunDiagnosticSection(key)
	drain()
	return ns.diagnostics.outputs[key]
end

local header = ns.GetDiagnosticClientHeader()
check(
	header
		== "Test Add-on 1.2.3 // Client 1.15.8 // Build 65000 // TOC 11508 // Locale enUS // Flavor Classic // Data Classic",
	"Report Header"
)

local settings = run("settings")
local _, headers = settings:gsub("Test Add%-on 1%.2%.3 // Client", "")
check(headers == 1, "the box prints the header once")
check(has(settings, "---- Test Context ----\nenabled: true"), "own probe block, its header stripped")
check(has(settings, "---- Broken Probe ----\nERROR: probe exploded"), "a throwing report is written as an error")
check(has(settings, "---- Saved Variables ----\nTestAddonDB = {"), "Saved Variables runs after the throw")
check(has(settings, "[6948] = true") or has(settings, "6948 = true"), "Saved Variables prints list rows")
check(has(settings, "bags = <2 characters>") and not has(settings, "Alice"), "Saved Variables summarizes a listed key")
check(
	has(settings, "scale = 7") and has(settings, "bags = <1 characters>") and not has(settings, "Carol"),
	"a profile named like a listed key prints in full, the listed key inside it still summarized"
)
check(has(settings, "note = ||cffff0000red||r"), "Saved Variables escapes pipes")
check(has(settings, "TestAddon v1.0.0 [loadable]") and has(settings, "OtherAddon v? [disabled]"), "Other Add-ons")
check(select(2, ns:GetDiagnosticReportStatus("broken")) == ns.DiagnosticsStrings.REPORT_ERROR_NOTE, "error note")
check(ns.diagnostics.running == nil, "run finished")

ns.brokenOptions = true
ns.diagnostics.lookupItem = "19019"
local code = run("code")
check(has(code, "[FAIL] CHAT_MSG_WHISPER (IsEventValid: INVALID)"), "Event Registration flags a bad event")
check(select(2, ns:GetDiagnosticReportStatus("events")) == "1 failed to register", "events note")
check(not has(code, "listening now"), "no ns.IsListeningFor, no listening state")
ns.IsListeningFor = function(event)
	return event == "PLAYER_LOGIN"
end
local events = ns:RunEventChecks()
check(has(events, "[PASS] PLAYER_LOGIN (IsEventValid: valid), listening now: yes"), "a held event says yes")
check(has(events, "[PASS] UNIT_AURA (IsEventValid: valid), listening now: no"), "a released event says no")
ns.IsListeningFor = nil
check(has(code, "[PASS] C_Item.GetItemInfo") and has(code, "[FAIL] C_Missing.Function"), "API Endpoints")
check(has(code, "[PASS] C_Item.GetItemInfo\n"), "a check with no detail prints its row alone")
check(has(code, "[PASS] C_Detail.Found -- found 3"), "a check's second return follows its row")
check(has(code, "[FAIL] C_Throws.Call -- call exploded"), "a throwing check shows its error")
check(has(code, "---- Item Lookup ----\nlooked up: 19019"), "a report's input reaches build")
check(not has(code, "(Validate Data)"), "no data files, no Validate Data API rows")
check(
	has(code, "[PASS] C_AddOns.GetNumAddOns (Diagnostics)") and has(code, "[PASS] SetCVar (Diagnostics)"),
	"the kit's own API rows"
)
check(has(code, "[FAIL] TestAddon: TestAddon.select: missing values"), "Options Tables flags a bad panel")
check(has(code, "[SKIP] TestAddon_Diagnostics"), "Options Tables skips an unregistered panel")
check(select(2, ns:GetDiagnosticReportStatus("optionsTables")) == "1 failed to validate", "Options Tables note")
check(validatingSeen == true and ns.validatingOptions == nil, "Options Tables flags its build as validation only")
check(select(2, ns:GetDiagnosticReportStatus("health")) == "1 failed", "own count note")
check(has(code, "AceConfigRegistry-3.0 (minor 21)"), "Library Versions")
ns.brokenOptions = nil

local localization = run("localization")
check(has(localization, "Locale keys (ns.L): 2"), "Locale Context")
check(has(localization, "[OK] YES (uiLabel YES): Yes") and has(localization, "[NIL] GONE"), "Game Names")
check(select(2, ns:GetDiagnosticReportStatus("names")) == "1 NIL", "Game Names note")
check(has(localization, "a||b\\nc"), "ns.DiagnosticShownText escapes pipes and line breaks")
check(select(2, ns:GetDiagnosticReportStatus("messagesWhispers")) == "1 over", "Message Length note")

-- Stop keeps what finished.
ns:RunDiagnosticSection("settings")
ns:StopDiagnosticRun()
drain()
check(has(ns.diagnostics.outputs.settings, ns.DiagnosticsStrings.REPORT_STOPPED), "Stop marks the box")
check(ns:GetDiagnosticReportStatus("addons") == "stopped", "Stop marks the rest stopped")

--------------------------------------------------------------------------------
-- Data tab (a fresh load, with a data file)
--------------------------------------------------------------------------------

do
	local dataNs = {}
	for key, value in pairs(ns) do
		dataNs[key] = value
	end
	dataNs.diagnostics, dataNs.DIAGNOSTIC_SECTIONS, dataNs.DIAGNOSTIC_REPORTS = nil, nil, nil
	assert(loadfile(KIT))("TestAddon", dataNs)
	dataNs.ITEMS_TABLE = { [6948] = { 1 }, [99999] = { 2 } }
	dataNs.COUNTS = { a = 1, b = 2, c = 3 }
	dataNs.DIAGNOSTIC_DATA_SOURCES = {
		{
			label = "Items",
			sources = {
				{
					table = "ITEMS_TABLE",
					kind = "item",
					rowId = function(key)
						return key
					end,
				},
				{ table = "COUNTS", kind = "other" },
				{ table = "NEVER_BUILT", kind = "item" },
			},
		},
	}
	local data = dataNs:GetDiagnosticSection("data")
	check(data ~= nil and keys(data) == "data1", "a data file adds the Data tab")
	check(dataNs:GetDiagnosticReportTitle("data1") == "Validate Data: Classic/Items-Classic.lua", "Validate Data title")
	dataNs:RunDiagnosticSection("data")
	drain()
	local out = dataNs.diagnostics.outputs.data
	check(has(out, "OK\tITEMS_TABLE\t6948\tHearthstone"), "an item on the client is OK")
	check(has(out, "NOT ON CLIENT\tITEMS_TABLE\t99999"), "an item not on the client is flagged")
	check(has(out, "Hearthstone >> Soulbound"), "the tooltip cell, color codes stripped")
	check(has(out, "COUNTS\t3"), "an other table prints its row count")
	check(has(out, "TABLE MISSING\tNEVER_BUILT"), "a table never built is flagged")
	local note = select(2, dataNs:GetDiagnosticReportStatus("data1"))
	check(has(note, "OK") and has(note, "NOT ON CLIENT"), "Validate Data note tallies statuses")
	dataNs:RunDiagnosticSection("code")
	drain()
	local dataCode = dataNs.diagnostics.outputs.code
	check(has(dataCode, "(Validate Data)"), "data files add Validate Data API rows")
	check(has(dataCode, "C_Spell.GetSpellInfo (Validate Data)"), "item sources add the spell reader rows")
	check(not has(dataCode, "C_QuestLog.GetQuestType (Validate Data)"), "no quest source, no quest reader rows")
	check(has(dataCode, "GameTooltip.SetHyperlink (Validate Data)"), "the scan tooltip fallback has a row")
end

--------------------------------------------------------------------------------
-- Event Log
--------------------------------------------------------------------------------

ns.DIAGNOSTIC_EVENT_EXCLUDE = { BAG_UPDATE = true }
ns.DIAGNOSTIC_MESSAGE_EVENTS = {
	UI_ERROR_MESSAGE = {
		id = 1,
		correlates = function(id)
			return id == 300
		end,
	},
}
ns.DIAGNOSTIC_GATED_EVENTS = {
	CHAT_MSG_ADDON = {
		reason = "another add-on's message",
		acts = function(prefix)
			return prefix == "MINE"
		end,
	},
	UNIT_AURA = {
		reason = "no aura we watch",
		decode = function(unit)
			if unit == "player" then
				return { n = 2, "decoded", unit }
			end
			return nil
		end,
	},
}

ns:StartEventLog()
for _ = 1, 50 do
	ns:LogEvent("UI_ERROR_MESSAGE", 56, "Ability is not ready yet.")
end
ns:LogEvent("UI_ERROR_MESSAGE", 300, "A more powerful spell is already active.")
ns:LogEvent("UI_ERROR_MESSAGE", "no id here")
ns:LogEvent("BAG_UPDATE", 1)
ns:LogEvent("CHAT_MSG_ADDON", "MINE", "hello")
ns:LogEvent("CHAT_MSG_ADDON", "THEIRS", "hello")
ns:LogEvent("UNIT_AURA", "player")
ns:LogEvent("UNIT_AURA", "nameplate1")
ns:LogEvent("PLAYER_LOGIN", "a|b", {}, nil)
ns:StopEventLog()
-- The dispatcher's one guarded call
if ns.diagnostics.logging then
	ns:LogEvent("PLAYER_LOGIN", "after stop")
end
ns:LogEventNow("PLAYER_LOGIN", "after stop")
local log = ns:BuildEventLogReport()

check(has(log, "UI_ERROR_MESSAGE(56, Ability is not ready yet.) x50"), "spam collapses to one counted row")
check(has(log, "UI_ERROR_MESSAGE(300, A more powerful spell is already active.)"), "a correlated id logs in full")
check(has(log, "UI_ERROR_MESSAGE(no id here)"), "a firing with no id logs verbatim")
check(not has(log, "BAG_UPDATE("), "an excluded event never logs")
check(has(log, "CHAT_MSG_ADDON(MINE, hello)"), "a gated firing the handler acts on logs")
check(has(log, "CHAT_MSG_ADDON(another add-on's message) x1"), "a gated firing it ignores counts under its reason")
check(has(log, "UNIT_AURA(decoded, player)"), "a decoded firing logs decoded")
check(has(log, "UNIT_AURA(no aura we watch) x1"), "an undecoded firing counts")
check(has(log, "PLAYER_LOGIN(a||b, table"), "arguments snapshot to text, pipes escaped")
check(not has(log, "after stop"), "Stop halts capture")

--------------------------------------------------------------------------------
-- Panel and the enable gate
--------------------------------------------------------------------------------

ns:SetDiagnosticsEnabled(false)
local off = ns.BuildDiagnosticsOptions()
check(off.args.runTests == nil and off.args.settings == nil, "off: the tabs are left out")
check(off.args.toggleEnable and off.args.descWarning, "off: the warning and toggle show")
check(resetCalls == 1, "off resets the add-on's live tools")
check(ns.diagnostics.log == nil and next(ns.diagnostics.outputs) == nil, "off clears the log and every box")
check(ns.diagnostics.lookupItem == nil, "off clears every report's input")

ns:SetDiagnosticsEnabled(true)
local on = ns.BuildDiagnosticsOptions()
local runTests = on.args.runTests.args
check(runTests.boxEventLog.order == 2 and runTests.boxLiveTool1.order == 3, "the live tool follows the Event Log")
check(runTests.boxTaint.order == 4, "the Taint Log follows the live tool")
check(runTests.boxEventLog.args.descPrivacy ~= nil, "a CHAT_MSG_* event adds the privacy hint")
check(on.args.settings and on.args.code and on.args.localization and not on.args.data, "report tabs")
check(on.args.settings.args.row1 and on.args.settings.args.row4 and not on.args.settings.args.row5, "a row per report")
local lookupRow = on.args.code.args.row5.args
check(lookupRow.cell2.type == "input" and lookupRow.cell3.type == "execute", "an input sits between label and Run")
lookupRow.cell2.set(nil, "  12345  ")
check(ns.diagnostics.lookupItem == "12345" and lookupRow.cell2.get() == "12345", "the input keeps its trimmed value")
lookupRow.cell2.set(nil, "   ")
check(ns.diagnostics.lookupItem == nil, "an empty input stores nil")

ns:SetTaintLog(true)
check(ns:GetTaintLogState() == 2, "Taint Log on is verbose")
ns:SetTaintLog(false)
check(ns:GetTaintLogState() == 0, "Taint Log off")
check(notified > 0, "the panel repaints through the add-on's registry")

print(string.format("%d checks, %d failures", checks, failures))
os.exit(failures == 0 and 0 or 1)
