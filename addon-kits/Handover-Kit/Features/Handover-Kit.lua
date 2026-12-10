local ADDON_NAME, ns = ...

-- luacheck: read globals C_AddOns C_Timer CreateFrame DisableAddOn GetRealmName IsAddOnLoaded IsLoggedIn
-- luacheck: read globals IsMacClient ReloadUI StaticPopup_Show UnitName
-- luacheck: globals StaticPopupDialogs

--[[
    Handover-Kit: a retired add-on handed over to the add-on that carries its
    features now. Both sides use it: the new add-on takes the old one over, and
    the old add-on's final release points players to the new one.

    Copied unchanged from Common-Core's addon-kits/Handover-Kit/ into
    Features/Handover-Kit.lua, after the other kits in the TOC, and checked
    byte for byte by CI. Never edit a copy: change Common-Core's and
    sync it (Common-Core/scripts/sync-addon-kits.sh).

    The kit knows nothing about the add-on. It reads only ns.L (ADDON_TITLE and
    the HANDOVER_ keys below, each with an English fallback), and is handed the
    rest. It never expires: a player can install the old add-on years from now,
    so neither side carries a removal date or a MIGRATION tag.

    New add-on side, called on the line after AceDB:New:

      Kit.TakeOver({
          folder = "Open-Sesame",          the old add-on's folder
          title = "Open Sesame",           the old add-on's title, in the popups
          savedVariables = "OpenSesameDB", the old add-on's SavedVariables global
          db = ns.db,                      this add-on's AceDB
          defaults = { ... },              optional: the old add-on's AceDB defaults
          applyAccount = function(data) end,
          applyProfile = function(data, oldProfileName) end,
      })

      - While the old table is loaded and global.handover[folder] holds no
        copy yet, the whole table is deep-copied there. That copy is the
        migration source from then on, even once the old add-on is deleted.
      - applyAccount runs once per account and applyProfile once per profile,
        each marked done in global.handover[folder]. Both get the copy, with
        every key AceDB stripped on save filled from defaults (the old
        add-on's, never this one's), and write old values over this add-on's
        own: old values win, once. oldProfileName is the copy's profileKeys
        entry for this character, else "Default".
      - While the old add-on is loaded, it is disabled for every character.
        After the first PLAYER_ENTERING_WORLD, following the welcome line,
        popup A shows in the session that made the copy, popup B otherwise.

    Old add-on side, in its final release, which keeps its SavedVariables line
    and its features:

      Kit.PointTo({
          folder = "GogoLoot",             the new add-on's folder
          title = "GogoLoot",              the new add-on's title
          url = "https://www.curseforge.com/wow/addons/gogoloot",
      })

      At PLAYER_LOGIN, while the new add-on isn't loaded, popup C shows, every
      login. While it is loaded, the old add-on stays silent.

    The new add-on lists the old folder in ## OptionalDeps, so the old table is
    loaded before this add-on opens its own.

    Strings, in every locale of both add-ons ({old} and {new} are the titles,
    {keys} is Ctrl+C or Cmd+C):

      HANDOVER_TAKEN_OVER      A: "{old} is now a part of {new}. All your settings migrated over, and {old}
                                  has been disabled."
      HANDOVER_DISABLED_AGAIN  B: "{old} is now a part of {new}, so it has been disabled again."
      HANDOVER_RELOAD          A, B: "Reload now to finish?"
      HANDOVER_RELOAD_NOW      A, B: "Reload Now"
      HANDOVER_LATER           A, B: "Later"
      HANDOVER_INSTALL         C: "{old} is now a part of {new}. Install {new} to keep getting updates."
      HANDOVER_COPY_HINT       C: "Press {keys} to copy the link."
      HANDOVER_OKAY            C: "Okay"
]]

local Kit = {}
ns.HandoverKit = Kit

local POPUP_PREFIX = "GOGO_HANDOVER_"

local ENGLISH = {
	HANDOVER_TAKEN_OVER = "{old} is now a part of {new}. All your settings migrated over, and {old} has been disabled.",
	HANDOVER_DISABLED_AGAIN = "{old} is now a part of {new}, so it has been disabled again.",
	HANDOVER_RELOAD = "Reload now to finish?",
	HANDOVER_RELOAD_NOW = "Reload Now",
	HANDOVER_LATER = "Later",
	HANDOVER_INSTALL = "{old} is now a part of {new}. Install {new} to keep getting updates.",
	HANDOVER_COPY_HINT = "Press {keys} to copy the link.",
	HANDOVER_OKAY = "Okay",
}

