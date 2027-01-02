"""Redraws every example strip and ../Infographics.html, the drawn style guide. Run it after any change to the kit:
python3 -B build_page.py"""
import glob
import html
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from infographic_kit import *  # noqa: E402

NAMES = [("Magic-Eraser-Erasing", "Magic Eraser, Erasing"), ("GogoLoot-Speedy-Loot", "GogoLoot, Speedy Loot"),
         ("Good-to-Go-Buff-Duty", "Good to Go, Buff Duty"), ("Water-Dispenser-Dispense", "Water Dispenser, Dispense"),
         ("Magic-Eraser-Merchant-Bank", "Magic Eraser, Merchant & Bank")]


def tile(name, box_, part, x=0, y=0, s=1.0, note="", **options):
    w, h = box_
    return '<figure><svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg><figcaption>%s%s</figcaption></figure>' % (
        w, h, name, place(part, w / 2 + x, h / 2 + y, s, **options), html.escape(name), "<small>%s</small>" % html.escape(note) if note else "")


def swatches(title, note, names):
    return '<div class="group"><h3>%s</h3><p>%s</p><ul class="sw">%s</ul></div>' % (title, note, "".join(
        '<li><i style="background:%s"></i><b>%s</b><code>%s</code></li>' % (PALETTE[k], k, PALETTE[k]) for k in names.split()))


def strip(i):
    file, name = NAMES[i]
    return '<figure class="strip"><img src="Infographics/Examples/%s.svg" width="1600" height="720" alt="%s, a three-frame comic strip"><figcaption>%s</figcaption></figure>' % (
        file, html.escape(name), html.escape(name))


for path in sorted(glob.glob(os.path.join(HERE, "Examples", "*.py"))):
    sys.argv = [path]
    runpy.run_path(path, run_name="__main__")

props = "".join([
    tile("spark", (140, 140), spark, s=1.8), tile("check", (140, 140), check, s=1.6), tile("cross", (140, 140), cross, s=1.6),
    tile("alert", (140, 140), alert), tile("cursor", (140, 140), cursor, -24, -38), tile("click", (140, 140), click, 16, 28, 1.3),
    tile("coin", (140, 140), coin, s=1.1), tile("gem", (140, 140), gem, note="any quality", c="RARE"), tile("potion", (140, 140), potion, 0, 4),
    tile("bottle", (140, 140), bottle, 0, 2, .95), tile("bread", (140, 140), bread, s=1.1), tile("scroll", (140, 140), scroll), tile("sheet", (140, 140), sheet, note="a blank scroll"), tile("sword", (140, 140), sword, -4, 4, note="any quality"),
    tile("axe", (140, 140), axe, -6, 2), tile("boot", (140, 140), boot, -6, 2), tile("fishbone", (140, 140), fishbone), tile("tusk", (140, 140), tusk, 0, 4),
    tile("tunic", (140, 140), tunic, note="any quality"), tile("shield", (140, 140), shield), tile("star", (140, 140), star, 0, 4), tile("paw", (140, 140), paw),
    tile("skull", (140, 140), skull, 0, 2, .88), tile("monster", (140, 140), monster, 0, 8), tile("monster", (140, 140), monster, 0, 8, note="scared", c="LEAF", scared=True),
    tile("shield", (140, 140), shield, note="broken", broken=True), tile("bow", (140, 140), bow, -6, 6), tile("arrows", (140, 140), arrows), tile("bandage", (140, 140), bandage),
    tile("pick", (140, 140), pick), tile("herb", (140, 140), herb), tile("ore", (140, 140), ore), tile("fish", (140, 140), fish), tile("meat", (140, 140), meat, 0, -4),
    tile("clam", (140, 140), clam, 0, 6), tile("clam", (140, 140), clam, 0, 14, .95, note="opened", opened=True), tile("pearl", (140, 140), pearl), tile("boar", (140, 140), boar, 4, 4),
    tile("pet", (140, 140), pet), tile("pet", (140, 140), pet, note="angry", mood="angry"), tile("heart", (140, 140), heart), tile("letter", (140, 140), letter),
    tile("fire", (140, 140), fire), tile("frost", (140, 140), frost), tile("heal", (140, 140), heal), tile("bolt", (140, 140), bolt),
    tile("die", (140, 140), die), tile("book", (140, 140), book), tile("horn", (140, 140), horn, -8, 0), tile("megaphone", (140, 140), megaphone, -16, 2, .9), tile("stopwatch", (140, 140), stopwatch, 0, 6),
    tile("dash", (140, 140), dash, 30, 0, note="behind a runner"), tile("eye", (140, 140), eye, note="tracking"),
    tile("quest", (140, 140), quest, note="! or ?"), tile("huh", (140, 140), huh), tile("pointer", (140, 140), pointer), tile("upgrade", (140, 140), upgrade, s=1.6), tile("mouse", (140, 140), mouse),
    tile("puff", (140, 140), puff), tile("key", (140, 140), key, text="F"),
    tile("slot", (140, 140), slot, note="ringed by quality", quality="EPIC", icon=place(sword, 0, 0, .66)), tile("slot", (140, 140), slot, note="with a count", icon=place(bread, 0, 0, .65), count="20"),
    tile("slot", (140, 140), slot, note="empty")])
