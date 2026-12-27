"""Infographic Kit: draws the three-frame comic strips the add-on READMEs use.

A strip is a short Python script beside this file (see Examples/). It names parts,
moods and colors; this file owns how they look, so every strip matches. The rules
are in Infographic-Kit.md. Python 3 standard library only.

Every <text> is drawn as outlines, so the SVG looks the same in any converter.
save() refuses a strip that breaks a rule it can check, and says which.
"""
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "Lettering.json"), encoding="utf-8") as handle:
    LETTERING = json.load(handle)

# ---------------------------------------------------------------- palette

PALETTE = {
    # Paper and ink
    "INK": "#1A1324", "PAPER": "#FFF4E4", "WHITE": "#FFFFFF", "PLATE": "#17121F", "SLOT": "#2B2438",
    "SHADE": "#3A1450",
    # The three moods
    "TROUBLE": "#E5484D", "HELP": "#8B4DFF", "WIN": "#22A45D",
    "TROUBLE_TEXT": "#FF7B72", "HELP_TEXT": "#C4A1FF", "WIN_TEXT": "#4ADE80", "QUIET": "#CFC6DC",
    # Chat, as ns.PALETTE and the client draw it
    "TITLE": "#FFD100", "INFO": "#00BBFF", "TEXT": "#FFFFFF", "SEPARATOR": "#AAAAAA", "SPELL": "#71D5FF",
    "SAY": "#FFFFFF", "PARTY": "#AAAAFF", "RAID": "#FF7F00", "WHISPER": "#FF80FF", "YELL": "#FF4040", "GUILD": "#40FF40",
    # Item quality
    "POOR": "#9D9D9D", "COMMON": "#FFFFFF", "UNCOMMON": "#1EFF00", "RARE": "#0070DD", "EPIC": "#A335EE",
    "LEGENDARY": "#FF8000", "ARTIFACT": "#E6CC80",
    # Money
    "GOLD": "#FFD700", "SILVER": "#C7C7CF", "COPPER": "#EDA55F",
    # Classes
    "DEATHKNIGHT": "#C41E3A", "DRUID": "#FF7C0A", "HUNTER": "#AAD372", "MAGE": "#3FC7EB", "MONK": "#00FF98",
    "PALADIN": "#F48CBA", "PRIEST": "#FFFFFF", "ROGUE": "#FFF468", "SHAMAN": "#0070DD", "WARLOCK": "#8788EE",
    "WARRIOR": "#C69B6D",
    # Unit bars
    "HEALTH": "#2FB457", "MANA": "#3B82F6", "RAGE": "#E5484D", "ENERGY": "#FFD100",
    # Materials: everything drawn is made of these
    "STEEL": "#C3CBDB", "IRON": "#6B7387", "BRASS": "#F5B82E", "LEATHER": "#A8662F", "HIDE": "#6E4023",
    "WOOD": "#C07A3E", "PARCHMENT": "#F3DDAE", "BONE": "#F4E9D0", "CLOTH": "#B98BE8", "RED": "#E5484D",
    "BLUE": "#2F80ED", "WATER": "#4CC3FF", "LEAF": "#58B947", "STONE": "#9A93A8", "NIGHT": "#3A3050",
    "PINK": "#FF5C93", "BLACK": "#2C2735",
    # Skin and hair
    "FAIR": "#FFD3AE", "TAN": "#DDA06B", "DEEP": "#8E5A3C", "ORC": "#7DB356", "GOBLIN": "#A6D22E", "DJINN": "#25A8F7",
    "TROLL": "#6FA8C9", "BLOND": "#FFCF4A", "BROWN": "#8A4B22", "GINGER": "#E8732C", "RAVEN": "#3B3150", "GRAY": "#D9D5E2",
}
_made = set(PALETTE.values())


def color(name):
    """A palette name's hex. A hex code is refused unless the kit mixed it itself."""
    if name in PALETTE:
        return PALETTE[name]
    if name in _made or name == "none":
        return name
    raise SystemExit("Infographic Kit: %r is not a palette color. Use a name from PALETTE." % (name,))


def mix(a, b, t):
    a, b = color(a), color(b)
    out = "#" + "".join("%02X" % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (1, 3, 5))
    _made.add(out)
    return out


def dark(c, t=.28):
    return mix(c, "SHADE", t)


def light(c, t=.45):
    return mix(c, "WHITE", t)


# ---------------------------------------------------------------- drawing

LINE = 5            # the one outline weight, on the finished strip
_scale = [1.0]      # the scale parts are being drawn at, so outlines never thin out
_uid = [0]


def n(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def lw(k=1.0):
    return n(LINE * k / _scale[-1])


class at:
    """with at(scale): parts drawn inside keep the house outline weight."""
    def __init__(self, scale):
        self.scale = scale

    def __enter__(self):
        _scale.append(_scale[-1] * self.scale)

    def __exit__(self, *_):
        _scale.pop()


def place(part, x, y, s=1.0, turn=0, flip=False, **options):
    """Draws a part function at x, y. The only way a part gets onto a strip."""
    with at(s):
        body = part(**options)
    return '<g transform="translate(%s %s)%s scale(%s %s)">%s</g>' % (
        n(x), n(y), " rotate(%s)" % n(turn) if turn else "", ("-%.3f" if flip else "%.3f") % s, "%.3f" % s, body)


def shape(d, fill, shade="", shine="", line=1.0, depth=.28):
    """A solid: flat fill, one shade plane, one light edge, then the ink outline."""
    _uid[0] += 1
    uid = "c%d" % _uid[0]
    out = '<path d="%s" fill="%s"/>' % (d, color(fill))
    if shade or shine:
        out = '<clipPath id="%s"><path d="%s"/></clipPath>' % (uid, d) + out + '<g clip-path="url(#%s)">' % uid
        if shade:
            out += '<path d="%s" fill="%s"/>' % (shade, dark(fill, depth))
        if shine:
            out += '<path d="%s" fill="%s"/>' % (shine, light(fill))
        out += "</g>"
    if line:
        out += '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (
            d, color("INK"), lw(line))
    return out


