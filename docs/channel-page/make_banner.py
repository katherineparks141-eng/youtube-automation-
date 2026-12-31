#!/usr/bin/env python3
"""Draw the YouTube channel banner (free, no AI). make_banner.py PHOTO OUT.jpg

PHOTO: the Aurora in the ice, 1912 (public domain, finished/ross-sea-party/source/pic/aurfloe.jpg).
Phones only show the middle 1546x423, so both names and the ship sit in there.
"""
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H, MID = 2560, 1440, 1280
L, T, R, B = 507, 508, 2053, 931            # what every screen shows
F = "/System/Library/Fonts/Supplemental/"


def fade(size, stops):
    """Top-to-bottom colour fade from [(0..1, rgb), ...]."""
    im = Image.new("RGB", (1, size[1]))
    for y in range(size[1]):
        p = y / (size[1] - 1)
        for (a, c), (b, d) in zip(stops, stops[1:]):
            if a <= p <= b:
                q = (p - a) / (b - a)
                im.putpixel((0, y), tuple(round(m + (n - m) * q) for m, n in zip(c, d)))
                break
    return im.resize(size)


def main(photo, out):
    # history side: the real photo, toned cold blue
    ship = ImageOps.colorize(ImageOps.grayscale(Image.open(photo)), (10, 18, 34), (222, 232, 240), (96, 122, 150))
    ship = ship.crop((0, 40, ship.width, ship.height - 40))      # the scan has a line along its edge
    w = 1420
    ship = ship.resize((w, round(ship.height * w / ship.width)), Image.LANCZOS)
    # night side: hills, moon and stars, drawn here
    im = fade((W, H), [(0, (20, 26, 62)), (.45, (52, 58, 112)), (.62, (120, 104, 150)), (1, (40, 52, 70))])
    d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    for _ in range(170):
        x, y, r = rnd.randint(MID, W), rnd.randint(0, 760), rnd.choice((1, 1, 2, 3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 246, 214))
    glow = Image.new("L", (W, H))
    ImageDraw.Draw(glow).ellipse((1800, 500, 2040, 740), fill=150)
    im.paste((255, 236, 184), (0, 0), glow.filter(ImageFilter.GaussianBlur(50)))
    d = ImageDraw.Draw(im)
    d.ellipse((1855, 550, 1985, 680), fill=(255, 240, 200))
    for box, c in (((1500, 790, 2900, 1900), (46, 76, 84)), ((900, 850, 2250, 2000), (34, 60, 70))):
        d.ellipse(box, fill=c)
    # join the two halves softly
    left = Image.new("RGB", (W, H), (222, 232, 240))
    top = 210
    left.paste(ship.crop((0, 0, w, 14)).resize((w, top)).filter(ImageFilter.GaussianBlur(20)), (-60, 0))
    left.paste(ship, (-60, top))
    end = top + ship.height
    left.paste(ship.crop((0, ship.height - 30, w, ship.height - 10)).resize((w, H - end + 30)), (-60, end - 30))
    mask = Image.new("L", (W, 1))
    for x in range(W):
        mask.putpixel((x, 0), max(0, min(255, round((MID + 40 - x) / 80 * 255))))
    im.paste(left, (0, 0), mask.resize((W, H)))
    # darker foot so the names read on any screen
    foot = fade((W, H), [(0, (0, 0, 0)), (.50, (0, 0, 0)), (.585, (205, 205, 205)), (.66, (205, 205, 205)), (.8, (120,) * 3),
                         (1, (120,) * 3)]).convert("L")
    im.paste((9, 14, 28), (0, 0), foot)
    d = ImageDraw.Draw(im)
    for cx, name, line in ((L + 386, "Forgotten & Found", "True stories history forgot"),
                           (R - 386, "Sleepy Meadow Stories", "Gentle bedtime stories for little ones")):
        d.text((cx, 838), name, font=ImageFont.truetype(F + "Georgia Bold.ttf", 57), fill=(255, 250, 238), anchor="ms")
        d.text((cx, 893), line, font=ImageFont.truetype(F + "Georgia.ttf", 34), fill=(236, 222, 190), anchor="ms")
    im.save(out, quality=92)


if __name__ == "__main__":
    main(*sys.argv[1:])
