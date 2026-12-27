import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from infographic_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.splitext(os.path.abspath(__file__))[0] + ".svg"

strip = Strip("Good to Go: Buff Duty")
GROUP = (("WARRIOR", 88), ("ROGUE", 248), ("PRIEST", 408))
BUFF = {"shield": place(shield, 0, 0, .68), "star": place(star, 0, 2, .7)}


def group(p, mood, y=456):
    for job, x in GROUP:
        p.add(shadow(x, y, 72), place(hero, x, y, 1.22, job=job, mood=mood[job]))


p = strip.panel("Buffs Wear Off")
group(p, {"WARRIOR": "worried", "ROGUE": "shock", "PRIEST": "worried"})
for (_, x), icon in zip(GROUP, ("shield", "star", "shield")):
    p.add('<g opacity=".55">%s</g>' % place(slot, x, 178, 1.0, icon=BUFF[icon]), place(cross, x + 42, 138, 1.15))
p.result("Nobody Noticed", "And the tank is about to pull.")

p = strip.panel("Buff Duty Knows")
rows = ""
for i, (job, icons) in enumerate((("WARRIOR", ("shield", "star")), ("ROGUE", ("star",)), ("PRIEST", ("shield",)))):
    y = 110 + i * 94
    rows += place(hero, 66, y + 36, .56, job=job, mood="happy")
    rows += "".join(place(slot, 164 + k * 94, y, .84, quality="BRASS" if (i, k) == (0, 0) else None, icon=BUFF[b]) for k, b in enumerate(icons))
p.add(place(window, 90, 112, w=318, h=356, title="Buff Duty"), '<g transform="translate(90 112)">%s</g>' % rows,
      place(cursor, 272, 238, 1.05),
      place(spark, 46, 190, 1.1), place(spark, 452, 160, .9), place(spark, 450, 390, 1.1))
p.result("One Click Each", "Every buff you owe, one window.")

p = strip.panel("Everyone's Buffed")
group(p, dict.fromkeys(("WARRIOR", "PRIEST", "ROGUE"), "joy"))
for (_, x), icon in zip(GROUP, ("shield", "star", "shield")):
    p.add(place(slot, x, 178, 1.0, quality="BRASS", icon=BUFF[icon]), place(check, x + 42, 138, 1.15))
p.add(place(spark, 170, 236, .9), place(spark, 326, 236, .9))
p.chat("GtG // Everyone's buffed.", "Good to Go!", base="TITLE")

strip.save(OUT)
