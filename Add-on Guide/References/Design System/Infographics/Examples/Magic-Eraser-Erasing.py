import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from infographic_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.splitext(os.path.abspath(__file__))[0] + ".svg"

strip = Strip("Magic Eraser: Erasing")

p = strip.panel("Bags Full Again")
p.add(shadow(180, 456, 120), shadow(392, 456, 70),
      place(tusk, 96, 258, 1.1, turn=-30), place(axe, 180, 196, 1.2, turn=-8), place(boot, 262, 222, 1.05, turn=24),
      place(bag, 180, 456, 1.2, full=True),
      place(slot, 392, 392, 1.2, quality="EPIC", icon=place(sword, 0, 0, .66)),
      place(cross, 436, 344, 1.2), place(alert, 392, 236, 1.1))
p.result("No Room!", "And look what just dropped.")

p = strip.panel("Pick Erase")
p.add(place(portal, 248, 430, 1.7),
      swoosh("M176,296 Q184,370 218,418"), swoosh("M320,296 Q312,370 278,418"),
      place(tusk, 248, 304, 1.25, turn=8),
      place(button, 248, 168, 1.3, text="Erase", w=200),
      place(cursor, 338, 190, 1.1),
      place(spark, 84, 290, 1.2), place(spark, 414, 330, 1.0), place(spark, 146, 370, .7), place(spark, 372, 384, .7))
p.chat("{INFO|Magic Eraser} {SEPARATOR|//} Erased", "{COMMON|[Bristleback Quilboar Tusk]} x2.")

p = strip.panel("Room for Loot")
p.add(shadow(160, 456, 105), shadow(370, 456, 85),
      place(bag, 160, 456, 1.2),
      place(hero, 370, 456, 1.45, job="WARRIOR", mood="joy"),
      place(slot, 160, 186, 1.15, quality="EPIC", icon=place(sword, 0, 0, .66)), place(check, 212, 134, 1.2),
      place(spark, 62, 170, 1.1), place(spark, 270, 226, .8), place(spark, 452, 186, 1.0))
p.result("+1 Free Bag Slot", "The good stuff comes home.")

strip.save(OUT)
