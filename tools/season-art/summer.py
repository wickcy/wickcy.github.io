"""An oblique shoreline with a striped parasol, a small sail, and tidal foam."""

from PIL import ImageDraw


PEOPLE = ((90, 60, "step", 1), (109, 64, "reach", -1))
ACTION_PEOPLE = ((88, 59, "wave", 1), (109, 64, "step", -1))


def parasol(draw):
    draw.polygon([(27, 59), (40, 53), (55, 52), (60, 54), (51, 58), (39, 61)],
                 fill="#d3b77f")
    draw.line([(38, 30), (33, 59)], fill="#806342", width=2)
    draw.line([(38, 30), (34, 56)], fill="#cfab75")
    # Individual wedges connect at the same finial. The scallops each have
    # their own shaded underside so the red and linen stripes read at 1x.
    top = (39, 20)
    for a, b, c, light, dark in [
        ((22, 32), (24, 35), (29, 33), "#d76d53", "#ab5648"),
        ((29, 33), (32, 36), (36, 34), "#fff1d2", "#d9c79e"),
        ((36, 34), (40, 37), (45, 34), "#e58060", "#b75d49"),
        ((45, 34), (49, 36), (53, 33), "#fff3d8", "#d8c39f"),
        ((53, 33), (57, 34), (59, 31), "#d67658", "#af604d"),
    ]:
        draw.polygon([top, a, b, c], fill=light)
        draw.polygon([a, (b[0], b[1] - 2), c, b], fill=dark)
    draw.line([(25, 29), (32, 24), (38, 21)], fill="#f7ad85")
    draw.line([(39, 20), (39, 18)], fill="#765a46")
    # Striped picnic throw in perspective.
    draw.polygon([(19, 60), (34, 55), (45, 60), (29, 65)], fill="#f5eacb")
    for x, y in [(23, 59), (27, 58), (31, 57)]:
        draw.line([(x, y), (x + 10, y + 5)], fill="#88a79b")
    for x in (29, 32, 35, 38, 41):
        y = 64 - (x - 29) // 3
        draw.line([(x, y), (x + 1, y + 1)], fill="#d7c398")


def sail(draw):
    draw.line([(150, 25), (151, 8)], fill="#657e77")
    draw.polygon([(149, 10), (148, 21), (139, 22)], fill="#e5c099")
    draw.polygon([(149, 11), (148, 19), (142, 20)], fill="#fff5d8")
    draw.polygon([(153, 13), (160, 23), (152, 22)], fill="#df9178")
    draw.polygon([(137, 24), (160, 24), (156, 27), (142, 26)], fill="#6a8075")
    draw.line([(141, 24), (157, 24)], fill="#efe7c6")
    draw.line([(146, 28), (156, 28)], fill="#b8d9cd")


