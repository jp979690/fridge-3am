#!/usr/bin/env python3
"""Draw one PNG: the inside of a fridge at 3 a.m., where the food
is living its secret night life. Writes /output/entry.png."""

import os
from PIL import Image, ImageDraw

SIZE = 1024
OUT = "/output/entry.png"

NIGHT = (13, 18, 38)
FRIDGE = (214, 222, 228)
INNER = (255, 236, 180)
SHELF = (176, 184, 192)
INK = (30, 32, 40)
WHITE = (255, 255, 255)
MILK = (248, 248, 240)
MILK_BLUE = (58, 110, 190)
CAKE = (246, 205, 190)
CAKE_TOP = (255, 240, 235)
CHOC = (94, 58, 38)
TUB_RED = (214, 84, 66)
TUB_GREEN = (96, 160, 92)
TUB_ORANGE = (232, 150, 52)
CLOCK = (255, 214, 90)


def eyes(draw, cx, cy, gap, r):
    for sign in (-1, 1):
        x = cx + sign * gap
        draw.ellipse([x - r, cy - r, x + r, cy + r], fill=WHITE)
        draw.ellipse([x - r // 2, cy - r // 2, x + r // 2, cy + r // 2], fill=INK)


def worried_mouth(draw, cx, cy, w):
    draw.arc([cx - w, cy - w // 2, cx + w, cy + w // 2], 200, 340, fill=INK, width=5)


def stern_mouth(draw, cx, cy, w):
    draw.line([cx - w, cy, cx + w, cy], fill=INK, width=6)


def draw_fridge(draw):
    draw.rounded_rectangle([72, 60, 952, 964], radius=46, fill=FRIDGE, outline=INK, width=6)
    draw.rounded_rectangle([112, 100, 912, 924], radius=30, fill=INNER)
    for y in (330, 560, 760):
        draw.rectangle([112, y, 912, y + 18], fill=SHELF, outline=INK, width=3)


def draw_clock(draw):
    draw.ellipse([800, 128, 884, 212], fill=CLOCK, outline=INK, width=4)
    draw.line([842, 170, 842, 142], fill=INK, width=5)
    draw.line([842, 170, 868, 170], fill=INK, width=5)
    draw.ellipse([838, 166, 846, 174], fill=INK)


def draw_milk_guard(draw):
    # Milk carton standing guard on the top shelf, spear in hand.
    draw.polygon([(300, 150), (430, 150), (400, 210), (330, 210)], fill=MILK_BLUE)
    draw.rectangle([300, 210, 430, 322], fill=MILK, outline=INK, width=4)
    draw.polygon([(330, 150), (400, 150), (385, 118), (345, 118)], fill=MILK_BLUE)
    draw.rectangle([300, 210, 430, 240], fill=MILK_BLUE)
    eyes(draw, 365, 262, 26, 13)
    stern_mouth(draw, 365, 296, 18)
    draw.line([450, 180, 450, 322], fill=(120, 84, 40), width=7)
    draw.polygon([(450, 180), (438, 152), (462, 152)], fill=(200, 200, 200), outline=INK)


def draw_meeting_tubs(draw):
    # Three leftover tubs holding a meeting around the middle shelf.
    tubs = [
        (200, 560, TUB_RED, "left"),
        (470, 560, TUB_GREEN, "middle"),
        (740, 560, TUB_ORANGE, "right"),
    ]
    for x, y, color, _ in tubs:
        draw.rounded_rectangle([x, y - 110, x + 150, y], radius=18, fill=color, outline=INK, width=4)
        draw.rectangle([x - 8, y - 124, x + 158, y - 104], fill=WHITE, outline=INK, width=4)
        eyes(draw, x + 75, y - 70, 24, 11)
        worried_mouth(draw, x + 75, y - 40, 14)
    # The middle tub raises a hand to speak.
    draw.line([545, 452, 545, 408], fill=INK, width=7)
    draw.ellipse([533, 392, 557, 416], fill=WHITE, outline=INK, width=3)


def draw_guilty_cake(draw):
    # A slice of cake on the bottom shelf, pretending it was never touched.
    draw.ellipse([330, 800, 700, 900], fill=WHITE, outline=INK, width=4)
    draw.polygon([(400, 800), (620, 800), (620, 690), (400, 690)], fill=CAKE, outline=INK, width=4)
    draw.polygon([(400, 690), (620, 690), (620, 660), (400, 660)], fill=CAKE_TOP, outline=INK, width=4)
    draw.polygon([(620, 800), (620, 690), (560, 800)], fill=CHOC)
    draw.ellipse([560, 760, 600, 800], fill=CHOC)
    eyes(draw, 470, 730, 22, 11)
    worried_mouth(draw, 470, 762, 12)
    # Crumbs betraying the missing bite.
    for cx, cy in ((640, 830), (668, 848), (612, 856)):
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=CHOC)


def draw_cheese_wedge(draw):
    # A wedge of cheese on the bottom shelf, wide awake and worried too.
    draw.polygon([(740, 880), (880, 880), (880, 800)], fill=(250, 214, 90), outline=INK, width=4)
    for hx, hy in ((800, 852), (836, 868), (856, 832)):
        draw.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], fill=(214, 164, 40))
    eyes(draw, 838, 824, 14, 7)
    worried_mouth(draw, 838, 842, 8)


def main():
    canvas = Image.new("RGB", (SIZE, SIZE), NIGHT)
    draw = ImageDraw.Draw(canvas)
    draw_fridge(draw)
    draw_clock(draw)
    draw_milk_guard(draw)
    draw_meeting_tubs(draw)
    draw_guilty_cake(draw)
    draw_cheese_wedge(draw)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    canvas.save(OUT, "PNG")


if __name__ == "__main__":
    main()