def flat(d, fill, opacity=1):
    return '<path d="%s" fill="%s"%s/>' % (d, color(fill), "" if opacity == 1 else ' opacity="%s"' % opacity)


def stroke(d, c="INK", k=1.0, w=None, dash="", opacity=1):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"%s%s/>' % (
        d, color(c), lw(k) if w is None else n(w), ' stroke-dasharray="%s"' % dash if dash else "",
        "" if opacity == 1 else ' opacity="%s"' % opacity)


def limb(d, c, w):
    """A tube with an ink outline: arms, legs, straps, handles."""
    return stroke(d, "INK", w=w + 2 * LINE / _scale[-1]) + stroke(d, c, w=w)


def oval(x, y, rx, ry=None):
    ry = rx if ry is None else ry
    return "M%s,%s a%s,%s 0 1 0 %s,0 a%s,%s 0 1 0 %s,0 Z" % (n(x - rx), n(y), n(rx), n(ry), n(2 * rx), n(rx), n(ry), n(-2 * rx))


def box(x, y, w, h, r=8):
    return "M%s,%s h%s a%s,%s 0 0 1 %s,%s v%s a%s,%s 0 0 1 -%s,%s h-%s a%s,%s 0 0 1 -%s,-%s v-%s a%s,%s 0 0 1 %s,-%s Z" % tuple(
        n(v) for v in (x + r, y, w - 2 * r, r, r, r, r, h - 2 * r, r, r, r, r, w - 2 * r, r, r, r, r, h - 2 * r, r, r, r, r))


# ---------------------------------------------------------------- lettering

SMALLEST = 26       # 13px once the README shows the strip at half size
_texts = []


def width(text, size, face="body"):
    f = LETTERING[face]
    total = 0
    for i, ch in enumerate(text):
        if ch not in f["glyphs"]:
            raise SystemExit("Infographic Kit: no lettering for %r in %r" % (ch, text))
        total += f["glyphs"][ch][0] + f["kern"].get(text[i:i + 2], 0)
    return total * size / 1000


def lettering(runs, x, y, size, face="body", anchor="middle", outline=0):
    """runs: a string plus color, or a list of (string, color)."""
    if size < SMALLEST:
        raise SystemExit("Infographic Kit: %r is set at %s; the smallest lettering is %s." % (runs, size, SMALLEST))
    f = LETTERING[face]
    whole = "".join(t for t, _ in runs)
    _texts.append(whole)
    pen = x - width(whole, size, face) * {"start": 0, "middle": .5, "end": 1}[anchor]
    k = size / 1000
    under, over, i = "", "", 0
    for text, c in runs:
        for ch in text:
            w, d = f["glyphs"][ch]
            if d:
                tag = '<path transform="translate(%s %s) scale(%.4f)" d="%s" ' % (n(pen), n(y), k, d)
                if outline:
                    under += tag + 'fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (
                        color("INK"), color("INK"), n(outline * 2 / k))
                over += tag + 'fill="%s"/>' % color(c)
            pen += (w + f["kern"].get(whole[i:i + 2], 0)) * k
            i += 1
    return under + over


def words(text, x, y, size=30, c="INK", face="title", anchor="middle", outline=0):
    return lettering([(text, c)], x, y, size, face, anchor, outline)


def markup(line, base="TEXT"):
    """'{INFO|GogoLoot} {SEPARATOR|//} You won {EPIC|[Blade]}.' as colored runs. {MONEY|1g 23s 40c} colors its coins."""
    runs = []
    for piece in re.split(r"(\{[A-Z_]+\|[^}]*\})", line):
        hit = re.match(r"\{([A-Z_]+)\|([^}]*)\}", piece)
        if not hit:
            if piece:
                runs.append((piece, base))
        elif hit.group(1) == "MONEY":
            for part in re.findall(r"[\d,]+|[gsc]|\s+", hit.group(2)):
                runs.append((part, {"g": "GOLD", "s": "SILVER", "c": "COPPER"}.get(part, base)))
        else:
            runs.append((hit.group(2), hit.group(1)))
    return runs


# ---------------------------------------------------------------- the strip

PANEL_W, PANEL_H, HEADER, CAPTION, GAP, EDGE = 496, 664, 80, 158, 28, 28
W, H = EDGE * 2 + PANEL_W * 3 + GAP * 2, EDGE * 2 + PANEL_H
GROUND = 452        # where feet stand, inside a panel
MOODS = {
    "trouble": dict(strong="TROUBLE", text="TROUBLE_TEXT", sky=("RED", .62), floor=("RED", .40), ray=("RED", .72)),
    "help": dict(strong="HELP", text="HELP_TEXT", sky=("HELP", .66), floor=("HELP", .46), ray=("HELP", .78)),
    "win": dict(strong="WIN", text="WIN_TEXT", sky=("WIN", .66), floor=("WIN", .42), ray=("BRASS", .62)),
}
ORDER = ("trouble", "help", "win")


def paper(name, t):
    return mix(name, "PAPER", t)


