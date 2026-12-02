"""Peach pasture. Coordinates are in the 192 by 80 native pixel grid."""

from random import Random

from PIL import ImageDraw


PEOPLE = ((70, 62, "point", 1), (55, 65, "stand", 1))
ACTION_PEOPLE = ((70, 62, "wave", 1), (55, 65, "reach", 1))


def peach_bough(draw, x, y, w, h):
    """A tier of blossom with a shaded underside and broken sunlit edge."""
    def points(corners):
        return [(x + round(dx * w / 12), y + round(dy * h / 8)) for dx, dy in corners]

    draw.polygon(points([(0, 3), (2, 2), (3, 1), (5, 1), (6, 0), (9, 1),
                         (10, 2), (12, 3), (12, 5), (10, 6), (9, 7),
                         (6, 7), (4, 8), (3, 7), (1, 7), (2, 5), (0, 5)]),
                 fill="#a65d66")
    draw.polygon(points([(0, 3), (2, 2), (3, 1), (6, 0), (8, 0), (10, 2),
                         (11, 2), (12, 4), (9, 4), (8, 6), (6, 5),
                         (4, 6), (3, 4), (1, 5)]), fill="#d7888a")
    draw.polygon(points([(1, 3), (3, 1), (5, 0), (8, 0), (10, 2), (7, 2),
                         (7, 3), (5, 2), (4, 4), (3, 3)]), fill="#f2ada3")
    draw.line(points([(2, 2), (4, 1), (5, 1)]), fill="#ffcec1")


def peach_tree(draw):
    draw.polygon([(16, 65), (23, 62), (27, 57), (29, 47), (26, 39), (19, 33),
                  (12, 31), (10, 28), (20, 31), (25, 34), (21, 24), (20, 19),
                  (24, 25), (28, 33), (31, 38), (36, 31), (39, 21), (42, 17),
                  (40, 29), (46, 27), (54, 23), (49, 28), (39, 33), (34, 41),
                  (34, 47), (32, 57), (33, 62), (40, 64), (30, 64), (27, 67),
                  (28, 63), (20, 66)], fill="#694f49")
    draw.line([(25, 61), (29, 56), (31, 46), (30, 42)], fill="#a17459", width=2)
    draw.line([(33, 40), (36, 33), (42, 29)], fill="#bc8c71")
    for cluster in [(5, 24, 19, 10), (8, 18, 21, 11), (18, 13, 20, 13),
                    (26, 17, 22, 12), (33, 12, 20, 11), (40, 18, 20, 9),
                    (45, 15, 14, 8), (12, 22, 15, 8), (20, 7, 18, 10),
                    (15, 11, 17, 9), (27, 9, 19, 10), (34, 7, 13, 9),
                    (7, 20, 14, 8), (2, 26, 13, 7)]:
        peach_bough(draw, *cluster)
    for x, y in [(7, 34), (16, 29), (45, 25), (57, 23), (23, 32), (49, 14)]:
        draw.line([(x, y + 1), (x + 2, y)], fill="#829258")


def cow(draw, x, y, right, grazing):
    # A broad cream body, irregular ink patches, long legs and a pink muzzle.
    def p(dx, dy):
        return (x + dx * right, y + dy)

    draw.line([p(2, 0), p(16, 0)], fill="#77905e", width=2)
    for dx in (3, 6, 12, 15):
        draw.line([p(dx, -5), p(dx, -1)], fill="#615f4f")
    draw.polygon([p(a, b) for a, b in [(1, -9), (3, -11), (13, -11), (16, -10),
                                        (16, -6), (13, -4), (5, -4), (2, -5)]],
                 fill="#fcf1d8")
    draw.polygon([p(a, b) for a, b in [(3, -10), (6, -11), (8, -10),
                                        (7, -8), (6, -7), (4, -8)]], fill="#484c43")
    draw.polygon([p(a, b) for a, b in [(11, -7), (13, -8), (15, -7),
                                        (14, -5), (12, -4), (11, -5)]], fill="#484c43")
    draw.line([p(1, -9), p(0, -7), p(-1, -5)], fill="#675f50")
    head = -6 if grazing else -10
    draw.line([p(15, -9), p(17, head + 1)], fill="#504e42", width=3)
    draw.polygon([p(16, head), p(18, head - 1), p(20, head + 1),
                  p(20, head + 3), p(18, head + 3)], fill="#f7ead2")
    draw.line([p(17, head - 1), p(16, head - 2)], fill="#675749")
    draw.point(p(19, head + 1), fill="#453e37")
    draw.line([p(19, head + 3), p(21, head + 3)], fill="#c78576")


def sheep(draw, x, y, looking_up=False, facing=1):
    def p(dx, dy):
        return (x + facing * dx, y + dy)

    draw.line([p(-1, 0), p(6, 0)], fill="#8da172")
    for dx in (0, 4):
        draw.line([p(dx, -2), p(dx, -1)], fill="#665e50")
    draw.polygon([p(-2, -4), p(-1, -5), p(-1, -6), p(2, -6), p(3, -7),
                  p(5, -6), p(6, -4), p(5, -2), p(0, -2), p(-2, -3)], fill="#ded8bf")
    draw.polygon([p(-2, -4), p(-1, -6), p(1, -6), p(2, -7), p(4, -7),
                  p(6, -5), p(4, -4), p(3, -5), p(1, -3)], fill="#fff8e3")
    head = -7 if looking_up else -4
    draw.line([p(5, -5), p(6, head), p(8, head + 1)], fill="#636355", width=2)
    draw.point(p(7, head - 1), fill="#a68d73")


