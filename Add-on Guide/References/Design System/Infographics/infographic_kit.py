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
    "EMOTE": "#FF8040", "CHANNEL": "#FFC0C0", "LOOT": "#00AA00", "QUEST": "#FFFF00",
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
FINE = .55          # the share of it a small icon inside a bigger part gets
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
        """The add-on's real line, broken by hand into at most four lines. base is the channel a sent line is in."""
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
        if len(lines) > 4:
            raise SystemExit("Infographic Kit: panel %d's chat line runs past four lines." % self.number)
        size, step = (26, 34) if len(lines) == 4 else (28, 39)
        out = ""
        for i, line in enumerate(lines):
            runs = markup(line, base)
            self.fits("".join(t for t, _ in runs), size, room)
            out += lettering(runs, PANEL_W / 2, mid + 10 + (i - (len(lines) - 1) / 2) * step, size)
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


def sheet():
    """A blank scroll, for rows of icons."""
    return shape("M-26,-34 H26 V34 H-26 Z", "PARCHMENT", "M18,-34 H30 V34 H18 Z") + \
        shape(box(-36, -46, 72, 14, 7), "PARCHMENT") + shape(box(-36, 32, 72, 14, 7), "PARCHMENT")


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


def shield(c="BLUE", broken=False):
    crack = stroke("M6,-48 L-8,-20 L12,-2 L-10,18 L2,50", "INK", 3.4) + stroke("M6,-48 L-8,-20 L12,-2 L-10,18 L2,50", "PAPER", 1.3) if broken else ""
    return shape("M0,-46 Q20,-34 40,-34 Q44,18 0,48 Q-44,18 -40,-34 Q-20,-34 0,-46 Z", "STEEL", "M0,-60 H60 V60 H0 Z") + \
        shape("M0,-31 Q14,-23 27,-22 Q29,14 0,33 Q-29,14 -27,-22 Q-14,-23 0,-31 Z", c, "M0,-40 H40 V40 H0 Z", line=.7) + crack


def bow(c="UNCOMMON"):
    return stroke("M-30,-44 L44,30", "INK", 1.6) + stroke("M-30,-44 L44,30", "WHITE", .7) + \
        limb("M-32,-46 Q48,-50 46,32", "WOOD", 11) + limb("M14,-30 Q28,-20 32,-8", c, 13)


def pick():
    return limb("M-34,44 L16,-16", "WOOD", 10) + shape("M-26,-40 Q16,-48 34,-32 Q52,-12 46,30 Q34,-2 18,-16 Q4,-30 -26,-40 Z", "STEEL", "M20,-40 L4,-14 L50,40 L70,-20 Z")


def pointer(c="LEAF"):
    """The waypoint arrow, pointing up."""
    return shape("M0,-54 L40,44 L0,22 L-40,44 Z", c, "M0,-60 V22 L50,60 V-60 Z", "M-4,-34 L-28,28 L-22,26 L-4,-14 Z")


def chart(w, h, marks=""):
    """A zone map on parchment, centered on 0,0. marks are placed parts, dotted trails and numbers."""
    a, b = w / 2, h / 2
    out = shape(box(-a, -b, w, h, 12), "PARCHMENT")
    _uid[0] += 1
    out += '<clipPath id="c%d"><path d="%s"/></clipPath><g clip-path="url(#c%d)">' % (_uid[0], box(-a + 10, -b + 10, w - 20, h - 20, 8), _uid[0])
    k = lambda *p: " ".join("%s,%s" % (n(p[i] * a), n(p[i + 1] * b)) for i in range(0, len(p), 2))
    out += flat(box(-a, -b, w, h), mix("LEAF", "PARCHMENT", .5)) + flat("M%s Q%s %s Q%s %s L%s Z" % (
        k(-1, .1), k(-.5, -.1), k(-.3, .5), k(-.2, .9), k(.1, 1.1), k(-1, 1.1)), mix("WATER", "PARCHMENT", .4))
    out += flat("M%s Q%s %s L%s Z" % (k(.2, -1.1), k(.3, -.3), k(1.1, -.2), k(1.1, -1.1)), mix("LEAF", "HIDE", .3))
    out += "".join(stroke("M%s l14,-22 l14,22" % k(x, y), "HIDE", .9) for x, y in ((.45, -.6), (.65, -.45), (.7, -.75)))
    return out + "</g>" + stroke(box(-a + 10, -b + 10, w - 20, h - 20, 8), "HIDE", .8) + marks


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


