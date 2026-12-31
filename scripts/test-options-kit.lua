-- Offline smoke test for addon-kits/Options-Kit: stubs the WoW and Ace APIs the kit touches,
-- then builds every kind of piece and checks its shape. Run from Common-Core: lua5.1 scripts/test-options-kit.lua
local notified, timers, registered, added = {}, {}, {}, {}
local widgetTypes, statusTables, dialog = {}, {}, nil
-- A frame: Show, Hide and scripts tracked, any other method a no-op.
local function Frame(fields)
	local frame = fields or {}
	frame.scripts = {}
	frame.Show = function(f)
		f.shown = true
	end
	frame.Hide = function(f)
		f.shown = false
	end
	frame.IsShown = function(f)
		return f.shown
	end
	frame.SetScript = function(f, name, script)
		f.scripts[name] = script
	end
	return setmetatable(frame, {
		__index = function()
			return function() end
		end,
	})
end
local items = { [6948] = { "Hearthstone", "|cffffffff|Hitem:6948|h[Hearthstone]|h|r", icon = 134414 } }
local tooltip = {
	SetText = function(self, text)
		self.text = text
	end,
	GetOwner = function(self)
		return self.owner
	end,
}
function hooksecurefunc(object, method, hook)
	local original = object[method]
	object[method] = function(...)
		original(...)
		hook(...)
	end
