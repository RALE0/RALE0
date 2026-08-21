# -*- coding: utf-8 -*-
"""CDMX pixel-art banner: Mexico City landmarks, smog, volcanoes and the Metro."""
from PIL import Image, ImageDraw
import math, os

W, H = 440, 156
SCALE = 3
FRAMES = 24
GND = 94
ROAD0, ROAD1 = 96, 110
WALK0, WALK1 = 112, 124
TUN0 = 126

C = {
    "sky1": "#2E9FD8", "sky2": "#4FBEEA", "sky3": "#7FD9F2", "sky4": "#B4ECF8", "sky5": "#E4F8FC",
    "sun": "#FFF6DC", "sunr": "#FFE9A8", "sunh": "#FFFDF2",
    "cloud": "#FFFFFF", "cloudsh": "#C6EEFB",
    "smog": "#D6C7B0", "smog2": "#C2B49E", "smogl": "#EDE2CD", "smogd": "#AC9F8B",
    "izta": "#9CBEEA", "iztash": "#87A9DC", "snow": "#FFFFFF", "snowsh": "#E2EEFB",
    "popo": "#7A9CD8", "poposh": "#6485C4", "smoke": "#CBDDF4", "smoke2": "#E6F0FC",
    "far": "#A8BCD2", "fard": "#94A9C0",
    "city": "#8FA6C2", "cityd": "#7A91AE", "cityl": "#A6BBD4", "citw": "#C6D8EA",
    "twrA": "#4A79B4", "twrAl": "#6698D2", "twrB": "#5686C2", "twrBl": "#74A6DE",
    "twrC": "#3F6BA6", "twrCl": "#5B87C2", "lit": "#FFD98A", "lit2": "#FFF0C0",
    "vir": "#2F5FA8", "virh": "#5C93D8", "vird": "#1E3F76", "virx": "#8FBCEC",
    "mit": "#3D6E9E", "mith": "#6FA3CE", "mitd": "#284C70", "mitx": "#A9D2EC",
    "st1": "#F6F1E4", "st2": "#DED4BF", "st3": "#BFB299", "st4": "#968A72",
    "cop": "#4FA88C", "coph": "#82D3BA", "copd": "#2F7A66",
    "amb": "#E9992F", "ambh": "#FFC463", "ambd": "#B86B14", "ambx": "#8A4E0C",
    "cat": "#EDE3CD", "catd": "#CBBFA2", "catx": "#A79781",
    "til": "#7E93B8", "tild": "#5A6E92", "tilh": "#A6BADA",
    "sil": "#C6D4E3", "silh": "#EDF4FB", "sild": "#93A6BC", "silx": "#6F849D",
    "con": "#D6C2A4", "conh": "#F0E2C8", "cond": "#A98F6C", "conx": "#7E6749",
    "bglass": "#5A6478", "bglassh": "#7E89A0",
    "qz": "#D8E6F0", "qzh": "#F4FBFF", "qzd": "#A8C2D6",
    "pink": "#E85F7A", "pinkdk": "#C43F5C", "pinkli": "#FF8FA3",
    "teal": "#2FB8A6", "tealdk": "#1E8C7E", "tealli": "#5FE0CE",
    "purp": "#7B5EA7", "purpdk": "#5C4482", "purpli": "#A385CE",
    "yell": "#F5C542", "yelldk": "#D19E22",
    "cream": "#FFF1E0", "creamdk": "#E8D7C0",
    "wood": "#8C5A3C", "wooddk": "#6B4229",
    "leaf": "#3FA35C", "leafdk": "#2C7A42", "leafli": "#63C77D",
    "jac": "#A06BD6", "jacli": "#C594EE", "jacdk": "#7B48B0",
    "trunk": "#6B4A3A", "trunkdk": "#4C3327",
    "gold": "#FFD24D", "goldhi": "#FFF3B0", "goldlt": "#FFFBE0",
    "golddk": "#C9871A", "goldx": "#96610F",
    "bronze": "#9A6B34", "bronzeh": "#C08F52", "bronzed": "#6E4A21",
    "mxg": "#0F8F4E", "mxgh": "#2CB36B", "mxgd": "#0A6E3C",
    "mxw": "#FFFFFF", "mxwd": "#DCD6C8",
    "mxr": "#D9202E", "mxrh": "#F0505C", "mxrd": "#A5111C",
    "road": "#4C4A50", "roaddk": "#3B393F", "line": "#EFE7CE",
    "walk": "#D8D0BE", "walkdk": "#B7AE9B", "curb": "#EFE8D7",
    "plaza": "#CFC6B2", "plazad": "#B0A692",
    "tun": "#1B1826", "tunw": "#2A2438", "tunl": "#3A3348", "rail": "#575060",
    "tile": "#E9E4D6", "tiled": "#CFC7B4", "tilex": "#B3A995",
    "rosa": "#E0367F", "rosad": "#A81E5C", "sign": "#2B2536",
    "plaqueb": "#A8823C", "plaqueh": "#D6AE68", "plaqued": "#5E4519",
    "inkw": "#3E3038",
    "mor": "#F5822B", "morh": "#FFA255", "mord": "#B85F14",
    "mwin": "#1E2430", "mwinl": "#8FD8F0",
    "dark": "#241F2E", "dark2": "#3A3348", "ink": "#2B3A55",
    "taxi": "#F45B9B", "taxidk": "#C93C78", "glass": "#9EDCF2",
    "carw": "#EDEAE2", "carwd": "#BFBAB0", "carwl": "#FFFFFF",
    "carr": "#D6343E", "carrd": "#9E1C25", "carrl": "#F2666E",
    "carb": "#3B6FA8", "carbd": "#27507D", "carbl": "#6E9DCE",
    "cars": "#9AA3AC", "carsd": "#6E767E", "carsl": "#C3CAD1",
    "cark": "#3A3644", "carkd": "#26232E", "carkl": "#5E5870",
    "pes": "#1E8C3C", "pesd": "#13612A", "pesl": "#43BC66",
    "exh": "#B9B2AA", "exh2": "#D8D2CB",
    "orange": "#F58220", "orangedk": "#C4651A",
    "red": "#E53E4E", "green": "#3FC46A",
    "skin": "#E8B48C", "white": "#FFFFFF", "magic": "#010203",
}


def hx(c):
    c = C.get(c, c).lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))


def rnd(*a):
    h = 2166136261
    for v in a:
        h ^= (int(v) & 0xFFFFFFFF); h = (h * 16777619) & 0xFFFFFFFF
    return ((h >> 8) & 0xFFFF) / 65535.0


