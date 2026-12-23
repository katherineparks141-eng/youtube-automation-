#!/usr/bin/env python3
"""Draw a clean dark map as a still picture, for shots where a route or a place matters.

    python3 pipeline/make_map.py MAP.json OUTPUT.png

MAP.json:
{"land": "ne_50m_land.geojson",            # Natural Earth land polygons (public domain):
                                            # https://naciscdn.org/naturalearth/ or the GeoJSON mirror
 "center": [-172, 68], "width_km": 2600,
 "places": [{"at": [-165.41, 64.50], "text": "NOME", "side": "right"}],
 "areas":  [{"at": [-154, 67], "text": "ALASKA"}],
 "ice": 70.2,                               # optional: pale ice north of this latitude
 "routes": {"relief": [[-165.4, 64.5], [-168.5, 66], [-176, 70.2]]}}

Next to OUTPUT.png it writes OUTPUT.json with every place and route as fractions of the picture,
ready to paste into a shot's "path" so assemble_shots.py can draw the line on screen.
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assemble_shots import find_font  # noqa: E402

W, H = 3840, 2160
SEA, LAND, COAST, ICE, INK = (16, 27, 39), (62, 76, 84), (150, 166, 172), (176, 192, 200), (238, 232, 218)


def project(lon, lat, lon0, lat0):
    """Azimuthal equidistant, in km from the centre. True distances from the middle of the map."""
    a, b, d = math.radians(lat), math.radians(lat0), math.radians(lon - lon0)
    c = math.acos(max(-1, min(1, math.sin(b) * math.sin(a) + math.cos(b) * math.cos(a) * math.cos(d))))
    k = 6371 * (c / math.sin(c) if c > 1e-9 else 1)
    return (k * math.cos(a) * math.sin(d),
            -k * (math.cos(b) * math.sin(a) - math.sin(b) * math.cos(a) * math.cos(d))), c


def densify(pts, step=0.4):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx = (x1 - x0 + 180) % 360 - 180
        n = max(1, int(max(abs(dx) * math.cos(math.radians(y0)), abs(y1 - y0)) / step))
        out += [(x0 + dx * i / n, y0 + (y1 - y0) * i / n) for i in range(1, n + 1)]
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    m = json.loads(src.read_text())
    lon0, lat0 = m["center"]
    scale = W / m["width_km"]

    def xy(lon, lat):
        (x, y), c = project(lon, lat, lon0, lat0)
        return (W / 2 + x * scale, H / 2 + y * scale), c

    im = Image.new("RGB", (W, H), SEA)
    d = ImageDraw.Draw(im)
    if "ice" in m:
        ring = [xy(lon, m["ice"] + 0.45 * math.sin(lon * 0.31) + 0.22 * math.sin(lon * 0.83))[0]
                for lon in [lon0 - 70 + i * 0.5 for i in range(281)]]
        ice = Image.new("L", (W, H), 0)
        ImageDraw.Draw(ice).polygon(ring + [(W * 2, -H), (-W, -H)], fill=120)
        im.paste(Image.new("RGB", (W, H), ICE), mask=ice.filter(ImageFilter.GaussianBlur(26)))
        d = ImageDraw.Draw(im)
    for lat in range(40, 90, 5):
        d.line([xy(lon0 - 80 + i, lat)[0] for i in range(161)], fill=(34, 48, 61), width=3)
    for lon in range(-180, 180, 10):
        d.line([xy(lon, 40 + i)[0] for i in range(49)], fill=(34, 48, 61), width=3)
    land = json.loads((src.parent / m["land"]).read_text())
    for f in land["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            pts = [xy(*p[:2]) for p in poly[0]]
            if min(c for _, c in pts) > 0.8:
                continue
            pts = [p for p, c in pts if c < 1.5]
            if len(pts) < 3 or not any(-W < x < 2 * W and -H < y < 2 * H for x, y in pts):
                continue
            d.polygon(pts, fill=LAND)
            # the 180 degree line is a cut in the data, not a coast: do not ink it
            raw = poly[0]
            for i in range(len(pts) - 1):
                if i + 1 < len(raw) and abs(raw[i][0]) > 179.99 and abs(raw[i + 1][0]) > 179.99:
                    d.line([pts[i], pts[i + 1]], fill=LAND, width=6)
                else:
                    d.line([pts[i], pts[i + 1]], fill=COAST, width=4)
    font = find_font()
    out = {"places": {}, "routes": {}}
    for a in m.get("areas", []):
        f = ImageFont.truetype(font[0], a.get("size", 84), index=font[1])
        d.text(xy(*a["at"])[0], " ".join(a["text"]), font=f, fill=(128, 145, 152), anchor="mm")
    for p in m.get("places", []):
        (x, y), _ = xy(*p["at"])
        f = ImageFont.truetype(font[0], p.get("size", 78), index=font[1])
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(255, 211, 61), outline=(16, 27, 39), width=5)
        dx, dy, anchor = {"right": (44, 0, "lm"), "left": (-44, 0, "rm"), "up": (0, -44, "mb"),
                          "down": (0, 44, "mt")}[p.get("side", "right")]
        d.text((x + dx, y + dy), p["text"], font=f, fill=INK, anchor=anchor, stroke_width=7, stroke_fill=(16, 27, 39))
        out["places"][p["text"]] = [round(x / W, 4), round(y / H, 4)]
    for name, pts in m.get("routes", {}).items():
        out["routes"][name] = [[round(q[0] / W, 4), round(q[1] / H, 4)] for q in (xy(*p)[0] for p in densify(pts))]
    im.save(sys.argv[2])
    Path(sys.argv[2]).with_suffix(".json").write_text(json.dumps(out) + "\n")
    print(f"Wrote {sys.argv[2]}", out["places"])


if __name__ == "__main__":
    main()