end
function LibStub(name)
	if name == "AceConfigRegistry-3.0" then
		return {
			NotifyChange = function(_, n)
				notified[#notified + 1] = n
			end,
			RegisterOptionsTable = function(_, n, b)
				registered[n] = b
			end,
		}
	elseif name == "AceConfigDialog-3.0" then
		dialog = {
			AddToBlizOptions = function(_, n, d, p)
				added[#added + 1] = { n, d, p }
				return {
					IsVisible = function()
						return false
					end,
					HookScript = function() end,
				},
					#added
			end,
			tooltip = tooltip,
			GetStatusTable = function(_, n)
				statusTables[n] = statusTables[n] or {}
				return statusTables[n]
			end,
			FeedGroup = function() end,
		}
		return dialog
	else
		return {
			RegisterWidgetType = function(_, n, constructor)
				widgetTypes[n] = constructor
			end,
			WidgetRegistry = {
				-- AceGUI's EditBox: a box and its OKAY button.
				EditBox = function()
					local editbox = Frame({
						SetJustifyH = function(e, justify)
							e.justify = justify
						end,
						SetTextInsets = function(e, ...)
							e.insets = { ... }
						end,
						GetScript = function(e, n)
							return function()
								e.ran = n
							end
						end,
					})
					return { editbox = editbox, button = Frame() }
				end,
			},
			RegisterAsWidget = function(_, w)
				return w
			end,
		}
	end
end
C_Item = {
	GetItemInfo = function(id)
		local i = items[id]
		if i then
			return i[1], i[2], nil, nil, nil, nil, nil, nil, nil, i.icon
		end
	end,
	RequestLoadItemDataByID = function() end,
	DoesItemExistByID = function(id)
		return id ~= 99999
	end,
}
C_Timer = {
	After = function(_, f)
		timers[#timers + 1] = f
	end,
}
C_Container = {
	GetContainerNumSlots = function(bag)
		return bag == 0 and 1 or 0
	end,
	GetContainerItemInfo = function()
		return { itemID = 6948 }
	end,
}
NUM_BAG_SLOTS = 4
CreateFrame = function()
	return Frame({
		CreateFontString = function()
			return {
				SetText = function(s, t)
					s.t = t
				end,
				GetStringWidth = function(s)
					return #s.t * 6
				end,
			}
		end,
	})
end
UnitClass = function()
	return "Druid", "DRUID"
end
GetUnitName = function()
	return "Aero"
end
RAID_CLASS_COLORS = { DRUID = { colorStr = "ffff7c0a" } }
InCombatLockdown = function()
	return false
end

local ns = {
	PALETTE = { TITLE = "FFD100", HELP = "CCCCCC", TEXT = "FFFFFF", MUTED = "808080", OFF = "CC3333" },
	L = setmetatable({ ADDON_TITLE = "Test Add-on" }, {
		__index = function(_, k)
			return k
		end,
	}),
	OPTIONS_REGISTRY = { General = "T", Feature = "T_Feature", Sub = "T_Sub" },
	db = { profile = { dispense = { party = false }, farm = true }, global = { cge = false } },
}
ns.FEATURES = {
	{
		store = "profile",
		setting = "farm",
		name = "FARM",
		caption = "ENABLE_FARM",
		desc = "ENABLE_FARM_DESC",
		block = true,
		icon = 134414,
	},
	{
		store = "global",
		setting = "cge",
		name = "CGE",
		caption = "ENABLE_CGE",
		desc = "ENABLE_CGE_DESC",
		confirm = "CGE_CONFIRM",
	},
	{ store = "global", setting = "x", name = "X", caption = "ENABLE_X", desc = "ENABLE_X_DESC" },
}
function ns:PrintMessage(m)
	ns.printed = m
end
local chunk = assert(loadfile(arg[1] or "addon-kits/Options-Kit/Options/Options-Kit.lua"))
chunk("TestAddon", ns)
local Kit = ns.OptionsKit
local function check(cond, msg)
	if not cond then
		error("FAIL: " .. msg, 2)
	end
	print("ok  " .. msg)
end

check(math.abs(ns.OPTIONS_CONTROL_WIDTH - 1.3) < 1e-9, "grid published as ns.OPTIONS_*")
-- settings paths
local get, set = Kit.Get("profile", "dispense.party"), Kit.Set("profile", "dispense.party")
set(nil, true)
check(ns.db.profile.dispense.party == true and get() == true, "dotted path writes and reads")
check(notified[#notified] ~= nil, "Set ends in ns.RefreshSettings")
ns.db.profile = { dispense = { party = "fresh" } }
check(get() == "fresh", "Get follows a replaced profile table")
local choice = Kit.GetChoice("profile", "mode", { a = "A", b = "B" }, "a")
ns.db.profile.mode = "gone"
check(choice() == "a", "GetChoice falls back to the default for a stale value")
-- rows
local pairsArg = Kit.FeatureSwitches(23)
check(pairsArg.args.pair1 and pairsArg.args.pair2 and not pairsArg.args.pair3, "three features make two pair rows")
check(pairsArg.args.pair1.args.cell1.width == Kit.PAIR_WIDTH, "pair toggles take PAIR_WIDTH")
check(pairsArg.args.pair2.args.cell2 == nil, "odd feature leaves the second cell empty")
check(pairsArg.args.pair1.args.cell1.name == "|T134414:16|t FARM", "a feature's icon leads its root switch caption")
check(pairsArg.args.pair1.args.cell2.name == "CGE", "a feature with no icon is captioned by its name alone")
local sw = Kit.FeatureSwitch("cge")
check(
	sw.confirm(nil, false) == "CGE_CONFIRM" and sw.confirm(nil, true) == false,
	"confirm asks only when switching off"
)
sw.set(nil, true)
check(ns.db.global.cge == true, "feature switch writes its store")
ns.FEATURES[4] = { store = "profile", setting = "strangers.enabled", name = "S", caption = "S_ENABLE", desc = "S_DESC" }
ns.db.profile.strangers = { enabled = false }
local nested = Kit.FeatureSwitch("strangers.enabled")
nested.set(nil, true)
check(
	ns.db.profile.strangers.enabled == true and nested.get() == true,
	"feature switch reads and writes a dotted setting"
)
ns.FEATURES[4] = nil
local sub = Kit.SubRow(5, nil, { { type = "toggle" } })
check(sub.args.indent.width == Kit.SUB_INDENT_WIDTH and sub.args.cell1.order == 1, "SubRow leads with the indent cell")
local short = Kit.ToggleRow(1, {
	type = "toggle",
	name = "Sound",
	get = function()
		return false
	end,
}, { preview = Kit.SoundPreview(function() end) })
check(
	short.args.toggle.width == Kit.LABEL_WIDTH and short.args.preview.hidden() == true,
	"short caption shares the line; extras hide while off"
)
local long = Kit.ToggleRow(1, {
	type = "toggle",
	name = string.rep("W", 80),
	get = function()
		return true
	end,
}, { control = { type = "select" } })
check(
	long.args.toggle.width == "full" and long.args.below.args.control.width == Kit.CONTROL_WIDTH,
	"long caption drops its setting to the line below"
)
local statusText = "Off"
local function StatusText()
	return statusText
end
local plain, spaced = Kit.StatusLine(StatusText, 5), Kit.StatusLine(StatusText, 5, true)
check(
	plain.type == "description" and plain.order == 5 and plain.name():find("Off", 1, true) and not plain.hidden(),
	"StatusLine: one silver line, shown while it has text"
)
check(
	spaced.type == "group"
		and spaced.inline
		and spaced.order == 5
		and spaced.args.space.order < spaced.args.line.order
		and spaced.args.line.name() == plain.name()
		and not spaced.hidden(),
	"StatusLine spaced: a spacer, then the line"
)
statusText = nil
check(plain.hidden() and spaced.hidden(), "StatusLine leaves with its text, spacer included")
local ex = Kit.Example(3, nil, function()
	return Kit.SentLine("PARTY", "Hi {rt4}")
end)
local line = ex.args.lines.args.cell1.name()
check(
	ex.args.space
		and ex.args.label.name():find("Example|r$")
		and line:find("Aero")
		and line:find("UI%-RaidTargetingIcon_4"),
	"Example: spacer, its own label line, then the sent line with You and the marker icon"
)
local two = Kit.Example(4, nil, function()
	return { "one", "two" }
end)
check(
	two.args.lines.args.cell1.name() == "one\n\ntwo",
	"Example takes several lines, one under the other, a blank line apart"
)
for _, old in ipairs({ "Example: %s", "Beispiel : %s", "\231\164\186\228\190\139\239\188\154%s" }) do
	Kit.SetText({ example = old })
	local label = Kit.Example(5, nil, function()
		return ""
	end).args.label
		.name()
	check(
		not label:find(":") and not label:find("\239\188\154") and not label:find(" |r"),
		"Example label drops a locale's colon: " .. old
	)
end
Kit.SetText({ example = "Example" })
-- Tint reopens its color only where the text closes more than it opened, so the color stack never grows.
local function MaxDepth(text)
	local depth, deepest = 0, 0
	for code in text:gmatch("|(.)") do
		if code == "c" then
			depth = depth + 1
			deepest = math.max(deepest, depth)
		elseif code == "r" then
			depth = depth - 1
		end
	end
	return deepest, depth
end
local coins = "|cffffffff5|r|cffffd700g|r |cffffffff3|r|cffc7c7cfs|r |cffffffff9|r|cffeda55fc|r"
local printed = "|cff00bbffMagic Eraser|r: |cffffffffSold 9 items for " .. coins .. ".|r"
local joined = table.concat({ Kit.PrintedLine(printed), Kit.PrintedLine(printed) }, "\n")
local deepest, open = MaxDepth(joined)
check(deepest <= 3 and open == 0, "PrintedLine: two joined lines stay shallow and close every color they open")
check(
	Kit.PrintedLine(printed) == "|cffFFFFFF" .. printed .. "|r",
	"PrintedLine leaves a line that closes its own colors untouched inside its tint"
)
check(Kit.Tint("TITLE", "a|rb") == "|cffFFD100a|r|cffFFD100b|r", "Tint reopens after a stray |r")
check(Kit.Tint("TITLE", "a||rb") == Kit.Color("TITLE", "a||rb"), "Tint leaves an escaped pipe alone")
local sent = Kit.SentLine("PARTY", "Need " .. items[6948][2] .. " x2 " .. items[6948][2])
deepest, open = MaxDepth(sent)
check(deepest <= 3 and open == 0, "SentLine with links stays shallow")
check(Kit.SentLine("SAY", "Hi"):find("says: Hi") and Kit.SentLine("YELL", "Hi"):find("^|cffFF4040"), "SentLine draws Say and Yell")
check(Kit.SentLine("GUILD", "Hi"):find("^|cff40FF40%[Guild%]"), "SentLine draws Guild")
check(Kit.SentLine("CHANNEL", "Hi", 1, "General"):find("^|cffFFC0C0%[1%. General%] %[.-Aero.-%]: Hi"), "SentLine draws a numbered channel")
local lr = Kit.LabelRow(5, nil, "Output", { type = "select" }, nil, "Reaches only your layer.")
check(
	lr.args.row and lr.args.helper.args.cell2.width == Kit.CONTROL_WIDTH,
	"LabelRow puts its helper line under the control"
)
local titled = Kit.LabelRow(6, nil, " ", { type = "select", desc = "Gold to keep." }, nil, nil, "Gold Reserve")
local function Hover(option)
	tooltip.owner = {
		obj = {
			GetUserData = function(_, key)
				return key == "option" and option or nil
			end,
		},
	}
	tooltip:SetText("")
	return tooltip.text
end
check(
	Hover(titled.args.cell2) == "Gold Reserve"
		and Hover(titled.args.cell1) == "Gold Reserve"
		and titled.args.cell2.name == ""
		and Hover(lr.args.row.args.cell2) == "",
	"LabelRow's title names the control on hover only, and an untitled row keeps its blank title"
)
local reserve = Kit.ToggleRow(8, {
	type = "toggle",
	name = "Keep a Reserve",
	get = function()
		return true
	end,
}, { control = { type = "select", desc = "Gold to keep." }, title = "Gold Reserve" })
local loose = Kit.SetTooltipTitle({ type = "select" }, "Amount")
check(
	Hover(reserve.args.control) == "Gold Reserve" and reserve.args.control.name == "" and Hover(loose) == "Amount",
	"ToggleRow's title and SetTooltipTitle name a captionless control on hover"
)
local link = Kit.LinkRow(7, "Discord", "https://example.com")
check(
	link.args.cell1.width == 0.6
		and link.args.cell1.name == Kit.Color("TITLE", "Discord")
		and link.args.cell2.width == Kit.ROW_WIDTH - 0.6
		and link.args.cell2.get() == "https://example.com",
	"LinkRow is a 0.6 TITLE caption beside a read-only URL box filling the row"
)
local sets = Kit.FieldSets(6, nil, { Kit.Desc("a"), Kit.Desc("b"), Kit.Desc("c") })
check(sets.args.space2 and sets.args.space3 and not sets.args.space1, "FieldSets puts a spacer between each set")
-- items
check(
	Kit.ParseItem("|Hitem:6948:0|h") == 6948
		and Kit.ParseItem(" 12 ") == 12
		and Kit.ParseItem("word") == nil
		and Kit.ParseItem("99999") == nil,
	"ParseItem reads links and IDs, refuses words and unknown IDs"
)
check(Kit.ItemName(6948):find("Hearthstone") and not Kit.ItemName(6948):find("%["), "ItemName drops the brackets")
check(Kit.ItemName(5):find("Loading ID: 5"), "uncached item reads as loading")
local list = { [6948] = true, [5] = true }
local args = Kit.ItemList({
	getSourceTable = function()
		return list
	end,
	onAdd = function(id)
		list[id] = true
	end,
	onRemove = function(id)
		list[id] = nil
	end,
	onClear = function() end,
	addFromBags = true,
	registryName = "T_Feature",
	labels = {
		addName = "Add",
		addHelp = "h",
		addInvalid = "bad",
		removeDesc = "r",
		empty = "e",
		fromBagsName = "B",
		clearName = "C",
	},
})
check(args.item6948 and args.item5 and args.foot, "ItemList draws a row per item and the foot")
check(args.item6948.order < args.item5.order, "loaded items sort above loading ones")
check(#timers > 0, "cold items start the warm poll")
local timersBefore = #timers
ns.validatingOptions = true
Kit.WarmItems({ 7 }, "T_Validate")
ns.validatingOptions = nil
check(#timers == timersBefore, "no warm poll while Diagnostics validates")
args.item5.args.cell2.func()
check(list[5] == nil, "remove icon removes")
-- panels
Kit.RegisterPanel("General", function() end, "Test Add-on")
Kit.RegisterPanel("Feature", function() end, "Feature")
Kit.RegisterPanel("Sub", function() end, "Sub", "Feature")
check(
	added[1][3] == nil and added[2][3] == "Test Add-on" and added[3][3] == 2,
	"root, child by name, sub-panel by parent category ID"
)
-- number field
local box = widgetTypes[Kit.NUMBER_BOX_WIDGET]()
local insets = box.editbox.insets
check(
	box.type == Kit.NUMBER_BOX_WIDGET and box.editbox.justify == "RIGHT" and insets[1] == 8 and insets[2] == 8,
	"number field: right-aligned, 8 in on both sides"
)
box.button:Show() -- AceGUI's ShowButton, as typing starts
box.editbox:SetTextInsets(0, 20, 3, 3)
check(box.button.scripts.OnClick and box.editbox.insets[2] == 28, "the check mark shows while typing, inset 28")
box.button:Hide() -- AceGUI's HideButton, on save
box.editbox:SetTextInsets(0, 0, 3, 3)
check(box.editbox.insets[1] == 8 and box.editbox.insets[2] == 8, "saved: back to 8 on both sides")
box.button.scripts.OnClick(box.button)
check(box.editbox.ran == "OnEnterPressed", "the check mark saves as Enter does")
-- tree rows
local function Region(y)
	local region = { points = { { "LEFT", nil, "LEFT", 24, y } } }
	function region.GetNumPoints(r)
		return #r.points
	end
	function region.GetPoint(r, i)
		return unpack(r.points[i])
	end
	function region.SetPoint(r, ...)
		r.points[1] = { ... }
	end
	return region
end
local row = Frame({ text = Region(2), icon = Region(1) })
function row.SetHeight(r, height)
	r.height = height
end
local sidebar = 488
local user = {}
local tree = {
	type = "TreeGroup",
	buttons = { row },
	lines = { 1, 2, 3 },
	treeframe = {
		GetHeight = function()
			return sidebar
		end,
	},
	GetUserData = function(_, key)
		return user[key]
	end,
	RefreshTree = function(self)
		row.text.points[1][5] = 2 -- AceGUI re-points the name 2 above the middle every refresh
	end,
}
local aceRefresh = tree.RefreshTree
Kit.PrepareTree("Sub", function()
	return "Aero"
end)
tree.status = statusTables.T_Sub.groups
user.appName = "Other"
dialog:FeedGroup("Other", {}, { children = { tree } })
check(rawget(row, "height") == nil and tree.RefreshTree == aceRefresh, "another add-on's tree is left alone")
user.appName = "T_Sub"
dialog:FeedGroup("T_Sub", {}, { children = { tree } })
check(row.height == 32 and row.text.points[1][5] == 0 and row.icon.points[1][5] == 0, "tree rows 32 tall, centered")
tree:RefreshTree()
check(row.text.points[1][5] == 0, "recentered on every refresh")
local wrapped = tree.RefreshTree
dialog:FeedGroup("T_Sub", {}, { children = { tree } })
check(tree.RefreshTree == wrapped, "a tree is wrapped once")
sidebar = 20 + 3 * 32 - 1
tree:RefreshTree()
check(row.height == 18 and row.text.points[1][5] == 2, "a list too long to fit at 32 keeps AceGUI's 18")
sidebar = 488
user.appName = "Other" -- pooled, then drawn by another add-on
tree:RefreshTree()
check(row.height == 18 and row.text.points[1][5] == 2, "another add-on's pooled tree gets its stock height back")
-- a second add-on with its own copy of the kit draws the same pooled tree, then the first draws it again
local ns2 = setmetatable({ OPTIONS_REGISTRY = { Sub = "U_Sub" } }, { __index = ns })
chunk("OtherAddon", ns2)
ns2.OptionsKit.PrepareTree("Sub", function()
	return "Aero"
end)
user.appName, tree.status = "U_Sub", statusTables.U_Sub.groups
dialog:FeedGroup("U_Sub", {}, { children = { tree } })
check(row.height == 32 and tree.RefreshTree ~= wrapped, "a second copy of the kit wraps the pooled tree too")
user.appName, tree.status = "T_Sub", statusTables.T_Sub.groups
dialog:FeedGroup("T_Sub", {}, { children = { tree } })
tree:RefreshTree()
check(row.height == 32 and row.text.points[1][5] == 0, "the outer copy keeps the first add-on's rows 32 tall")
user.appName = "Other"
tree:RefreshTree()
check(row.height == 18, "and still gives a third add-on's tree its stock height back")
InCombatLockdown = function()
	return true
end
ns:OpenOptionsPanel()
check(ns.printed ~= nil, "Combat Guard prints")
print("all passed")