class Cv:
    def __init__(s, bg="sky3"):
        s.im = Image.new("RGB", (W, H), hx(bg)); s.d = ImageDraw.Draw(s.im)
    def R(s, x0, y0, x1, y1, c):
        if x1 < x0 or y1 < y0: return
        s.d.rectangle([int(x0), int(y0), int(x1), int(y1)], fill=hx(c))
    def P(s, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < W and 0 <= y < H: s.im.putpixel((x, y), hx(c))
    def HL(s, x0, x1, y, c): s.R(x0, y, x1, y, c)
    def VL(s, x, y0, y1, c): s.R(x, y0, x, y1, c)
    def dither(s, x0, y0, x1, y1, c, step=2, off=0):
        for y in range(int(y0), int(y1) + 1):
            for x in range(int(x0), int(x1) + 1):
                if (x + y + off) % step == 0: s.P(x, y, c)
    def blob(s, cx, cy, rx, ry, c):
        for y in range(int(cy - ry), int(cy + ry) + 1):
            dy = (y - cy) / float(ry)
            if abs(dy) > 1: continue
            dx = int(rx * math.sqrt(max(0.0, 1 - dy * dy)))
            s.HL(int(cx - dx), int(cx + dx), y, c)
    def dome(s, cx, yb, rx, ry, c, hi, dk):
        for y in range(int(yb - ry), int(yb) + 1):
            dy = (y - yb) / float(ry)
            dx = int(rx * math.sqrt(max(0.0, 1 - dy * dy)))
            s.HL(cx - dx, cx + dx, y, c)
            s.HL(cx - dx, cx - dx + max(1, dx // 3), y, hi)
            s.HL(cx + dx - max(0, dx // 4), cx + dx, y, dk)
    def arch(s, cx, y0, y1, hw, c):
        """Round-topped opening from y0 (springing of the arch) to y1."""
        r = hw
        for y in range(y0 - r, y1 + 1):
            if y < y0:
                dy = (y0 - y) / float(r)
                w = int(r * math.sqrt(max(0.0, 1 - dy * dy)))
            else:
                w = r
            s.HL(cx - w, cx + w, y, c)


# ═════════════════════════════════════════════ tiny pixel font
FONT = {
    "A": [".##.", "#..#", "####", "#..#", "#..#"],
    "B": ["###.", "#..#", "###.", "#..#", "###."],
    "C": [".###", "#...", "#...", "#...", ".###"],
    "D": ["###.", "#..#", "#..#", "#..#", "###."],
    "E": ["####", "#...", "###.", "#...", "####"],
    "G": [".###", "#...", "#.##", "#..#", ".###"],
    "H": ["#..#", "#..#", "####", "#..#", "#..#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "L": ["#...", "#...", "#...", "#...", "####"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"],
    "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "O": [".##.", "#..#", "#..#", "#..#", ".##."],
    "P": ["###.", "#..#", "###.", "#...", "#..."],
    "R": ["###.", "#..#", "###.", "#.#.", "#..#"],
    "S": [".###", "#...", ".##.", "...#", "###."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#..#", "#..#", "#..#", "#..#", ".##."],
    "V": ["#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "Y": ["#...#", ".#.#.", "..#..", "..#..", "..#.."],
    " ": ["..", "..", "..", "..", ".."],
}


def text_w(msg):
    return sum(len(FONT[ch][0]) + 1 for ch in msg) - 1


def text(v, x, y, msg, c, shadow=None):
    for ch in msg:
        g = FONT[ch]
        for r, row in enumerate(g):
            for k, bit in enumerate(row):
                if bit == "#":
                    if shadow: v.P(x + k + 1, y + r + 1, shadow)
                    v.P(x + k, y + r, c)
        x += len(g[0]) + 1
    return x


def pictogram(v, x, y, kind="angel"):
    """Station pictograms, drawn flat the way the Metro's own set is."""
    v.R(x, y, x + 9, y + 9, "white"); v.R(x, y, x + 9, y, "tiled")
    v.VL(x, y, y + 9, "tiled"); v.VL(x + 9, y, y + 9, "tilex")
    v.HL(x, x + 9, y + 9, "tilex")
    c2 = x + 4
    if kind == "angel":                              # Insurgentes
        v.P(c2, y + 1, "gold"); v.HL(c2 - 3, c2 + 3, y + 2, "gold")
        v.P(c2 - 3, y + 1, "golddk"); v.P(c2 + 3, y + 1, "golddk")
        v.HL(c2 - 1, c2 + 1, y + 3, "golddk")
        v.VL(c2, y + 4, y + 6, "gold")
        v.HL(c2 - 2, c2 + 2, y + 7, "golddk"); v.HL(c2 - 3, c2 + 3, y + 8, "gold")
    elif kind == "arch":                             # Revolución
        v.HL(c2 - 3, c2 + 3, y + 2, "cop")
        v.P(c2 - 4, y + 3, "cop"); v.P(c2 + 4, y + 3, "cop")
        v.P(c2, y + 1, "copd")
        v.VL(c2 - 4, y + 4, y + 8, "cop"); v.VL(c2 + 4, y + 4, y + 8, "cop")
        v.VL(c2 - 3, y + 4, y + 8, "copd"); v.VL(c2 + 3, y + 4, y + 8, "copd")
        v.HL(c2 - 4, c2 + 4, y + 8, "cop")
    elif kind == "palace":                           # Bellas Artes
        v.HL(c2 - 2, c2 + 2, y + 2, "amb"); v.HL(c2 - 3, c2 + 3, y + 3, "amb")
        v.P(c2, y + 1, "ambd")
        v.HL(c2 - 4, c2 + 4, y + 4, "ambd")
        v.R(c2 - 4, y + 5, c2 + 4, y + 8, "st3")
        for k in (-3, -1, 1, 3): v.VL(c2 + k, y + 5, y + 8, "st4")
    else:                                            # Cuauhtémoc -- feathered glyph
        v.HL(c2 - 3, c2 + 3, y + 2, "twrC")
        v.P(c2 - 4, y + 3, "twrC"); v.P(c2 + 4, y + 3, "twrC")
        v.R(c2 - 2, y + 3, c2 + 2, y + 6, "twrCl")
        v.P(c2 - 1, y + 4, "twrC"); v.P(c2 + 1, y + 4, "twrC")
        v.HL(c2 - 2, c2 + 2, y + 7, "twrC")


def plaque(v, x, y, msg):
    """Small dedication plate -- not a station sign. The easter egg."""
    w = text_w(msg) + 9
    v.R(x, y, x + w, y + 10, "tiled")
    v.R(x + 1, y + 1, x + w - 1, y + 9, "plaqueb")
    v.R(x + 1, y + 1, x + w - 1, y + 1, "plaqueh")
    v.VL(x + 1, y + 1, y + 9, "plaqueh")
    v.HL(x + 1, x + w - 1, y + 9, "plaqued")
    v.VL(x + w - 1, y + 2, y + 9, "plaqued")
    text(v, x + 5, y + 3, msg, "plaqued")


def stamp(v, fn, f, ink="ink"):
    lay = Cv("magic"); fn(lay, f)
    src, dst = lay.im.load(), v.im.load()
    M, K = hx("magic"), hx(ink)
    for y in range(H):
        for x in range(W):
            if src[x, y] != M: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and src[nx, ny] != M:
                    dst[x, y] = K; break
    for y in range(H):
        for x in range(W):
            if src[x, y] != M: dst[x, y] = src[x, y]


# ═════════════════════════════════════════════ sky
def sky(v):
    for y0, y1, c in [(0, 20, "sky1"), (20, 38, "sky2"), (38, 54, "sky3"),
                      (54, 68, "sky4"), (68, 93, "sky5")]:
        v.R(0, y0, W - 1, y1, c)
    for y, c in [(18, "sky2"), (36, "sky3"), (52, "sky4"), (66, "sky5")]:
        v.dither(0, y, W - 1, y + 3, c, 2)
    v.blob(58, 26, 22, 22, "sunr"); v.blob(58, 26, 19, 19, "sun")
    v.blob(54, 22, 12, 12, "sunh")
    v.dither(34, 4, 82, 48, "sunh", 4)


def puff(v, x, y, w, h):
    v.blob(x, y, w, h, "cloud")
    v.blob(x - w * .45, y + h * .35, w * .55, h * .75, "cloud")
    v.blob(x + w * .5, y + h * .3, w * .5, h * .7, "cloud")
    v.HL(int(x - w * .95), int(x + w * .95), int(y + h * .95), "cloudsh")


def clouds(v, f):
    t = f / float(FRAMES)
    for i, (x, y, w, h) in enumerate([(40, 22, 19, 6), (160, 13, 22, 6), (320, 26, 16, 5),
                                      (100, 36, 13, 4), (250, 42, 11, 3), (390, 17, 18, 5)]):
        puff(v, (x + t * (24 + i * 8)) % (W + 120) - 60, y, w, h)


def smoglayer(v, y0, y1, c, s0, s1, off=0):
    """Dithered haze thickening downward. s0/s1 are dither steps (bigger = thinner)."""
    span = float(max(1, y1 - y0))
    for y in range(y0, y1 + 1):
        t = (y - y0) / span
        step = max(2, int(round(s0 - t * (s0 - s1))))
        v.dither(0, y, W - 1, y, c, step, off + y)


# ═════════════════════════════════════════════ valley
def mountains(v, f):
    prof = [(4, 92), (24, 80), (46, 66), (64, 54), (80, 44), (96, 38), (112, 41), (128, 34),
            (146, 31), (164, 36), (182, 45), (200, 54), (220, 64), (242, 76), (264, 88), (284, 93)]
    for i in range(len(prof) - 1):
        x0, y0 = prof[i]; x1, y1 = prof[i + 1]
        for x in range(x0, x1):
            yy = int(y0 + (y1 - y0) * (x - x0) / float(x1 - x0))
            v.VL(x, yy, 93, "izta"); v.VL(x, yy, yy + 2, "iztash")
    for x in range(80, 182):
        top = 34 - int(7 * math.sin((x - 80) / 102.0 * math.pi))
        v.VL(x, top + 3, top + 6 + int(5 * rnd(x, 7)), "snow")
    v.dither(76, 42, 188, 54, "snowsh", 3)

    px, py = 352, 18
    for y in range(py, 93):
        w = int((y - py) * 1.15)
        v.HL(px - w, px + w, y, "popo")
        v.HL(px - w, px - w + max(1, w // 3), y, "poposh")
    v.HL(px - 6, px + 6, py, "poposh"); v.HL(px - 5, px + 5, py + 1, "snow")
    for y in range(py + 2, py + 16):
        w = int((y - py) * 1.15); n = int(w * (.55 - (y - py) * .024))
        v.HL(px - w, px - w + n, y, "snow"); v.HL(px + w - n, px + w, y, "snow")
    v.dither(px - 22, py + 14, px + 22, py + 22, "snowsh", 3)
    for i in range(9):
        yy = py - 2 - i * 2.2 - ((f * .55 + i * 1.3) % 2.2)
        xx = px + math.sin(f * .12 + i * .45) * (1.2 + i * .55) + i * .5
        r = 2.2 + i * .55
        v.blob(xx, yy, r, r * .8, "smoke2" if i % 3 == 0 else "smoke")
    v.blob(px + 1, py - 3, 2.5, 2, "smoke2")


def far_city(v, f):
    """Distant sprawl climbing the valley walls -- deepest layer."""
    x = 0
    while x < W:
        w = 3 + int(rnd(x, 11) * 5)
        top = 72 + int(rnd(x, 12) * 14)
        if rnd(x, 13) > .88: top -= 7
        v.R(x, top, x + w - 1, 93, "far")
        v.HL(x, x + w - 1, top, "city")
        v.VL(x + w - 1, top, 93, "fard")
        x += w


def valley_city(v, f):
    x = 0
    while x < W:
        w = 5 + int(rnd(x, 1) * 8)
        top = 70 + int(rnd(x, 2) * 17)
        if rnd(x, 5) > .82: top -= 9
        c = "cityl" if rnd(x, 6) > .55 else "city"
        v.R(x, top, x + w - 1, 93, c)
        v.HL(x, x + w - 1, top, "citw")
        v.VL(x + w - 1, top, 93, "cityd")
        for wy in range(top + 3, 92, 4):
            for wx in range(x + 1, x + w - 1, 3):
                if rnd(wx, wy, 7) > .48: v.P(wx, wy, "citw")
        x += w
    # scattered mid-rise towers so the distance is not a flat wall
    for sx in range(6, W, 27):
        h0 = 56 + int(rnd(sx, 21) * 14)
        bw = 6 + int(rnd(sx, 22) * 5)
        v.R(sx, h0, sx + bw, 93, "cityl" if rnd(sx, 23) > .5 else "city")
        v.HL(sx, sx + bw, h0, "citw"); v.VL(sx + bw, h0, 93, "cityd")
        for wy in range(h0 + 3, 90, 4):
            for wx in range(sx + 1, sx + bw, 3):
                if rnd(wx, wy, 24) > .5: v.P(wx, wy, "citw")


# ═════════════════════════════════════════════ modern towers
def win_grid(v, x0, y0, x1, y1, f, seed, step=3, off="twrC"):
    for y in range(y0, y1 + 1, step):
        for x in range(x0, x1 + 1, 2):
            r = rnd(seed, x, y); on = r > .52
            if rnd(seed, x, y, 9) > .93: on = ((f // 5) + int(r * 7)) % 2 == 0
            v.P(x, y, "lit" if on else off)


def torre_mayor(v, f):
    x0, x1, top = 128, 142, 56
    v.R(x0, top, x1, 93, "twrB"); v.blob((x0 + x1) // 2, top, 7, 3, "twrB")
    v.R(x0, top, x0 + 2, 93, "twrBl"); v.VL(x1, top, 93, "twrC")
    win_grid(v, x0 + 3, top + 3, x1 - 2, 90, f, 2)


def torre_reforma(v, f):
    """Tapered wedge: two concrete faces meeting a full-height glazed slot."""
    top, b = 38, 93
    for y in range(top, b + 1):
        t = (y - top) / float(b - top); w = int(4 + t * 8)
        v.HL(150 - w // 2, 150 + w, y, "twrC")
        v.HL(150 - w // 2, 150 - w // 2 + 1, y, "twrCl")
    v.VL(154, top + 3, b, "glass")
    for y in range(top + 5, b - 2, 4): v.P(154, y, "lit")
    win_grid(v, 147, top + 4, 152, b - 3, f, 3)
    v.VL(150, top - 4, top, "dark2")
    v.P(150, top - 5, "red" if (f // 4) % 3 else "lit2")


def bbva(v, f):
    """Torre BBVA Mexico: rounded slab under a diagonal X-brace exoskeleton."""
    x0, x1, top = 160, 176, 44
    v.R(x0, top, x1, 93, "twrA")
    v.R(x0, top, x0 + 2, 93, "twrAl"); v.VL(x1, top, 93, "twrC")
    v.P(x0, top, "sky4"); v.P(x1, top, "sky4")
    win_grid(v, x0 + 3, top + 3, x1 - 2, 90, f, 4, step=3)
    # garden floors -- double-height planted terraces
    for gy in (56, 70, 84):
        v.R(x0 + 1, gy, x1 - 1, gy + 1, "leafdk")
        for gx in range(x0 + 1, x1 - 1, 3): v.P(gx, gy, "leaf")
    # diagonal exoskeleton -- diamond lattice
    iw = x1 - x0 - 2
    for sy in range(top + 2, 93, 12):
        for i in range(12):
            yy = sy + i
            if yy > 92: break
            xr = x0 + 1 + int(i * iw / 12.0)
            xl = x1 - 1 - int(i * iw / 12.0)
            v.P(xr, yy, "st1"); v.P(xl, yy, "st2")
        v.HL(x0, x1, min(92, sy + 11), "st2")
    v.VL(x0 + 1, top, 93, "st2"); v.VL(x1 - 1, top, 93, "st2")
    v.HL(x0, x1, top, "st1")


def torre_virreyes(v, f):
    """Faceted royal-blue crystal -- volume cut back at the base, flaring up."""
    x0, x1, top, b = 180, 196, 48, 93
    for y in range(top, b + 1):
        t = (y - top) / float(b - top)
        left = x0 + int(t * 5)                    # sloped, undercut base
        right = x1 - int((1 - t) * 2)
        v.HL(left, right, y, "vir")
        v.HL(left, left + 2, y, "virh")
        v.VL(right, y, y, "vird")
    # crystalline facets
    for k, (fx0, fy0, dx, dy, n) in enumerate([(x0 + 2, 50, 1, 3, 15), (x0 + 8, 48, 1, 4, 12),
                                               (x1 - 4, 54, -1, 4, 10), (x0 + 5, 62, 1, 2, 12)]):
        for i in range(n):
            xx, yy = fx0 + dx * i, fy0 + dy * i
            if yy > b: break
            c = "virx" if k % 2 == 0 else "vird"
            v.VL(xx, yy, min(b, yy + 2), c)
    for y in range(52, 90, 4):
        for x in range(x0 + 3, x1 - 1, 3):
            if rnd(31, x, y) > .55: v.P(x, y, "lit")
    v.HL(x0, x1 - 2, top, "virx")


def mitikah(v, f):
    """Torre Mitikah: oval envelope, tapering, notched crown. Tallest in the city."""
    cx, top, b = 341, 20, 93
    for y in range(top, b + 1):
        t = (y - top) / float(b - top)
        hw = 3 + t * 5
        if y < top + 6: hw *= math.sqrt(max(.15, (y - top + 1) / 6.0))   # rounded crown
        hw = max(1, int(round(hw)))
        v.HL(cx - hw, cx + hw, y, "mit")
        v.HL(cx - hw, cx - hw + 1, y, "mith")
        v.VL(cx + hw, y, y, "mitd")
    v.VL(cx, top + 1, top + 7, "sky2")            # the crown notch
    v.VL(cx - 1, top + 1, top + 4, "mitx")
    v.VL(cx + 1, top + 1, top + 4, "mitx")
    for y in range(top + 8, b - 2, 3):
        for x in range(cx - 5, cx + 6, 2):
            r = rnd(41, x, y)
            on = r > .5
            if rnd(41, x, y, 5) > .9: on = ((f // 5) + int(r * 7)) % 2 == 0
            v.P(x, y, "lit" if on else "mitx")
    v.HL(cx - 7, cx + 7, 92, "mitd"); v.HL(cx - 8, cx + 8, 93, "mitd")


def torre_latino(v, f):
    """Torre Latinoamericana: 1956 setbacks, mullioned shaft, mirador, antenna."""
    cx, b = 362, 93
    v.R(cx - 11, 84, cx + 11, b, "twrA")           # podium
    v.R(cx - 11, 84, cx + 11, 84, "twrAl")
    v.R(cx - 8, 36, cx + 8, 84, "twrBl")           # shaft
    v.R(cx - 8, 36, cx - 6, 84, "glass")
    v.R(cx + 6, 36, cx + 8, 84, "twrB")
    for x in range(cx - 7, cx + 8, 2): v.VL(x, 37, 83, "twrB")   # vertical mullions
    for y in range(39, 83, 3):
        for x in range(cx - 6, cx + 7, 2):
            r = rnd(77, x, y); on = r > .45
            if rnd(77, x, y, 3) > .9: on = ((f // 5) + int(r * 7)) % 2 == 0
            v.P(x, y, "lit" if on else "glass")
    v.R(cx - 10, 32, cx + 10, 36, "twrA")          # mirador
    v.R(cx - 10, 32, cx + 10, 32, "twrAl")
    for x in range(cx - 9, cx + 10, 2): v.P(x, 34, "lit2")
    v.R(cx - 6, 27, cx + 6, 32, "twrBl")           # crown setbacks
    v.R(cx - 6, 27, cx + 6, 27, "twrAl")
    v.R(cx - 4, 23, cx + 4, 27, "twrB"); v.R(cx - 4, 23, cx + 4, 23, "twrBl")
    v.VL(cx, 8, 23, "dark2"); v.VL(cx + 1, 12, 23, "dark2")
    v.HL(cx - 2, cx + 3, 15, "dark2"); v.HL(cx - 2, cx + 3, 19, "dark2")
    v.P(cx, 7, "red" if (f // 4) % 3 else "lit2")


def pantalon(v, f):
    """Arcos Bosques Torre I -- 'El Pantalon'."""
    x0, x1, lw = 250, 282, 11
    v.R(x0, 56, x0 + lw, 93, "con"); v.R(x1 - lw, 56, x1, 93, "con")
    v.R(x0, 56, x0 + 2, 93, "conh"); v.R(x1 - lw, 56, x1 - lw + 2, 93, "conh")
    v.VL(x0 + lw, 56, 93, "cond"); v.VL(x1, 56, 93, "cond")
    v.R(x0, 42, x1, 56, "con"); v.R(x0, 42, x1, 43, "conh"); v.R(x0, 55, x1, 56, "cond")
    v.R(x0, 42, x0 + 2, 56, "conh")
    for y in range(59, 92, 4):
        v.R(x0 + 3, y, x0 + lw - 2, y + 1, "bglass")
        v.R(x1 - lw + 3, y, x1 - 2, y + 1, "bglass")
        if rnd(61, y) > .55: v.R(x0 + 3, y, x0 + lw - 2, y, "bglassh")
        if rnd(62, y) > .55: v.R(x1 - lw + 3, y, x1 - 2, y, "bglassh")
    for y in range(45, 54, 3):
        v.R(x0 + 3, y, x1 - 3, y + 1, "bglass")
        for wx in range(x0 + 4, x1 - 3, 5):
            if rnd(63, wx, y) > .5: v.P(wx, y, "lit")
    v.R(x0 + lw + 1, 56, x1 - lw - 1, 57, "conx")
    v.VL((x0 + x1) // 2, 38, 42, "dark2")
    v.P((x0 + x1) // 2, 37, "red" if (f // 4) % 3 else "lit2")


def estela(v, f):
    cx = 196
    v.R(cx - 3, 32, cx + 3, 93, "qz")
    v.R(cx - 3, 32, cx - 2, 93, "qzh"); v.VL(cx + 3, 32, 93, "qzd")
    for y in range(34, 92, 4):
        v.HL(cx - 2, cx + 2, y, "qzd")
        v.P(cx, y + 1, "qzd"); v.P(cx, y + 2, "qzd")
        if ((f // 3) + y // 4) % 6 == 0: v.HL(cx - 2, cx + 2, y + 1, "lit2")
    v.R(cx - 4, 30, cx + 4, 32, "qzh"); v.R(cx - 4, 30, cx + 4, 30, "white")
    v.R(cx - 5, 90, cx + 5, 93, "st3"); v.R(cx - 5, 90, cx + 5, 90, "st2")


def powerlines(v, f):
    for px in (120, 330):
        v.R(px, 10, px + 1, GND, "dark2")
        v.R(px - 5, 16, px + 6, 17, "dark2")
        v.R(px - 4, 22, px + 5, 23, "dark2")
    def wire(x0, y0, x1, y1, sag):
        for x in range(x0, x1 + 1):
            t = (x - x0) / float(max(1, x1 - x0))
            v.P(x, int(round(y0 + (y1 - y0) * t + sag * math.sin(math.pi * t))), "dark2")
    wire(-10, 12, 120, 16, 6); wire(120, 16, 330, 18, 13); wire(330, 18, 450, 13, 8)
    wire(-10, 21, 120, 23, 7); wire(120, 23, 330, 25, 15); wire(330, 25, 450, 21, 9)
    for i in range(4):
        bx = int((40 + i * 40 + f * 1.8) % 470) - 15
        by = 32 + i * 4 + int(math.sin(f * .35 + i) * 1.5)
        wing = 0 if (f // 3 + i) % 2 == 0 else 1
        v.P(bx, by, "dark2"); v.P(bx - 1, by - wing, "dark2"); v.P(bx + 1, by - wing, "dark2")


# ═════════════════════════════════════════════ monuments
def revolucion(v, f):
    cx = 52
    v.R(cx - 30, 90, cx + 30, GND, "st3"); v.R(cx - 30, 90, cx + 30, 90, "st2")
    v.R(cx - 27, 87, cx + 27, 89, "st2"); v.R(cx - 27, 87, cx + 27, 87, "st1")
    for px in (cx - 25, cx + 15):                       # piers
        v.R(px, 60, px + 10, 87, "st2")
        v.R(px, 60, px + 2, 87, "st1"); v.R(px + 9, 60, px + 10, 87, "st3")
        for y in range(66, 86, 6): v.HL(px + 1, px + 8, y, "st3")
    v.arch(cx, 74, 87, 15, "st4")               # deep arch
    v.arch(cx, 74, 87, 13, "st4")
    v.arch(cx, 75, 87, 11, "dark2")
    v.arch(cx, 78, 87, 8, "dark")
    v.R(cx - 5, 80, cx + 5, 87, "st3")
    for dx in range(-4, 5, 3): v.VL(cx + dx, 81, 87, "st4")
    v.R(cx - 15, 60, cx + 15, 66, "st2"); v.R(cx - 15, 60, cx + 15, 61, "st1")
    v.R(cx - 30, 55, cx + 30, 60, "st2")                # entablature
    v.R(cx - 30, 55, cx + 30, 55, "st1"); v.R(cx - 30, 59, cx + 30, 60, "st3")
    for dx in range(-28, 29, 4): v.VL(cx + dx, 57, 58, "st3")
    for dx in (-27, 27):                                # bronze sculpture groups
        v.R(cx + dx - 3, 49, cx + dx + 2, 55, "bronze")
        v.R(cx + dx - 3, 49, cx + dx - 2, 55, "bronzeh")
        v.P(cx + dx - 1, 47, "bronze"); v.P(cx + dx, 48, "bronzeh")
        v.P(cx + dx + 2, 50, "bronzed")
    v.R(cx - 16, 45, cx + 16, 55, "st2")                # drum
    v.R(cx - 16, 45, cx - 13, 55, "st1"); v.R(cx + 13, 45, cx + 16, 55, "st3")
    for dx in range(-13, 14, 5):
        v.VL(cx + dx, 47, 54, "st1"); v.VL(cx + dx + 1, 47, 54, "st3")
    v.R(cx - 17, 43, cx + 17, 45, "st2"); v.R(cx - 17, 43, cx + 17, 43, "st1")
    v.dome(cx, 43, 17, 13, "cop", "coph", "copd")       # copper dome
    for dx in range(-15, 16, 3):
        v.VL(cx + dx, 32 + int(abs(dx) * .62), 43, "copd")
    v.R(cx - 4, 26, cx + 4, 31, "cop"); v.R(cx - 4, 26, cx - 2, 31, "coph")
    v.R(cx - 5, 25, cx + 5, 25, "copd")
    v.dome(cx, 25, 4, 3, "cop", "coph", "copd")
    v.VL(cx, 18, 22, "copd"); v.HL(cx - 2, cx + 2, 20, "copd")


def catedral(v, f):
    cx = 104
    v.R(cx - 24, 88, cx + 24, GND, "catd"); v.R(cx - 24, 88, cx + 24, 88, "cat")
    v.R(cx - 10, 62, cx + 10, 70, "cat")                # dome drum
    v.R(cx - 10, 62, cx - 8, 70, "st1"); v.R(cx + 8, 62, cx + 10, 70, "catd")
    for dx in range(-8, 9, 4): v.VL(cx + dx, 64, 69, "catd")
    v.dome(cx, 62, 11, 11, "til", "tilh", "tild")       # tiled dome
    for dx in range(-9, 10, 3): v.VL(cx + dx, 52 + int(abs(dx) * .55), 62, "tild")
    v.R(cx - 4, 48, cx + 4, 51, "cat"); v.R(cx - 4, 48, cx - 3, 51, "st1")
    v.R(cx - 5, 47, cx + 5, 47, "catd")
    v.dome(cx, 47, 4, 3, "til", "tilh", "tild")
    v.VL(cx, 40, 44, "catx"); v.HL(cx - 2, cx + 2, 42, "catx")
    for tx in (cx - 22, cx + 10):                       # bell towers
        v.R(tx, 52, tx + 12, 70, "cat")
        v.R(tx, 52, tx + 2, 70, "st1"); v.R(tx + 10, 52, tx + 12, 70, "catd")
        v.R(tx + 2, 56, tx + 10, 64, "catx")
        v.arch(tx + 6, 60, 64, 3, "dark2")
        v.HL(tx + 1, tx + 11, 65, "catd"); v.HL(tx + 1, tx + 11, 55, "catd")
        v.R(tx - 1, 50, tx + 13, 52, "cat"); v.R(tx - 1, 50, tx + 13, 50, "st1")
        v.dome(tx + 6, 50, 6, 5, "catd", "cat", "catx")
        v.VL(tx + 6, 41, 45, "catx"); v.HL(tx + 5, tx + 7, 43, "catx")
    v.R(cx - 22, 70, cx + 22, 89, "cat")                # facade
    v.R(cx - 22, 70, cx + 22, 71, "st1"); v.R(cx + 18, 70, cx + 22, 89, "catd")
    v.R(cx - 22, 78, cx + 22, 79, "catd")
    v.arch(cx, 84, 89, 6, "catx"); v.arch(cx, 85, 89, 4, "dark2")
    for dx in (-15, 13):
        v.arch(cx + dx, 84, 89, 4, "catx"); v.arch(cx + dx, 85, 89, 2, "dark2")
    v.R(cx - 3, 72, cx + 3, 76, "til"); v.R(cx - 2, 73, cx + 2, 75, "lit2")
    for dx in (-17, -9, 8, 16): v.arch(cx + dx, 74, 77, 2, "catx")
    v.R(cx - 20, 86, cx + 20, 87, "catd")


def bellas_artes(v, f):
    cx = 308
    v.R(cx - 28, 89, cx + 28, GND, "st3"); v.R(cx - 28, 89, cx + 28, 89, "st2")
    v.R(cx - 25, 86, cx + 25, 88, "st2"); v.R(cx - 25, 86, cx + 25, 86, "st1")
    v.R(cx - 24, 72, cx + 24, 86, "st1")                # marble body
    v.R(cx + 18, 72, cx + 24, 86, "st2"); v.R(cx - 24, 72, cx + 24, 73, "st2")
    for dx in range(-22, 23, 5):                        # colonnade
        v.VL(cx + dx, 76, 85, "st2"); v.VL(cx + dx + 1, 76, 85, "st1")
        v.P(cx + dx, 75, "st3"); v.P(cx + dx + 1, 75, "st3")
    v.R(cx - 24, 74, cx + 24, 75, "st2")
    v.R(cx - 9, 74, cx + 9, 76, "st1")                  # central portico
    v.arch(cx, 82, 86, 5, "ambd"); v.arch(cx, 83, 86, 3, "dark2")
    for dx in (-6, 6): v.VL(cx + dx, 76, 85, "st3")
    for dx in (-20, -11, 11, 20):                       # roof sculpture groups
        v.R(cx + dx - 1, 68, cx + dx + 1, 72, "bronze")
        v.P(cx + dx - 1, 68, "bronzeh"); v.P(cx + dx + 1, 70, "bronzed")
    for dx in (-17, 17):                                # side domes
        v.R(cx + dx - 6, 71, cx + dx + 6, 73, "st2")
        v.R(cx + dx - 6, 71, cx + dx - 4, 73, "st1")
        v.dome(cx + dx, 71, 7, 7, "amb", "ambh", "ambd")
        for k in range(-5, 6, 3): v.VL(cx + dx + k, 65 + abs(k), 71, "ambd")
        v.VL(cx + dx, 61, 63, "ambd")
    v.R(cx - 12, 64, cx + 12, 70, "st2")                # drum
    v.R(cx - 12, 64, cx - 9, 70, "st1"); v.R(cx + 9, 64, cx + 12, 70, "st3")
    for dx in range(-9, 10, 4): v.VL(cx + dx, 65, 69, "st3")
    v.dome(cx, 64, 14, 13, "amb", "ambh", "ambd")       # main Talavera dome
    for dx in range(-12, 13, 3):
        v.VL(cx + dx, 52 + int(abs(dx) * .72), 64, "ambd")
    for dx in range(-10, 11, 5):
        v.P(cx + dx, 56 + int(abs(dx) * .6), "ambx")
    v.R(cx - 4, 45, cx + 4, 50, "amb"); v.R(cx - 4, 45, cx - 2, 50, "ambh")
    v.R(cx - 5, 44, cx + 5, 44, "ambd")
    v.dome(cx, 44, 4, 3, "ambh", "white", "amb")
    v.R(cx - 2, 39, cx + 2, 40, "bronze")               # aguila y serpiente
    v.P(cx, 38, "bronzeh"); v.P(cx - 3, 38, "bronzed"); v.P(cx + 3, 38, "bronzed")
    v.VL(cx, 40, 43, "bronzed")


def soumaya(v, f):
    """Museo Soumaya -- asymmetric hourglass, 16,000 hexagonal tiles."""
    cx = 400
    left = [16, 18, 19, 20, 20, 21, 21, 21, 20, 20, 19, 19, 18, 17, 17, 16, 15, 15, 14,
            13, 13, 12, 11, 11, 10, 10, 9, 9, 8, 8, 8, 8, 9, 9, 10, 11, 12]
    right = [13, 15, 16, 17, 18, 18, 19, 19, 19, 18, 18, 17, 17, 16, 16, 15, 14, 14, 13,
             12, 12, 11, 11, 10, 10, 9, 9, 8, 8, 7, 7, 7, 7, 8, 8, 9, 10]
    for i in range(len(left)):
        y = 57 + i
        v.HL(cx - left[i], cx + right[i], y, "sil")
        v.HL(cx - left[i], cx - left[i] + 2, y, "silh")
        v.HL(cx + right[i] - 3, cx + right[i], y, "sild")
        v.P(cx + right[i], y, "silx"); v.P(cx - left[i], y, "silh")
        for x in range(cx - left[i] + 3, cx + right[i] - 3):
            k = (x * 2 + (y // 2) * 5) % 9
            if k == 0: v.P(x, y, "sild")
            elif k == 3: v.P(x, y, "silh")
            elif k == 6: v.P(x, y, "silx")
    v.HL(cx - 14, cx + 11, 56, "silh"); v.HL(cx - 10, cx + 7, 55, "silh")
    v.R(cx - 13, 90, cx + 12, GND, "st3"); v.R(cx - 13, 90, cx + 12, 90, "st2")
    v.R(cx - 5, 85, cx + 4, 93, "dark2"); v.R(cx - 5, 85, cx + 4, 85, "silx")


def angel(v, f):
    """El Angel de la Independencia."""
    cx = 224
    v.R(cx - 25, 89, cx + 25, GND, "st3"); v.R(cx - 25, 89, cx + 25, 89, "st2")
    v.R(cx - 21, 85, cx + 21, 88, "st2"); v.R(cx - 21, 85, cx + 21, 85, "st1")
    v.R(cx - 17, 81, cx + 17, 84, "st1"); v.R(cx + 11, 81, cx + 17, 84, "st2")
    v.R(cx - 17, 81, cx + 17, 81, "white")
    for dx in (-18, 18):                                 # corner bronze groups
        v.R(cx + dx - 2, 82, cx + dx + 2, 88, "bronze")
        v.VL(cx + dx - 2, 82, 88, "bronzeh"); v.VL(cx + dx + 2, 83, 88, "bronzed")
        v.P(cx + dx, 80, "bronzeh"); v.P(cx + dx - 1, 81, "bronze")
    for dx in (-9, 9):
        v.R(cx + dx - 1, 84, cx + dx + 1, 88, "bronze"); v.P(cx + dx - 1, 83, "bronzeh")
    v.R(cx - 11, 68, cx + 11, 80, "st1")                 # pedestal
    v.R(cx + 6, 68, cx + 11, 80, "st2"); v.R(cx - 11, 68, cx + 11, 68, "white")
    v.R(cx - 12, 66, cx + 12, 67, "st2"); v.R(cx - 12, 66, cx + 12, 66, "st1")
    for y in (72, 76): v.HL(cx - 11, cx + 11, y, "st2")
    v.R(cx - 5, 70, cx + 5, 75, "bronze"); v.R(cx - 4, 71, cx + 4, 74, "bronzed")
    v.P(cx - 5, 70, "bronzeh"); v.P(cx + 5, 70, "bronzeh")
    for y in range(31, 66):                              # column with entasis
        t = (y - 31) / 35.0
        hw = 4 + int(round(1.4 * t))
        v.HL(cx - hw, cx + hw, y, "st1")
        v.HL(cx - hw, cx - hw + 1, y, "white")
        v.HL(cx + hw - 1, cx + hw, y, "st2")
        if (y - 31) % 5 == 0: v.HL(cx - hw, cx + hw, y, "st2")
    v.VL(cx - 2, 33, 65, "st2"); v.VL(cx + 2, 33, 65, "st2")
    v.R(cx - 6, 30, cx + 6, 30, "st2")                   # necking
    v.R(cx - 7, 26, cx + 7, 29, "st1")                   # Corinthian capital
    v.R(cx - 7, 26, cx + 7, 26, "white"); v.R(cx + 4, 26, cx + 7, 29, "st2")
    for dx in (-6, -2, 2, 6): v.P(cx + dx, 28, "st3")

    # ── Winged Victory. Columns either side of the torso are left empty so the
    # outline pass puts sky between wing and body and the figure reads.
    WTOP = [12, 11, 10, 8, 7, 6, 4, 3, 2, 2]
    WBOT = [16, 16, 15, 14, 13, 12, 11, 10, 9, 8]
    for i in range(10):                                  # her right wing (lit)
        x = cx - 4 - i; t, b = WTOP[i], WBOT[i]
        v.VL(x, t, b, "gold")
        v.P(x, t, "goldhi"); v.P(x, t + 1, "goldhi")
        if i % 3 == 2: v.VL(x, b - 1, b + 1, "golddk")
        elif i % 2 == 0: v.P(x, (t + b) // 2 + 1, "golddk")
    v.VL(cx - 4, WTOP[0], WBOT[0], "golddk")
    for i in range(10):                                  # her left wing (shaded)
        x = cx + 6 + i; t, b = WTOP[i], WBOT[i]
        v.VL(x, t, b, "golddk")
        v.P(x, t, "gold"); v.P(x, t + 1, "gold")
        if i % 3 == 2: v.VL(x, b - 1, b + 1, "goldx")
        elif i % 2 == 0: v.P(x, (t + b) // 2 + 1, "goldx")
    v.VL(cx + 6, WTOP[0], WBOT[0], "goldx")
    # robe -- the biggest mass, flaring to her left
    ROBE = [(-2, 4), (-2, 5), (-3, 6), (-3, 6), (-4, 7), (-4, 7), (-5, 8), (-4, 8), (-3, 7)]
    for k, (l, r) in enumerate(ROBE):
        y = 15 + k
        v.HL(cx + l, cx + r, y, "gold")
        v.HL(cx + l, cx + l + 1, y, "goldhi")
        v.HL(cx + r - 1, cx + r, y, "golddk")
        if k % 3 == 1: v.P(cx + 1, y, "golddk")
        if k % 3 == 2: v.P(cx + r - 3, y, "goldx")
    v.HL(cx - 3, cx + 7, 23, "golddk")                   # hem
    v.P(cx + 5, 21, "goldhi"); v.P(cx + 6, 22, "gold")   # leg emerging
    v.R(cx - 4, 24, cx + 4, 25, "gold")                  # base she stands on
    v.HL(cx - 5, cx + 5, 25, "golddk"); v.HL(cx - 4, cx + 4, 24, "goldhi")
    v.R(cx - 1, 10, cx + 3, 15, "goldhi")                # torso
    v.VL(cx - 1, 10, 15, "goldlt"); v.VL(cx + 3, 11, 15, "gold")
    v.P(cx + 1, 12, "gold"); v.P(cx + 2, 14, "golddk")
    v.R(cx, 5, cx + 2, 8, "goldlt")                      # head
    v.P(cx + 2, 7, "goldhi"); v.P(cx + 2, 8, "gold")
    v.R(cx, 9, cx + 2, 9, "gold")                        # neck
    v.HL(cx - 1, cx + 3, 4, "gold")                      # hair
    v.P(cx - 1, 4, "golddk"); v.P(cx + 3, 4, "golddk")
    v.P(cx - 1, 5, "gold"); v.P(cx + 3, 5, "golddk")
    # her right arm raised, holding the laurel crown
    v.P(cx - 2, 11, "goldhi"); v.P(cx - 3, 10, "goldhi")
    v.P(cx - 4, 9, "goldlt"); v.P(cx - 5, 8, "goldhi")
    v.P(cx - 6, 7, "goldlt"); v.P(cx - 6, 6, "goldhi")
    for a in range(12):
        ang = a * math.pi / 6.0
        v.P(cx - 8 + round(2.7 * math.sin(ang)), 3 - round(2.4 * math.cos(ang)),
            "goldlt" if a < 6 else "gold")
    # her left arm lowered, holding the broken chain
    v.P(cx + 4, 12, "goldhi"); v.P(cx + 5, 13, "goldhi")
    v.P(cx + 5, 14, "gold"); v.P(cx + 6, 15, "gold")
    v.P(cx + 6, 17, "golddk"); v.P(cx + 6, 19, "golddk"); v.P(cx + 5, 21, "goldx")
    g = (f // 2) % 12
    if g < 4:
        sx, sy = cx + 13 - g, 2 + g
        v.P(sx, sy, "white")
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)): v.P(sx + dx, sy + dy, "goldhi")


def glorieta(v, f):
    cx = 224
    v.R(cx - 44, 91, cx + 44, 93, "leafdk")
    for x in range(cx - 44, cx + 45, 3): v.P(x, 91, "leaf")
    for lx in (cx - 36, cx + 36):
        v.VL(lx, 82, 93, "dark2"); v.R(lx - 1, 79, lx + 1, 81, "lit2")


def flag(v, f):
    """Bandera Monumental -- a proper ripple with shaded troughs."""
    x = 126
    v.VL(x, 40, 93, "st3"); v.VL(x + 1, 40, 93, "st4")
    v.R(x - 1, 38, x + 2, 39, "gold")
    for i in range(28):
        ph = i * .38 - f * .5
        wob = 2.6 * math.sin(ph)
        y0 = 44 + int(round(wob)) + int(i * .12)
        hgt = 13 - int(abs(math.sin(ph)) * 1.2)
        band = i / 28.0
        if band < .34: c, cd, ch = "mxg", "mxgd", "mxgh"
        elif band < .67: c, cd, ch = "mxw", "mxwd", "white"
        else: c, cd, ch = "mxr", "mxrd", "mxrh"
        v.VL(x + 2 + i, y0, y0 + hgt, c)
        if math.cos(ph) < -.3: v.VL(x + 2 + i, y0, y0 + hgt, cd)
        elif math.cos(ph) > .5: v.VL(x + 2 + i, y0 + 1, y0 + hgt - 1, ch)
        v.P(x + 2 + i, y0, cd); v.P(x + 2 + i, y0 + hgt, cd)
    ex = x + 13; ey = 48 + int(round(2.6 * math.sin(13 * .38 - f * .5)))
    v.R(ex, ey + 2, ex + 3, ey + 5, "bronze")
    v.P(ex + 1, ey + 1, "bronzed"); v.P(ex + 3, ey + 6, "bronzed")


# ═════════════════════════════════════════════ street level
def tinaco(v, x, y):
    v.R(x, y - 4, x + 5, y, "dark2"); v.R(x, y - 4, x + 5, y - 4, "walkdk")
    v.R(x, y - 3, x + 1, y, "dark")


def shops(v, f):
    g = GND
    v.R(0, 72, 24, g, "pink"); v.R(0, 72, 24, 74, "pinkdk"); v.R(0, 72, 2, g, "pinkli")
    for y in range(78, 90, 6):
        for x in range(3, 22, 6):
            v.R(x, y, x + 3, y + 3, "dark2")
            if rnd(31, x, y) > .45: v.R(x, y, x + 3, y + 1, "lit")
    v.R(0, 88, 24, 89, "cream"); tinaco(v, 14, 72)
    v.R(132, 78, 158, g, "teal"); v.R(132, 78, 158, 80, "tealdk"); v.R(132, 78, 134, g, "tealli")
    v.R(135, 83, 142, 88, "dark2"); v.R(135, 83, 142, 84, "glass")
    v.R(147, 83, 155, 88, "dark2"); v.R(147, 83, 155, 84, "glass")
    v.R(133, 89, 157, 90, "cream")
    for x in range(133, 158, 4): v.R(x, 89, x + 1, 90, "pinkdk")
    v.R(141, 90, 149, g, "wooddk"); v.VL(141, 90, g, "wood"); tinaco(v, 150, 78)
    v.R(160, 74, 180, g, "purp"); v.R(160, 74, 180, 76, "purpdk"); v.R(160, 74, 162, g, "purpli")
    for y in range(80, 90, 6):
        for x in range(163, 178, 6):
            v.R(x, y, x + 3, y + 3, "dark2")
            if rnd(41, x, y) > .5: v.R(x, y, x + 3, y + 1, "lit")
    tinaco(v, 172, 74)
    v.R(254, 80, 270, g, "yell"); v.R(254, 80, 270, 81, "yelldk")
    v.R(257, 85, 264, 90, "dark2"); v.R(256, 90, 268, g, "creamdk")
    v.R(404, 74, 424, g, "pink"); v.R(404, 74, 424, 76, "pinkdk")
    v.R(404, 78, 424, 82, "cream"); v.R(406, 79, 422, 81, "dark")
    for x in range(407, 422, 2): v.P(x, 80, "lit2")
    v.R(402, 83, 426, 86, "cream")
    for x in range(402, 427, 4): v.R(x, 83, x + 1, 86, "red")
    v.R(402, 86, 426, 86, "creamdk")
    v.R(406, 88, 414, g, "dark2"); v.R(406, 88, 414, 88, "orange")
    v.R(417, 88, 424, g, "wooddk"); v.R(418, 89, 423, 92, "orange")
    tinaco(v, 416, 74)
    v.R(426, 82, W - 1, g, "cream"); v.R(426, 82, W - 1, 83, "creamdk")
    v.R(424, 68, W - 3, 74, "orange"); v.R(424, 68, W - 3, 69, "white")
    for i, col in enumerate([1, 1, 0, 1, 1]):
        if col: v.VL(426 + i, 70, 73, "white")
    v.P(428, 71, "white"); v.P(427, 70, "white"); v.P(429, 70, "white")
    v.VL(428, 74, 82, "dark2")


def papel(v, f):
    cols = ["red", "yell", "teal", "jac", "orange"]
    for x in range(136, 182):
        y = 68 + int(3 * math.sin((x - 136) / 45.0 * math.pi))
        v.P(x, y, "dark2")
        i = (x - 136) // 6
        if (x - 136) % 6 in (1, 2, 3, 4):
            v.VL(x, y + 1, y + 4 + int(math.sin(f * .4 + i) * .9), cols[i % len(cols)])


def treeline(v, f):
    for x in range(0, W, 10):
        if 198 <= x <= 250: continue
        sw = math.sin(f * .3 + x) * .5
        v.R(x + 4, 90, x + 5, GND, "trunkdk")
        v.blob(x + 5 + sw, 90, 5.5, 4.2, "leafdk")
        v.blob(x + 2 + sw, 91, 3.4, 2.8, "leafdk")
        v.blob(x + 8 + sw, 91, 3.4, 2.8, "leafdk")
        v.blob(x + 4 + sw, 89, 3.2, 2.4, "leaf")
        v.P(int(x + 3 + sw), 86, "leafli"); v.P(int(x + 6 + sw), 87, "leafli")


def palms(v, x, ground):
    v.VL(x, ground - 18, ground, "trunkdk"); v.VL(x + 1, ground - 18, ground, "trunk")
    for a, l in [(-1.1, 8), (-.5, 9), (0, 7), (.6, 9), (1.15, 8)]:
        for i in range(l):
            xx = x + int(math.sin(a) * i); yy = ground - 18 - int(math.cos(a) * i * .55) - 1
            v.P(xx, yy, "leaf"); v.P(xx, yy + 1, "leafdk")


def jacaranda(v, x, ground):
    v.R(x - 1, ground - 20, x + 1, ground, "trunk"); v.VL(x - 1, ground - 20, ground, "trunkdk")
    v.R(x - 5, ground - 25, x - 2, ground - 16, "trunkdk")
    v.R(x + 2, ground - 24, x + 5, ground - 17, "trunkdk")
    for ox, oy, r in [(0, -30, 10), (-8, -25, 7), (8, -26, 7), (-3, -35, 7), (6, -33, 6)]:
        v.blob(x + ox, ground + oy, r, r * .78, "jac")
    for ox, oy, r in [(-2, -34, 6), (7, -28, 4), (-8, -27, 4)]:
        v.blob(x + ox, ground + oy, r, r * .75, "jacli")
    for ox, oy, r in [(3, -22, 5), (-7, -21, 4)]:
        v.blob(x + ox, ground + oy, r, r * .7, "jacdk")


def street(v, f):
    v.R(0, GND, W - 1, GND + 1, "plazad")
    v.R(0, ROAD0, W - 1, ROAD1, "road"); v.R(0, ROAD0, W - 1, ROAD0 + 1, "roaddk")
    for x in range(0, W, 14):
        if 200 <= x <= 250: continue
        v.R(x, 104, x + 7, 104, "line")
    for x in range(202, 248, 5): v.R(x, ROAD0 + 3, x + 2, ROAD1 - 1, "line")
    v.R(0, 111, W - 1, 111, "curb"); v.R(0, WALK0, W - 1, WALK1, "walk")
    for x in range(0, W, 9): v.VL(x, WALK0 + 1, WALK1, "walkdk")
    v.R(0, WALK1 - 1, W - 1, WALK1, "walkdk")


def metro(v, f):
    """Metro platform cutaway -- tiled station wall behind, train in front."""
    WY0, WY1 = TUN0 + 2, TUN0 + 14
    v.R(0, TUN0 - 1, W - 1, TUN0, "dark2")
    v.R(0, TUN0 + 1, W - 1, H - 1, "tun")
    v.R(0, WY0, W - 1, WY1, "tile")
    for x in range(0, W, 6): v.VL(x, WY0, WY1, "tiled")
    for y in range(WY0 + 3, WY1, 5): v.HL(0, W - 1, y, "tiled")
    v.R(0, WY0, W - 1, WY0, "rosa"); v.R(0, WY0 + 1, W - 1, WY0 + 1, "rosad")
    v.R(0, WY1 - 1, W - 1, WY1, "rosa")
    # Stations sit under the landmark they actually serve.
    for sx, name, kind in [(10, "REVOLUCION", "arch"), (88, "CUAUHTEMOC", "feather"),
                           (190, "INSURGENTES", "angel"), (272, "BELLAS ARTES", "palace")]:
        pictogram(v, sx, WY0 + 3, kind)
        text(v, sx + 13, WY0 + 4, name, "sign", "tilex")
        v.VL(sx + 11, WY0 + 3, WY0 + 12, "tiled")
        v.R(sx + 15 + text_w(name), WY0 + 5, sx + 16 + text_w(name), WY0 + 10, "rosa")
    plaque(v, 366, WY0 + 3, "DAVID VIEYRA")
    for x in range(18, W, 58):
        v.R(x, TUN0 + 1, x + 4, TUN0 + 1, "lit2")
        v.dither(x - 4, WY0, x + 8, WY0 + 2, "lit2", 3)
    v.R(0, H - 2, W - 1, H - 2, "rail")
    for x in range(0, W, 5): v.R(x, H - 1, x + 2, H - 1, "tunl")
    CAR, GAP = 62, 5
    TY = WY1 - 1
    off = int((f / float(FRAMES)) * (CAR + GAP))
    x = -CAR - GAP + off
    while x < W + CAR:
        v.R(x, TY, x + CAR, TY + 1, "dark2")
        v.R(x, TY + 2, x + CAR, H - 3, "mor")
        v.R(x, TY + 2, x + CAR, TY + 3, "morh")
        v.R(x, H - 5, x + CAR, H - 3, "mord")
        v.R(x + 2, TY + 5, x + CAR - 2, TY + 9, "mwin")
        for wx in range(x + 3, x + CAR - 2, 9):
            v.R(wx, TY + 5, wx + 6, TY + 8, "mwinl")
            v.R(wx, TY + 5, wx + 6, TY + 5, "white")
        for dx in (10, 30, 50): v.R(x + dx, TY + 4, x + dx + 1, H - 5, "mord")
        v.R(x, TY + 11, x + CAR, TY + 11, "white")
        v.R(x + CAR, TY + 2, x + CAR + GAP, H - 4, "dark")
        for wx in (x + 12, x + CAR - 12): v.blob(wx, H - 3, 4, 2, "dark")
        x += CAR + GAP


# ═════════════════════════════════════════════ traffic
def wheels(v, x1, x2, y, f):
    for wx in (x1, x2):
        v.blob(wx, y - 1, 2.6, 1.6, "dark")
        v.P(wx + (1 if (f * 3 + wx) % 4 < 2 else -1), y - 1, "walkdk")


def lights(v, x, w, y, d, f, seed):
    """Headlight leading, brake light trailing -- brakes flicker in a jam."""
    hx_, tx = (x + w - 1, x) if d > 0 else (x, x + w - 1)
    v.P(hx_, y - 4, "lit2")
    v.P(tx, y - 4, "mxr" if ((f // 3) + seed) % 3 else "red")


def exhaust(v, x, y, f, seed):
    if ((f // 4) + seed) % 3: return
    for i in range(3):
        v.P(x + int(math.sin(f * .4 + i) * 1.2), y - 3 - i * 2 - int((f * .5) % 3),
            "exh2" if i else "exh")


def v_car(v, x, y, f, d, c, cd, cl):
    v.R(x + 1, y - 6, x + 22, y - 2, c)
    v.R(x + 1, y - 3, x + 22, y - 2, cd)
    v.R(x + 1, y - 6, x + 3, y - 5, cl)
    v.R(x + 6, y - 9, x + 17, y - 7, c)
    v.R(x + 6, y - 9, x + 17, y - 9, cl)
    v.R(x + 7, y - 8, x + 11, y - 7, "glass")
    v.R(x + 13, y - 8, x + 16, y - 7, "glass")
    lights(v, x, 24, y, d, f, x)
    wheels(v, x + 5, x + 18, y, f)


def v_vocho(v, x, y, f, d, c, cd, cl):
    """The Beetle -- rounded everywhere."""
    v.blob(x + 10, y - 5, 10, 4, c)
    v.R(x + 1, y - 5, x + 19, y - 2, c)
    v.R(x + 1, y - 3, x + 19, y - 2, cd)
    v.blob(x + 10, y - 8, 6, 3, c)
    v.blob(x + 10, y - 8, 5, 2, "glass")
    v.VL(x + 10, y - 9, y - 7, c)
    v.P(x + 3, y - 6, cl); v.P(x + 4, y - 7, cl)
    lights(v, x, 20, y, d, f, x)
    wheels(v, x + 5, x + 16, y, f)


def v_taxi(v, x, y, f, d):
    v_vocho(v, x, y, f, d, "taxi", "taxidk", "pinkli")
    v.R(x + 1, y - 4, x + 19, y - 3, "carw")
    v.R(x + 7, y - 12, x + 13, y - 11, "yell")
    v.P(x + 10, y - 13, "yelldk")


def v_combi(v, x, y, f, d, c, cd, cl):
    """VW combi -- flat face, split screen."""
    v.R(x + 1, y - 11, x + 25, y - 2, c)
    v.R(x + 1, y - 3, x + 25, y - 2, cd)
    v.R(x + 1, y - 11, x + 25, y - 11, cl)
    v.R(x + 1, y - 7, x + 25, y - 6, "carw")
    v.R(x + 3, y - 10, x + 23, y - 8, "glass")
    v.VL(x + 13, y - 10, y - 8, c)
    v.R(x + 4, y - 15, x + 22, y - 12, "carwd")          # roof rack
    v.R(x + 4, y - 15, x + 22, y - 15, "wood")
    lights(v, x, 26, y, d, f, x)
    wheels(v, x + 6, x + 20, y, f)


def v_pesero(v, x, y, f, d):
    """Green-and-white pesero."""
    v.R(x + 1, y - 12, x + 31, y - 2, "carw")
    v.R(x + 1, y - 6, x + 31, y - 2, "pes")
    v.R(x + 1, y - 3, x + 31, y - 2, "pesd")
    v.R(x + 1, y - 12, x + 31, y - 12, "carwl")
    v.R(x + 3, y - 11, x + 29, y - 8, "glass")
    for gx in range(x + 9, x + 29, 7): v.VL(gx, y - 11, y - 8, "pes")
    v.R(x + 4, y - 7, x + 14, y - 7, "pesl")
    lights(v, x, 32, y, d, f, x)
    wheels(v, x + 7, x + 25, y, f)


def v_pickup(v, x, y, f, d, c, cd, cl):
    v.R(x + 1, y - 6, x + 26, y - 2, c)
    v.R(x + 1, y - 3, x + 26, y - 2, cd)
    cab = (x + 15, x + 25) if d > 0 else (x + 2, x + 12)
    v.R(cab[0], y - 10, cab[1], y - 6, c)
    v.R(cab[0], y - 10, cab[1], y - 10, cl)
    v.R(cab[0] + 1, y - 9, cab[1] - 1, y - 8, "glass")
    bed = (x + 2, x + 13) if d > 0 else (x + 14, x + 25)
    v.R(bed[0], y - 8, bed[1], y - 6, cd)
    v.R(bed[0] + 1, y - 10, bed[0] + 5, y - 9, "wood")   # cargo
    v.R(bed[0] + 6, y - 9, bed[1] - 1, y - 9, "wooddk")
    lights(v, x, 27, y, d, f, x)
    wheels(v, x + 5, x + 21, y, f)


def v_truck(v, x, y, f, d):
    box = (x + 1, x + 26) if d > 0 else (x + 12, x + 37)
    cab = (x + 27, x + 37) if d > 0 else (x + 1, x + 11)
    v.R(box[0], y - 14, box[1], y - 3, "carw")
    v.R(box[0], y - 14, box[1], y - 13, "carwl")
    v.R(box[0], y - 4, box[1], y - 3, "carwd")
    v.R(box[0] + 3, y - 11, box[1] - 3, y - 7, "orange")
    v.R(cab[0], y - 10, cab[1], y - 3, "carr")
    v.R(cab[0], y - 10, cab[1], y - 10, "carrl")
    v.R(cab[0] + 1, y - 9, cab[1] - 1, y - 7, "glass")
    v.R(x + 1, y - 3, x + 37, y - 2, "carkd")
    lights(v, x, 38, y, d, f, x)
    wheels(v, x + 7, x + 31, y, f)


def v_moto(v, x, y, f, d):
    v.blob(x + 2, y - 2, 2.4, 2, "dark"); v.blob(x + 11, y - 2, 2.4, 2, "dark")
    v.R(x + 3, y - 5, x + 10, y - 3, "cark")
    v.R(x + 5, y - 8, x + 9, y - 5, "carr")
    v.R(x + 8, y - 9, x + 11, y - 7, "carkl")            # rider
    v.R(x + 6, y - 11, x + 9, y - 8, "carb")
    v.R(x + 6, y - 13, x + 9, y - 11, "cark")
    v.P(x + 7, y - 14, "cark")
    v.P(x + 12, y - 5, "lit2" if d > 0 else "red")


def v_metrobus(v, x, y, f, d):
    v.R(x, y - 14, x + 56, y - 3, "red")
    v.R(x, y - 14, x + 56, y - 14, "pinkli")
    v.R(x, y - 4, x + 56, y - 3, "pinkdk")
    v.R(x + 2, y - 12, x + 54, y - 9, "glass")
    for gx in range(x + 9, x + 54, 9): v.VL(gx, y - 12, y - 9, "red")
    v.R(x, y - 8, x + 56, y - 8, "carw")
    for dx in (x + 8, x + 30, x + 48):                   # doors
        v.R(dx, y - 12, dx + 1, y - 4, "pinkdk")
    lights(v, x, 57, y, d, f, x)
    wheels(v, x + 10, x + 46, y, f)


# lane patterns: (draw fn, width, trailing gap). Period = sum of width+gap.
LANE_FAR = [
    (lambda v, x, y, f, d: v_car(v, x, y, f, d, "cars", "carsd", "carsl"), 24, 5),
    (lambda v, x, y, f, d: v_vocho(v, x, y, f, d, "carw", "carwd", "carwl"), 20, 6),
    (lambda v, x, y, f, d: v_car(v, x, y, f, d, "carb", "carbd", "carbl"), 24, 5),
    (lambda v, x, y, f, d: v_vocho(v, x, y, f, d, "cark", "carkd", "carkl"), 20, 7),
    (lambda v, x, y, f, d: v_car(v, x, y, f, d, "carw", "carwd", "carwl"), 24, 6),
]
LANE_NEAR = [
    (lambda v, x, y, f, d: v_metrobus(v, x, y, f, d), 57, 5),
    (lambda v, x, y, f, d: v_taxi(v, x, y, f, d), 20, 4),
    (lambda v, x, y, f, d: v_pickup(v, x, y, f, d, "cars", "carsd", "carsl"), 27, 4),
    (lambda v, x, y, f, d: v_pesero(v, x, y, f, d), 32, 4),
    (lambda v, x, y, f, d: v_moto(v, x, y, f, d), 13, 4),
    (lambda v, x, y, f, d: v_truck(v, x, y, f, d), 38, 5),
    (lambda v, x, y, f, d: v_car(v, x, y, f, d, "carr", "carrd", "carrl"), 24, 4),
    (lambda v, x, y, f, d: v_combi(v, x, y, f, d, "pes", "pesd", "pesl"), 26, 4),
    (lambda v, x, y, f, d: v_vocho(v, x, y, f, d, "yell", "yelldk", "lit2"), 20, 5),
]


def lane(v, f, pattern, y, d):
    period = sum(w + g for _, w, g in pattern)
    shift = int(round(f * period / float(FRAMES)))
    base = -period + (shift if d > 0 else period - shift)
    while base < W + period:
        x = base
        for fn, w, g in pattern:
            if -w <= x <= W:
                fn(v, x, y, f, d)
                if (x // 7) % 3 == 0:
                    exhaust(v, x if d > 0 else x + w, y, f, x)
            x += w + g
        base += period


def traffic(v, f):
    lane(v, f, LANE_FAR, 102, -1)     # heading west, low cars only
    lane(v, f, LANE_NEAR, 110, 1)     # heading east, everything else


def people(v, f):
    def person(x, y, top, bot, hair, bob):
        yy = y - bob
        v.R(x, yy - 6, x + 2, yy - 4, hair); v.R(x, yy - 4, x + 2, yy - 3, "skin")
        v.R(x, yy - 3, x + 2, yy, top); v.R(x, yy, x + 2, yy + 3, bot)
        v.P(x, yy + 3, "dark"); v.P(x + 2, yy + 3, "dark")
    b = 1 if (f // 4) % 2 == 0 else 0
    for x, t, bt, hr, ph in [(58, "teal", "dark2", "dark", b), (66, "yell", "purp", "trunkdk", 1 - b),
                             (186, "pinkli", "dark2", "dark", b), (266, "orange", "dark2", "trunkdk", 1 - b),
                             (330, "teal", "wooddk", "dark", b), (378, "purpli", "dark2", "trunkdk", 1 - b)]:
        person(x, 121, t, bt, hr, ph)
    dx = 150 + int(math.sin(f * .26) * 3)
    v.R(dx, 121, dx + 5, 123, "wood"); v.R(dx + 5, 119, dx + 7, 121, "wood")
    v.P(dx + 7, 119, "wooddk"); v.P(dx, 120, "wooddk")
    v.P(dx, 124, "wooddk"); v.P(dx + 4, 124, "wooddk")
    v.R(286, 119, 302, 123, "cream"); v.R(286, 117, 302, 119, "red")
    v.R(286, 119, 302, 119, "creamdk")
    v.blob(289, 124, 2, 2, "dark"); v.blob(299, 124, 2, 2, "dark")
    for i in range(4): v.P(289 + i * 3, 118, "yell")
    for i in range(3):
        v.P(294 + int(math.sin(f * .3 + i) * 1.5), 115 - i * 2 - int((f * .6 + i * 2) % 4), "white")


def props(v, f):
    v.R(94, 120, 108, 121, "wood"); v.R(94, 117, 108, 118, "wood")
    v.VL(95, 118, 124, "wooddk"); v.VL(107, 118, 124, "wooddk")
    bx = 234
    v.blob(bx, 122, 3, 3, "dark2"); v.blob(bx + 10, 122, 3, 3, "dark2")
    v.R(bx, 118, bx + 10, 119, "teal"); v.P(bx + 5, 117, "tealdk")
    v.R(bx + 9, 116, bx + 10, 118, "tealdk")


def trafficlight(v, f):
    x, y = 274, 84
    v.R(x, y, x + 1, WALK0, "dark2"); v.R(x - 2, y - 10, x + 3, y, "dark")
    ph = (f // 8) % 3
    v.R(x - 1, y - 9, x + 2, y - 7, "red" if ph == 0 else "dark2")
    v.R(x - 1, y - 6, x + 2, y - 4, "yell" if ph == 1 else "dark2")
    v.R(x - 1, y - 3, x + 2, y - 1, "green" if ph == 2 else "dark2")


def petals(v, f):
    for i in range(10):
        sx = [14, 20, 26, 414, 420, 426, 16, 418, 22, 424][i]
        yy = 90 + (f * 1.4 + i * 7) % 38
        if yy > WALK1: continue
        v.P(sx + int(math.sin(f * .3 + i * 1.3) * 3), int(yy), "jacli" if i % 2 else "jac")


# ═════════════════════════════════════════════ compose
def frame(f):
    v = Cv()
    sky(v); clouds(v, f)
    mountains(v, f)
    smoglayer(v, 62, 93, "smogl", 9, 5)           # haze over the volcanoes
    far_city(v, f)
    smoglayer(v, 70, 93, "smog", 9, 4, 3)         # inversion layer
    valley_city(v, f)
    torre_mayor(v, f); torre_reforma(v, f); bbva(v, f)
    stamp(v, torre_virreyes, f); stamp(v, mitikah, f)
    stamp(v, pantalon, f); stamp(v, estela, f)
    smoglayer(v, 80, 93, "smog2", 11, 6, 1)
    powerlines(v, f)
    stamp(v, revolucion, f); stamp(v, catedral, f)
    stamp(v, bellas_artes, f); stamp(v, torre_latino, f); stamp(v, soumaya, f)
    shops(v, f)
    stamp(v, angel, f, "inkw")
    treeline(v, f); glorieta(v, f); papel(v, f); flag(v, f)
    jacaranda(v, 18, WALK1); jacaranda(v, 420, WALK1)
    palms(v, 196, GND); palms(v, 252, GND)
    street(v, f); trafficlight(v, f)
    props(v, f); petals(v, f); people(v, f)
    traffic(v, f)
    metro(v, f)
    return v.im


if __name__ == "__main__":
    out = os.path.dirname(os.path.abspath(__file__))
    frames = [frame(f).resize((W * SCALE, H * SCALE), Image.NEAREST) for f in range(FRAMES)]
    frames[0].save(os.path.join(out, "preview.png"))
    pal = frames[0].convert("P", palette=Image.ADAPTIVE, colors=128)
    fr = [im.quantize(palette=pal, dither=Image.NONE) for im in frames]
    fr[0].save(os.path.join(out, "cdmx-banner.gif"), save_all=True, append_images=fr[1:],
               duration=90, loop=0, optimize=True, disposal=2)
    print("ok", round(os.path.getsize(os.path.join(out, "cdmx-banner.gif")) / 1024), "KB")