class Panel:
    def __init__(self, number, title):
        self.number, self.title, self.mood = number, title, ORDER[number - 1]
        self.art, self.caption = [], None

    def add(self, *art):
        """Pictures, back to front. y runs from 80 under the title to 506 at the caption; feet stand at GROUND."""
        self.art.extend(art)

    def chat(self, *lines, base="TEXT"):
        """The add-on's real line, broken by hand into at most three lines. base is the channel a sent line is in."""
        self.caption = ("chat", lines, base)

    def result(self, big, small):
        self.caption = ("result", big, small)

    def draw(self):
        m = MOODS[self.mood]
        strong = m["strong"]
        out = backdrop(self.mood)
        out += flat("M0,0 H%d V%d H0 Z" % (PANEL_W, HEADER), strong) + flat("M0,0 H%d V26 H0 Z" % PANEL_W, light(strong, .22))
        out += stroke("M0,%d H%d" % (HEADER, PANEL_W), k=1.2)
        size = 44
        while width(self.title, size, "title") > PANEL_W - 106:
            size -= 1
            if size < 36:
                raise SystemExit("Infographic Kit: the title %r is too long." % self.title)
        out += words(self.title, 88, 55, size, "WHITE", anchor="start", outline=4)
        out += "".join(self.art)
        out += shape(oval(46, 40, 27), "PAPER", line=1) + words(str(self.number), 46, 54, 38, "INK")
        top = PANEL_H - CAPTION
        out += flat("M0,%d H%d V%d H0 Z" % (top, PANEL_W, PANEL_H), "PLATE") + stroke("M0,%d H%d" % (top, PANEL_W), k=1.2)
        out += flat("M0,%d H%d V%d H0 Z" % (top + 3, PANEL_W, top + 9), strong)
        out += self.draw_caption(top, m)
        return out

    def draw_caption(self, top, m):
        if not self.caption:
            raise SystemExit("Infographic Kit: panel %d has no caption." % self.number)
        mid, room = top + 6 + (CAPTION - 6) / 2, PANEL_W - 44
        if self.caption[0] == "result":
            _, big, small = self.caption
            size = 50
            while width(big, size, "title") > room:
                size -= 1
                if size < 38:
                    raise SystemExit("Infographic Kit: the result %r is too long." % big)
            self.fits(small, 27, room)
            return words(big, PANEL_W / 2, mid + 2, size, m["text"]) + words(small, PANEL_W / 2, mid + 44, 27, "QUIET", "body")
        _, lines, base = self.caption
        if len(lines) > 3:
            raise SystemExit("Infographic Kit: panel %d's chat line runs past three lines." % self.number)
        out = ""
        for i, line in enumerate(lines):
            runs = markup(line, base)
            self.fits("".join(t for t, _ in runs), 28, room)
            out += lettering(runs, PANEL_W / 2, mid + 10 + (i - (len(lines) - 1) / 2) * 39, 28)
        return out

    def fits(self, text, size, room):
        if width(text, size) > room:
            raise SystemExit("Infographic Kit: %r is %d wide; a caption line holds %d." % (text, width(text, size), room))


class Strip:
    def __init__(self, name):
        self.name, self.panels = name, []
        _texts.clear()

    def panel(self, title):
        self.panels.append(Panel(len(self.panels) + 1, title))
        return self.panels[-1]

    def svg(self):
        if len(self.panels) != 3:
            raise SystemExit("Infographic Kit: a strip is exactly three panels.")
        out = '<rect width="%d" height="%d" rx="36" fill="%s"/>' % (W, H, color("INK"))
        frame = box(0, 0, PANEL_W, PANEL_H, 22)
        for i, p in enumerate(self.panels):
            x = EDGE + i * (PANEL_W + GAP)
            out += '<g transform="translate(%d %d)"><clipPath id="p%d"><path d="%s"/></clipPath><g clip-path="url(#p%d)">%s</g>' % (
                x, EDGE, i, frame, i, p.draw())
            out += '<path d="%s" fill="none" stroke="%s" stroke-width="6"/></g>' % (frame, color("PAPER"))
        for i in (1, 2):
            x = EDGE + i * (PANEL_W + GAP) - GAP / 2
            out += '<g transform="translate(%s 306)">%s%s</g>' % (
                n(x), shape(oval(0, 0, 29), "BRASS", "M-40,8 Q0,34 40,8 V40 H-40 Z"), stroke("M-6,-12 L7,0 L-6,12", k=1.7))
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
                % (W, H, W, H, self.name.replace("&", "&amp;")) + out + "</svg>\n")

    def save(self, path):
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.svg())
        print("Drew %s" % path)


# ---------------------------------------------------------------- backdrops

def backdrop(mood):
    """Paper tinted by the mood, a sunburst, a floor. Never scenery: the picture is the prop."""
    m = MOODS[mood]
    sky, floor, ray = paper(*m["sky"]), paper(*m["floor"]), paper(*m["ray"])
    far = mix(sky, floor, .75)
    cx, cy = PANEL_W / 2, 330
    out = flat("M0,0 H%d V%d H0 Z" % (PANEL_W, PANEL_H), sky)
    for i in range(14):
        a, b = math.radians(i * 360 / 14), math.radians(i * 360 / 14 + 12.5)
        out += flat("M%s,%s L%s,%s L%s,%s Z" % tuple(n(v) for v in (
            cx, cy, cx + 640 * math.cos(a), cy + 640 * math.sin(a), cx + 640 * math.cos(b), cy + 640 * math.sin(b))), ray)
    for row in range(7):                        # halftone, thinning out down the right edge
        for col in range(9):
            r = 6.5 - row * .55 - col * .5
            if r > 1:
                out += flat(oval(PANEL_W - 12 - col * 19 - (row % 2) * 9.5, 100 + row * 17, r), far)
    out += flat("M0,418 Q%d,404 %d,418 V%d H0 Z" % (PANEL_W / 2, PANEL_W, PANEL_H), floor)
    out += flat("M0,418 Q%d,404 %d,418 V424 Q%d,410 0,424 Z" % (PANEL_W / 2, PANEL_W, PANEL_W / 2), mix(floor, "INK", .25))
    return out


