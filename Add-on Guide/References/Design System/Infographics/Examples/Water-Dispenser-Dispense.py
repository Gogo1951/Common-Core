import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from infographic_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.splitext(os.path.abspath(__file__))[0] + ".svg"

strip = Strip("Water Dispenser: Dispense")

p = strip.panel("Raid Night")
p.add(shadow(248, 456, 90), place(hero, 248, 456, 1.45, job="MAGE", mood="worried"),
      place(bubble, 114, 152, text="Water pls?", tail=1), place(bubble, 386, 146, text="Water?", tail=-1),
      place(bubble, 88, 280, .95, text="Water!", tail=1), place(bubble, 404, 266, .95, text="H2O!!", tail=-1))
p.result("Everyone's Thirsty", "Forty trades, all counted by hand.")

p = strip.panel("Open Trade")
item = lambda x, y, part, count, **k: place(slot, x, y, 1.0, quality="COMMON", icon=part, count=count)
p.add(shadow(84, 456, 60), place(hero, 84, 456, 1.02, job="MAGE", mood="happy"),
      place(window, 158, 112, w=310, h=346, title="Trade"),
      item(238, 226, place(bottle, 0, 0, .62), "20"), item(346, 226, place(bottle, 0, 0, .62), "20"),
      item(238, 336, place(bottle, 0, 0, .62), "20"), item(346, 336, place(bread, 0, -4, .72), "20"),
      place(check, 458, 118, 1.35),
      place(button, 313, 420, .92, w=230, text="Trade", c="WIN"),
      place(spark, 62, 170, 1.1), place(spark, 110, 236, .8))
p.result("Already Filled", "The right rank for their level.")

p = strip.panel("Pull the Boss")
for job, x in (("PALADIN", 88), ("HUNTER", 248), ("WARLOCK", 408)):
    p.add(shadow(x, 456, 72), place(hero, x, 456, 1.22, job=job, mood="joy"), place(bottle, x, 186, .92, turn=(x - 248) / 14))
p.add(place(spark, 170, 160, 1.0), place(spark, 326, 160, 1.0), place(spark, 170, 246, .7), place(spark, 326, 246, .7))
p.result("Raid Hydrated", "You hardly had to click a thing.")

strip.save(OUT)