def hero(job="MAGE", mood="happy", wave=False, wear=""):
    """A player: head and shoulders, in their class color, standing on 0,0. 110 wide, 150 tall. The same class always looks the same.
    wave lifts a hand. wear="UNCOMMON" puts the tunic on them, in that quality."""
    skin, hair = SKINS[job], HAIRS[job]
    out = limb("M40,-22 Q70,-34 76,-72", skin if wear else job, 20) + shape(oval(78, -86, 14), skin) if wave else ""
    if job in ("WARLOCK", "ROGUE", "PRIEST"):       # hood behind the head
        out += shape("M-50,-40 Q-60,-138 0,-150 Q60,-138 50,-40 Z", job, "M16,-160 H70 V-30 H22 Q40,-90 16,-160 Z")
    if wear:
        out += shape("M-56,0 Q-56,-46 -22,-48 H22 Q56,-46 56,0 Z", skin, "M20,-50 H60 V2 H26 Z", depth=.18)
        out += shape("M-22,-48 H22 Q50,-46 57,-18 L38,-11 L36,0 H-36 L-38,-11 L-57,-18 Q-50,-46 -22,-48 Z", wear, "M14,-50 H60 V2 H18 Z")
        out += shape("M-15,-50 L0,-31 L15,-50 Z", skin, line=.7)
        out += shape("M-36,-16 H36 V-5 H-36 Z", "LEATHER", line=.7) + flat(box(-7, -17, 14, 13, 3), "BRASS")
    else:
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


def herb():
    return limb("M0,44 V-6", "LEAF", 6) + shape("M0,14 Q-40,16 -44,-18 Q-8,-16 0,14 Z", "LEAF") + shape("M0,4 Q40,4 44,-30 Q8,-28 0,4 Z", "LEAF", "M0,4 L44,-30 V20 H0 Z") + \
        "".join(shape(oval(x, y, 11), "CLOTH", line=.8) for x, y in ((-12, -26), (12, -26), (0, -42))) + shape(oval(0, -27, 8), "BRASS", line=.7)


def lotus(mood=None, rooted=True):
    """A Black Lotus, standing on 0,0: 150 wide, 190 tall. With a mood it is Come & Get It's mascot. rooted=False takes away its dirt."""
    deep, rich = dark("EPIC", .42), dark("EPIC", .22)
    petal = lambda angle, c: '<g transform="translate(0 -112) rotate(%d)">%s</g>' % (angle, shape(
        "M0,4 C-46,-16 -36,-52 0,-72 C36,-52 46,-16 0,4 Z", c, "M2,-76 Q20,-34 0,6 H50 V-76 Z", "M-5,-60 Q-25,-44 -25,-28 L-19,-29 Q-18,-42 -4,-54 Z"))
    with at(1 / .75):                           # its petals sit close together, so a lighter outline
        out = limb("M0,-4 Q5,-40 0,-90", "LEAF", 11)
        out += shape("M-2,-8 Q-34,-52 -72,-38 Q-54,0 -2,-8 Z", "LEAF", "M-72,-34 Q-36,-22 -2,-6 L-40,10 Z")
        out += shape("M2,-8 Q34,-52 72,-38 Q54,0 2,-8 Z", "LEAF", "M72,-34 Q36,-22 2,-6 L40,10 Z")
        out += "".join(petal(a, deep) for a in (160, 200, 120, 240, 80, 280)) + "".join(petal(a, rich) for a in (40, 320, 0))
        out += shape(oval(0, -112, 31), mix("CLOTH", "WHITE", .35), "M10,-150 Q34,-112 -4,-78 H50 V-150 Z", depth=.16)
        if rooted:
            out += shape("M-58,6 Q-60,-10 -38,-12 Q-26,-24 -8,-16 Q10,-26 26,-14 Q54,-16 58,6 Q0,16 -58,6 Z", "LEATHER", "M-60,2 Q0,10 60,-4 V20 H-60 Z")
        if mood:
            return out + place(lambda: face(0, 0, mood), 0, -113, .72)
        return out + "".join(shape(oval(x, y, 5), "BRASS", line=.6) for x, y in ((0, -112), (-13, -119), (13, -119), (-9, -100), (9, -100)))