def shadow(x, y, w):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity=".28"/>' % (n(x), n(y), n(w), n(w * .16), color("INK"))


# ---------------------------------------------------------------- parts
# Each is centered on 0,0 and about 100 across, unless it says otherwise. Two to six
# solids, one shade plane, one light edge. Draw a missing part here, never in a strip.

def spark(c="BRASS"):
    """The avatars' hollow gold sparkle, 40 across."""
    return shape("M0,-20 Q3,-4 20,0 Q3,4 0,20 Q-3,4 -20,0 Q-3,-4 0,-20 Z", c, line=.7)


def check():
    return shape(oval(0, 0, 24), "WIN", "M-30,8 Q0,26 30,8 V30 H-30 Z") + stroke("M-10,1 L-3,9 L11,-8", "WHITE", 1.4)


def cross():
    return shape(oval(0, 0, 24), "TROUBLE", "M-30,8 Q0,26 30,8 V30 H-30 Z") + stroke("M-8,-8 L8,8 M8,-8 L-8,8", "WHITE", 1.4)


def alert():
    """The exclamation mark: 30 wide, 80 tall."""
    return shape("M-13,-42 Q0,-50 13,-42 L7,10 Q0,15 -7,10 Z", "TROUBLE", "M3,-50 H20 V20 H0 Z") + shape(oval(0, 30, 10), "TROUBLE")


def rush(c="WHITE"):
    """Speed lines trailing off to the left, 100 wide."""
    return "".join(stroke("M%d,%d H%d" % (x, y, x + w), "INK", 2.8) + stroke("M%d,%d H%d" % (x, y, x + w), c, 1.3)
                   for x, y, w in ((-50, -30, 78), (-24, 0, 62), (-50, 30, 88)))


def cursor():
    """The tip is at 0,0."""
    return shape("M0,0 L0,66 L16,52 L27,78 L41,72 L30,47 L51,46 Z", "WHITE", "M0,66 L51,46 L51,90 H0 Z", depth=.16)


def click():
    """Three ticks around a cursor's tip at 0,0."""
    return "".join(stroke(d, "INK", 2.8) + stroke(d, "BRASS", 1.4) for d in ("M-12,-20 L-20,-38", "M8,-22 L14,-41", "M-23,-3 L-42,-9"))


def coin():
    return shape(oval(0, 0, 40), "BRASS", "M-6,-44 Q46,-10 2,44 H60 V-60 Z") + stroke(oval(0, 0, 26), dark("BRASS"), .8) + \
        flat("M0,-15 L13,0 L0,15 L-13,0 Z", dark("BRASS")) + flat("M-31,-12 Q-27,-27 -12,-32 L-10,-26 Q-22,-22 -25,-10 Z", light("BRASS", .7))


def coins(metal="GOLD", count=4):
    """A stack standing on 0,0. metal is GOLD, SILVER or COPPER."""
    out = ""
    for i in range(count):
        x, y = (0, 7, -5, 4, -3, 6)[i % 6], -i * 21
        out += shape("M%d,%d V%d A46,15 0 0 0 %d,%d V%d Z" % (x - 46, y - 32, y - 12, x + 46, y - 12, y - 32), metal,
                     "M%d,%d H%d V%d H%d Z" % (x + 12, y - 40, x + 60, y + 12, x + 12))
        out += shape(oval(x, y - 32, 46, 15), light(metal, .3))
    return out


def gem(c="UNCOMMON"):
    return shape("M-24,-34 H24 L46,-8 L0,42 L-46,-8 Z", c, "M14,-8 H60 L0,50 Z", "M-24,-34 L-46,-8 H-14 L-6,-34 Z") + \
        stroke("M-46,-8 H46 M-14,-8 L0,42 L14,-8 L6,-34 M-14,-8 L-6,-34", k=.6)


def potion(c="RED"):
    return shape("M-13,-30 V-12 Q-38,0 -36,24 Q-34,44 0,44 Q34,44 36,24 Q38,0 13,-12 V-30 Z", light(c, .72)) + \
        shape("M-34,12 Q-16,4 0,12 Q18,20 35,12 Q40,44 0,44 Q-40,44 -34,12 Z", c, "M12,0 H50 V50 H-6 Q22,38 12,0 Z", line=.7) + \
        shape(box(-19, -40, 38, 13, 5), "STEEL") + shape(box(-11, -54, 22, 16, 4), "WOOD") + stroke("M-23,14 Q-22,4 -14,-1", "WHITE", 1)


def bottle():
    """Water, 50 wide and 124 tall."""
    return shape("M-10,-46 Q-25,-36 -25,-16 V46 Q-25,58 -13,58 H13 Q25,58 25,46 V-16 Q25,-36 10,-46 Z", "WATER",
                 "M9,-50 H40 V62 H2 Q16,40 9,-50 Z", "M-17,-24 h7 v72 h-7 Z") + \
        shape("M-25,-8 H25 V32 H-25 Z", "BLUE", "M10,-8 H25 V32 H10 Z", line=.8) + \
        flat("M0,-3 Q12,12 10,18 Q6,27 0,27 Q-6,27 -10,18 Q-12,12 0,-3 Z", "WHITE") + shape(box(-14, -62, 28, 18, 5), "BLUE")


