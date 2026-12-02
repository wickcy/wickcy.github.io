"""An aurora over a snowy tarn, seen from a pine-covered ridge."""

from math import sin, tau
from random import Random

from PIL import ImageColor, ImageDraw


PEOPLE = ((97, 65, "sit", 1), (109, 64, "sit", 1))
ACTION_PEOPLE = ((97, 65, "point", 1), (109, 64, "sit", 1))


def pine(draw, x, foot, h, distant=False):
    dark, light, frost = (("#557583", "#718e99", "#a8c0c2") if distant else
                          ("#304f57", "#456b6a", "#d8e6e2"))
    top = foot - h
    draw.line([(x, top + h // 2), (x, foot)], "#526466" if distant else "#5a534c")
    for fraction, breadth in [(0.81, 0.25), (0.57, 0.19), (0.38, 0.14)]:
        bottom = top + round(h * fraction) + 1
        tip = bottom - round(h * 0.40)
        w = max(2, round(h * breadth))
        draw.polygon([(x, tip), (x + w - 1, bottom - 2), (x + w, bottom),
                      (x + 1, bottom - 1), (x, bottom + 1),
                      (x - w, bottom + 1), (x - w + 1, bottom - 1)], dark)
        draw.polygon([(x, tip), (x, bottom - 2), (x - w + 1, bottom)], light)
        draw.line([(x, tip), (x - max(1, w // 2), bottom - 3), (x - w + 1, bottom - 2)], frost)
    draw.line([(x, top), (x, top + 2)], frost)


def snow_peak(draw, ridge, shades):
    """Follow the snowline across the face, turning at the main rock seam."""
    left, summit, right = ridge
    x, y = summit
    lx, ly = left
    rx, ry = right
    light, stone, ice = shades
    seam = x + (rx - x) // 4
    west = [(lx + (x - lx) // 3, ly - (ly - y) // 4 - 2),
            (lx + (x - lx) // 2, ly - (ly - y) // 2 + 1),
            (x - (x - lx) // 4, y + (ly - y) // 4 + 1), (x - 3, y + 2)]
    east = [(x + 5, y + 5), (x + (rx - x) // 3, y + (ry - y) // 3 - 1),
            (x + (rx - x) * 3 // 5, y + (ry - y) // 2 + 2)]
    draw.polygon([left, *west, summit, *east, right], stone)
    draw.polygon([left, *west, summit, (seam, y + 8), (seam - 4, y + 10),
                  (seam + 3, max(ly, ry) - 2)], light)
    snowline = [(x + (rx - x) * 2 // 5, y + (ry - y) * 2 // 5),
                (x + 4, y + 5), (x + 5, y + 8), (x + 1, y + 5),
                (x - 1, y + 8), (x - 2, y + 5),
                (x - (x - lx) // 3, y + (ly - y) // 3 + 1)]
    draw.polygon([summit, *snowline], ice)
    draw.line([(x - 4, y + 7), (x - 7, y + 10), (x - 7, y + 12),
               (x - 11, y + 15)], ice)
    draw.line([(x + 8, y + 9), (x + 11, y + 13), (x + 13, y + 14)], light)


def paint(art):
    d = ImageDraw.Draw(art.base)
    rng = Random(469)
    # Stepped silhouette of the night sky, nested between the outer pine trees.
    sky = [(18, 48), (20, 42), (26, 42), (26, 35), (31, 35), (31, 31),
           (38, 31), (38, 27), (43, 27), (43, 23), (50, 23), (50, 19),
           (55, 19), (55, 16), (63, 16), (63, 12), (72, 12), (72, 9),
           (82, 9), (82, 7), (91, 7), (91, 5), (104, 5), (104, 4),
           (116, 4), (116, 6), (126, 6), (126, 8), (135, 8), (135, 10),
           (143, 10), (143, 13), (150, 13), (150, 17), (156, 17), (156, 22),
           (163, 22), (163, 27), (168, 27), (168, 34), (173, 34), (173, 44),
           (169, 52), (142, 61), (73, 62)]
    nights = ["#30435d", "#344b65", "#39536a", "#416275", "#507282"]
    d.polygon(sky, nights[0])
    sky_rgb = ImageColor.getcolor(nights[0], "RGBA")
    for y in range(16, 59):
        band = min(4, 1 + (y - 16) // 9)
        for x in range(17, 175):
            if art.base.getpixel((x, y)) == sky_rgb:
                d.point((x, y), nights[band])
    # Stars have gaps, so the shape of the aurora stays legible.
    for x, y in [(44, 29), (58, 23), (65, 29), (73, 16), (80, 28),
                 (82, 12), (90, 19), (93, 9), (101, 13), (112, 8),
                 (119, 12), (126, 19), (136, 13), (142, 22), (147, 31),
                 (154, 20), (157, 27), (166, 39), (54, 31)]:
        d.point((x, y), "#d7dfc9")
    d.line([(72, 20), (74, 20)], "#c0cfcb")
    d.line([(73, 19), (73, 21)], "#d5e0d1")
    # A faint first range behind the closer, sharply lit peaks.
    d.polygon([(13, 50), (33, 42), (46, 43), (63, 32), (76, 40),
               (90, 28), (104, 36), (117, 30), (130, 40), (144, 34),
               (160, 42), (179, 48), (171, 56), (67, 61)], "#8799a8")
    d.line([(49, 42), (63, 32), (69, 36)], "#c6d1d2")
    d.line([(82, 34), (90, 28), (96, 32)], "#d4d9d8")
    snow_peak(d, ((8, 57), (46, 28), (76, 53)), ("#9aaeba", "#6a8091", "#e1e8df"))
    snow_peak(d, ((43, 58), (72, 36), (96, 54)), ("#bbc9cd", "#718899", "#e5e9e0"))
    snow_peak(d, ((84, 55), (119, 29), (151, 53)), ("#a6b9c1", "#688395", "#e2ece6"))
    snow_peak(d, ((120, 53), (143, 35), (178, 55)), ("#a6b8bd", "#708b99", "#dae3df"))
    d.polygon([(11, 53), (42, 46), (62, 48), (73, 46), (92, 49), (110, 46),
               (139, 45), (156, 47), (173, 49), (184, 54), (172, 60),
               (138, 60), (100, 64), (51, 66), (13, 58)], "#7c969e")
    for x in range(14, 179, 4):
        y = 51 + round(abs(95 - x) / 29) + rng.randrange(3)
        pine(d, x, y, rng.randrange(5, 12), True)
    # The blue tarn and its horizontal reflections separate the mountain ranges.
    d.polygon([(14, 57), (48, 52), (83, 50), (97, 51), (121, 49),
               (142, 50), (171, 54), (179, 57), (151, 61), (115, 63),
               (75, 68), (44, 65), (22, 62)], "#8eafb6")
    for x, y, w in [(45, 55, 21), (69, 53, 18), (99, 52, 7), (119, 51, 14),
                    (95, 56, 22), (61, 57, 14), (51, 60, 20), (132, 54, 16),
                    (81, 59, 17), (111, 59, 9)]:
        d.line([(x, y), (x + w, y)], "#bfd2d0")
    # The rough, drawn edge of the snowbank is bright with a narrow slate lip.
    bank = [(3, 62), (18, 57), (34, 59), (45, 62), (67, 62), (83, 60),
            (99, 61), (118, 56), (143, 53), (159, 49), (175, 51),
            (182, 53), (180, 55), (187, 57), (183, 60), (189, 62),
            (180, 64), (166, 64), (159, 68), (141, 69), (130, 72),
            (113, 72), (100, 76), (88, 75), (77, 77), (62, 75),
            (46, 75), (40, 72), (24, 71), (17, 68), (6, 67), (10, 65)]
    d.polygon(bank, "#9db5ba")
    d.polygon([(x, y - (2 if y > 64 else 0)) for x, y in bank], "#dbe6e2")
    d.polygon([(6, 63), (20, 58), (34, 60), (43, 63), (58, 65),
               (47, 67), (29, 64), (17, 65)], "#edf0e7")
    d.polygon([(52, 68), (76, 61), (99, 61), (114, 57), (133, 55),
               (145, 55), (130, 59), (121, 60), (113, 63), (93, 66),
               (78, 66), (63, 69)], "#edf1e9")
    d.polygon([(123, 69), (140, 63), (151, 62), (166, 56), (179, 56),
               (174, 59), (156, 64), (145, 66)], "#edf1e9")
    for x, y, h in [(13, 63, 15), (25, 64, 21), (38, 63, 13),
                    (152, 58, 15), (173, 57, 22), (181, 61, 12)]:
        pine(d, x, y, h)
    # Furrowed glints and two faint tracks on the snow in front of the couple.
    for x, y, w in [(21, 67, 9), (44, 69, 6), (67, 72, 9), (112, 68, 5),
                    (129, 68, 7), (154, 61, 5), (76, 75, 3), (141, 66, 4)]:
        d.line([(x, y), (x + w, y)], "#bed0d0")
    for x, y in [(64, 71), (69, 71), (74, 69), (79, 69), (84, 67), (89, 67)]:
        d.line([(x, y), (x + 1, y)], "#aabfc0")
    for x, y in [(4, 69), (16, 71), (42, 75), (119, 75), (167, 68), (185, 64)]:
        d.line([(x, y), (x + 3, y)], "#b4c8c9")

    night_pixels = {ImageColor.getcolor(color, "RGBA") for color in nights}
    for i, image in enumerate(art.frame):
        overlay = ImageDraw.Draw(image)
        phase = i * tau / len(art.frame)
        # Scalloped luminous lower edge with vertical curtains tapering at either end.
        for x in range(55, 150):
            u = (x - 55) / 94
            weight = sin(u * tau / 2)
            foot = round(24 - 6 * sin(u * 6 + 0.15) + 3 * sin(u * 11)
                         + weight * sin(phase + u * 5))
            height = round(weight * (10.4 + 2.9 * sin(u * 21 + 1)
                                     + 2 * sin(u * 108) + sin(phase + u * 3)))
            for rise in range(max(1, height)):
                y = foot - rise
                if art.base.getpixel((x, y)) not in night_pixels:
                    continue
                brightness = max(0, (1 - rise / max(1, height)) * weight)
                alpha = round(28 + 208 * brightness)
                if rise > height * 0.64:
                    color = (130, 152, 191, alpha)
                elif rise > 2:
                    color = (82, 182, 167, alpha)
                else:
                    color = (147, 224, 178, alpha)
                overlay.point((x, y), color)
        for x, y in [(51, 32), (137, 18)]:
            if i in (1, 2):
                overlay.point((x, y), "#ddeddc")
    for i, (x, y, length) in enumerate([(131, 12, 1), (127, 14, 3), (122, 16, 5),
                                          (117, 18, 6), (112, 20, 3), (109, 21, 1)]):
        overlay = ImageDraw.Draw(art.action[i])
        overlay.line([(x + length, y - length // 2), (x, y)], "#a6c6c7")
        overlay.point((x, y), "#f6f1d4")
