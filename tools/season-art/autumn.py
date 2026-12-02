"""Gold woodland, a footbridge and a leaf carried down to the travellers."""

from random import Random

from PIL import ImageDraw


PEOPLE = ((99, 55, "stand", 1), (119, 52, "stand", -1))
ACTION_PEOPLE = ((99, 55, "reach", 1), (119, 52, "point", -1))


def birch(draw, x, floor, height, radius, palette, seed):
    shade, mid, bright, glint = palette
    rng = Random(seed)
    top = floor - height
    lean = rng.choice((-2, -1, 1, 2))
    tip = x + lean
    draw.line([(x - 1, floor), (x - 1, floor - 6), (tip, top + 3)], "#79563e", 3)
    draw.line([(x - 1, floor - 1), (x - 1, floor - 7), (tip - 1, top + 3)], "#e8c68c")
    for direction in (-1, 1):
        draw.line([(tip, top + 18), (tip + direction * 3, top + 13),
                   (tip + direction * (radius - 3), top + 9)], "#956d47")
    for y in range(top + 11, floor - 2, 5):
        draw.line([(x - 1, y), (x, y)], "#805c43")
    # Separate sprays of foliage leave pieces of pale trunk visible between them.
    sprigs = [(-0.64, 0.65), (-0.26, 0.95), (0.36, 0.83), (0.65, 0.58),
              (-0.44, 0.36), (0.15, 0.48), (0.48, 0.30), (-0.04, 0.05)]
    for dx, dy in sprigs:
        cx = tip + round(dx * radius)
        cy = top + round(dy * radius * 1.2)
        rx = max(3, round(radius * rng.uniform(0.38, 0.58)))
        ry = max(3, round(rx * 0.8))
        draw.polygon([(cx - rx, cy), (cx - rx + 2, cy - ry + 1), (cx, cy - ry),
                      (cx + rx - 2, cy - ry + 1), (cx + rx, cy + 1),
                      (cx + rx - 2, cy + ry), (cx - 2, cy + ry + 1),
                      (cx - rx + 1, cy + ry - 1)], shade)
        draw.ellipse((cx - rx, cy - ry, cx + rx - 1, cy + ry - 2), mid)
        draw.ellipse((cx - rx, cy - ry, cx + 2, cy + 1), bright)
        for _ in range(4):
            lx = cx + rng.randint(-rx + 1, rx - 1)
            ly = cy + rng.randint(-ry + 1, ry - 1)
            draw.line([(lx, ly), (lx + rng.randrange(1, 3), ly)], rng.choice((glint, mid, bright)))


def leaf(draw, x, y, turn, color):
    if turn % 3 == 0:
        draw.line([(x, y), (x + 2, y + 1)], color)
        draw.point((x + 1, y - 1), color)
    elif turn % 3 == 1:
        draw.line([(x, y), (x + 1, y + 2)], color)
    else:
        draw.line([(x, y + 1), (x + 2, y)], color)
        draw.point((x, y + 2), "#a86238")