def bread():
    return shape("M-44,18 Q-54,-22 -18,-28 Q4,-36 28,-26 Q54,-16 44,18 Q40,28 0,28 Q-40,28 -44,18 Z", "WOOD", "M-50,8 Q0,22 50,2 V40 H-50 Z") + \
        "".join(stroke("M%d,-20 q10,10 6,24" % x, light("WOOD", .6), 1.3) for x in (-24, -2, 20))


def scroll():
    return shape("M-26,-34 H26 V34 H-26 Z", "PARCHMENT", "M8,-34 H30 V34 H8 Z") + stroke("M-14,-14 H12 M-14,0 H14 M-14,14 H6", "HIDE", .7) + \
        shape(box(-36, -46, 72, 18, 9), "PARCHMENT") + shape(box(-36, 28, 72, 18, 9), "PARCHMENT")


def sword(c="EPIC"):
    """Points up and right. c is the hilt, usually the item's quality."""
    return shape("M-20,8 L36,-50 L52,-52 L50,-36 L-8,20 Z", "STEEL", "M52,-52 L50,-36 L-8,20 L-14,14 Z") + \
        limb("M-22,22 L-40,40", "HIDE", 9) + limb("M-34,2 Q-20,10 -2,34", c, 9) + shape(oval(-43, 43, 9), c)


def axe():
    return limb("M-32,44 L20,-30", "WOOD", 10) + \
        shape("M4,-36 Q28,-62 50,-34 Q56,-10 38,10 Q34,-8 18,-10 Z", "IRON", "M22,-12 Q46,-14 50,-40 L70,20 H20 Z")


def boot():
    return shape("M-26,-44 H12 L14,2 Q42,6 46,30 V38 H-28 Q-20,0 -26,-44 Z", "LEATHER", "M-28,18 Q10,30 50,16 V40 H-30 Z") + \
        shape("M-30,34 H48 V46 H-30 Z", "HIDE") + shape(box(-32, -50, 50, 16, 6), "LEATHER") + stroke("M-6,-20 L12,-24 M-6,-6 L13,-10", "PARCHMENT", .9)


def fishbone():
    return stroke("M-14,0 H36", "INK", 3.4) + stroke("M-2,-18 V18 M14,-15 V15 M28,-11 V11", "INK", 2.8) + stroke("M-14,0 H36", "BONE", 1.6) + \
        stroke("M-2,-18 V18 M14,-15 V15 M28,-11 V11", "BONE", 1.1) + shape("M36,0 L54,-20 L50,0 L54,20 Z", "BONE") + \
        shape("M-12,-22 Q-44,-22 -54,0 Q-44,22 -12,22 Q-4,0 -12,-22 Z", "BONE", "M-60,8 Q-30,16 0,6 V30 H-60 Z") + \
        stroke("M-37,-8 l9,9 m0,-9 l-9,9", k=.8)


def tusk():
    return shape("M-36,34 Q-34,-30 40,-46 Q2,-14 0,34 Q-18,46 -36,34 Z", "BONE", "M-14,50 Q-14,-6 44,-50 L50,50 Z") + \
        stroke("M-34,16 Q-18,26 -1,16", "HIDE", .8)


def tunic(c="UNCOMMON"):
    return shape("M-18,-40 Q0,-26 18,-40 L48,-20 L36,6 L25,0 V42 H-25 V0 L-36,6 L-48,-20 Z", c, "M10,-40 H60 V50 H6 Q18,0 10,-40 Z") + \
        shape("M-25,14 H25 V26 H-25 Z", "LEATHER", line=.7) + flat(box(-8, 13, 16, 14, 3), "BRASS")


def shield(c="BLUE"):
    return shape("M0,-46 Q20,-34 40,-34 Q44,18 0,48 Q-44,18 -40,-34 Q-20,-34 0,-46 Z", "STEEL", "M0,-60 H60 V60 H0 Z") + \
        shape("M0,-31 Q14,-23 27,-22 Q29,14 0,33 Q-29,14 -27,-22 Q-14,-23 0,-31 Z", c, "M0,-40 H40 V40 H0 Z", line=.7)


def star(c="BRASS"):
    pts = " L".join("%s,%s" % (n(r * math.sin(math.radians(i * 36))), n(-r * math.cos(math.radians(i * 36))))
                    for i, r in enumerate([46, 21] * 5))
    return shape("M" + pts + " Z", c, "M0,-50 H60 V60 H0 L0,20 Z")


def paw(c="CLOTH"):
    return shape("M0,-4 Q22,-2 30,22 Q32,40 14,38 Q0,34 -14,38 Q-32,40 -30,22 Q-22,-2 0,-4 Z", c, "M6,-10 H50 V50 H4 Z") + \
        "".join(shape(oval(x, y, 11, 14), c) for x, y in ((-36, -4), (-15, -28), (15, -28), (36, -4)))


def skull():
    """The body you loot, 130 across."""
    bones = "".join(limb(d, "BONE", 13) for d in ("M-54,-26 L54,40", "M54,-26 L-54,40"))
    ends = "".join(shape(oval(x, y, 11), "BONE") for x, y in ((-60, -22), (-50, -36), (60, -22), (50, -36), (-60, 36), (-50, 50), (60, 36), (50, 50)))
    return bones + ends + shape("M-46,-14 Q-46,-60 0,-60 Q46,-60 46,-14 Q46,8 28,16 V34 Q0,44 -28,34 V16 Q-46,8 -46,-14 Z", "BONE",
                                "M20,-64 Q38,-20 14,50 H70 V-70 Z") + \
        flat(oval(-18, -10, 13, 14), "INK") + flat(oval(18, -10, 13, 14), "INK") + flat("M0,4 L8,18 H-8 Z", "INK") + \
        stroke("M-12,26 V36 M0,28 V38 M12,26 V36", k=.8)


