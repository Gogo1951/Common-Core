# INFOGRAPHIC KIT

Every README infographic is a three-frame comic strip drawn with `infographic_kit.py`. The kit owns the look; a strip only picks the story, the parts and the words. `../Infographics.html` shows the palette, the cast, every part and the examples.

## The story

Always three frames, left to right. The frame's number sets its color, so nobody picks one.

| Frame | Color | Shows |
|---|---|---|
| 1. The moment | Red | A problem, an action or an event the player knows from their own game. Someone is worried, bored or shocked, or something doesn't fit. |
| 2. The add-on helps | Purple | The add-on at work: its button, its window or its chat line. No other frame shows the add-on. |
| 3. The happy ending | Green and gold | What the player got: smiles, check marks, coins, sparkles. |

- **It reads without words.** Cover the text: the three pictures alone still tell the story.
- **Carry one thing through all three.** The bag that was bulging is the bag that's neat; the sword that didn't fit is the sword that does; the worried faces are the ones cheering.
- **Frame 3 pays off frame 1**, not frame 2. "+1 Free Bag Slot" answers "No Room!".
- **Three different pictures.** The same boss, bag or window in every frame tells no story. Squint, and no frame could be mistaken for its neighbor.
- **Frame 3 has a face in it**, or the thing the player walked away with. A tidy grid of random items is filler.
- **Gear that finds an owner is worn in frame 3** (`hero(wear="UNCOMMON")`), never floating beside them.
- **No two strips in a README share an ending.** Line up the last frames and change the twins.
- **Make it a little funny.** "Click. Click. Click."

## The picture

- **Simple.** One big thing per frame, two or three at most, and a few sparkles. A player sees it at half size, while scrolling.
- **Big.** The main thing fills at least half the picture's height. An item on its own is drawn at 0.9 or larger; inside a slot, about 0.65.
- **On the ground.** People, bags, chests and stalls stand at `GROUND` (452) on a `shadow`. Loot, bubbles and slots float.
- **Everything is there for the story.** Fill a bag or an action bar with what this feature is about, never with the same potion, bread and gem.
- **A player is always a `hero`:** no silhouettes, stick figures or colored dots.
- **Text the reader isn't meant to read is bars:** `chatbox` lines, quest pages, window rows.
- **Small icons get a lighter outline.** `minimap(marks=[(herb, -42, -38, .42), ...])` draws its marks at about half the house outline, whatever the map's size.
- **Nothing covers a face, a word or an icon.** The cursor's tip touches the edge of what it clicks.
- **Show the thing arriving, not its path.** A shirt going into the mailbox needs no line, arrow or speed lines. Leave out any person or symbol the story still works without.
- **Clear of the arrows.** Between frames, an arrow covers the 16 px at each inner edge from y 275 to 337. Keep people, badges and bubbles out of it.
- **The avatars lend touches, not themselves:** the ink outline, the gold sparkle, GogoLoot's purple sack, Magic Eraser's portal. A mascot appears only when the maintainer asks, redrawn simply from the kit's shapes.
- **No Blizzard art, icons or screenshots.**

## Color

Parts take a name from `PALETTE`, never a hex code.

- **Classes:** a player wears their class color, and each class always has the same face (`hero(job="MAGE")`). Use a mix of classes.
- **Item quality:** a slot's ring, a link, and gear drawn in its quality use the real quality color. Junk is POOR or COMMON; the drop worth having is RARE or EPIC.
- **Money:** GOLD, SILVER and COPPER, for coin stacks and for the letters in an amount.
- **Chat:** a line is in the colors the game draws it (Style Guide → Example Lines).

## Words

- **Title:** two to four words, Title Case.
- **Caption:** either `result(big, small)`, a two to four word punch line over one short sentence, or `chat(...)`, the add-on's real line word for word, on at most four lines, copied from its README's Sample Messages or `enUS.lua` as it is today and never from the old picture. A line that needs more becomes a `result`. One or two chat captions a strip, never three.
- **Player names come from the house roster** (Style Guide → Example Lines), in the class of the hero drawn. Check a strip the maintainer hands over for this too.
- Break a chat line between phrases. A link, a name and its verb, or ` // ` with the name before it never splits.
- Lettering in a picture is only what a button, window, key or bubble says. A bubble holds one to three words.

## What gets a strip

Every feature block whose picture is an infographic, whatever its alt text says: many old ones have none, so open the image. A poster built around a screenshot (before and after, labels, arrows) is an infographic too. A plain screenshot of the add-on stays.

## Drawing a strip

Fetch the kit, its lettering, its previewer and the examples into one folder in the session scratchpad:

```bash
for f in infographic_kit.py Lettering.json preview.py Examples/{Magic-Eraser-Erasing,Magic-Eraser-Merchant-Bank,GogoLoot-Speedy-Loot,Good-to-Go-Buff-Duty,Water-Dispenser-Dispense}.{py,svg}; do curl -fsSLO "https://raw.githubusercontent.com/Gogo1951/Common-Core/main/Add-on%20Guide/References/Design%20System/Infographics/$f" || echo "Failed: $f"; done
```

Look at the example SVGs, then copy the script closest to the story, beside the kit, and run it with the output path:

```bash
python3 -B README-Infographic-Erasing.py README-Infographic-Erasing.svg
```

- Inside a panel, x runs 0 to 496 and the picture is y 84 to 500. Every part goes on with `place(part, x, y, scale, turn=, flip=, ...)`, drawn back to front.
- In a chat line, `{INFO|Magic Eraser}` colors a piece and `{MONEY|1g 23s 40c}` colors the coins. `base=` is the channel of a sent line.
- The kit stops with a message when a line is too wide, a title too long, lettering too small, or a color isn't in the palette. Shorten the words; never work around it.
- **Look at it before showing it**, once at 1600 wide and once at 800: render both PNGs (below) and read them. The browser pane shows the strip to the maintainer, not to you. Fix anything touching, clipped, covered or hard to read.

Render the two PNGs. The first line, run once, puts the renderer in `lib/` beside the kit:

```bash
python3 -m pip install -q --no-cache-dir --only-binary=:all: --target lib resvg-py
```

```bash
python3 -B preview.py README-Infographic-Erasing.svg
```

**A part the kit lacks** is drawn in the strip's own script for that session, by the kit's recipe: `shape()` with two to six solids, one shade plane on the right or underneath, one light edge, `lw()` outlines, palette names. Then Guide Feedback proposes adding it here, so the next strip has it.

After any change to the kit, run `python3 -B build_page.py`: it redraws the examples and `../Infographics.html`.

## Lettering

`Lettering.json` holds the letter shapes as outlines, so an SVG looks the same in every converter with no font installed. The shapes come from Lilita One (Copyright 2011 Juan Montoreano) and Nunito (Copyright 2014 The Nunito Project Authors), both under the [SIL Open Font License 1.1](https://openfontlicense.org).