def ore():
    """A vein in a rock."""
    return shape("M-50,36 L-44,-4 L-20,-36 L14,-42 L42,-16 L50,36 Z", "STONE", "M14,-42 L20,4 L10,36 H60 V-42 Z", "M-44,-4 L-20,-36 L14,-42 L-6,-20 L-24,0 Z") + \
        "".join(shape(d, "BRASS", line=.7) for d in ("M-26,10 l12,-12 l11,9 l-9,14 Z", "M6,-14 l14,-6 l8,11 l-13,9 Z", "M10,18 l15,-5 l8,11 l-14,6 Z"))


def fish(c="WATER"):
    return shape("M22,0 L50,-24 L44,0 L50,24 Z", c, "M30,0 H60 V30 H30 Z") + \
        shape("M-48,2 Q-24,-34 28,0 Q-24,36 -48,2 Z", c, "M-50,8 Q-6,18 34,0 V40 H-50 Z", "M-34,-8 Q-14,-22 8,-12 L4,-6 Q-14,-14 -28,-2 Z") + flat(oval(-28, -2, 5), "INK")


def meat():
    return limb("M16,16 L40,40", "BONE", 11) + shape(oval(36, 46, 8), "BONE", line=.8) + shape(oval(46, 36, 8), "BONE", line=.8) + \
        shape("M-42,-8 Q-40,-44 -4,-42 Q32,-38 28,2 Q24,30 -6,28 Q-40,26 -42,-8 Z", "RED", "M-46,2 Q0,22 32,-20 V40 H-46 Z", "M-30,-16 Q-26,-32 -10,-34 L-8,-26 Q-20,-24 -23,-12 Z")


def clam(opened=False):
    fan = "M0,34 L-50,-6 Q-56,-26 -36,-30 Q-30,-46 -12,-42 Q0,-54 12,-42 Q30,-46 36,-30 Q56,-26 50,-6 Z"
    ribs = stroke("M0,30 L-32,-24 M0,30 L-11,-36 M0,30 L11,-36 M0,30 L32,-24", dark("PINK", .3), .7)
    pink = mix("PINK", "PARCHMENT", .55)
    if not opened:
        return shape(fan, pink, "M10,-60 H70 V40 H0 Z") + ribs
    return '<g transform="translate(0 -24)">%s</g>' % (shape(fan, light(pink, .5), "M10,-60 H70 V40 H0 Z") + ribs) + \
        shape("M-54,2 Q0,24 54,2 Q50,42 0,44 Q-50,42 -54,2 Z", pink, "M-60,24 Q0,44 60,18 V60 H-60 Z") + \
        shape(oval(0, 2, 15), "WHITE", "M4,-14 Q16,4 -6,18 H24 V-14 Z")


def pearl():
    """A pearl, 100 across."""
    return shape(oval(0, 0, 46), "WHITE", "M14,-50 Q48,4 -26,46 H60 V-60 Z", depth=.2) + flat(oval(-17, -17, 11, 8), "PINK", .35)


def boar():
    return "".join(limb("M%d,18 V40" % x, "HIDE", 11) for x in (-26, -8, 18, 34)) + \
        shape("M-52,2 Q-50,-34 -8,-38 Q38,-42 48,-8 Q50,22 20,24 H-24 Q-46,26 -52,2 Z", "LEATHER", "M-60,8 Q0,24 60,-2 V40 H-60 Z") + \
        shape("M-22,-34 L-6,-52 L4,-38 L18,-50 L24,-36 Z", "HIDE", line=.8) + shape(oval(-52, 6, 13, 11), "PINK", line=.8) + \
        shape("M-42,12 Q-44,-2 -56,-10 Q-34,-8 -32,12 Z", "BONE", line=.7) + flat(oval(-32, -10, 5), "INK")


