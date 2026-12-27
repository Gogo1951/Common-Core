import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from infographic_kit import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.splitext(os.path.abspath(__file__))[0] + ".svg"

strip = Strip("Magic Eraser: Merchant & Bank")

p = strip.panel("Junk Everywhere")
p.add(shadow(138, 456, 110), shadow(364, 456, 110),
      place(boot, 90, 232, 1.1, turn=-22), place(axe, 176, 206, 1.15, turn=6),
      place(bag, 138, 456, 1.15, full=True),
      place(fishbone, 330, 266, 1.15, turn=-58), place(scroll, 410, 262, 1.0, turn=16),
      place(chest, 364, 456, 1.2, opened=True))
p.result("Bags and Bank", "Stuffed with stuff you never use.")

p = strip.panel("Visit a Merchant")
p.add(shadow(330, 458, 150),
      place(stall, 338, 456, 1.05),
      swoosh("M70,360 Q80,214 214,330"),
      place(fishbone, 84, 386, .95, turn=-30), place(boot, 78, 286, .88, turn=-14), place(axe, 150, 226, .88, turn=20),
      place(coin, 256, 326, .6), place(coin, 420, 326, .6),
      place(spark, 56, 176, 1.1), place(spark, 116, 134, .8))
p.chat("{INFO|Magic Eraser} {SEPARATOR|//} Sold 6 items", "(4 bag slots), worth {MONEY|1g 23s 40c}.")

p = strip.panel("Room and Riches")
p.add(shadow(130, 456, 100), shadow(340, 458, 140),
      place(bag, 130, 456, 1.1), place(check, 200, 270, 1.4),
      place(coins, 286, 456, 1.05, metal="GOLD", count=6), place(coins, 432, 456, .85, metal="COPPER", count=2),
      place(coins, 366, 468, .95, metal="SILVER", count=3),
      place(spark, 70, 190, 1.0), place(spark, 372, 214, 1.2), place(spark, 446, 290, .8))
p.result("+4 Free Bag Slots", "And a little richer, too.")

strip.save(OUT)
