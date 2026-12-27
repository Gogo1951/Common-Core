"""Renders a strip to PNG at 1600 and 800 wide, so the session can read it: python3 -B preview.py Strip.svg
Writes Strip-1600.png and Strip-800.png beside it. Needs resvg-py (Infographic-Kit.md, Drawing a strip)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import resvg_py  # noqa: E402

for path in sys.argv[1:]:
    for width in (1600, 800):
        out = "%s-%d.png" % (os.path.splitext(path)[0], width)
        with open(out, "wb") as handle:
            handle.write(bytes(resvg_py.svg_to_bytes(svg_path=os.path.abspath(path), width=width)))
        print("Drew %s" % out)