big = "".join([
    tile("bag", (240, 230), bag, 0, 100), tile("bag", (240, 230), bag, 0, 100, note="full", full=True), tile("sack", (240, 230), sack, 0, 90, note="GogoLoot's"),
    tile("chest", (240, 230), chest, 0, 80), tile("coins", (240, 230), coins, 0, 74, note="gold, silver, copper"), tile("portal", (240, 230), portal, note="Magic Eraser's"),
    tile("bubble", (240, 230), bubble, text="Water pls?"), tile("boom", (240, 230), boom, s=.95, text="POOF!"), tile("button", (240, 230), button, text="Erase", w=170),
    tile("window", (240, 230), window, -100, -90, w=200, h=180, title="Loot"), tile("bar", (240, 230), bar, -90, 0, w=180, share=.7),
    tile("stall", (240, 230), stall, 0, 104, .74), tile("mailbox", (240, 230), mailbox, 0, 96), tile("gift", (240, 230), gift, 0, 76), tile("gift", (240, 230), gift, 0, 50, note="opened", opened=True),
    tile("badge", (240, 230), badge, 0, -14, 1.2, icon=place(gift, 0, 24, .44)), tile("tombstone", (240, 230), tombstone, 0, 70, 1.2), tile("gate", (240, 230), gate, 0, 106),
    tile("minimap", (240, 230), minimap, s=.98, marks=[(herb, -42, -38, .42), (ore, 46, 34, .42), (herb, 34, -52, .42)]),
    tile("lotus", (240, 230), lotus, 0, 92), tile("lotus", (240, 230), lotus, 0, 92, note="Come & Get It's", mood="joy"),
    tile("chart", (240, 230), chart, w=220, h=170, marks=place(quest, -40, -20, .45) + place(quest, 40, 36, .45, mark="?")),
    tile("chatbox", (240, 230), chatbox, -105, -60, w=210, h=150, lines=[[("WARRIOR", .3), ("LOOT", .5)], [("PRIEST", .2), ("LOOT", .7)], [("MAGE", .35), ("LOOT", .4)]]),
    tile("whisper", (240, 230), whisper, 0, -10, 1.2, note="dots or a part"), tile("tooltip", (240, 230), tooltip, -108, -52, w=216, rows=[("Badge", "TITLE", "", ""), ("Gifts", "QUIET", "128", "WHITE")]),
    tile("toast", (240, 230), toast, -112, 0, w=224, icon=place(slot, 0, 0, .7, quality="RARE", icon=place(gem, 0, 0, .62, c="RARE")), text="Gem x2", c="RARE"),
    tile("unit", (240, 230), unit, -112, 0, w=224, job="MAGE", power=("MANA", .6)),
    tile("actionbar", (240, 230), actionbar, s=1.0, icons=[place(fire, 0, 0, .55), place(heal, 0, 0, .55)], lit=1), tile("pips", (240, 230), pips, have=3),
    tile("hero", (240, 230), hero, -10, 88, 1.1, note="waving", job="DRUID", mood="joy", wave=True), tile("hero", (240, 230), hero, 0, 88, 1.1, note="wearing the tunic, any quality", job="HUNTER", mood="joy", wear="UNCOMMON")])
cast = "".join(tile(job.title(), (150, 190), hero, 0, 88, 1.0, note=PALETTE[job], job=job, mood="happy")
               for job in "DRUID HUNTER MAGE MONK PALADIN PRIEST ROGUE SHAMAN WARLOCK WARRIOR DEATHKNIGHT".split()).replace(">Deathknight<", ">Death Knight<")
moods = "".join(tile(m, (150, 190), hero, 0, 88, 1.0, job="PALADIN", mood=m) for m in "worried shock angry bored happy joy".split())