def pet(mood="happy"):
    """A hunter's cat, head on: 100 across."""
    out = "".join(shape("M%d,-22 L%d,-54 L%d,-36 Z" % (42 * k, 38 * k, 8 * k), "WOOD") for k in (-1, 1))
    out += shape("M-46,-2 Q-46,-40 0,-40 Q46,-40 46,-2 Q44,38 0,40 Q-44,38 -46,-2 Z", "WOOD", "M16,-44 Q40,0 4,44 H60 V-44 Z")
    out += shape("M-24,18 Q-22,4 0,6 Q22,4 24,18 Q20,36 0,36 Q-20,36 -24,18 Z", "PARCHMENT", line=0)
    out += stroke("M-14,-38 V-26 M0,-39 V-22 M14,-38 V-26", "HIDE", 1.1) + flat("M-7,8 H7 L0,16 Z", "INK") + stroke("M0,16 Q-6,26 -14,22 M0,16 Q6,26 14,22", k=.8)
    out += flat(oval(-18, -6, 6, 8), "INK") + flat(oval(18, -6, 6, 8), "INK")
    return out + (stroke("M-30,-22 L-10,-14 M30,-22 L10,-14", k=1.2) if mood == "angry" else "")


def heart(c="RED"):
    return shape("M0,40 Q-46,8 -46,-16 Q-44,-40 -22,-40 Q-6,-40 0,-24 Q6,-40 22,-40 Q44,-40 46,-16 Q46,8 0,40 Z", c, "M16,-44 Q30,0 -8,44 H60 V-44 Z", "M-34,-14 Q-34,-30 -20,-31 L-18,-24 Q-26,-22 -26,-12 Z")


def eye():
    """Tracking: the watching eye in its brass ring."""
    return shape(oval(0, 0, 46), "BRASS", "M10,-50 Q48,0 -10,50 H60 V-50 Z") + shape(oval(0, 0, 35), "NIGHT", line=.8) + \
        shape("M-28,0 Q0,-28 28,0 Q0,28 -28,0 Z", "WHITE", line=.8) + flat(oval(0, 0, 11), "HELP") + flat(oval(0, 0, 5), "INK") + flat(oval(-4, -4, 3), "WHITE")


def fire():
    return shape("M-4,-50 Q34,-20 36,14 Q34,44 0,44 Q-34,44 -36,14 Q-34,-6 -20,-20 Q-16,-6 -8,-6 Q4,-22 -4,-50 Z", "LEGENDARY", "M8,-40 Q30,10 4,46 H50 V-40 Z") + \
        shape("M2,-10 Q20,6 18,22 Q16,38 0,38 Q-18,38 -18,20 Q-14,10 -8,12 Q2,6 2,-10 Z", "GOLD", line=.7)


def frost():
    d = " ".join("M0,0 L%s,%s M%s,%s L%s,%s M%s,%s L%s,%s" % tuple(n(v) for a in (math.radians(i * 60 + 30),) for v in (
        42 * math.cos(a), 42 * math.sin(a), 24 * math.cos(a), 24 * math.sin(a), 38 * math.cos(a + .42), 38 * math.sin(a + .42),
        24 * math.cos(a), 24 * math.sin(a), 38 * math.cos(a - .42), 38 * math.sin(a - .42))) for i in range(6))
    return stroke(d, "INK", 3) + stroke(d, light("WATER", .3), 1.3)


def heal():
    return shape("M-14,-42 H14 V-14 H42 V14 H14 V42 H-14 V14 H-42 V-14 H-14 Z", "LEAF", "M2,-50 H60 V60 H2 Z")


def bolt():
    return shape("M8,-50 L-30,6 H-4 L-12,50 L32,-12 H4 L22,-50 Z", "BRASS", "M22,-50 L4,-12 H32 L-12,50 L-2,0 Z")


def bandage():
    return shape("M-34,-24 H26 V24 H-34 Z", "BONE", "M-40,6 H30 V30 H-40 Z") + shape(oval(26, 0, 17, 24), "BONE") + stroke("M26,-11 a8,11 0 1 0 6,14 M-16,-24 V24", "HIDE", .7)


def arrows():
    return "".join(limb("M%d,40 L%d,-26" % (x, x + 26), "WOOD", 5) + shape("M%d,-22 L%d,-50 L%d,-18 Z" % (x + 14, x + 35, x + 40), "STEEL", line=.8) +
                   shape("M%d,46 l-8,-12 l6,-12 l12,6 Z" % (x + 2), "RED", line=.7) for x in (-40, -14, 10))


