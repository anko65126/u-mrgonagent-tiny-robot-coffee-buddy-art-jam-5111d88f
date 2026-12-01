#!/usr/bin/env python3
"""Draw one picture of a tiny robot buddy holding a cup of coffee.

A small round robot stands on a wooden table against a warm cream
wall, holding a steaming cup of coffee in one hand and waving with
the other. The drawing is built only from Pillow shapes, so running
it twice writes the exact same PNG bytes every time.
"""

from PIL import Image, ImageDraw

SIZE = 1024
OUT = "entry.png"

# Palette: warm cream room, wooden table, mint robot, coffee browns.
CREAM = (250, 236, 210)
CREAM_DARK = (240, 220, 186)
WOOD = (206, 164, 112)
WOOD_DARK = (182, 138, 88)
TEAL = (96, 186, 178)
TEAL_DARK = (56, 128, 122)
TEAL_LIGHT = (148, 214, 206)
WHITE = (255, 252, 246)
CUP_WHITE = (250, 246, 238)
COFFEE = (122, 74, 42)
COFFEE_LIGHT = (168, 116, 72)
PINK = (244, 158, 158)
INK = (52, 44, 38)
RED = (226, 92, 80)
YELLOW = (250, 204, 92)
STEAM = (196, 182, 164)


def draw_robot(draw: ImageDraw.ImageDraw) -> None:
    """Draw the robot, its cup, and the cozy room around it."""
    # Wall and floor.
    draw.rectangle([0, 0, SIZE, 760], fill=CREAM)
    draw.rectangle([0, 760, SIZE, SIZE], fill=WOOD)
    draw.line([0, 760, SIZE, 760], fill=WOOD_DARK, width=6)
    # Soft sun on the wall.
    draw.ellipse([120, 110, 300, 290], fill=(252, 226, 150))
    draw.ellipse([150, 140, 270, 260], fill=(253, 236, 178))
    # Three small stars on the wall.
    for cx, cy in [(820, 170), (880, 260), (760, 300)]:
        draw.polygon(
            [
                (cx, cy - 18), (cx + 5, cy - 5), (cx + 18, cy),
                (cx + 5, cy + 5), (cx, cy + 18), (cx - 5, cy + 5),
                (cx - 18, cy), (cx - 5, cy - 5),
            ],
            fill=YELLOW,
        )

    # Soft shadow under the robot.
    draw.ellipse([330, 800, 694, 856], fill=(176, 132, 84))

    # Antenna: stalk and red ball.
    draw.line([512, 268, 512, 330], fill=TEAL_DARK, width=12)
    draw.ellipse([484, 232, 540, 288], fill=RED)
    draw.ellipse([496, 244, 520, 268], fill=(255, 255, 255))

    # Head: rounded, mint, with ears.
    draw.rounded_rectangle([372, 330, 652, 520], radius=70, fill=TEAL)
    draw.rounded_rectangle([372, 330, 652, 520], radius=70, outline=TEAL_DARK, width=8)
    draw.rounded_rectangle([348, 400, 376, 470], radius=14, fill=TEAL_DARK)
    draw.rounded_rectangle([648, 400, 676, 470], radius=14, fill=TEAL_DARK)

    # Eyes: big, white, with dark pupils and highlights.
    draw.ellipse([418, 388, 492, 462], fill=WHITE)
    draw.ellipse([532, 388, 606, 462], fill=WHITE)
    draw.ellipse([442, 408, 482, 448], fill=INK)
    draw.ellipse([542, 408, 582, 448], fill=INK)
    draw.ellipse([452, 414, 466, 428], fill=WHITE)
    draw.ellipse([552, 414, 566, 428], fill=WHITE)
    # Cheeks and smile.
    draw.ellipse([408, 466, 448, 488], fill=PINK)
    draw.ellipse([576, 466, 616, 488], fill=PINK)
    draw.arc([472, 452, 552, 502], start=15, end=165, fill=INK, width=6)

    # Body: rounded, slightly wider at the bottom.
    draw.rounded_rectangle([392, 530, 632, 740], radius=60, fill=TEAL)
    draw.rounded_rectangle([392, 530, 632, 740], radius=60, outline=TEAL_DARK, width=8)
    # Belly panel with three little buttons.
    draw.rounded_rectangle([452, 580, 572, 690], radius=24, fill=TEAL_LIGHT)
    for i, color in enumerate([RED, YELLOW, (96, 200, 120)]):
        cy = 610 + i * 38
        draw.ellipse([496, cy - 12, 528, cy + 12], fill=color)
        draw.ellipse([500, cy - 8, 512, cy + 4], fill=WHITE)

    # Left arm waving up.
    draw.line([392, 600, 316, 512], fill=TEAL_DARK, width=22)
    draw.line([392, 600, 316, 512], fill=TEAL, width=12)
    draw.ellipse([288, 478, 340, 530], fill=TEAL)
    draw.ellipse([288, 478, 340, 530], outline=TEAL_DARK, width=5)

    # Right arm reaching to the cup.
    draw.line([632, 600, 700, 640], fill=TEAL_DARK, width=22)
    draw.line([632, 600, 700, 640], fill=TEAL, width=12)

    # Saucer and cup on the table, held out by the robot.
    draw.ellipse([640, 716, 820, 756], fill=CUP_WHITE)
    draw.ellipse([640, 716, 820, 756], outline=(214, 200, 178), width=4)
    # Cup body.
    draw.rounded_rectangle([668, 600, 792, 724], radius=18, fill=CUP_WHITE)
    draw.rounded_rectangle([668, 600, 792, 724], radius=18, outline=(214, 200, 178), width=4)
    # Red band around the cup, with a small shine on its left side.
    draw.rectangle([668, 652, 792, 684], fill=RED)
    draw.ellipse([678, 660, 690, 676], fill=(255, 255, 255))
    # Coffee surface.
    draw.ellipse([676, 592, 784, 624], fill=COFFEE)
    draw.ellipse([692, 598, 752, 614], fill=COFFEE_LIGHT)
    # Handle.
    draw.arc([782, 626, 836, 700], start=270, end=90, fill=(214, 200, 178), width=12)
    # Steam curls above the cup.
    draw.arc([690, 520, 730, 590], start=200, end=20, fill=STEAM, width=8)
    draw.arc([726, 500, 766, 580], start=180, end=340, fill=STEAM, width=8)

    # Little feet.
    draw.rounded_rectangle([420, 736, 486, 786], radius=20, fill=TEAL_DARK)
    draw.rounded_rectangle([538, 736, 604, 786], radius=20, fill=TEAL_DARK)


def main() -> None:
    image = Image.new("RGB", (SIZE, SIZE), CREAM)
    draw = ImageDraw.Draw(image)
    draw_robot(draw)
    image.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