def monster(c="RED", scared=False):
    """A round, horned mob: 100 across."""
    out = "".join(shape(d, "BONE") for d in ("M-34,-24 Q-60,-34 -52,-64 Q-34,-54 -14,-40 Z", "M34,-24 Q60,-34 52,-64 Q34,-54 14,-40 Z"))
    out += shape(oval(0, 0, 44), c, "M10,-50 Q48,0 -14,50 H70 V-60 Z")
    out += shape(oval(-16, -6, 12), "WHITE", line=.7) + shape(oval(16, -6, 12), "WHITE", line=.7)
    out += flat(oval(-13, -4, 5), "INK") + flat(oval(13, -4, 5), "INK")
    if scared:
        return out + stroke("M-30,-22 L-12,-27 M30,-22 L12,-27", k=1.3) + shape(oval(0, 22, 9, 11), "INK")
    return out + stroke("M-30,-26 L-8,-14 M30,-26 L8,-14", k=1.6) + shape("M-20,16 Q0,10 20,16 Q14,32 0,32 Q-14,32 -20,16 Z", "INK") + \
        flat("M-14,15 L-9,24 L-4,14 Z M14,15 L9,24 L4,14 Z", "WHITE")


SKINS = {"WARRIOR": "FAIR", "PALADIN": "TAN", "HUNTER": "TROLL", "ROGUE": "GOBLIN", "PRIEST": "FAIR", "SHAMAN": "ORC", "MAGE": "FAIR",
         "WARLOCK": "TAN", "DRUID": "DEEP", "DEATHKNIGHT": "FAIR", "MONK": "FAIR"}
HAIRS = {"WARRIOR": "BROWN", "PALADIN": "BLOND", "HUNTER": "PINK", "ROGUE": "RAVEN", "PRIEST": "BLOND", "SHAMAN": "RAVEN", "MAGE": "GRAY",
         "WARLOCK": "RAVEN", "DRUID": "GINGER", "DEATHKNIGHT": "GRAY", "MONK": "RAVEN"}


def hero(job="MAGE", mood="happy"):
    """A player: head and shoulders, in their class color, standing on 0,0. 110 wide, 150 tall. The same class always looks the same."""
    skin, hair = SKINS[job], HAIRS[job]
    out = ""
    if job in ("WARLOCK", "ROGUE", "PRIEST"):       # hood behind the head
        out += shape("M-50,-40 Q-60,-138 0,-150 Q60,-138 50,-40 Z", job, "M16,-160 H70 V-30 H22 Q40,-90 16,-160 Z")
    out += shape("M-56,0 Q-56,-46 -22,-48 H22 Q56,-46 56,0 Z", job, "M20,-50 H60 V2 H26 Z")
    out += shape("M-15,-50 L0,-28 L15,-50 Z", light(job, .55) if job != "PRIEST" else "BRASS", line=.7)
    if job in ("HUNTER", "ROGUE", "SHAMAN"):
        for k in (-1, 1):
            out += shape("M%d,-94 L%d,-112 L%d,-76 Z" % (36 * k, 72 * k, 38 * k), skin)
    out += shape(oval(0, -86, 42, 40), skin, "M18,-130 Q44,-86 6,-44 H60 V-130 Z", depth=.18)
    if job in ("WARLOCK", "ROGUE", "PRIEST"):
        out += shape("M-42,-88 Q-40,-128 0,-128 Q40,-128 42,-88 Q26,-110 0,-110 Q-26,-110 -42,-88 Z", hair, line=.8)
    else:
        out += shape("M-44,-82 Q-52,-132 0,-132 Q52,-132 44,-82 Q36,-104 14,-106 Q-4,-98 -24,-106 Q-38,-100 -44,-82 Z", hair,
                     "M18,-140 H60 V-70 H34 Z")
    if job == "MAGE":
        out += shape("M-34,-116 Q-20,-150 14,-182 Q20,-150 36,-116 Z", job, "M8,-182 H50 V-110 H14 Z") + \
            shape("M-66,-108 Q0,-134 66,-108 Q60,-96 0,-108 Q-60,-96 -66,-108 Z", job)
    if job == "WARRIOR":
        out += shape("M-46,-96 Q-48,-138 0,-138 Q48,-138 46,-96 Q0,-114 -46,-96 Z", "STEEL", "M14,-140 H60 V-80 H20 Z") + \
            shape("M-8,-110 V-150 Q0,-158 8,-150 V-110 Z", job)
    if job == "PALADIN":
        out += shape("M-46,-98 Q0,-120 46,-98 V-114 Q0,-136 -46,-114 Z", "BRASS", "M14,-140 H60 V-80 H20 Z") + shape(oval(0, -118, 8), job, line=.7)
    if job == "SHAMAN":
        out += shape("M-46,-98 Q0,-116 46,-98 V-110 Q0,-128 -46,-110 Z", job) + shape("M24,-114 Q30,-152 50,-160 Q52,-132 34,-108 Z", "WHITE")
    if job == "HUNTER":
        out += shape("M-50,-106 Q-30,-150 22,-140 L62,-108 Q0,-122 -50,-106 Z", job, "M16,-140 L62,-108 H10 Z") + \
            shape("M-20,-134 Q-34,-162 -58,-162 Q-52,-134 -30,-122 Z", "RED")
    if job == "DRUID":
        for k in (-1, 1):
            out += limb("M%d,-124 Q%d,-146 %d,-162 M%d,-144 L%d,-150" % (22 * k, 28 * k, 48 * k, 32 * k, 52 * k), "BONE", 7)
        out += shape("M0,-112 Q-16,-126 0,-142 Q16,-126 0,-112 Z", "LEAF", line=.8)
    return out + face(0, -82, mood)


