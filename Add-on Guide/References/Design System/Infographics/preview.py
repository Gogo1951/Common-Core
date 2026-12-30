"""Renders a strip to PNG at 1600 and 800 wide, so the session can read it: python3 -B preview.py Strip.svg
Writes Strip-1600.png and Strip-800.png beside it. Needs resvg-py (Infographic-Kit.md, Drawing a strip)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import resvg_py  # noqa: E402

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as handle:
        svg = handle.read()
    for width, height in ((1600, 720), (800, 360)):
        out = "%s-%d.png" % (os.path.splitext(path)[0], width)
        # Sized in the SVG itself: older resvg-py keeps the full canvas when only asked for a width.
        sized = svg.replace('width="1600" height="720"', 'width="%d" height="%d"' % (width, height), 1)
        with open(out, "wb") as handle:
            handle.write(bytes(resvg_py.svg_to_bytes(svg_string=sized)))
        print("Drew %s" % out)
