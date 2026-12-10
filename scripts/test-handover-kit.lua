-- Offline smoke test for addon-kits/Handover-Kit: stubs the WoW APIs the kit touches (add-on state,
-- frames and their events, C_Timer, StaticPopups, ReloadUI), then plays logins through both sides and
-- checks what is copied, applied, disabled and shown.
-- Run from Common-Core: lua5.1 scripts/test-handover-kit.lua

local say = print
local KIT = arg[1] or "addon-kits/Handover-Kit/Features/Handover-Kit.lua"

local failures = 0
local function check(condition, label)
	if not condition then
		failures = failures + 1
		say("FAIL: " .. label)
	end
end

-- The game: which add-ons are loaded, what was disabled, frames, timers, popups.
local loaded, disabled, frames, timers, shown = {}, {}, {}, {}, {}
local reloads, mac, loggedIn = 0, false, false
local character, realm = "Main", "Realm"

C_AddOns = {
	IsAddOnLoaded = function(folder)
		return loaded[folder] or false
	end,
	DisableAddOn = function(...)
		disabled[#disabled + 1] = { count = select("#", ...), folder = (...) }
	end,
}
C_Timer = {
	After = function(_, fn)
		timers[#timers + 1] = fn
	end,
}
local function RunTimers()
	while #timers > 0 do
		table.remove(timers, 1)()
	end
end
-- Frames, font strings, edit boxes and buttons: one stand-in that records what the kit sets.
local named = {}
local NO_OPS = {
	"SetWidth",
	"SetSize",
	"SetFrameStrata",
	"SetToplevel",
	"EnableMouse",
	"SetBackdrop",
	"SetAutoFocus",
	"SetFocus",
}
local function Widget(name)
	local widget = { events = {}, scripts = {}, highlights = 0, name = name }
	for _, method in ipairs(NO_OPS) do
		widget[method] = function() end
	end
	function widget:RegisterEvent(event)
		self.events[event] = true
	end
	function widget:UnregisterEvent(event)
		self.events[event] = nil
	end
	function widget:SetScript(script, fn)
		self.scripts[script] = fn
	end
	function widget:SetPoint(point, relativeTo, relativePoint, x, y)
		self.point = { point = point, relativeTo = relativeTo, relativePoint = relativePoint, x = x, y = y }
	end
	function widget:SetText(text)
		self.text = text
	end
	function widget:GetText()
		return self.text
	end
	function widget:HighlightText()
		self.highlights = self.highlights + 1
	end
	function widget:GetName()
		return self.name
	end
	function widget:GetHeight()
		return self.height or 12
	end
	function widget:SetHeight(height)
		self.height = height
	end
	function widget:Show()
		self.visible = true
		if self.name then
			shown[#shown + 1] = self.name
		end
	end
	function widget:Hide()
		self.visible = false
	end
	function widget:CreateFontString()
		return Widget()
	end
	return widget
end
function CreateFrame(_, name)
	local frame = Widget(name)
	frames[#frames + 1] = frame
	if name then
		named[name] = frame
	end
	return frame
end
UIParent = Widget()
UISpecialFrames = {}
local function Fire(event)
	for _, frame in ipairs(frames) do
		if frame.events[event] and frame.scripts.OnEvent then
			frame.scripts.OnEvent(frame, event)
		end
	end
	RunTimers()
end
StaticPopupDialogs = {}
function StaticPopup_Show(name)
	shown[#shown + 1] = name
end
function ReloadUI()
	reloads = reloads + 1
end
function IsMacClient()
	return mac
end
function IsLoggedIn()
	return loggedIn
end
function UnitName()
	return character
end
function GetRealmName()
	return realm
end

-- A login: fresh frames, timers and popups, then the kit loaded into a fresh namespace.
local function Login(addonName, L)
	frames, timers, shown, disabled = {}, {}, {}, {}
	loggedIn = false
	local ns = { L = L }
	assert(loadfile(KIT))(addonName, ns)
	return ns.HandoverKit
end

-- A stand-in for the add-on's AceDB: one global table across logins, a profile per character.
local savedGlobal = {}
local function OpenDatabase(profile)
	return {
		global = savedGlobal,
		keys = { char = character .. " - " .. realm },
		GetCurrentProfile = function()
			return profile
		end,
	}
end

local OLD_DEFAULTS = {
	global = { notify = true, ignore = {} },
	profile = { speedy = true, sound = "Coin" },
}
local accountCalls, profileCalls = {}, {}
local function TakeOver(kit, profile)
	kit.TakeOver({
		folder = "Open-Sesame",
		title = "Open Sesame",
		savedVariables = "OpenSesameDB",
		db = OpenDatabase(profile),
		defaults = OLD_DEFAULTS,
		applyAccount = function(data, oldProfileName)
			accountCalls[#accountCalls + 1] = { data = data, name = oldProfileName }
		end,
		applyProfile = function(data, oldProfileName)
			profileCalls[#profileCalls + 1] = { data = data, name = oldProfileName }
		end,
	})
end

local NEW_L = { ADDON_TITLE = "GogoLoot" }

--------------------------------------------------------------------------------
-- New Add-on Side
--------------------------------------------------------------------------------

-- 1. Nothing to take over: the old add-on was never on here.
local kit = Login("GogoLoot", NEW_L)
TakeOver(kit, "Main - Realm")
Fire("PLAYER_LOGIN")
Fire("PLAYER_ENTERING_WORLD")
check(savedGlobal.handover["Open-Sesame"].copy == nil, "no copy without the old table")
check(#accountCalls == 0 and #profileCalls == 0, "nothing applied without a copy")
check(#disabled == 0 and #shown == 0, "nothing disabled or shown when the old add-on isn't loaded")

-- 2. First login with both: copied, applied, disabled, popup A after the world loads.
OpenSesameDB = {
	profileKeys = { ["Main - Realm"] = "Main - Realm" },
	profiles = { ["Main - Realm"] = { speedy = false } },
	global = { ignore = { 1234 } },
}
loaded["Open-Sesame"] = true
kit = Login("GogoLoot", NEW_L)
TakeOver(kit, "Main - Realm")
local record = savedGlobal.handover["Open-Sesame"]
check(type(record.copy) == "table" and record.copy ~= OpenSesameDB, "the whole old table is copied")
OpenSesameDB.profiles["Main - Realm"].speedy = "changed"
check(record.copy.profiles["Main - Realm"].speedy == false, "the copy is deep")
check(record.copy.global.notify == nil, "the stored copy keeps the old table as saved")
check(#accountCalls == 1 and accountCalls[1].name == "Main - Realm", "applyAccount runs once, with the profileKeys entry")
check(accountCalls[1].data.global.notify == true, "a stripped account key is filled with the old default")
check(accountCalls[1].data.global.ignore[1] == 1234, "an old account value wins over its default")
check(#profileCalls == 1 and profileCalls[1].name == "Main - Realm", "applyProfile gets the profileKeys entry")
local oldProfile = profileCalls[1].data.profiles["Main - Realm"]
check(oldProfile.speedy == false, "an old profile value wins over its default")
check(oldProfile.sound == "Coin", "a stripped profile key is filled with the old default")
check(#disabled == 1 and disabled[1].folder == "Open-Sesame", "the old add-on is disabled")
check(disabled[1].count == 1, "disabled with no character argument")
check(#shown == 0, "no popup before the world loads")
Fire("PLAYER_LOGIN")
check(#shown == 0, "no popup at PLAYER_LOGIN")
Fire("PLAYER_ENTERING_WORLD")
check(#shown == 1 and shown[1] == "GOGO_HANDOVER_A_GogoLoot", "popup A after PLAYER_ENTERING_WORLD")
local popup = StaticPopupDialogs[shown[1]]
check(
	popup.text
		== "Open Sesame is now a part of GogoLoot. All your settings migrated over, and Open Sesame has been disabled."
			.. "\n\nReload now to finish?",
	"popup A's text"
)
check(popup.button1 == "Reload Now" and popup.button2 == "Later", "popup A's buttons")
popup.OnAccept()
check(reloads == 1, "Reload Now reloads")
Fire("PLAYER_ENTERING_WORLD")
check(#shown == 1, "the popup shows after the first loading screen only")

-- 3. Next login: the old add-on is off, its table isn't loaded. Nothing to do.
loaded["Open-Sesame"] = false
OpenSesameDB = nil
kit = Login("GogoLoot", NEW_L)
TakeOver(kit, "Main - Realm")
Fire("PLAYER_ENTERING_WORLD")
check(#accountCalls == 1 and #profileCalls == 1, "nothing applies twice")
check(#disabled == 0 and #shown == 0, "silent once the old add-on is off")

-- 4. An alt's first login: its own profile, from the copy, the old add-on long gone.
character = "Alt"
kit = Login("GogoLoot", NEW_L)
TakeOver(kit, "Alt - Realm")
check(#accountCalls == 1, "the account applies once, not per character")
check(#profileCalls == 2 and profileCalls[2].name == "Default", "no profileKeys entry reads Default")
check(profileCalls[2].data.profiles.Default.speedy == true, "a profile the old table lacks gets the old defaults")

-- 5. Turned back on: disabled again, popup B, no second copy.
OpenSesameDB = { profiles = { ["Main - Realm"] = { speedy = "newer" } } }
loaded["Open-Sesame"] = true
local copyBefore = record.copy
kit = Login("GogoLoot", NEW_L)
TakeOver(kit, "Alt - Realm")
Fire("PLAYER_ENTERING_WORLD")
check(record.copy == copyBefore, "the copy is never replaced")
check(#accountCalls == 1 and #profileCalls == 2, "turning it back on applies nothing")
check(#disabled == 1 and disabled[1].count == 1, "disabled again")
check(#shown == 1 and shown[1] == "GOGO_HANDOVER_B_GogoLoot", "popup B")
check(
	StaticPopupDialogs[shown[1]].text
		== "Open Sesame is now a part of GogoLoot, so it has been disabled again.\n\nReload now to finish?",
	"popup B's text"
)

-- 6. An unnamed login: db.keys.char is the client's placeholder; charKey names the real profile key.
loaded["Open-Sesame"] = false
OpenSesameDB = nil
savedGlobal.handover["Open-Sesame"] = {
	copy = { profileKeys = { ["Main - Realm"] = "Shared" }, profiles = { Shared = { speedy = false } } },
	account = true,
}
character = "Unknown"
profileCalls = {}
kit = Login("GogoLoot", NEW_L)
kit.TakeOver({
	folder = "Open-Sesame",
	title = "Open Sesame",
	savedVariables = "OpenSesameDB",
	db = OpenDatabase("Main - Realm"),
	defaults = OLD_DEFAULTS,
	charKey = "Main - Realm",
	applyProfile = function(data, oldProfileName)
		profileCalls[#profileCalls + 1] = { data = data, name = oldProfileName }
	end,
})
check(#profileCalls == 1 and profileCalls[1].name == "Shared", "charKey reads the real profileKeys entry")
check(profileCalls[1].data.profiles.Shared.speedy == false, "charKey's old profile value reaches applyProfile")
character = "Main"

--------------------------------------------------------------------------------
-- Old Add-on Side
--------------------------------------------------------------------------------

local OLD_L = { ADDON_TITLE = "Open Sesame" }
local LINK = "https://www.curseforge.com/wow/addons/gogoloot"
local function PointTo(oldKit)
	oldKit.PointTo({ folder = "GogoLoot", title = "GogoLoot", url = LINK })
end

-- 6. The new add-on isn't installed: popup C at PLAYER_LOGIN, every login.
character = "Main"
loaded["GogoLoot"] = false
for login = 1, 2 do
	kit = Login("Open-Sesame", OLD_L)
	PointTo(kit)
	check(#shown == 0, "no popup before PLAYER_LOGIN")
	Fire("PLAYER_LOGIN")
	check(#shown == 1 and shown[1] == "GOGO_HANDOVER_C_Open-Sesame", "popup C, login " .. login)
end
local link = named["GOGO_HANDOVER_C_Open-Sesame"]
check(link.visible, "popup C is up")
check(
	link.message.text == "Open Sesame is now a part of GogoLoot. Install GogoLoot to keep getting updates.",
	"popup C's message"
)
check(link.hint.text == "Press Ctrl+C to copy the link.", "popup C's hint")
check(link.okay.text == "Okay", "popup C's one button")
check(UISpecialFrames[#UISpecialFrames] == "GOGO_HANDOVER_C_Open-Sesame", "Escape closes popup C")

-- Top to bottom: the message, the link, the hint, Okay.
check(link.message.point.relativeTo == link and link.message.point.point == "TOP", "the message opens popup C")
check(
	link.box.point.relativeTo == link.message and link.box.point.relativePoint == "BOTTOM",
	"the link under the message"
)
check(link.hint.point.relativeTo == link.box and link.hint.point.relativePoint == "BOTTOM", "the hint under the link")
check(link.okay.point.relativeTo == link.hint and link.okay.point.relativePoint == "BOTTOM", "Okay under the hint")
check(link.height == 16 + 12 + 8 + 32 + 8 + 12 + 12 + 21 + 16, "popup C is as tall as its lines")

-- The box: holds the link, selected; can't be changed; re-selects.
local box = link.box
check(box.text == LINK and box.highlights == 1, "the box holds the link, selected")
box.text = "typed over"
box.scripts.OnTextChanged(box)
check(box.text == LINK and box.highlights == 2, "the box puts the link back and re-selects")
box.scripts.OnEscapePressed(box)
check(not link.visible, "Escape in the box closes popup C")
link:Show()
link.okay.scripts.OnClick(link.okay)
check(not link.visible, "Okay closes popup C")

-- 7. On a Mac, the hint names Cmd+C.
mac = true
kit = Login("Open-Sesame", OLD_L)
PointTo(kit)
Fire("PLAYER_LOGIN")
check(named[shown[1]].hint.text == "Press Cmd+C to copy the link.", "Cmd+C on a Mac")
mac = false

-- 8. Called after PLAYER_LOGIN has passed: still shown, on the next frame.
kit = Login("Open-Sesame", OLD_L)
loggedIn = true
PointTo(kit)
RunTimers()
check(#shown == 1, "a late call still shows popup C")

-- 9. The new add-on is loaded: the old one stays silent.
loaded["GogoLoot"] = true
kit = Login("Open-Sesame", OLD_L)
PointTo(kit)
Fire("PLAYER_LOGIN")
check(#shown == 0, "silent while the new add-on is loaded")
loaded["GogoLoot"] = false

--------------------------------------------------------------------------------
-- Text
--------------------------------------------------------------------------------

-- 10. A translation puts the names in its own order.
kit = Login("Open-Sesame", {
	ADDON_TITLE = "100% Open",
	HANDOVER_INSTALL = "Installiere {new}: {old} gehört jetzt dazu.",
	HANDOVER_OKAY = "Okay!",
})
PointTo(kit)
Fire("PLAYER_LOGIN")
link = named[shown[1]]
check(link.message.text == "Installiere GogoLoot: 100% Open gehört jetzt dazu.", "translated, names reordered")
check(link.okay.text == "Okay!", "a translated button")
check(link.hint.text == "Press Ctrl+C to copy the link.", "an untranslated key reads English")

-- 11. Without a title of its own, the kit names the add-on by its folder.
kit = Login(
	"Open-Sesame",
	setmetatable({}, {
		__index = function(_, key)
			return key
		end,
	})
)
PointTo(kit)
Fire("PLAYER_LOGIN")
check(
	named[shown[1]].message.text:find("Open-Sesame is now a part of GogoLoot.", 1, true),
	"AceLocale's echoed key falls back to English and the folder"
)

-- 12. StaticPopup_Show formats A's and B's text, so a % in a title reaches it doubled.
loaded["Open-Sesame"] = true
kit = Login("GogoLoot", NEW_L)
kit.TakeOver({
	folder = "Open-Sesame",
	title = "100% Open",
	savedVariables = "OpenSesameDB",
	db = OpenDatabase("Main - Realm"),
})
Fire("PLAYER_ENTERING_WORLD")
check(StaticPopupDialogs[shown[1]].text:find("100%% Open is now", 1, true), "a % in a title is doubled for A and B")

if failures > 0 then
	say(failures .. " failed")
	os.exit(1)
end
say("Handover-Kit: all checks passed")