def face(x, y, mood):
    """happy, joy, worried, shock, angry or bored: dot eyes, brows and one mouth."""
    e = lambda d, k=1.0: '<g transform="translate(%s %s)">%s</g>' % (n(x), n(y), d)
    dots = flat(oval(-15, -2, 5.5, 7.5), "INK") + flat(oval(15, -2, 5.5, 7.5), "INK") + flat(oval(-17, -5, 2), "WHITE") + flat(oval(13, -5, 2), "WHITE")
    if mood == "joy":
        return e(stroke("M-22,1 Q-15,-9 -8,1 M8,1 Q15,-9 22,1") + shape("M-14,10 H14 Q12,28 0,28 Q-12,28 -14,10 Z", "INK", line=.8) +
                 flat("M-8,23 Q0,16 8,23 Q0,29 -8,23 Z", "RED"))
    if mood == "happy":
        return e(dots + stroke("M-12,12 Q0,24 12,12"))
    if mood == "worried":
        return e(dots + stroke("M-24,-13 L-10,-19 M24,-13 L10,-19", k=.9) + stroke("M-12,20 Q-6,11 0,17 Q6,23 12,15") +
                 shape("M34,-34 Q45,-18 42,-11 Q34,-4 27,-11 Q24,-18 34,-34 Z", "WATER", line=.7))
    if mood == "shock":
        eyes = "".join(shape(oval(k * 16, -4, 11, 13), "WHITE", line=.7) + flat(oval(k * 16, -3, 4), "INK") for k in (-1, 1))
        return e(eyes + shape(oval(0, 20, 8, 10), "INK", line=.6))
    if mood == "angry":
        return e(dots + stroke("M-25,-18 L-8,-11 M25,-18 L8,-11", k=1.2) + stroke("M-11,19 Q0,9 11,19"))
    if mood == "bored":
        return e(dots + stroke("M-24,-8 H-6 M6,-8 H24", k=1.3) + stroke("M-10,16 H10"))
    raise SystemExit("Infographic Kit: no face for %r." % mood)


def bag(full=False):
    """The player's backpack, standing on 0,0: 180 wide, 170 tall. full bulges it and pops the seams."""
    out = limb("M-28,-150 Q-28,-184 0,-184 Q28,-184 28,-150", "HIDE", 12)
    body = "M-74,-10 Q-98,-90 -62,-140 Q0,-176 62,-140 Q98,-90 74,-10 Q0,12 -74,-10 Z" if full else \
        "M-66,-8 Q-78,-90 -56,-138 Q0,-164 56,-138 Q78,-90 66,-8 Q0,6 -66,-8 Z"
    out += shape(body, "LEATHER", "M28,-180 Q66,-80 30,20 H120 V-180 Z", "M-64,-110 Q-58,-132 -38,-142 L-32,-134 Q-50,-124 -54,-104 Z")
    out += shape(box(-46, -66, 92, 52, 14), "LEATHER", "M14,-70 H60 V0 H18 Z")
    out += shape("M-70,-104 Q-66,-146 0,-160 Q66,-146 70,-104 Q0,-70 -70,-104 Z", mix("LEATHER", "WOOD", .6), "M26,-170 H90 V-70 H30 Q50,-120 26,-170 Z")
    out += shape(box(-13, -98, 26, 34, 6), "BRASS", "M3,-100 H20 V-60 H3 Z")
    if full:
        out += stroke("M-80,-50 l-12,-5 m10,17 l-13,2 M80,-50 l12,-5 m-10,17 l13,2", k=.9)
    return out


def sack():
    """GogoLoot's purple loot sack, standing on 0,0: 170 wide, 170 tall, the mouth open at the top."""
    return shape(oval(0, -138, 52, 17), "NIGHT") + \
        shape("M-52,-138 Q0,-112 52,-138 Q50,-118 62,-104 Q100,-50 74,-12 Q0,14 -74,-12 Q-100,-50 -62,-104 Q-50,-118 -52,-138 Z",
              mix("EPIC", "HELP", .3), "M26,-150 Q78,-60 24,20 H120 V-150 Z", "M-66,-74 Q-62,-90 -50,-100 L-44,-92 Q-54,-84 -58,-70 Z") + \
        limb("M-54,-110 Q0,-84 54,-110", "BRASS", 9)


def chest(opened=False):
    """Standing on 0,0: 170 wide."""
    out = ""
    if opened:
        out += shape("M-80,-76 Q-84,-140 -56,-146 H56 Q84,-140 80,-76 Z", dark("WOOD", .4)) + shape("M-70,-72 Q0,-112 70,-72 Z", "BRASS")
    else:
        out += shape("M-82,-72 Q-84,-124 -50,-126 H50 Q84,-124 82,-72 Z", "WOOD", "M30,-130 H100 V-60 H36 Z")
    out += shape(box(-82, -78, 164, 78, 8), "WOOD", "M-90,-26 H90 V10 H-90 Z")
    for x in (-62, 46):
        out += shape("M%d,-78 h16 V0 h-16 Z" % x, "BRASS", line=.8)
    return out + shape(box(-17, -90, 34, 38, 7), "BRASS", "M4,-90 H20 V-50 H4 Z") + flat(oval(0, -74, 5), "INK") + flat("M-3,-74 H3 L4,-60 H-4 Z", "INK")