--------------------------------------------------------------------------------
-- Text
--------------------------------------------------------------------------------

--[[
    A locale string, else the kit's English. Read raw: AceLocale answers a
    missing key with the key's own name.
]]
local function Text(key)
	local value = type(ns.L) == "table" and rawget(ns.L, key)
	if type(value) == "string" and value ~= "" and value ~= key then
		return value
	end
	return ENGLISH[key] or key
end

local function OwnTitle()
	local value = type(ns.L) == "table" and rawget(ns.L, "ADDON_TITLE")
	if type(value) == "string" and value ~= "" and value ~= "ADDON_TITLE" then
		return value
	end
	return ADDON_NAME
end

-- {word} placeholders filled, so a translation can put the names in any order.
local function Fill(text, tokens)
	return (text:gsub("{(%a+)}", function(word)
		return tokens[word]
	end))
end

-- StaticPopup_Show formats its text, so a % in a title must reach it doubled.
local function PopupSafe(text)
	return (text:gsub("%%", "%%%%"))
end

--------------------------------------------------------------------------------
-- Add-ons
--------------------------------------------------------------------------------

local function IsLoaded(folder)
	if C_AddOns and C_AddOns.IsAddOnLoaded then
		return C_AddOns.IsAddOnLoaded(folder) and true or false
	end
	return IsAddOnLoaded and IsAddOnLoaded(folder) and true or false
end

-- No character argument: disabled for every character, not just this one.
local function Disable(folder)
	if C_AddOns and C_AddOns.DisableAddOn then
		C_AddOns.DisableAddOn(folder)
	elseif DisableAddOn then
		DisableAddOn(folder)
	end
end

--[[
    The kit's own frame, for the one event each side waits on. fn runs once;
    when the event has already passed (a late call), it runs on the next frame.
]]
local function After(event, passed, fn)
	if passed then
		C_Timer.After(0, fn)
		return
	end
	local frame = CreateFrame("Frame")
	frame:RegisterEvent(event)
	frame:SetScript("OnEvent", function(self)
		self:UnregisterEvent(event)
		self:SetScript("OnEvent", nil)
		fn()
	end)
end

--------------------------------------------------------------------------------
-- Saved Data
--------------------------------------------------------------------------------

local function DeepCopy(value, seen)
	if type(value) ~= "table" then
		return value
	end
	seen = seen or {}
	if seen[value] then
		return seen[value]
	end
	local copy = {}
	seen[value] = copy
	for key, inner in pairs(value) do
		copy[DeepCopy(key, seen)] = DeepCopy(inner, seen)
	end
	return copy
end

-- Every key the target lacks, from defaults. AceDB's "*" and "**" wildcards are not keys.
local function FillDefaults(target, defaults)
	for key, value in pairs(defaults) do
		if key ~= "*" and key ~= "**" then
			if target[key] == nil then
				target[key] = DeepCopy(value)
			elseif type(target[key]) == "table" and type(value) == "table" then
				FillDefaults(target[key], value)
			end
		end
	end
end

local function CharacterKey(db)
	if db.keys and db.keys.char then
		return db.keys.char
	end
	return UnitName("player") .. " - " .. GetRealmName()
end

--[[
    The copy as the old add-on saw it: a fresh deep copy, with the old
    add-on's defaults filled in where AceDB stripped them on save. profile
    defaults fill every saved profile and the one this character used; char
    defaults every saved character and this one. The stored copy stays as
    the old table was.
]]
local function Filled(copy, defaults, oldProfileName, charKey)
	local data = DeepCopy(copy)
	if type(defaults) ~= "table" then
		return data
	end
	for scope, scopeDefaults in pairs(defaults) do
		if scope == "profile" or scope == "char" then
			local container = scope == "profile" and "profiles" or "char"
			local own = scope == "profile" and oldProfileName or charKey
			data[container] = type(data[container]) == "table" and data[container] or {}
			data[container][own] = type(data[container][own]) == "table" and data[container][own] or {}
			for _, saved in pairs(data[container]) do
				if type(saved) == "table" then
					FillDefaults(saved, scopeDefaults)
				end
			end
		else
			FillDefaults(data, { [scope] = scopeDefaults })
		end
	end
	return data
end

--------------------------------------------------------------------------------
-- Popups
--------------------------------------------------------------------------------

