# WoW Add-on README Generation (Editing, `README.md`)

**Read `References/Pass Preamble.md` first; it governs everything below.** Pass Name: `README generation`. Write scope: **`README.md` only** — plus `README-Infographic-{Feature-Name}.svg` in the session scratchpad (Infographic), and the pitch-sync surfaces (every TOC's `## Notes` and `OPTIONS_DESCRIPTION` in every locale) when the pitch changes.

**This prompt is the request.** Pasted on its own, it means: run the whole pass now and regenerate the launch folder's `README.md` by the rules below. Never ask whether to run it or how much of it; the only questions are Phase 2's.

## Workflow — five phases (0–4), all required

0. **Read** — the preamble's Read first list, then the add-on's `README.md` (the local file is the raw source; Session Prep pulled it from `main`), its TOCs, `Locales/enUS.lua`, and enough of the code to know what a player gets.
1. **Research** — the Pairs With candidates (section 9).
2. **Clarify** — only what the record doesn't answer (Style Guide → ASKING THE MAINTAINER). A synced pitch is left alone unless the maintainer asked for a new one (Sync duty). An empty phase is normal.
3. **Write** — `README.md` in the section order below, the pitch last; an infographic for each feature block without an image, and a new one for each due a redraw (Infographic → Redraw); every copy of the pitch when it changed.
4. **Report** — a few lines in chat: what changed, any infographic to convert and upload, and the pitch surfaces rewritten, if any. Then Guide Feedback.

## Voice & Tone

**A sales document.** Written for a player browsing CurseForge or GitHub who is deciding whether to install. Say what makes the sale, then stop. Nothing about how it works under the hood, and nothing they don't need to make that call. Friendly, direct, lightly playful. WoW slang welcome.

**High level, and short.** Say what it does for the player, never how or when: "Cleans trash out of your bags," not the thresholds and conditions behind it. Leave out edge cases, settings and exceptions; the options' tooltips carry those. Sell the outcome, and what a player misses out on without it. Write the draft, then cut about a third before showing it.

**Trivial never earns a line.** Plumbing a player never weighs, like muting an error sound: it doesn't sell, so it doesn't appear, Tips & Tricks included. A quick way to control a core feature is not trivial (Good to Go's "Hold Shift while opening the bank to skip restocking that time" stays). Test every line by asking whether a player deciding to install would miss it. If not, delete it. A line flagged as technical or trivial is cut, never reworded and put back.

**Show, don't tell.** Players skim. Anything an image, a table, or a screenshot already says gets no prose of its own.

## Naming & Formatting

- **Full Name and Short Name** — the add-on's two names, and where each goes: Style Guide → ADD-ON NAMES. The README talks about the add-on by its Full Name.
- **Long Name** — CurseForge title and SEO metadata only; never appears in the README body. Format: `Full Name // Descriptive Subtitle`. Example: `GogoLoot // Don't Let Loot Slow Down Your Zug!`.
- **Separator** — ` // ` is the separator throughout (between feature title and benefit, in the status lines, in Special Thanks bullets). Em dashes and en dashes are never used, in any slot or sentence; the title-to-benefit slot is always ` // `. Hyphens are fine everywhere, including the pitch — "auto-loot" is correct, not a violation.

## Image Handling

**Images live in the feature blocks, one per block, and nowhere else.** Copy each tag from the local `README.md` **verbatim**, character for character: URL, alt text, width, height, align and every other attribute. When a block has no image, move in the existing screenshot that best shows that feature at work; any tag left over, an Options screenshot included, is dropped.

**Never change a tag's format.** `<img>` stays `<img>` and `![alt](url)` stays `![alt](url)`: going from `<img>` to Markdown drops the width, so the image renders full size. This holds even when the URL looks tokenized or expired. Never take a tag from GitHub's rendered page, whose image URLs are proxied, and never invent a URL, alt text or placeholder: a block with no tag goes without one until the maintainer pastes one back (Infographic, below).

## Required Sections (in order)

### 0. Retirement Notice (a retired add-on's final release only)

Above the H1, a bold line naming the add-on it is now part of, linked to that add-on's CurseForge page from the master list, then a short H1 notice that this is the final release, why to install the successor, and a Download list with the successor's CurseForge and Wago links. When the README already has one, keep it verbatim.

### 1. Title

H1, `Full Name (Short Name)`: `# Good to Go (GtG)`. When the two names are the same, the name alone: `# Tracking Eye`. That's it.

### 2. Description

One to three sentences, **255 characters max**, written to be found in CurseForge search: lead with what the add-on is, in the words players type into the search box, then list what it covers (Control Freak: "Combat announcer for taunts, interrupts, fears, tank deaths, bad pets..."). Never names the add-on; selling the *why* is the TL;DR's job. Plain prose only — no markdown (no bold, no links, no headers) and no em-dashes (use a comma, period, or ` // `): this summary syncs to the in-game `OPTIONS_DESCRIPTION` and every TOC's `## Notes`, where the Style Guide's In-Game Rendering Rules bind it and symbols leak through as literal characters.

**Build this last.** Most players find the add-on through CurseForge or Google search, so these are the README's most important 255 characters.

**TL;DR line.** Directly under the pitch, a `**TL;DR:**` label (colon inside the bold) and one or two short sentences: the elevator pitch of *why* you'd use it, in benefits to the player. No BS, no fluff. README-only (it syncs nowhere), written fresh rather than restating the pitch, free of the add-on's name, and bound only by the no-em-dash and straight-quotes rules.

**Sync duty:** when the pitch changes, the same pass rewrites every copy of it: `## Notes` in every TOC (the flavor TOCs match line for line), enUS `OPTIONS_DESCRIPTION`, and `OPTIONS_DESCRIPTION` in every other locale, translated fresh from the new English per `Development/07 - Localization Review.md` and the In-Game Rendering Rules. No locale keeps the old pitch. **When an existing pitch is already synced across those surfaces, leave it alone, neither edited nor proposed** — the cascade cost (up to fourteen surfaces, including ten translations) outranks a marginal keyword gain. Rewrite a synced pitch only on the maintainer's say-so.

**SEO rules:**

- Pack in terms users actually search for: the words a player types to find what this add-on does.
- Cover the obvious nouns *and* their synonyms (e.g., "tracking," "minimap tracking," "find herbs," "find ore," "gathering").
- **Do not name WoW flavors** (Classic, SoD, Forever, Anniversary, Cata Classic, MoP Classic, Retail) in the pitch — not even "Works with Classic and Anniversary." That information lives in Testing & Localization Status, apart from a feature block's not-on-every-flavor warning (Features). The pitch sells value; flavor support is metadata.
- Avoid author-commentary framing like "A smarter X for Y." Lead with what users search for, not with editorializing.

### 3. Features

No `## Features` header and no emoji list. Directly under the TL;DR, before Setup, one block per core feature; a single-feature add-on has one. A core feature is a distinct reason to install. Anything smaller goes in Tips & Tricks, or nowhere.

Each block, in this order:

1. **`### Feature Name`** — the name the player sees in the add-on, in Title Case.
2. **One image** — a screenshot (Image Handling) or an infographic (below).
3. **Bullets, one per real reason to install.** No filler to pad the count, and nothing real dropped to shrink it. `* **Bullet Title** // ` and the benefit, never a run-on. Bullet titles in Title Case, no emojis. Every bullet is a reason to install, in the player's words, never how it works. **Feature not on every flavor:** when one feature doesn't work on a client the add-on otherwise supports, its block opens its bullets with a plain warning line, `* ⚠️ This feature does not work in {Flavor} or {Flavor}.`, outside the bold-title format; this is the one place a flavor is named outside Testing & Localization Status. When only one part of a feature, given its own bullet, is missing on a flavor, end that bullet with ` (not in {Flavor} or {Flavor})`, the only other place a flavor is named.
4. **A table**, only when it says something faster than bullets can (Good to Go's list of consumable macros).
5. **`Sample Messages`**, optional and usually left out: only when a line helps the pitch (below).

```markdown
### Restocker

<img width="800" src="https://github.com/user-attachments/assets/fa63db86-8638-4483-9f18-f47765ba8a8f" />

* **Pick Your Staples Once** // Every merchant and bank visit tops up your food, water, ammo, and reagents.
* **Your List Levels with You** // Food, water, ammo, poisons, and reagents climb to the next tier as you level.
```

Common bloat, cut on sight:

- Restating the pitch or TL;DR as a bullet.
- Splitting one capability into two bullets, or saying the same thing in two blocks.
- A bullet that can't stand without the one next to it: merge or cut.
- Localization, which belongs in Testing & Localization Status, and only there.

**Optional:** a **Safety First** bullet is great in the block of a feature that touches inventory, chat, or anything destructive.

```markdown
* **Safety First** // Never touches quest items, BoP gear, recipes, mounts, pets, or legendaries.
```

**Required when true:** a feature that **starts off**, **can be turned off**, or **can be set up the player's way** says so in its block, in one bullet, usually the last. Players weigh these before installing: a feature that starts off looks broken until they know to turn it on, and "you can switch it off" or "you pick which ones" answers the worry that stops an install. Say it as a benefit in the player's words, never the menu path or slash command (Setup has those). Skip it only for a feature with no switch or settings.

```markdown
* **Off Until You Want It** // Starts off. Turn it on in the options whenever you're ready.
```

```markdown
* **Your Rules** // Choose which bags it sorts, or switch it off entirely.
```

**Sample Messages.** Not required, and most features don't need them: a block without them is complete. Include a line only if it helps the pitch, making a player want the add-on more than the bullets alone do. Routine prints never qualify: progress and counts, "Done.", confirmations, limit or refusal notices, and errors. When in doubt, leave them out. A feature that has them ends its own block with a plain line reading `Sample Messages`, after its bullets (and table), never a `####` header: Markdown draws `###` and `####` too close in size to tell apart. Then that feature's best few lines, five at most, each its own paragraph with a blank line between them. Never a separate section after the features, and never one feature's lines under another's block. The bold label names what triggers the line, a comma, then where it lands: `**Self:**` is a print to the player's own window, `**Party:**` or `**Raid:**` a group announcement, `**Message To {Name}:**` a whisper; prefix `🔊 & ` when the line also plays a sound. The text is the line as the game shows it, with links as `[Name]` and names from the house roster (Style Guide → Example Lines), minus the target marker: a sent line starts at its first word, never `{rtN}`:

```markdown
### Restocker

<img width="800" src="https://github.com/user-attachments/assets/fa63db86-8638-4483-9f18-f47765ba8a8f" />

* **Pick Your Staples Once** // Every merchant and bank visit tops up your food, water, ammo, and reagents.

Sample Messages

**Back in Town, 🔊 & Self:** GtG // Don't forget to restock while you're in town!

**Ready Check, Self:** GtG // Missing Items : Healthstone, Mana Potion
```

Every README has at least one feature block; a README without one is broken.

**Infographic.** Where a feature's value fits in a picture, and it nearly always does, this pass draws one for each feature block that has no image. A block that already has one keeps it verbatim unless the maintainer asked for a new one or it is due a redraw.

- **Redraw (until every add-on is done)** — every infographic is being replaced with one drawn by Opus 5.6 or greater, whose drawings are much better. Each run of this pass on such a model redraws every infographic its README already has that was added before 2026-12-26 (`git log --reverse -S'{image URL}' --format=%as -- README.md`, first line), fresh from the template rather than traced from the old picture. Screenshots stay. The old tag stays in place until the maintainer pastes back the new one. On an older model, redraw nothing and say so in the Report. Once no README holds an older infographic, delete this bullet.

- **Style** — copy `References/Canonical Files/Infographic Template.svg` (the Magic Eraser infographic) and keep everything its comment says to keep: canvas, colors, fonts, card frames, number badges, arrows, caption boxes. Swap only titles, pictures, and caption text. Never invent a new look.
- **Story** — always exactly three cards, left to right, in one of two arcs: **Problem → Add-on → Solution** (the moment the player hits the problem, what the add-on does about it, the problem gone) or **Opportunity → Add-on → Benefit** (a moment the player could get more from, what the add-on does with it, what they gain). The middle card is always the add-on at work: its chat line, its window, or the player clicking its button; anything else the player does (casting the spell, finishing the quest) belongs in card 1. Never two cards, and never more than three: a story that seems to have two beats is missing its first or last card, so draw the moment before the add-on acts or the payoff after it. Titles are two to four words. Caption boxes hold either the add-on's real chat line, in the colors the game draws it (Style Guide → Example Lines: a print in its branded colors, a sent line in its channel's, links in theirs), or a big green result with one short gray line under it.
- **Words** — a dozen or so per card, all in the titles and captions. The picture carries the rest.
- **Captions** — lay out every caption the template's way: one centered `<text>` per line, a literal space wherever two colored pieces meet on a line (SVG draws adjacent `<tspan>`s with no gap, so `[Taunt]on` and `Aeroused` happen), and the words exactly as the game prints them. Break lines at phrase boundaries with lengths roughly even: the add-on name keeps its ` // `, and a link, a name and its verb, or a short phrase like "was resisted" never splits across lines. Before showing it, measure each caption line in the browser pane (open any web page, such as https://example.com, and inject the SVG into its body with the JavaScript tool; a local file opens as a static snapshot that can't be measured) (`getBBox().width`, under the box width minus 40) and zoom in to check every space.
- **Pictures** — flat, simple shapes built from the template's pieces (bag slots, mini-map button, cursor, sparkles). Never Blizzard art, icons, or screenshots pasted in.
- **Output** — write each to `README-Infographic-{Feature-Name}.svg` in the session scratchpad (`/tmp/claude-*`, outside the repo, so it never ships or commits, and the template already allows the write; `.claude/` always prompts), open it in the browser pane to check it renders, and show it to the maintainer. The maintainer converts it to PNG and uploads it; this pass never fabricates the URL. Until the maintainer pastes back the `<img width="800" src="..." />` tag, that block goes without an image, or keeps its old one when this is a redraw.

### 4. `## Setup`

Numbered list, 4-6 steps.

- Step 1 is always Install (plain text, not bolded) with **both** the CurseForge and Wago links inline — e.g. *Install the add-on, ideally using [CurseForge](URL) or [Wago](URL).* Pull both URLs from the master list (`References/Gogo Add-ons Complete List.md`).
- When the add-on has options, step 2 opens them: the slash command, and the mini-map menu when there is a button (*Type `/cmd`, or pick [Short Name] Options in the mini-map menu, to open the Options Interface.*). This is the README's one mention of a slash command.
- Last step is a short, funny outcome line in the user's voice, italicised with underscores and in straight quotes (`_"..."_`): a play on a movie line or meme, themed to what the add-on actually does. Examples:
  - GogoLoot // _"If you ain't first, you're last."_
  - Magic Eraser // _"But wait, there's more bag space!"_
  - Good to Go // _"I love it when a plan comes together."_
  - Tracking Eye // _"All your nodes are belong to us."_
  - Water Dispenser // _"You had me at H₂O."_
- Don't reuse a line across add-ons; if the themes overlap, the outcome still shouldn't.

### 5. `## Tips & Tricks`

The smaller, non-core things a player is glad to have read after installing, and nothing else. Short, with tables and bullets over paragraphs. Never a repeat of anything a feature block says, never a trivial option (Voice & Tone), and no Options panel list, settings inventory or slash command list (the options' tooltips carry those).

- **`### Mini-map Button`** (whenever the add-on has one) — a table: `Left-Click, or rest your cursor on it | Opens the mini-map menu`, plus a `Right-Click | [its job]` row when the button keeps one (Style Guide → MINIMAP MENU → Button Clicks), plus one line on what the menu holds.
- **A game setting the add-on changes and leaves changed** (a lasting CVar write) — always disclosed here, so then the section is never skipped (Style Guide → WRITING USER CVARS). A setting muted for a moment and put back gets no line.
- Beyond those, **at most two** sub-sections worth a player's time: a why-it-works-this-way story (Control Freak's "Every Alert Works the Same Way"), or a `### Good to Know` list of small non-core features and class-specific callouts, in the feature bullet format, five at most.

Skip the section when none of these applies.

### 6. `## Testing & Localization Status`

Every flavor line, newest game at the top, Season of Discovery on its own line since its item data diverges meaningfully from regular Classic. The version strings are **hardcoded** — paste them verbatim; they're bumped with the interface targets in `Development/01 - Local Setup.md`.

Per-add-on, change **only** the colored status emoji. The template's emojis are defaults for a *new* file — **when regenerating over an existing README, preserve its per-flavor emojis**, never downgrading a 🟡 the author set.

**Status legend:**

- 🟢 Works, Fully Tested
- 🟡 Likely Works, Partially Tested
- 🔴 Likely Won't Work, No Testing

**Section template (paste this, change only the emojis):**

```markdown
🔴 World of Warcraft // 12.1.7

🔴 Mists of Pandaria Classic // 5.5.4

🟢 Burning Crusade Anniversary // 2.5.6

🟢 World of Warcraft: Forever // 1.60.1

🟡 World of Warcraft: Season of Discovery // 1.15.9

🟢 World of Warcraft: Classic // 1.15.9

**Available Locales** // enUS, deDE, esES, esMX, frFR, itIT, koKR, ptBR, ruRU, zhCN, zhTW
```

The locale list matches the master list's Shared constants — the source of truth for the set. Don't extend or trim it based on the testing matrix.

### 7. `## Appreciation & History` (optional)

History first, then Special Thanks. Include a block only when it has entries, and skip the whole section when neither does — never an empty heading. Every lead line is canonical: use it verbatim, never reword. No additional prose.

**History** — the ancestry. Pick the one lead line that is true:

```markdown
👾 **I didn't create this add-on, I just updated it.**
```

when Gogo1951 took over someone else's add-on, or

```markdown
🚀 **This add-on stands on the shoulders of those that came before.**
```

when Gogo1951 rolled prior add-ons, WeakAuras, or an absorbed subsystem into this one. Then the ancestors:

```markdown
* {Ancestor Author Name}'s [{Ancestor Add-on Name}]({URL})
```

**Special Thanks** — testers, translators, and anyone who played a key role. Names come from the existing README or the maintainer, never invented; no one to thank means no sub-section. Bold name, ` // `, then a sentence in the maintainer's voice on what they did:

```markdown
### Special Thanks

* **{Name}** // {What they did, as a full sentence.}
```

### 8. `## Get Involved`

Always present, verbatim except the GitHub URL. CurseForge and Wago live in Setup, so they're not repeated here.

```markdown
❤️ **You can help make this better!** Feedback, code contributions, testing, and localization assistance are always appreciated. If you'd like to get involved, please reach out.

* [GitHub]({URL})
* [Discord](https://discord.gg/eh8hKq992Q)
```

### 9. `## Related Add-ons`

**Pairs With only:** add-ons that work well alongside this one. No overlaps or alternatives; where two add-ons really conflict, the add-on checks for the other in game instead.

**Cap: 5 entries.** Selection order:

1. **Gogo1951's own add-ons first,** when they genuinely pair with this one.
2. **Then highest usage.** Read the Total Downloads figure off each candidate's CurseForge listing and keep the biggest. A candidate with no CurseForge listing ranks below every one that has one.
3. **Fewer than five is fine.** Never pad to the cap.

**Nothing in History appears here too.** History is the ancestry; this is what to run beside it.

**Where to look:** Gogo1951's own add-ons (`References/Gogo Add-ons Complete List.md`), add-ons this one's code reads or checks for, and the add-ons its players are known to run beside it. No competitor search.

**Filter to live add-ons on our flavors.** Every entry runs on at least one client the add-on ships a TOC for and was updated within the last 12 months, both read off its listing.

**Take each URL from the listing's address bar, never from the add-on's title.** CurseForge slugs freeze at the original title, and a guessed slug that works today through a redirect breaks silently later.

**Format:** one `### 🟢 Pairs With` sub-section, skipped with the whole section when it has no entries. Inside it, one `*` bullet per add-on, alphabetical by add-on name. Escape Markdown characters in author names (`enshadowed\_`).

```markdown
### 🟢 Pairs With

* oscarucb's [RaidBuffStatus](https://www.curseforge.com/wow/addons/raidbuffstatus)
```

## What Doesn't Belong Here

- Technical details — SavedVariables, APIs, architecture, file maps, character limits, contributing rules.
- Speculation, "TODO" notes, or upcoming features that aren't shipped. This document describes what the add-on does today.