page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Infographic style guide</title>
<meta name="claude:search" content="Style guide for the three-frame comic strip infographics in the Gogo add-on READMEs. Shows the frame recipe, the color palette with class, item quality and money colors, the cast, every drawn part by name, and five example strips on a dark ink page.">
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@500;800&display=swap">
<style>
:root{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#1A1324;color:#FFF4E4;font:500 16px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}
section,header{padding:clamp(28px,4vw,56px) max(5vw,16px)}section>*,header>*{max-width:1240px;margin-inline:auto}
h1,h2,h3{font-family:"Lilita One",Nunito,sans-serif;font-weight:400;line-height:1.05;margin-block:0 12px}
h1{font-size:clamp(34px,5vw,52px)}h2{font-size:32px}h3{font-size:21px}p{margin-block:0 16px}p,li{max-width:70ch}
section>p,header>p,section>h2,header>h1{max-width:1240px}
figure{margin:0}img,svg{display:block;width:100%%;height:auto}
.strip{margin-block:0 28px}figcaption{padding-top:8px;font-weight:800}
small{display:block;font-size:13px;font-weight:500;color:#CFC6DC}code{font:13px ui-monospace,monospace;color:#CFC6DC}
.lilac{background:#D7BCEC;color:#1A1324}.lilac small{color:#4a3a5e}
.moods{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.moods div{padding:20px;border:5px solid #FFF4E4;border-radius:18px;color:#fff}
.moods p{margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:20px 12px;text-align:center}
.big{grid-template-columns:repeat(auto-fill,minmax(160px,1fr));margin-top:28px}
.groups{columns:3 280px;column-gap:40px}.group{break-inside:avoid;padding-bottom:28px}
.sw{list-style:none;margin:0;padding:0}.sw li{display:flex;align-items:center;gap:10px;padding:4px 0}
.sw i{width:44px;height:28px;border-radius:7px;border:2px solid #FFF4E4}.sw b{flex:1;font-size:14px;overflow-wrap:anywhere}
.group p{font-size:15px;color:#CFC6DC}
</style></head><body>
<header><h1>Infographic style guide</h1>
<p>Every README infographic is a three-frame comic strip, drawn from one kit so they all match.</p>%s</header>
<section class="lilac"><h2>Three frames, three moods</h2>
<p>The colors tell the story before anyone reads a word: red, purple, green, always in that order.</p>
<div class="moods">
<div style="background:#C2363B"><h3>1. The moment</h3><p>A problem, an action or an event the player knows. Worried, bored or shocked faces, crosses, things that don't fit.</p></div>
<div style="background:#7434E6"><h3>2. The add-on helps</h3><p>Its button, its window or its chat line, at work. No other frame shows the add-on.</p></div>
<div style="background:#177A43"><h3>3. The happy ending</h3><p>What the player got out of it. Big smiles, check marks, coins, gold sparkles.</p></div></div></section>
<section><h2>Palette</h2><p>Parts take color names, never hex codes. The kit refuses a color that isn't here.</p><div class="groups">%s</div></section>
<section class="lilac"><h2>The cast</h2><p>One face per class, always in its class color, always the same.</p><div class="grid">%s</div>
<h3 style="margin-top:36px">Moods</h3><div class="grid">%s</div></section>
<section class="lilac" style="padding-top:0"><h2>The parts</h2><p>Bold ink outline, flat color, one shadow side, one light edge. The gold sparkle, the purple sack and the portal come from the avatars.</p><div class="grid">%s</div><div class="grid big">%s</div></section>
<section><h2>More examples</h2>%s</section>
</body></html>
""" % (strip(0), "".join([
    swatches("Item quality", "Slot rings, item links, and gear drawn in its quality.", "POOR COMMON UNCOMMON RARE EPIC LEGENDARY"),
    swatches("Money", "Coin stacks, and the g, s and c in an amount.", "GOLD SILVER COPPER"),
    swatches("Classes", "What each player wears, and their name in a line.", "DEATHKNIGHT DRUID HUNTER MAGE MONK PALADIN PRIEST ROGUE SHAMAN WARLOCK WARRIOR"),
    swatches("Moods", "Title bars. Each has a lighter partner for the big caption.", "TROUBLE HELP WIN TROUBLE_TEXT HELP_TEXT WIN_TEXT QUIET"),
    swatches("Chat", "The add-on's prints, links, and the channel a sent line is in.", "INFO SEPARATOR TEXT TITLE SPELL QUEST LOOT EMOTE PARTY RAID WHISPER YELL GUILD CHANNEL"),
    swatches("Ink and paper", "Outlines, panel frames, caption plates.", "INK PAPER PLATE SLOT"),
    swatches("Materials", "What everything else is made of.", "STEEL IRON BRASS LEATHER HIDE WOOD PARCHMENT BONE STONE RED BLUE WATER LEAF CLOTH")]),
    cast, moods, props, big, "".join(strip(i) for i in range(1, 5)))
with open(os.path.join(HERE, "..", "Infographics.html"), "w", encoding="utf-8") as handle:
    handle.write(page)
print("Drew Infographics.html")