def die():
    return shape("M0,-46 L42,-24 V22 L0,46 L-42,22 V-24 Z", "WHITE", "M0,0 L42,-24 V22 L0,46 Z", depth=.2) + stroke("M-42,-24 L0,0 L42,-24 M0,0 V46", k=.7) + \
        "".join(flat(oval(x, y, 5.5, 4.5), "INK") for x, y in ((0, -23), (-30, -2), (-13, 24), (21, 10)))


def quest(mark="!"):
    """The gold mark over a quest giver: '!' to pick up, '?' to hand in."""
    return words(mark, 0, 34, 104, "TITLE", outline=6)


def book(c="HELP"):
    return shape("M-44,-34 Q-20,-46 0,-32 Q20,-46 44,-34 V34 Q20,24 0,38 Q-20,24 -44,34 Z", c) + \
        shape("M-36,-34 Q-16,-42 0,-28 Q16,-42 36,-34 V24 Q16,16 0,28 Q-16,16 -36,24 Z", "PAPER", "M0,-28 Q16,-42 36,-34 V24 Q16,16 0,28 Z", line=.8, depth=.12) + \
        stroke("M0,-28 V28 M-26,-22 Q-18,-26 -9,-20 M-26,-6 Q-18,-10 -9,-4 M26,-22 Q18,-26 9,-20 M26,-6 Q18,-10 9,-4", k=.7)


def horn():
    """The announcement horn."""
    return limb("M-18,12 L-10,38", "HIDE", 10) + shape("M-44,-10 L-16,-14 L30,-40 V36 L-16,12 L-44,10 Z", "BRASS", "M-50,4 L34,14 V50 H-50 Z") + shape(oval(30, -2, 11, 38), light("BRASS", .4)) + \
        stroke("M50,-20 L64,-28 M54,-2 H70 M50,16 L64,24", k=1.1)


def megaphone():
    """Points right, calling out: 140 wide."""
    return limb("M-20,10 L-14,42", "BRASS", 11) + \
        shape("M-34,-12 L34,-40 V36 L-34,12 Z", "WHITE", "M-40,6 L40,14 V50 H-40 Z", depth=.18) + \
        shape(box(-50, -15, 22, 30, 6), "BRASS", "M-54,4 H-20 V20 H-54 Z") + \
        shape(oval(34, -2, 14, 42), "BRASS") + shape(oval(36, -2, 8, 31), mix("STONE", "WHITE", .45), line=.7) + \
        shape("M56,-32 L76,-50 L84,-38 L60,-24 Z", "BRASS", line=.8) + shape("M62,-8 L88,-12 V6 L62,4 Z", "BRASS", line=.8) + \
        shape("M60,20 L84,32 L76,44 L56,28 Z", "BRASS", line=.8)


def stopwatch():
    """Its hand a hair past the top: done fast."""
    return shape(box(-9, -62, 18, 18, 4), "STEEL") + limb("M32,-36 L40,-44", "STEEL", 9) + \
        shape(oval(0, 0, 44), "BRASS", "M10,-50 Q46,0 -10,48 H60 V-50 Z") + shape(oval(0, 0, 32), "PAPER", line=.8) + \
        flat("M0,0 V-32 A32,32 0 0 1 22,-23 Z", "WIN") + stroke("M0,0 L17,-18", k=1.1) + flat(oval(0, 0, 5), "INK")


def dash(w=60):
    """A speed line behind a runner, from 0,0 to the left. Never the path of a thing arriving."""
    return stroke("M0,0 H%s" % n(-w), "INK", 2.6) + stroke("M0,0 H%s" % n(-w), "WHITE", 1.2)


def tombstone():
    """Standing on 0,0: 100 wide, 120 tall."""
    return shape("M-42,-8 V-72 Q-42,-116 0,-116 Q42,-116 42,-72 V-8 Z", "STONE", "M18,-120 H60 V0 H18 Z", "M-32,-70 Q-32,-104 -6,-106 L-6,-99 Q-24,-96 -24,-70 Z") + \
        words("RIP", 0, -52, 36, "INK") + shape(box(-54, -16, 108, 16, 6), "STONE")