def paint(art):
    d = ImageDraw.Draw(art.base)
    rng = Random(9031)
    gold = ("#be772f", "#d79a39", "#ebba4c", "#f4d57d")
    orange = ("#ab5839", "#c66b3b", "#dd8c48", "#efad63")
    ochre = ("#ae874e", "#c4a059", "#d6b773", "#e5ca8e")
    # Soft ridges set the scale behind the much darker foreground grove.
    d.polygon([(9, 52), (31, 36), (43, 35), (54, 28), (63, 31), (77, 26),
               (90, 18), (97, 19), (104, 24), (113, 22), (131, 34),
               (148, 29), (171, 49), (182, 56), (57, 62)], "#d8cfab")
    d.polygon([(8, 52), (28, 38), (47, 41), (63, 31), (78, 34), (92, 29),
               (110, 39), (127, 30), (145, 36), (157, 32), (176, 47),
               (183, 56), (68, 63)], "#c4be8e")
    for x in range(22, 169, 3):
        y = 44 + round(abs(89 - x) / 35) + rng.choice((-2, -1, 0, 1))
        h = rng.randrange(4, 10)
        d.polygon([(x - 3, y + 1), (x, y - h), (x + 3, y + 1)], "#aaa57b")
    ground = [(3, 58), (17, 51), (34, 47), (59, 46), (77, 49), (97, 47),
              (123, 44), (143, 40), (159, 43), (175, 48), (187, 53),
              (181, 58), (187, 58), (171, 63), (155, 64), (147, 68),
              (124, 68), (111, 73), (88, 73), (75, 76), (61, 73),
              (43, 72), (36, 69), (21, 69), (12, 64), (18, 63)]
    d.polygon(ground, "#af854d")
    d.polygon([(5, 58), (28, 48), (54, 46), (83, 50), (102, 48), (124, 44),
               (144, 40), (166, 45), (185, 53), (173, 55), (158, 55),
               (136, 59), (118, 59), (93, 64), (74, 69), (48, 68),
               (30, 64), (15, 63)], "#cdab62")
    # A shaded stream runs under the open span of the small timber bridge.
    stream = [(79, 46), (86, 47), (88, 49), (101, 51), (103, 54),
              (96, 59), (89, 61), (100, 64), (105, 66), (105, 69),
              (93, 73), (76, 76), (67, 74), (88, 68), (77, 65),
              (77, 61), (88, 56), (96, 53), (92, 51), (82, 50)]
    d.polygon(stream, "#76928a")
    d.line([(79, 61), (90, 56), (98, 54), (99, 52)], "#adc3ad")
    d.line([(75, 74), (95, 68), (95, 66), (83, 63)], "#a5bba6")
    for x, y in [(82, 62), (87, 59), (93, 66), (83, 71), (99, 53), (74, 74)]:
        d.line([(x, y), (x + 3, y)], "#d6d6b8")
    # Texture stays inside the terrain, preserving its irregular paper edge.
    earth = {art.base.getpixel((39, 61)), art.base.getpixel((62, 70))}
    for _ in range(190):
        x, y = rng.randrange(7, 184), rng.randrange(47, 75)
        if art.base.getpixel((x, y)) in earth:
            d.line([(x, y), (x + rng.randrange(1, 3), y)],
                   rng.choice(("#bd914d", "#dfbb69", "#e5bc72", "#bc804e")))

    for index, (x, y, h, r, palette) in enumerate([
        (17, 53, 18, 7, ochre), (43, 51, 30, 9, orange), (59, 49, 23, 7, ochre),
        (67, 48, 17, 6, gold), (141, 45, 20, 7, ochre), (153, 47, 28, 8, orange),
        (172, 50, 20, 7, ochre), (19, 59, 29, 10, orange),
        (41, 57, 43, 13, gold), (60, 54, 31, 8, gold), (163, 56, 38, 12, gold)
    ]):
        birch(d, x, y, h, r, palette, 321 + index)
    # Sunlit path meets the two ends of the sloping bridge.
    d.polygon([(38, 66), (57, 59), (72, 56), (81, 54), (84, 58), (66, 62),
               (60, 65), (46, 69)], "#eed199")
    d.polygon([(122, 51), (138, 46), (147, 46), (156, 43), (158, 44),
               (150, 48), (140, 49), (131, 53)], "#ebcb8b")
    for x in (78, 127):
        y = 57 if x == 78 else 50
        d.line([(x, y), (x, y + 8)], "#6f5139", 2)
    deck = [(74, 55), (128, 47), (133, 49), (132, 52), (77, 61), (72, 58)]
    d.polygon(deck, "#725339")
    d.polygon([(72, 56), (128, 47), (133, 49), (77, 58)], "#d5a268")
    d.line([(77, 58), (132, 49)], "#eed09a")
    for x in range(77, 130, 4):
        y = round(56 - (x - 74) * 0.16)
        d.line([(x, y - 1), (x + 3, y + 1)], "#a57b51")
    for x in (75, 89, 104, 119, 128):
        y = round(55 - (x - 74) * 0.16)
        d.line([(x, y), (x, y - 6)], "#795c40")
        d.point((x, y - 6), "#d7b87d")
    d.line([(75, 50), (128, 42)], "#98734d")
    for x, y in [(33, 67), (42, 66), (61, 62), (143, 53), (158, 58), (67, 69)]:
        leaf(d, x, y, x, "#b66336")
    for x, y in [(13, 64), (23, 70), (40, 73), (134, 69), (167, 64), (181, 59)]:
        d.line([(x, y), (x + 3, y)], "#c6a870")

    for i, image in enumerate(art.frame):
        frame = ImageDraw.Draw(image)
        for path, color in [
            ([(54, 29), (56, 30), (57, 32), (56, 34), (54, 36), (53, 38)], "#d28a3e"),
            ([(151, 35), (149, 36), (148, 38), (148, 39), (149, 41), (151, 43)], "#bc6c38")
        ]:
            x, y = path[i]
            leaf(frame, x, y, i, color)
    for i, (x, y) in enumerate([(109, 22), (112, 26), (110, 30), (106, 34), (104, 39), (104, 44)]):
        leaf(ImageDraw.Draw(art.action[i]), x, y, i, "#b75b33")
