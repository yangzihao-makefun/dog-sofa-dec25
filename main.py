#!/usr/bin/env python3
"""Golden retriever, exploded sofa, total innocence.

One square picture drawn with the standard library:
a proud golden sitting in a blizzard of cushion fluff,
one cushion still smoking stuffing behind him, ears up,
tail wagging, eyes saying the sofa did it to itself.
Same bytes on every run.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        at = (y * W + x) * 3
        px[at:at + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            at = row + x * 3
            px[at:at + 3] = bytes(rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def line(x0, y0, x1, y1, w, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(x0 + (x1 - x0) * i // steps,
               y0 + (y1 - y0) * i // steps, w, rgb)


def tri(ax, ay, bx, by, cx, cy, rgb):
    area = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
    if area == 0:
        return
    for y in range(min(ay, by, cy), max(ay, by, cy) + 1):
        for x in range(min(ax, bx, cx), max(ax, bx, cx) + 1):
            u = ((bx - x) * (cy - y) - (cx - x) * (by - y)) / area
            v = ((cx - x) * (ay - y) - (ax - x) * (cy - y)) / area
            if u >= 0 and v >= 0 and u + v <= 1:
                put(x, y, rgb)


def fluff(cx, cy, r):
    for dx, dy, rr in ((0, 0, r), (-r, r // 3, r * 2 // 3),
                       (r, r // 3, r * 2 // 3), (0, -r // 2, r * 3 // 4)):
        circle(cx + dx, cy + dy, rr, (250, 248, 240))
    circle(cx - r // 3, cy - r // 4, r // 3, (255, 255, 252))


def scene():
    # Room: warm wall, skirting, rug.
    rect(0, 0, W, 700, (238, 222, 196))
    rect(0, 700, W, H, (166, 118, 82))
    ellipse(512, 880, 470, 120, (146, 64, 58))
    ellipse(512, 880, 400, 92, (172, 84, 72))
    # Window with daylight, picture frame askew.
    rect(90, 90, 330, 420, (250, 246, 235))
    rect(110, 110, 310, 400, (174, 214, 232))
    line(210, 110, 210, 400, 7, (250, 246, 235))
    line(110, 255, 310, 255, 7, (250, 246, 235))
    circle(262, 168, 34, (252, 224, 130))
    tri(700, 120, 920, 160, 880, 330, (120, 84, 60))
    tri(720, 150, 895, 182, 862, 305, (196, 160, 110))
    circle(800, 225, 42, (150, 178, 150))
    # The sofa: teal, one cushion burst open.
    rect(150, 470, 874, 760, (52, 110, 112))
    rect(150, 470, 874, 560, (62, 126, 128))
    rect(120, 540, 240, 790, (44, 96, 98))
    rect(784, 540, 904, 790, (44, 96, 98))
    rect(250, 580, 500, 740, (70, 138, 140))
    rect(524, 580, 774, 740, (70, 138, 140))
    # Burst cushion: dark tear, stuffing erupting.
    ellipse(650, 640, 105, 70, (30, 62, 64))
    for cx, cy, r in ((650, 600, 58), (590, 640, 44), (715, 635, 48),
                      (650, 545, 40), (560, 585, 34), (745, 580, 36)):
        fluff(cx, cy, r)
    # Fluff everywhere: floor, rug, air.
    for cx, cy, r in ((240, 830, 42), (380, 890, 52), (700, 870, 48),
                      (830, 820, 40), (520, 930, 44), (170, 760, 34),
                      (880, 720, 36), (430, 800, 30), (760, 940, 38),
                      (300, 950, 36), (620, 790, 28)):
        fluff(cx, cy, r)
    for cx, cy in ((420, 420), (560, 350), (760, 430), (330, 520),
                   (850, 500), (500, 480)):
        fluff(cx, cy, 20)
    # The golden, sitting proud in the middle of it all.
    gold = (222, 164, 82)
    dark = (196, 132, 58)
    cream = (246, 220, 168)
    ellipse(512, 760, 150, 170, gold)          # body
    ellipse(512, 800, 92, 120, cream)          # chest
    ellipse(400, 905, 86, 42, gold)            # haunches
    ellipse(624, 905, 86, 42, gold)
    rect(452, 800, 492, 930, gold)             # front legs
    rect(532, 800, 572, 930, gold)
    ellipse(472, 938, 42, 20, cream)           # paws
    ellipse(552, 938, 42, 20, cream)
    line(640, 850, 770, 760, 26, gold)         # wagging tail
    circle(778, 752, 34, cream)
    circle(512, 560, 118, gold)                # head
    ellipse(398, 575, 44, 96, dark)            # ears
    ellipse(626, 575, 44, 96, dark)
    ellipse(512, 618, 66, 48, cream)           # muzzle
    ellipse(512, 592, 26, 18, (52, 38, 34))    # nose
    line(512, 610, 512, 632, 5, (52, 38, 34))
    line(512, 632, 482, 646, 5, (52, 38, 34))  # innocent smile
    line(512, 632, 542, 646, 5, (52, 38, 34))
    circle(466, 545, 13, (40, 30, 28))         # eyes, wide
    circle(558, 545, 13, (40, 30, 28))
    circle(470, 540, 4, (255, 255, 255))
    circle(562, 540, 4, (255, 255, 255))
    line(438, 505, 492, 492, 7, dark)          # raised brows
    line(532, 492, 586, 505, 7, dark)
    fluff(512, 452, 30)                        # fluff on his head
    fluff(430, 700, 24)
    fluff(600, 720, 22)
    # A scrap of cushion fabric in one paw's reach.
    tri(610, 920, 700, 900, 660, 960, (52, 110, 112))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as handle:
        handle.write(png)


def main():
    scene()
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    write_png(os.path.join(target, "entry.png"))
    print("golden retriever, exploded sofa, no regrets")


if __name__ == "__main__":
    main()

# Second revision Dec 25: fluff on the head and the
# fabric scrap by the paw sell the story; the raised
# brows and wide eyes carry the innocence.