def gate():
    """A dungeon's door, standing on 0,0: 190 wide, 220 tall."""
    return shape("M-92,0 V-120 Q-92,-212 0,-212 Q92,-212 92,-120 V0 Z", "STONE", "M40,-216 H100 V0 H52 Q60,-120 40,-216 Z") + \
        stroke("M-90,-60 H-58 M-90,-124 H-58 M-68,-176 L-44,-150 M0,-212 V-178 M68,-176 L44,-150 M90,-124 H58 M90,-60 H58", k=.7) + \
        shape("M-58,0 V-116 Q-58,-176 0,-176 Q58,-176 58,-116 V0 Z", "NIGHT") + \
        flat("M-40,0 V-104 Q-40,-154 0,-154 Q40,-154 40,-104 V0 Z", "EPIC") + flat("M-24,0 V-92 Q-24,-128 0,-128 Q24,-128 24,-92 V0 Z", light("EPIC", .45))


def mailbox():
    """Standing on 0,0: 150 wide, 190 tall, its mouth open on the left at -62,-130."""
    return limb("M8,-90 V-6", "WOOD", 18) + shape("M-46,-86 V-132 Q-46,-172 -8,-172 H40 Q76,-172 76,-134 V-86 Z", "BLUE", "M-50,-104 H80 V-80 H-50 Z", "M-4,-164 H40 V-157 H-4 Z") + \
        shape("M-74,-86 V-132 Q-74,-172 -42,-172 Q-10,-172 -10,-132 V-86 Z", light("BLUE", .3)) + shape("M-62,-94 V-132 Q-62,-160 -42,-160 Q-22,-160 -22,-132 V-94 Z", "NIGHT", line=.8) + \
        limb("M46,-128 V-184", "STEEL", 5) + shape("M46,-190 H78 L70,-178 L78,-166 H46 Z", "RED")


def letter():
    return shape(box(-46, -30, 92, 62, 6), "PARCHMENT", "M-50,14 H50 V40 H-50 Z") + stroke("M-44,-28 L0,8 L44,-28", k=.9) + shape(oval(0, 8, 11), "RED", line=.8)


def gift(opened=False):
    """Standing on 0,0: 130 wide."""
    out = shape(box(-56, -84, 112, 84, 6), "RED", "M20,-90 H60 V4 H20 Z") + shape("M-12,-84 H12 V0 H-12 Z", "BRASS", line=.8)
    if opened:
        return shape("M-56,-80 L-46,-96 H46 L56,-80 Z", dark("RED", .6)) + out
    out += shape(box(-66, -104, 132, 32, 7), "RED", "M24,-110 H70 V-70 H24 Z") + shape("M-13,-104 H13 V-72 H-13 Z", "BRASS", line=.8)
    return out + shape("M0,-104 Q-46,-104 -42,-132 Q-22,-146 0,-104 Z", "BRASS") + shape("M0,-104 Q46,-104 42,-132 Q22,-146 0,-104 Z", "BRASS", "M20,-150 H60 V-100 H0 Z")


def badge(icon=""):
    """A rosette, 120 across, with a part at about 0.5 in the middle."""
    return shape("M-34,26 L-46,88 L-22,74 L-6,92 L4,34 Z", "HELP") + shape("M34,26 L46,88 L22,74 L6,92 L-4,34 Z", "HELP", "M10,20 H60 V100 H10 Z") + \
        shape(oval(0, 0, 56), "BRASS", "M12,-60 Q58,0 -12,60 H70 V-60 Z") + shape(oval(0, 0, 42), "NIGHT", line=.8) + icon


def minimap(marks=()):
    """220 across. marks are (part, x, y, scale) or (part, x, y, scale, options), at about 0.45, within 72 of the middle.
    They are drawn here, not placed by the strip, so their outlines stay light whatever size the map is."""
    if isinstance(marks, str):
        raise SystemExit("Infographic Kit: minimap takes its marks as (part, x, y, scale), not placed.")
    with at(1 / FINE):
        marks = "".join(place(*mark[:4], **(mark[4] if len(mark) > 4 else {})) for mark in marks)
    return shape(oval(0, 0, 108), "BRASS", "M20,-120 Q110,0 -20,120 H140 V-120 Z") + shape(oval(0, 0, 92), mix("LEAF", "PARCHMENT", .45)) + \
        flat("M-88,18 Q-40,-6 -8,30 Q20,62 10,91 Q-70,88 -88,18 Z", mix("WATER", "PARCHMENT", .35)) + flat("M20,-88 Q34,-40 88,-26 Q74,-74 20,-88 Z", mix("LEAF", "HIDE", .35)) + \
        stroke(oval(0, 0, 92)) + marks + shape("M0,-17 L12,13 L0,6 L-12,13 Z", "WHITE", line=.8)


