"""Render the level-three 3D worked diagram. Requires Pillow."""
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 900, 440
BACKGROUND = "#152034"
INK, SUBTLE = "#f3f7ff", "#b5c4d9"
AQUA, AMBER, GRID = "#6aded6", "#ffc66d", "#35445c"


def frame(theta):
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    pen = ImageDraw.Draw(image)
    main = ImageFont.load_default(size=25)
    small = ImageFont.load_default(size=17)
    cosine, sine = cos(theta), sin(theta)

    def project(x, y, z):
        return 440 + 170 * ((x - 2.5) * cosine + (y - .55) * sine), (
            265 + 67 * ((y - .55) * cosine - (x - 2.5) * sine) - 152 * z
        )

    def line(start, end, color, width=1):
        pen.line((project(*start), project(*end)), fill=color, width=width)

    def circle(point, color, radius, *, ring=False):
        x, y = project(*point)
        pen.ellipse((x-radius, y-radius, x+radius, y+radius),
                    outline=color, width=2, fill=None if ring else color)

    for y in (0, .36, .72, 1.08):
        line((.8, y, 0), (4.2, y, 0), GRID)
    for x in (1, 2, 3, 4):
        line((x, 0, 0), (x, 1.08, 0), GRID)
    line((.8, 0, 0), (4.2, 0, 0), AMBER, 2)
    for x in (1, 2, 4):
        circle((x, 0, 0), AMBER, 6, ring=True)
        px, py = project(x, 0, 0)
        pen.text((px-10, py-22), f"{x}D", font=small, fill=AMBER)

    for center, label in ((1.5, "3,072"), (2.25, "4,608"), (3, "6,144")):
        color = INK if center == 2.25 else AQUA
        line((center, 0, 0), (center, .72, 0), "#42667a")
        line((center, .72, 0), (center, .72, .83), color, 4 if center == 2.25 else 2)
        circle((center, .72, .83), color, 6)
        x, y = project(center, .72, .83)
        pen.text((x-18, y-26), label, font=small, fill=color)

    pen.text((27, 21), "Actual return centers and canonical gaps", fill=INK, font=main)
    pen.text((27, 58), "Level 3   |   D = 2,048   |   All stems have exponent 3", fill=SUBTLE, font=small)
    pen.text((27, 392), "Actual centers", fill=AQUA, font=small)
    pen.text((171, 392), "Powers of two", fill=AMBER, font=small)
    pen.text((318, 392), "4,608 is 512 from 2D. The canonical gap 4,092 is 4 from 2D.",
             fill=SUBTLE, font=small)
    return image


frames = [frame(.87 * cos(2 * pi * index / 48)) for index in range(48)]
frames[0].save(HERE / "construction.gif", save_all=True, append_images=frames[1:],
               duration=64, loop=0, optimize=True)