def paint(art):
    draw = ImageDraw.Draw(art.base)
    # Distant island and its two headlands break the skyline.
    draw.polygon([(19, 25), (31, 23), (40, 19), (49, 19), (54, 16), (63, 14),
                  (70, 16), (78, 20), (84, 20), (92, 23), (100, 24), (93, 27)],
                 fill="#b8cec0")
    draw.polygon([(29, 25), (42, 23), (51, 23), (62, 19), (68, 18), (80, 22),
                  (85, 22), (93, 24), (99, 25)], fill="#9bb8a9")
    draw.polygon([(10, 31), (24, 28), (37, 27), (47, 25), (69, 25), (79, 24),
                  (104, 24), (120, 23), (145, 23), (166, 24), (177, 25),
                  (175, 27), (187, 29), (181, 31), (189, 33), (184, 36),
                  (190, 38), (183, 42), (187, 44), (179, 47), (181, 49),
                  (172, 52), (175, 55), (169, 57), (173, 59), (155, 64),
                  (158, 66), (145, 69), (113, 67), (60, 49), (14, 41)],
                 fill="#72b5be")
    draw.polygon([(13, 31), (38, 29), (56, 27), (95, 26), (72, 28),
                  (109, 28), (124, 26), (158, 25), (176, 26), (149, 28),
                  (118, 29), (97, 30), (59, 30), (42, 32), (19, 33)],
                 fill="#a5cfc9")
    draw.polygon([(11, 37), (34, 33), (54, 34), (70, 35), (88, 38), (99, 41),
                  (122, 43), (138, 46), (148, 46), (166, 49), (180, 48),
                  (172, 52), (175, 55), (169, 57), (173, 59), (155, 64),
                  (158, 66), (145, 69), (113, 66), (57, 47), (14, 41)],
                 fill="#8dccca")
    draw.polygon([(7, 37), (20, 34), (37, 34), (53, 37), (69, 38), (80, 41),
                  (91, 46), (106, 50), (118, 56), (129, 57), (141, 61),
                  (156, 61), (169, 57), (161, 62), (151, 65), (155, 66),
                  (145, 69), (111, 66), (58, 48), (13, 43)], fill="#b6dcce")
    draw.polygon([(4, 40), (18, 37), (37, 36), (51, 38), (65, 39), (77, 42),
                  (87, 48), (101, 53), (112, 58), (124, 62), (136, 63),
                  (146, 66), (157, 65), (154, 68), (142, 70), (148, 71),
                  (126, 73), (101, 73), (85, 75), (68, 74), (58, 76),
                  (48, 74), (36, 74), (28, 70), (17, 70), (20, 67),
                  (8, 65), (13, 62), (4, 60), (10, 57), (3, 54),
                  (8, 50), (4, 48), (9, 44)], fill="#e8d199")
    # Dry sand and wet sand have deliberately separate values.
    draw.polygon([(5, 48), (18, 41), (39, 40), (54, 43), (68, 46), (78, 50),
                  (92, 56), (106, 59), (116, 64), (129, 67), (143, 68),
                  (137, 70), (119, 69), (104, 65), (85, 60), (69, 52),
                  (48, 47), (33, 45), (24, 46), (12, 50)], fill="#daba83")
    draw.polygon([(14, 60), (35, 52), (51, 51), (63, 53), (78, 59), (95, 64),
                  (116, 69), (123, 70), (101, 69), (75, 64), (51, 58),
                  (38, 57), (18, 63)], fill="#efdbab")
    # Still pools and long pale glints, with room around the moving swash.
    for x, y, length, color in [
        (57, 28, 11, "#d5e7d7"), (80, 33, 22, "#a6d2cc"),
        (98, 30, 13, "#b9dcce"), (119, 32, 18, "#5da7b2"),
        (137, 30, 12, "#cbe5d5"), (164, 29, 10, "#bcddd2"),
        (157, 35, 17, "#8ac6c5"), (109, 35, 8, "#d6e9dc"),
        (136, 37, 17, "#8bc6c3"), (152, 40, 20, "#69aeb7"),
        (116, 40, 9, "#88c7c4"), (146, 45, 11, "#a7d7cd"),
        (170, 43, 9, "#c5e3d7"), (143, 52, 12, "#b7dfd1"),
        (137, 56, 8, "#d1e8d7"), (158, 54, 8, "#aed9cc"),
        (123, 48, 7, "#d7ead9"), (64, 33, 7, "#c5ded0")]:
        draw.line([(x, y), (x + length // 3, y), (x + length // 3 + 1, y - 1),
                   (x + length, y - 1)], fill=color)
    sail(draw)
    parasol(draw)
    # Drifted shell, the pair's footprints, and a few wind-cut sand marks.
    for x, y in [(51, 70), (58, 68), (65, 66), (71, 65), (78, 63), (84, 62),
                 (79, 71), (86, 69), (93, 68), (99, 67)]:
        draw.line([(x, y), (x + 1, y - 1)], fill="#bb9e76")
        draw.point((x + 3, y + 1), fill="#c6a97d")
    for x, y in [(13, 57), (22, 64), (47, 66), (65, 56), (71, 69), (116, 71),
                 (53, 60), (30, 68), (57, 72), (42, 51), (51, 49)]:
        draw.line([(x, y), (x + 2, y)], fill="#d0b585")
    draw.polygon([(61, 70), (63, 68), (65, 68), (67, 70), (65, 71), (62, 71)],
                 fill="#cd8f75")
    draw.line([(62, 70), (64, 69)], fill="#fff0cf")
    # A gull or two give the sea more depth without filling the sky with ink.
    for x, y in [(109, 15), (119, 12)]:
        draw.line([(x, y), (x + 2, y + 1), (x + 4, y - 1)], fill="#98ada2")

    shore = [(6, 39), (18, 37), (34, 36), (50, 38), (64, 39), (77, 43),
             (87, 48), (99, 52), (112, 58), (124, 62), (136, 63), (146, 66),
             (157, 65)]
    for i, image in enumerate(art.frame):
        frame = ImageDraw.Draw(image)
        displacement = (0, 1, 2, 2, 1, 0)[i]
        swash = [(x - displacement, y + displacement) for x, y in shore]
        frame.line(swash, fill="#edf2d9", width=2)
        for k in (1, 3, 6, 8, 10):
            x, y = swash[k]
            frame.line([(x + 1, y - 2), (x + 4, y - 2)], fill="#edf6e5")
        for x, y, phase in [(94, 32, 0), (133, 42, 2), (168, 38, 4)]:
            tick = (i + phase) % 6
            length = (1, 2, 4, 4, 2, 1)[tick]
            frame.line([(x, y), (x + length, y)], fill="#dbeddf")
    # A hand-drawn arc travels from the woman's foot to her companion.
    drops = [
        [(107, 63), (105, 61), (104, 62)],
        [(106, 58), (103, 55), (100, 57), (108, 57)],
        [(101, 52), (98, 49), (95, 52), (103, 49), (100, 54)],
        [(96, 48), (93, 47), (90, 49), (99, 51), (95, 52)],
        [(93, 51), (90, 52), (88, 55), (95, 54), (92, 57)],
        [(89, 58), (92, 59), (87, 59), (94, 59)],
    ]
    for i, image in enumerate(art.action):
        frame = ImageDraw.Draw(image)
        for x, y in drops[i]:
            frame.line([(x, y), (x + 1, y + 2)], fill="#70afba")
            frame.point((x, y), fill="#f6f7de")
        if i < 3:
            frame.line([(104 - i, 62), (106, 64), (109 + i, 64), (111 + i, 63)],
                       fill="#f2eed2")