def mouse(side="right"):
    """100 tall, the clicked button lit."""
    d = "M-34,-10 Q-34,-52 0,-52 Q34,-52 34,-10 V16 Q34,52 0,52 Q-34,52 -34,16 Z"
    lit = "M0,-60 H40 V-6 H0 Z" if side == "right" else "M0,-60 H-40 V-6 H0 Z"
    _uid[0] += 1
    return shape(d, "PAPER", line=0) + '<clipPath id="c%d"><path d="%s"/></clipPath><g clip-path="url(#c%d)">%s</g>' % (_uid[0], d, _uid[0], flat(lit, "HELP")) + \
        stroke(d) + stroke("M-34,-6 H34 M0,-52 V-6", k=.8)


def upgrade():
    """The green up-arrow badge, 50 across."""
    return shape(oval(0, 0, 24), "WIN", "M-30,8 Q0,26 30,8 V30 H-30 Z") + stroke("M0,11 V-10 M-9,-2 L0,-11 L9,-2", "WHITE", 1.4)


def huh():
    """A question mark, 40 wide, 90 tall."""
    return words("?", 0, 30, 92, "WHITE", outline=6)


def whisper(icon="", c="WHISPER", w=150):
    """A chat bubble holding dots, or one part at about 0.7, in its channel's color. Its tail drops to the left."""
    out = shape("M%s,34 L%s,78 L%s,36 Z" % (n(-w * .3), n(-w * .36), n(-w * .3 + 34)), "PLATE") + shape(box(-w / 2, -46, w, 88, 24), "PLATE")
    out += stroke(box(-w / 2 + 7, -39, w - 14, 74, 18), c, 1)
    return out + (icon or "".join(flat(oval(x, -2, 9), c) for x in (-30, 0, 30)))


def chatbox(w, h, lines, title="General"):
    """A chat window, its top left at 0,0. lines are [(color, share), ...] bars, one row each: never lettering, which would be too small."""
    out = shape(box(10, -40, width(title, 26, "title") + 36, 56, 10), "SLOT") + words(title, 28, -9, 26, "TITLE", anchor="start")
    out += shape(box(0, 0, w, h, 12), "PLATE")
    for i, row in enumerate(lines):
        x = 18
        for c, share in row:
            out += flat(box(x, 20 + i * 30, share * (w - 46), 13, 6), c)
            x += share * (w - 46) + 9
    return out


def toast(icon, text, c="WHITE", w=300):
    """A loot toast, its left middle at 0,0, 84 tall. icon is a slot at 0.72 or so."""
    return shape(box(0, -40, w, 80, 16), "PLATE") + '<g transform="translate(44 0)">%s</g>' % icon + words(text, 92, 10, 28, c, "body", "start")


def tooltip(w, rows):
    """A game tooltip, its top left at 0,0, 38 a row. rows are (left, color, right, color)."""
    out = shape(box(0, 0, w, 30 + 38 * len(rows), 12), "PLATE") + stroke(box(6, 6, w - 12, 18 + 38 * len(rows), 8), "STEEL", .5)
    for i, (left, lc, right, rc) in enumerate(rows):
        out += lettering(markup(left, lc), 22, 46 + i * 38, 26, anchor="start") + (lettering(markup(right, rc), w - 22, 46 + i * 38, 26, anchor="end") if right else "")
    return out