def paint(art):
    draw = ImageDraw.Draw(art.base)
    # The rear hills share the front meadow's irregular paper-cut silhouette.
    draw.polygon([(36, 43), (49, 36), (59, 35), (70, 30), (82, 29), (91, 25),
                  (100, 23), (111, 23), (126, 26), (139, 31), (152, 31),
                  (162, 29), (174, 29), (183, 33), (177, 37), (146, 46)],
                 fill="#bbceab")
    draw.polygon([(42, 45), (64, 39), (83, 38), (98, 32), (114, 29), (123, 27),
                  (139, 31), (155, 33), (175, 32), (184, 34), (171, 41),
                  (133, 49), (67, 51)], fill="#9bb595")
    draw.polygon([(8, 56), (22, 48), (37, 44), (54, 41), (68, 41), (86, 44),
                  (106, 42), (125, 36), (144, 34), (157, 34), (172, 36),
                  (189, 42), (184, 46), (167, 48), (134, 54), (98, 62),
                  (40, 68)], fill="#a9be79")
    draw.polygon([(8, 58), (19, 53), (31, 51), (50, 49), (69, 48), (91, 50),
                  (115, 49), (139, 44), (158, 41), (177, 41), (188, 43),
                  (177, 47), (183, 49), (170, 53), (174, 55), (153, 61),
                  (132, 64), (126, 67), (101, 69), (91, 72), (70, 74), (59, 73),
                  (46, 76), (41, 74), (32, 75), (31, 72), (19, 71), (23, 68),
                  (10, 68), (13, 65), (3, 65), (7, 62), (3, 62)], fill="#c1cf89")
    draw.polygon([(4, 65), (14, 61), (31, 56), (48, 55), (54, 57), (50, 59),
                  (42, 60), (35, 64), (20, 68), (10, 68), (13, 65)], fill="#96b075")
    draw.polygon([(30, 72), (59, 65), (77, 63), (91, 60), (104, 60), (86, 65),
                  (68, 70), (46, 74)], fill="#d9ce91")
    # Thin brush marks follow the contour of each pasture.
    for x, y, length in [(42, 45, 12), (87, 39, 7), (132, 37, 12), (108, 43, 11),
                         (169, 39, 8), (143, 56, 10), (116, 63, 9), (53, 70, 12),
                         (98, 53, 8), (26, 52, 9), (77, 48, 7)]:
        draw.line([(x, y), (x + length // 2, y - 1), (x + length, y - 1)],
                  fill="#cad99c")
    # Fence recedes diagonally towards the open pasture.
    for offset in (0, 3):
        draw.line([(28, 58 + offset), (51, 54 + offset), (85, 48 + offset)],
                  fill="#927858", width=2)
        draw.line([(28, 57 + offset), (85, 47 + offset)], fill="#c1a57a")
    for x, y, height in [(29, 64, 11), (43, 62, 12), (57, 59, 11),
                         (71, 57, 11), (85, 54, 10)]:
        draw.rectangle((x, y - height, x + 2, y), fill="#897050")
        draw.line([(x, y - height), (x, y - 1)], fill="#b39869")
    peach_tree(draw)
    cow(draw, 115, 44, -1, True)
    cow(draw, 126, 44, 1, False)
    for x, y, up, facing in [(160, 44, True, 1), (150, 48, False, -1),
                             (125, 55, False, 1), (157, 55, False, 1)]:
        sheep(draw, x, y, up, facing)
    # Dense wildflower tufts only at the near edge.
    rng = Random(27)
    for left, bottom in [(18, 67), (39, 71), (81, 70), (95, 64), (133, 60)]:
        for _ in range(5):
            x, y = left + rng.randrange(7), bottom - rng.randrange(3)
            draw.line([(x, y), (x + 1, y - rng.randrange(1, 4))], fill="#78955e")
            if rng.random() < .65:
                draw.point((x + 1, y - 3), fill=rng.choice(("#fff1c4", "#edb37e")))

    for i, image in enumerate(art.frame):
        frame = ImageDraw.Draw(image)
        sheep(frame, 110, 55, i in (2, 3), -1)
        for px, py, phase in [(47, 26, 0), (16, 34, 3), (54, 31, 2)]:
            tick = (i + phase) % 6
            frame.line([(px + tick, py + tick * 2), (px + tick + 1, py + tick * 2)],
                       fill="#eaa298")
    for i, image in enumerate(art.action):
        frame = ImageDraw.Draw(image)
        for px, py, phase in [(37, 27, 1), (45, 25, 0), (49, 31, 3), (51, 24, 2),
                              (39, 32, 2), (28, 32, 4), (43, 28, 5)]:
            x = px + i * 3 + (phase if i % 2 else 0)
            y = py + i * 4 + phase
            frame.line([(x, y), (x + 1, y + i % 2)], fill="#d98d89")
            frame.point((x, y - 1), fill="#ffc4b4")
