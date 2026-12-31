# Pretty Wide Quest Log: Options Panels

**State:** live: every panel in Options/ is built on Options-Kit.lua and passes the Options Panels checks. No mini-map button.
**Live code:** [`Options/Options.lua`](https://github.com/Gogo1951/Pretty-Wide-Quest-Log/blob/main/Options/Options.lua), [`Options/Options-General.lua`](https://github.com/Gogo1951/Pretty-Wide-Quest-Log/blob/main/Options/Options-General.lua), [`Options/Options-Utilities.lua`](https://github.com/Gogo1951/Pretty-Wide-Quest-Log/blob/main/Options/Options-Utilities.lua).
**Needs first:** `Options-Kit.md` (in Common-Core).
**Labels:** `Type: Refactor`, `Type: Design`, `Area: Options`.

## Panel Tree

In this order, each registered through `Kit.RegisterPanel`:

1. Pretty Wide Quest Log (root)
2. Quests
3. Maps
4. Automation
5. Group Questing
6. Profiles
7. Feedback & Support
8. Diagnostic Tools

## Root Page

No /Commands section, and no silver line under Key Bindings saying what the key does.

## Panels

- **Quests:** a silver `Kit.StatusLine` under its two dropdowns always shows and says what they add up to ("At level 12, that's quests from level 6 to 15.").

## Onto the Kit

- Copy `Options/Options-Kit.lua`; delete the five grid lines from `Data/Data.lua`.
- `Options-Utilities.lua`: delete the standard helpers, `OptionsStatusLine`, `OptionsSubLabel`, `OptionsSubRow` (callers pass lists now), `OptionsExampleRow`, `RenderSample` (becomes `Kit.PrintedLine` / `Kit.SentLine`).
- `Options.lua`: `Kit.RegisterPanel` calls; delete `AddPanel`, `AddPanelUnder`.
- **One Refresh:** sets keep their feature applies, then call `ns.RefreshSettings()`. Today none repaints, so a change on one panel shows stale on the others until it's reopened.

## Keeps

README-Notes: Prints lead with the Short Name; Party whispers are fixed text.