def portal():
    """Magic Eraser's portal, 200 wide, lying on the floor at 0,0."""
    return shape(oval(0, 0, 100, 27), "EPIC") + flat(oval(0, 2, 80, 20), light("EPIC", .5)) + flat(oval(0, 4, 62, 15), dark("EPIC", .7)) + flat(oval(0, 7, 38, 8), "INK")


def slot(quality=None, icon="", count=""):
    """A bag slot, 92 across, ringed in the item's quality color. icon is a placed part; an empty slot is a dashed one."""
    if not icon:
        return flat(box(-46, -46, 92, 92, 14), "SLOT", .16) + stroke(box(-44, -44, 88, 88, 13), "WIN", 1, dash="13 11")
    out = shape(box(-46, -46, 92, 92, 14), "SLOT") + stroke(box(-39, -39, 78, 78, 9), quality or "IRON", 1.1) + icon
    return out + (words(count, 38, 38, 30, "WHITE", anchor="end", outline=3.5) if count else "")


def window(w, h, title="", edge="BRASS"):
    """An in-game window, its top left at 0,0. With a title it gets a 48 tall title bar."""
    out = shape(box(0, 0, w, h, 16), "PLATE") + stroke(box(6, 6, w - 12, h - 12, 11), edge, .7)
    if title:
        out += words(title, 22, 38, 28, "TITLE", anchor="start") + stroke("M8,52 H%s" % n(w - 8), edge, .5)
    return out


def button(w, text, c="HELP"):
    """Centered on 0,0, 54 tall."""
    return shape(box(-w / 2, -27, w, 54, 13), c, "M%s,8 H%s V40 H%s Z" % (n(-w / 2), n(w / 2), n(-w / 2)), depth=.2) + \
        words(text, 0, 10, 30, "WHITE", outline=3)


def key(text):
    return shape(box(-36, -30, 72, 72, 13), "STONE") + shape(box(-36, -38, 72, 66, 13), "PAPER") + words(text, 0, 8, 38)


def bubble(text, tail=-1, c="INK"):
    """A speech bubble centered on 0,0. The tail drops to the left (-1) or right (1)."""
    lines = text.split("\n")
    w, h = max(width(t, 32, "title") for t in lines) + 48, len(lines) * 36 + 28
    k = tail * w * .22
    d = box(-w / 2, -h / 2, w, h, min(28, h / 2))
    out = shape("M%s,%s L%s,%s L%s,%s Z" % tuple(n(v) for v in (k - 14, h / 2 - 6, k + tail * 22, h / 2 + 32, k + 14, h / 2 - 6)), "WHITE")
    out += shape(d, "WHITE") + flat("M%s,%s h28 v7 h-28 Z" % (n(k - 14), n(h / 2 - 9)), "WHITE")
    return out + "".join(words(t, 0, -h / 2 + 44 + i * 36, 32, c) for i, t in enumerate(lines))


def boom(text, c="BRASS"):
    """A comic sound effect on a burst: one word."""
    half = width(text, 46, "title") / 2 + 34
    pts = " L".join("%s,%s" % (n(half * r * math.cos(math.radians(i * 15))), n(half * .62 * r * math.sin(math.radians(i * 15))))
                    for i, r in enumerate([1.22, .92] * 12))
    return shape("M" + pts + " Z", c, "M-400,16 Q0,60 400,6 V300 H-400 Z", depth=.18) + words(text, 0, 16, 46, "WHITE", outline=5)


def bar(w, share, c="HEALTH"):
    """A unit bar, its left end at 0,0, 24 tall."""
    return shape(box(0, -12, w, 24, 11), "SLOT") + (flat(box(4, -8, max(16, (w - 8) * share), 16, 8), c) if share else "")


def puff(c="WHITE"):
    """A cloud of dust or a poof, 120 across."""
    return shape("M-48,22 Q-66,10 -52,-8 Q-52,-32 -26,-28 Q-8,-50 14,-32 Q40,-38 44,-12 Q66,0 48,20 Q36,36 12,28 Q-10,40 -26,28 Q-40,32 -48,22 Z", c,
                 "M-70,12 Q0,30 70,4 V50 H-70 Z", depth=.14)


def swoosh(d, c="HELP"):
    """The path something flew along: ink under color."""
    return stroke(d, "INK", 3.2) + stroke(d, light(c, .25), 1.7)


def stall(roof="RED", keeper="MONK"):
    """A merchant at their stall, its counter's foot at 0,0: 280 wide, 290 tall."""
    out = limb("M-112,-90 V-262", "WOOD", 12) + limb("M112,-90 V-262", "WOOD", 12) + '<g transform="translate(0 -84)">%s</g>' % hero(keeper)
    out += shape(box(-118, -96, 236, 96, 8), "WOOD", "M-130,-34 H130 V10 H-130 Z") + stroke("M-60,-76 V-4 M0,-76 V-4 M60,-76 V-4", k=.7)
    out += shape(box(-130, -106, 260, 26, 9), mix("WOOD", "PARCHMENT", .4))
    for i in range(5):
        x = -135 + i * 54
        out += shape("M%d,-270 H%d V-214 A27,24 0 0 1 %d,-214 Z" % (x, x + 54, x), roof if i % 2 == 0 else "WHITE", "M%d,-222 h54 v40 h-54 Z" % x)
    return out + shape(box(-141, -286, 282, 22, 8), "WOOD")