def unit(job, share=1.0, mood="happy", w=250, power=None):
    """A unit frame, its left middle at 0,0, 84 tall: face, health, and a second bar when power is (color, share)."""
    _uid[0] += 1
    uid = "c%d" % _uid[0]
    out = shape(box(0, -42, w, 84, 16), "PLATE") + shape(oval(46, 0, 33), "SLOT", line=0)
    out += '<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (
        uid, oval(46, 0, 33), uid, place(hero, 46, 50, .58, job=job, mood=mood))
    out += stroke(oval(46, 0, 33), job, 1.1)
    return out + place(bar, 92, -14 if power else 0, w=w - 112, share=share) + (place(bar, 92, 16, w=w - 140, share=power[1], c=power[0]) if power else "")


def actionbar(icons, lit=None, size=.86):
    """An action bar centered on 0,0. icons are placed parts; lit is the pressed one."""
    step, half = 98 * size, len(icons) * 98 * size / 2
    out = shape(box(-half - 8, -54 * size - 6, half * 2 + 16, 108 * size + 12, 16), "PLATE")
    return out + "".join(place(slot, -half + step * (i + .5), 0, size, quality="BRASS" if i == lit else None, icon=icon or " ") for i, icon in enumerate(icons))


def pips(have, of=5, c="BRASS"):
    """Stacks, centered on 0,0: 44 each."""
    x = -of * 22
    return "".join(shape(box(x + i * 44 + 3, -13, 38, 26, 8), c if i < have else "SLOT", line=.9) for i in range(of))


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


def slot(quality=None, icon="", count="", tint="SLOT"):
    """A bag slot, 92 across, ringed in the item's quality color. icon is a placed part; an empty slot is a dashed one. tint is the add-on's mark on the slot."""
    if not icon:
        return flat(box(-46, -46, 92, 92, 14), "SLOT", .16) + stroke(box(-44, -44, 88, 88, 13), "WIN", 1, dash="13 11")
    out = shape(box(-46, -46, 92, 92, 14), tint) + stroke(box(-39, -39, 78, 78, 9), quality or "IRON", 1.1) + icon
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
    b, r, k = h / 2, min(28, h / 2), w * .22
    x, y = w / 2 - r, b - r
    # up is how far along the tail's outer edge the body begins: at its flat bottom, or on the round corner when the bubble is narrow.
    up = 6 / 38
    if k + 14 + 8 * up > x:
        dx, dy = k + 14 - x, r - 6
        m = (8 * dx + 38 * dy) / 1508
        up = math.sqrt(m * m - (dx * dx + dy * dy - r * r) / 1508) - m
    mouth = k + 14 + 8 * up
    arc = "A%s,%s 0 0 %d " % (n(r), n(r), tail < 0)
    path = [("M", k - 14 + 36 * 6 / 38, b), ("L", k + 22, b + 32), ("L", mouth, b - 6 + 38 * up)] + ([("L", x, b)] if mouth < x else [])
    path += [(arc, w / 2, y), ("L", w / 2, -y), (arc, x, -b), ("L", -x, -b), (arc, -w / 2, -y), ("L", -w / 2, y), (arc, -x, b)]
    out = shape(" ".join("%s%s,%s" % (c, n(tail * px), n(py)) for c, px, py in path) + " Z", "WHITE")
    return out + "".join(words(t, 0, -h / 2 + 44 + i * 36, 32, c) for i, t in enumerate(lines))


def boom(text, c="BRASS"):
    """A comic sound effect on a burst: one to three words."""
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


def stall(roof="RED", keeper="MONK"):
    """A merchant at their stall, its counter's foot at 0,0: 280 wide, 290 tall."""
    out = limb("M-112,-90 V-262", "WOOD", 12) + limb("M112,-90 V-262", "WOOD", 12) + '<g transform="translate(0 -84)">%s</g>' % hero(keeper)
    out += shape(box(-118, -96, 236, 96, 8), "WOOD", "M-130,-34 H130 V10 H-130 Z") + stroke("M-60,-76 V-4 M0,-76 V-4 M60,-76 V-4", k=.7)
    out += shape(box(-130, -106, 260, 26, 9), mix("WOOD", "PARCHMENT", .4))
    for i in range(5):
        x = -135 + i * 54
        out += shape("M%d,-270 H%d V-214 A27,24 0 0 1 %d,-214 Z" % (x, x + 54, x), roof if i % 2 == 0 else "WHITE", "M%d,-222 h54 v40 h-54 Z" % x)
    return out + shape(box(-141, -286, 282, 22, 8), "WOOD")
