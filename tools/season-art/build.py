"""Rebuild the homepage's four pixel-art PNG sheets using Python and Pillow."""

import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

from PIL import Image, ImageColor, ImageDraw

sys.dont_write_bytecode = True
WIDTH, HEIGHT, FRAMES = 192, 80, 6
OUTPUT = Path(__file__).resolve().parents[2] / "public" / "images" / "seasons"

# Outlines, shaded locks, freckles, and ear are drawn facing right.
# The ponytail and the boy's cowlick survive changes of coat and viewing direction.
BOY_HEAD = (
    "   dd d  ",
    "  dHHhdd ",
    " dHhHhHHd",
    " dHHHhhh ",
    "  dHssffe",
    "  Hsffkff",
    "   sfffp ",
    "    spp  ",
)
GIRL_HEAD = (
    "    ddd  ",
    "   dHhHd ",
    " ihtHhHHd",
    "hHtdHhsh ",
    "hd  Hsffe",
    "Hd  ssfkf",
    " d   ffp ",
    "     pp  ",
)
HEAD_INK = {
    "d": "#473937", "H": "#594239", "h": "#795642",
    "s": "#e9a57a", "f": "#ffcc9c", "p": "#c47d64",
    "e": "#f4b58c", "k": "#493e39", "t": "#c96745", "i": "#e39161",
}

# Each pair contains the shirt's shade, main colour, and sunlit shoulder.
WARDROBE = {
    "spring": (("#806b46", "#e0bc75", "#f5d898"), ("#966452", "#de9975", "#f5bd8b")),
    "summer": (("#a16e41", "#ebbf70", "#ffe5aa"), ("#347478", "#70b6ae", "#a6d8c5")),
    "autumn": (("#5a6758", "#93a185", "#c1c3a0"), ("#914d42", "#bf6a4f", "#e9a16f")),
    "winter": (("#374e5b", "#66808c", "#93aab0"), ("#92594e", "#c6795e", "#e9a777")),
}


def stamp(image, rows, inks, left, top):
    for y, row in enumerate(rows, top):
        for x, key in enumerate(row, left):
            if key != " ":
                image.putpixel((x, y), ImageColor.getrgb(inks[key]) + (255,))


def traveler(season, person, pose, facing, frame, active):
    """Draw a sprite with its ground anchor at (10, 20)."""
    sprite = Image.new("RGBA", (21, 22))
    draw = ImageDraw.Draw(sprite)
    shade, coat, light = WARDROBE[season][person]
    trousers = "#475556" if person == 0 else "#535967"
    sole = "#54473f"
    skin = HEAD_INK["f"]
    bare = season == "summer"

    if pose == "sit":
        draw.line([(8, 17), (12, 17), (13, 19)], fill=trousers, width=3)
        draw.line([(10, 16), (14, 16), (15, 18)], fill="#718086", width=2)
        draw.line([(12, 20), (15, 20)], fill=sole)
        draw.line([(15, 19), (17, 19)], fill=sole)
    else:
        far_foot = 6 if pose == "step" else 8
        front_foot = 13 if pose == "step" else 11
        draw.line([(8, 15), (far_foot, 19)], fill=trousers, width=2)
        draw.line([(10, 15), (front_foot, 19)], fill="#637076", width=2)
        if bare:
            draw.line([(far_foot, 18), (far_foot, 19)], fill="#d19170", width=2)
            draw.line([(front_foot, 18), (front_foot, 19)], fill=skin, width=2)
        draw.line([(far_foot, 20), (far_foot + 2, 20)], fill="#c68767" if bare else sole)
        draw.line([(front_foot, 20), (front_foot + 2, 20)], fill="#dda180" if bare else sole)

    # Sitting bends the knees, allowing the entire upper body to settle naturally.
    dy = 3 if pose == "sit" else 0
    coat_rows = ("   LL ", "  Lccs", " scccs", " scccs", " scccs", " ssccs")
    stamp(sprite, coat_rows, {"L": light, "c": coat, "s": shade}, 6, 9 + dy)

    if person == 0:
        pack = (" gg ", "gGGg", "gPGg", "gGGg", " ggg")
        stamp(sprite, pack, {"g": "#314e45", "G": "#527b62", "P": "#9ca881"}, 4, 10 + dy)
        draw.point((8, 10 + dy), fill="#42664f")
    else:
        draw.line([(10, 9 + dy), (7, 13 + dy)], fill="#855c46")
        bag = (" oo ", "occo", " obo")
        stamp(sprite, bag, {"o": "#994d37", "c": "#dd8959", "b": "#bf6947"}, 4, 12 + dy)

    if season == "winter":
        scarf = "#d49d69" if person == 0 else "#c0b58b"
        draw.line([(8, 9 + dy), (11, 9 + dy)], fill=scarf)
        draw.line([(8, 9 + dy), (7, 12 + dy)], fill=scarf)
    elif season == "summer" and person == 0:
        draw.line([(8, 11), (11, 11)], fill="#f9de9c")
        draw.line([(8, 13), (11, 13)], fill="#f9de9c")

    arm_y = 11 + dy
    hand_y = 14 + dy
    if pose == "point":
        arm = [(11, arm_y), (13, arm_y), (15, arm_y - 2)]
    elif pose == "reach":
        arm = [(11, arm_y), (13, arm_y + 1), (15, arm_y)]
    elif pose == "wave":
        swing = int(active and frame in (1, 2, 4))
        arm = [(11, arm_y), (13, arm_y - 1), (14 + swing, arm_y - 4)]
    elif pose == "sit":
        arm = [(11, arm_y), (12, hand_y), (14, hand_y - 1)]
    else:
        arm = [(11, arm_y), (12, arm_y + 1), (12, hand_y)]
    draw.line(arm, fill=shade, width=2)
    draw.line(arm[:2], fill=light)
    draw.point(arm[-1], fill=skin)

    inks = HEAD_INK.copy()
    if frame == (4 if person == 0 else 2):
        inks["k"] = "#99684f"
    stamp(sprite, (BOY_HEAD, GIRL_HEAD)[person], inks, 5, 1 + dy)
    return sprite if facing == 1 else sprite.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def blank():
    return Image.new("RGBA", (WIDTH, HEIGHT))


def render(season):
    scene = importlib.import_module(season)
    art = SimpleNamespace(base=blank(), frame=[blank() for _ in range(FRAMES)],
                          action=[blank() for _ in range(FRAMES)])
    scene.paint(art)
    sheet = Image.new("RGBA", (WIDTH * FRAMES, HEIGHT * 2))
    for row, people in enumerate((scene.PEOPLE, getattr(scene, "ACTION_PEOPLE", scene.PEOPLE))):
        for frame in range(FRAMES):
            cell = Image.alpha_composite(art.base, art.frame[frame])
            # Ground shadows sit below both figures, regardless of which is closer.
            shadows = blank()
            shadow_draw = ImageDraw.Draw(shadows)
            for x, y, pose, facing in people:
                shadow_draw.ellipse((x - 4, y - 1, x + 5, y + 1), fill=(54, 57, 52, 52))
            cell.alpha_composite(shadows)
            for person, (x, y, pose, facing) in sorted(enumerate(people), key=lambda entry: entry[1][1]):
                cell.alpha_composite(traveler(season, person, pose, facing, frame, row), (x - 10, y - 20))
            if row:
                cell.alpha_composite(art.action[frame])
            sheet.paste(cell, (frame * WIDTH, row * HEIGHT))
    return sheet


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name in WARDROBE:
        render(name).save(OUTPUT / f"{name}.png", optimize=True)