-- A and B: the old add-on keeps running until a reload, so a reload is offered.
local function ShowReload(which, body)
	local name = POPUP_PREFIX .. which .. "_" .. ADDON_NAME
	StaticPopupDialogs[name] = {
		text = PopupSafe(body .. "\n\n" .. Text("HANDOVER_RELOAD")),
		button1 = Text("HANDOVER_RELOAD_NOW"),
		button2 = Text("HANDOVER_LATER"),
		OnAccept = function()
			ReloadUI()
		end,
		timeout = 0,
		whileDead = true,
		hideOnEscape = true,
		preferredIndex = 3,
	}
	StaticPopup_Show(name)
end

local function EditBoxOf(dialog)
	if dialog.GetEditBox then
		return dialog:GetEditBox()
	end
	return dialog.editBox or dialog.EditBox
end

-- C: the link sits selected in a box that can't be changed, ready to copy.
local function ShowLink(body, url)
	local name = POPUP_PREFIX .. "C_" .. ADDON_NAME
	local keys = (IsMacClient and IsMacClient()) and "Cmd+C" or "Ctrl+C"
	local function Close(box)
		box:GetParent():Hide()
	end
	StaticPopupDialogs[name] = {
		text = PopupSafe(body .. "\n\n" .. Fill(Text("HANDOVER_COPY_HINT"), { keys = keys })),
		button1 = Text("HANDOVER_OKAY"),
		hasEditBox = true,
		editBoxWidth = 280,
		OnShow = function(self)
			local box = EditBoxOf(self)
			box:SetText(url)
			box:SetFocus()
			box:HighlightText()
		end,
		EditBoxOnTextChanged = function(box)
			if box:GetText() ~= url then
				box:SetText(url)
			end
			box:HighlightText()
		end,
		EditBoxOnEnterPressed = Close,
		EditBoxOnEscapePressed = Close,
		timeout = 0,
		whileDead = true,
		hideOnEscape = true,
		preferredIndex = 3,
	}
	StaticPopup_Show(name)
end

--------------------------------------------------------------------------------
-- New Add-on: Take Over
--------------------------------------------------------------------------------

function Kit.TakeOver(spec)
	local db = spec.db
	db.global.handover = type(db.global.handover) == "table" and db.global.handover or {}
	local record = type(db.global.handover[spec.folder]) == "table" and db.global.handover[spec.folder] or {}
	db.global.handover[spec.folder] = record

	local copiedNow = false
	local old = _G[spec.savedVariables]
	if record.copy == nil and type(old) == "table" then
		record.copy = DeepCopy(old)
		copiedNow = true
	end

	if type(record.copy) == "table" then
		local charKey = CharacterKey(db)
		local profileKeys = record.copy.profileKeys
		local oldProfileName = type(profileKeys) == "table" and profileKeys[charKey] or "Default"
		local profile = db:GetCurrentProfile()
		record.profiles = type(record.profiles) == "table" and record.profiles or {}
		local accountDone, profileDone = record.account, record.profiles[profile]
		if not (accountDone and profileDone) then
			local data = Filled(record.copy, spec.defaults, oldProfileName, charKey)
			if not accountDone then
				if spec.applyAccount then
					spec.applyAccount(data)
				end
				record.account = true
			end
			if not profileDone then
				if spec.applyProfile then
					spec.applyProfile(data, oldProfileName)
				end
				record.profiles[profile] = true
			end
		end
	end

	if IsLoaded(spec.folder) then
		Disable(spec.folder)
		local tokens = { old = spec.title, new = OwnTitle() }
		local which = copiedNow and "A" or "B"
		local body = Fill(Text(copiedNow and "HANDOVER_TAKEN_OVER" or "HANDOVER_DISABLED_AGAIN"), tokens)
		-- The welcome line prints as the world loads; the popup follows it.
		After("PLAYER_ENTERING_WORLD", false, function()
			C_Timer.After(0, function()
				ShowReload(which, body)
			end)
		end)
	end
end

--------------------------------------------------------------------------------
-- Old Add-on: Point To
--------------------------------------------------------------------------------

function Kit.PointTo(spec)
	After("PLAYER_LOGIN", IsLoggedIn and IsLoggedIn(), function()
		if IsLoaded(spec.folder) then
			return
		end
		local body = Fill(Text("HANDOVER_INSTALL"), { old = OwnTitle(), new = spec.title })
		ShowLink(body, spec.url)
	end)
end
