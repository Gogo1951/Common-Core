import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from infographic_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.splitext(os.path.abspath(__file__))[0] + ".svg"

strip = Strip("GogoLoot: Speedy Loot")

p = strip.panel("Stuck Looting")
row = lambda y, q, icon: place(slot, 58, y, .74, quality=q, icon=icon) + place(bar, 106, y, w=118, share=0)
p.add(shadow(120, 456, 90), place(hero, 120, 456, 1.5, job="ROGUE", mood="bored"),
      place(window, 226, 122, 1.0, w=248, h=330, title="Loot"),
      '<g transform="translate(226 122)">%s%s%s</g>' % (
          row(98, "UNCOMMON", place(tunic, 0, 0, .62)), row(182, "RARE", place(gem, 0, 0, .62, c="RARE")),
          row(266, "COMMON", place(potion, 0, 4, .62))),
      place(click, 398, 318, 1.0), place(cursor, 398, 318, 1.05))
p.result("Click. Click. Click.", "Your group is already pulling.")

p = strip.panel("No Loot Window")
p.add(shadow(108, 456, 90), shadow(378, 456, 110),
      swoosh("M130,330 Q200,96 372,236"), swoosh("M150,350 Q236,180 360,250"),
      place(skull, 108, 400, 1.15),
      place(sack, 378, 456, 1.25),
      place(tunic, 166, 234, .95, turn=-14), place(gem, 262, 166, .95, c="RARE", turn=10), place(potion, 358, 186, .9, turn=24),
      place(coin, 250, 268, .72), place(spark, 60, 200, 1.1), place(spark, 446, 130, .9), place(spark, 250, 400, .8))
p.result("Zoom!", "It's all in your bags already.")

p = strip.panel("Pull the Next Pack")
p.add(shadow(166, 456, 88), shadow(396, 456, 92),
      place(rush, 52, 398, .95),
      place(hero, 166, 456, 1.45, job="ROGUE", mood="joy"), place(sword, 250, 372, 1.3, turn=8, c="EPIC"),
      place(monster, 356, 208, 1.05, c="MANA", scared=True), place(monster, 366, 404, 1.0, c="RED", scared=True),
      place(monster, 428, 302, 1.0, c="LEAF", scared=True),
      place(spark, 262, 150, 1.1), place(spark, 60, 180, .9))
p.result("Less Downtime", "Don't let loot slow down your zug!")

strip.save(OUT)
