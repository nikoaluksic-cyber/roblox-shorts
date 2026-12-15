import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=4242)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
HIDE = [0, -400, 0]
END = 99

T_BECOMES, T_TIGER_N, T_TIGER, T_NOW, T_MY, T_LAMBO, T_DRIVE, T_IT, T_GMA, T_GPA, T_FETCH = w(9), w(12), w(15), w(16), w(21), w(26), w(27), w(32), w(38), w(42), w(43)
T_SO, T_THEN, T_HELD, T_TREXW, T_BOOM, T_TREX2, T_THEN2, T_ROOF, T_HE, T_SAT, T_NOW2 = w(50), w(62), w(70), w(76), w(77), w(78), w(82), w(85), w(86), w(87), w(92)
T_CHEW, T_AND, T_GPA2, T_BENNY, T_THINK, T_MOUNT, T_NOW3, T_ANDW, T_SMALLER, T_MOM, T_POOF, T_NOW4 = w(96), w(103), w(105), w(110), w(115), w(119), w(120), w(127), w(130), w(132), w(133), w(134)
T_ONE, T_OTHER, T_WITH = w(139), w(142), w(149)
T_SITHIT = T_SAT + 0.22
T_MPOOF = T_MOUNT + 0.12


def smooth(gid, keys, **extra):
    GROUPS[gid] = dict({"type": "move", "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys] + [[END, HIDE if keys[-1][1] is None else list(keys[-1][1])]]}, **extra)


def win_keys(t0, t1=None):
    k = [(0, None), (t0 - 0.001, None), (t0, (0, 0, 0))]
    if t1 is not None:
        k += [(t1 - 0.001, (0, 0, 0)), (t1, None)]
    return k


def shown(gid, t0, t1=None, **extra):
    smooth(gid, win_keys(t0, t1), **extra)


def wag(gid, fn, base, t0, t1=None, amp=28, freq=3.0, axis="y", keys=None):
    group_parts(gid, fn)
    k = keys if keys is not None else win_keys(t0, t1)
    GROUPS[gid] = {"type": "wag", "base": list(base), "axis": axis, "amp": amp, "freq": freq,
                   "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in k] + [[END, HIDE if k[-1][1] is None else list(k[-1][1])]]}


TRIM, GLASS = (250, 250, 250), (160, 210, 240)
RED, GOLD, PINK, BLACK = (220, 40, 45), (240, 200, 60), (240, 110, 130), (25, 25, 28)


# ================================================================== builders
def nice_house(x, wall, roof, z=-16.0, w=16, d=14, h=10, roof_group=None):
    shutter = tuple(int(c * 0.7) for c in roof)
    fz = z + d / 2
    block((x, 0.42, z), (w + 0.4, 0.7, d + 0.4), (200, 195, 190), "Concrete")
    block((x, h / 2 + 0.38, z), (w, h - 0.62, d), wall, "SmoothPlastic")

    def roofparts():
        s_ = d / math.sqrt(2)
        block((x, h, z), (w - 0.2, s_, s_), wall, "SmoothPlastic", (45, 0, 0))
        L = d / math.sqrt(2) + 1.2
        for side in (1, -1):
            block((x, h + d / 4 + 0.3, z + side * (d / 4 + 0.3)), (w + 1.4, 0.5, L), roof, "SmoothPlastic", (side * 45, 0, 0))
        block((x, h + 0.05, fz + 0.9), (w + 1.4, 0.35, 0.35), TRIM, "SmoothPlastic")
        block((x + w * 0.3, h + 3.6, z - 1.5), (1.8, 4.0, 1.8), (170, 80, 70), "Brick")
    if roof_group:
        group_parts(roof_group, roofparts)
    else:
        roofparts()
    block((x, 3.85, fz + 0.10), (3.8, 6.9, 0.12), TRIM, "SmoothPlastic")
    block((x, 3.7, fz + 0.25), (3.0, 6.4, 0.12), (110, 70, 45), "SmoothPlastic")
    for py in (2.2, 5.0):
        block((x, py, fz + 0.36), (2.2, 2.0, 0.04), (95, 60, 38), "SmoothPlastic")
    ball((x + 1.05, 3.6, fz + 0.45), 0.3, (230, 190, 60), "Metal")
    block((x, 7.6, fz + 0.9), (5.0, 0.3, 1.8), roof, "SmoothPlastic", (-12, 0, 0))
    block((x + 2.6, 5.8, fz + 0.2), (0.5, 0.8, 0.3), (40, 40, 45), "Metal")
    ball((x + 2.6, 5.6, fz + 0.5), 0.45, (255, 230, 170), "Neon")
    for wx in (-w * 0.3, w * 0.3):
        cxw, cy = x + wx, h * 0.55
        block((cxw, cy, fz + 0.10), (3.6, 3.2, 0.12), TRIM, "SmoothPlastic")
        block((cxw, cy, fz + 0.21), (3.0, 2.6, 0.06), GLASS, "Glass")
        block((cxw, cy, fz + 0.29), (0.18, 2.6, 0.06), TRIM, "SmoothPlastic")
        block((cxw, cy, fz + 0.36), (3.0, 0.18, 0.06), TRIM, "SmoothPlastic")
        for sx in (-2.35, 2.35):
            block((cxw + sx, cy, fz + 0.10), (0.9, 3.2, 0.12), shutter, "SmoothPlastic")
        block((cxw, cy - 1.9, fz + 0.45), (3.4, 0.6, 0.7), (130, 85, 55), "Wood")
        for i in range(5):
            ball((cxw - 1.3 + i * 0.65, cy - 1.45, fz + 0.45), 0.5, [(250, 90, 120), (255, 220, 80), (250, 250, 250)][i % 3])


def yard(hx, mailbox=True):
    for side in (-1, 1):
        for k in range(3):
            bush(hx + side * 10.5, -12 + k * 2.8, 0.9)
    flowers(hx - 5.5, -6.6, 5)
    if mailbox:
        block((hx + 6.5, 1.6, -5.9), (0.25, 3.2, 0.25), (60, 60, 65), "Metal")
        block((hx + 6.5, 3.4, -5.9), (0.9, 0.8, 1.4), (60, 90, 170), "Metal")


def bubble(gid, x, y, z, text, t0, t1, wd=None, tail=-1):
    wd = wd or max(3.0, 0.62 * len(text) + 1.2)
    def b():
        sign((x, y, z), (wd, 1.7, 0.2), text, (25, 25, 25), (255, 255, 255), yaw=180)
        block((x + tail * wd * 0.25, y - 1.0, z), (0.55, 0.55, 0.18), (255, 255, 255), "SmoothPlastic", (0, 0, 45))
    group_parts(gid, b)
    shown(gid, t0, t1)


def seg(p0, p1, th, c, m="SmoothPlastic", **kw):
    L = math.dist(p0, p1)
    yaw = math.degrees(math.atan2(p1[0] - p0[0], p1[2] - p0[2]))
    pitch = -math.degrees(math.asin((p1[1] - p0[1]) / L))
    block(tuple((a + b) / 2 for a, b in zip(p0, p1)), (th, th, L), c, m, (pitch, yaw, 0), **kw)


def poof(gid, x, y, z, t, size=1.0, dur=0.5):
    def b():
        for k in range(9):
            a = k * 2 * math.pi / 9
            ball((x + math.cos(a) * 1.6 * size, y + 1.2 * size + (k % 3) * 0.7 * size, z + math.sin(a) * 1.6 * size), random.uniform(1.6, 2.4) * size, (250, 250, 250))
        ball((x, y + 1.8 * size, z), 2.8 * size, (255, 255, 255))
        for k in range(8):
            a = k * 2 * math.pi / 8 + 0.3
            block((x + math.cos(a) * 3.0 * size, y + 1.0 * size + (k % 4) * 0.8 * size, z + math.sin(a) * 3.0 * size), (0.4 * size,) * 3, (255, 225, 80), "Neon", (45, 45, 0))
    group_parts(gid, b)
    GROUPS[gid] = {"type": "scale", "base": [x, y, z], "track": [[0, 0], [t - 0.001, 0], [t, 0.4], [t + 0.08, 1.2], [t + dur * 0.6, 1.0], [t + dur, 0]]}


DOGC = [((230, 180, 90), (200, 140, 60)), ((140, 90, 50), (100, 60, 35)), ((240, 238, 230), (210, 205, 195))]


def dog_parts(s=1.0, ci=0, collar=RED):
    c, c2 = DOGC[ci % len(DOGC)]
    parts = [("Block", (0, 1.3 * s, 0.1 * s), (1.2 * s, 1.0 * s, 2.2 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 2.1 * s, -1.25 * s), (1.0 * s, 1.0 * s, 1.0 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.88 * s, -1.95 * s), (0.62 * s, 0.5 * s, 0.5 * s), c2, "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0, 2.05 * s, -2.22 * s), (0.28 * s, 0.24 * s, 0.2 * s), BLACK, "SmoothPlastic", (0, 0, 0)),
             ("Block", (-0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, 12)),
             ("Block", (0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, -12)),
             ("Ball", (-0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.95 * s, 1.35 * s), (0.22 * s, 0.9 * s, 0.22 * s), c, "SmoothPlastic", (-35, 0, 0)),
             ("Block", (0, 1.72 * s, -0.86 * s), (1.04 * s, 0.22 * s, 0.24 * s), collar, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.58 * s, -2.05 * s), (0.26 * s, 0.06 * s, 0.34 * s), PINK, "SmoothPlastic", (25, 0, 0))]
    for lx in (-0.38, 0.38):
        for lz in (-0.7, 0.85):
            parts.append(("Block", (lx * s, 0.42 * s, lz * s), (0.34 * s, 0.84 * s, 0.34 * s), c, "SmoothPlastic", (0, 0, 0)))
    return parts


def tiger_parts(s=1.25):
    T, W, K = (240, 140, 40), (250, 245, 235), (30, 25, 25)
    p = [("Block", (0, 2.6, 0), (2.4, 2.0, 4.6), T), ("Block", (0, 3.9, -2.9), (2.0, 1.8, 1.7), T),
         ("Block", (0, 3.55, -3.92), (1.1, 0.8, 0.5), W), ("Block", (0, 3.85, -4.2), (0.45, 0.3, 0.12), (200, 90, 100)),
         ("Block", (0, 3.0, 3.3), (0.3, 0.3, 2.4), T), ("Block", (0, 3.0, 4.6), (0.34, 0.34, 0.5), K),
         ("Block", (0, 2.6, -2.33), (1.6, 1.4, 0.06), W)]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.75, 4.95, -2.8), (0.6, 0.6, 0.3), T), ("Ball", (sx * 0.75, 4.95, -2.97), (0.34, 0.34, 0.1), W),
              ("Ball", (sx * 0.45, 4.25, -3.78), (0.3, 0.34, 0.1), K), ("Ball", (sx * 0.4, 4.32, -3.84), (0.1, 0.1, 0.04), W),
              ("Ball", (sx * 0.7, 3.42, -3.6), (0.7, 0.6, 0.5), W),
              ("Block", (sx * 0.3, 4.55, -3.79), (0.18, 0.45, 0.06), K)]
        for lz in (-1.6, 1.6):
            p += [("Block", (sx * 0.75, 0.85, lz), (0.8, 1.7, 0.8), T), ("Block", (sx * 0.75, 0.12, lz - 0.12), (0.9, 0.24, 1.0), W)]
    for zz in (-1.3, -0.3, 0.7, 1.7):
        p.append(("Block", (0, 2.62, zz), (2.46, 2.06, 0.24), K))
    p.append(("Block", (0, 3.5, -2.0), (2.06, 0.25, 1.0), RED))          # collar
    return [(sh, tuple(v * s for v in pos), tuple(v * s for v in size), c, "SmoothPlastic", (0, 0, 0)) for sh, pos, size, c in p]


def lambo_parts(roll=0.0):
    Y, D = (250, 200, 30), (35, 35, 40)
    p = [("Block", (0, 1.2, 0), (4.4, 1.2, 9.0), Y, (0, 0, 0)), ("Block", (0, 1.65, -3.9), (4.2, 0.5, 1.6), Y, (0, 0, 0)),
         ("Block", (0, 2.1, -2.4), (4.2, 0.6, 2.6), Y, (0, 0, 0)), ("Block", (0, 2.9, -0.9), (3.8, 1.3, 0.15), GLASS, (-35, 0, 0)),
         ("Block", (0, 2.25, 3.1), (4.2, 0.9, 2.6), Y, (0, 0, 0)), ("Block", (0, 3.45, 4.2), (4.6, 0.2, 0.9), D, (0, 0, 0)),
         ("Block", (0, 0.75, 0), (4.5, 0.3, 7.0), D, (0, 0, 0)), ("Ball", (0, 1.7, -4.75), (0.7, 0.5, 0.4), BLACK, (0, 0, 0)),
         ("Block", (0, 1.12, -5.0), (0.8, 0.1, 1.0), PINK, (25, 0, 0))]
    for sx in (-1, 1):
        p += [("Block", (sx * 0.95, 2.0, 0.6), (1.4, 1.0, 1.4), D, (0, 0, 0)), ("Block", (sx * 0.95, 2.75, 1.4), (1.4, 1.6, 0.35), D, (0, 0, 0)),
              ("Block", (sx * 1.6, 2.95, 4.2), (0.2, 0.75, 0.2), D, (0, 0, 0)),
              ("Ball", (sx * 1.3, 1.95, -4.62), (0.95, 0.95, 0.3), (255, 255, 255), (0, 0, 0)),
              ("Ball", (sx * 1.25, 1.9, -4.8), (0.45, 0.45, 0.12), BLACK, (0, 0, 0)),
              ("Block", (sx * 2.25, 2.25, -2.9), (0.4, 1.5, 0.9), (170, 110, 40), (0, 0, sx * 18))]
        for wz in (-3.0, 3.0):
            p += [("Cylinder", (sx * 2.25, 0.8, wz), (0.7, 1.6, 1.6), (30, 30, 30), (0, 0, 0)),
                  ("Cylinder", (sx * 2.29, 0.8, wz), (0.7, 0.8, 0.8), (200, 200, 210), (0, 0, 0))]
    out = []
    cr, sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))
    for sh, pos, size, c, r in p:
        x, y, z = pos
        if roll:
            x, y = x * cr - (y - 0.0) * sr, x * sr + y * cr
        out.append((sh, (x, y, z), size, c, "SmoothPlastic" if c != GLASS else "Glass", (r[0], r[1], r[2] + roll)))
    return out


def lambo_tail(roll=0.0):
    x, y = 0.0, 3.7
    if roll:
        cr, sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))
        x, y = x * cr - y * sr, x * sr + y * cr
    return [("Block", (x, y, 4.85), (0.35, 2.0, 0.35), (250, 200, 30), "SmoothPlastic", (-30, 0, roll))]


def limo_parts():
    K, C = (25, 25, 30), (200, 200, 210)
    p = [("Block", (0, 1.5, 0), (4.4, 1.8, 16), K, "SmoothPlastic", (0, 0, 0)), ("Block", (0, 3.05, 0.6), (4.0, 1.3, 10), K, "SmoothPlastic", (0, 0, 0)),
         ("Block", (0, 1.9, 0), (4.46, 0.15, 16.06), C, "Metal", (0, 0, 0)), ("Block", (0, 1.4, -8.03), (3.6, 0.5, 0.06), C, "Metal", (0, 0, 0))]
    for sx in (-1, 1):
        p.append(("Block", (sx * 2.02, 3.1, 0.6), (0.06, 0.8, 9.2), (40, 50, 70), "Glass", (0, 0, 0)))
        p += [("Block", (sx * 1.6, 3.0, -7.4), (0.12, 1.4, 0.12), C, "Metal", (0, 0, 0)), ("Block", (sx * 1.6, 3.5, -7.0), (0.06, 0.6, 0.8), (60, 90, 200) if sx < 0 else (220, 50, 50), "SmoothPlastic", (0, 0, 0))]
        for wz in (-5.5, 0.0, 5.5):
            p.append(("Cylinder", (sx * 2.25, 0.8, wz), (0.7, 1.6, 1.6), (20, 20, 20), "SmoothPlastic", (0, 0, 0)))
    return p


def board_parts():
    p = [("Block", (0, 1.0, 0), (4.6, 0.35, 15), (25, 25, 30), "SmoothPlastic", (0, 0, 0)),
         ("Cylinder", (0, 1.0, -7.5), (0.35, 4.6, 4.6), (25, 25, 30), "SmoothPlastic", (0, 0, 90)),
         ("Cylinder", (0, 1.0, 7.5), (0.35, 4.6, 4.6), (25, 25, 30), "SmoothPlastic", (0, 0, 90)),
         ("Block", (0, 1.2, 0), (4.0, 0.06, 13), (60, 60, 65), "SmoothPlastic", (0, 0, 0))]
    for sx in (-1, 1):
        for wz in (-6.0, 6.0):
            p.append(("Cylinder", (sx * 1.7, 0.45, wz), (0.8, 0.9, 0.9), (250, 210, 40), "SmoothPlastic", (0, 0, 0)))
        p.append(("Block", (sx * 0.0, 0.75, -6.0 if sx < 0 else 6.0), (3.0, 0.3, 0.5), (180, 180, 190), "Metal", (0, 0, 0)))
    return p


G, BEL, SPK = (95, 175, 85), (205, 225, 150), (60, 130, 60)


def trex_parts(s=1.0, sit=False, tail=True):
    dy = -6.0 if sit else 0.0
    p = []
    if sit:
        for sx in (-1, 1):
            p += [("Block", (sx * 2.4, 2.2, -0.8), (2.8, 3.0, 5.6), G), ("Block", (sx * 2.4, 0.5, -3.9), (2.8, 1.0, 4.0), G)]
            for k in (-1, 0, 1):
                p.append(("Block", (sx * 2.4 + k * 0.8, 0.3, -6.1), (0.5, 0.4, 0.6), (250, 250, 245)))
    else:
        for sx in (-1, 1):
            p += [("Block", (sx * 2.3, 7.0, 1.2), (2.8, 5.0, 3.6), G), ("Block", (sx * 2.3, 2.9, 1.8), (2.0, 4.4, 2.0), G),
                  ("Block", (sx * 2.3, 0.5, 0.6), (2.8, 1.0, 4.2), G)]
            for k in (-1, 0, 1):
                p.append(("Block", (sx * 2.3 + k * 0.8, 0.3, -1.6), (0.5, 0.4, 0.6), (250, 250, 245)))
    up = [("Block", (0, 11.4, 1.4), (6.2, 6.4, 10.0), G), ("Block", (0, 10.6, -3.66), (4.4, 4.6, 0.3), BEL),
          ("Block", (0, 15.3, -4.2), (4.8, 5.6, 4.4), G), ("Block", (0, 18.6, -7.4), (5.2, 4.0, 7.6), G),
          ("Block", (0, 15.9, -7.6), (4.6, 1.3, 6.4), G), ("Block", (0, 16.6, -7.7), (4.7, 0.35, 6.6), (130, 40, 45)),
          ("Block", (0, 16.6, -4.2), (5.3, 1.0, 4.9), RED), ("Ball", (0, 15.85, -6.75), (1.2, 1.2, 0.4), GOLD),
          ("Block", (0.6, 16.25, -11.55), (1.2, 0.25, 1.8), PINK)]
    for sx in (-1, 1):
        up += [("Ball", (sx * 1.5, 19.6, -11.25), (1.7, 1.7, 0.5), (255, 255, 255)), ("Ball", (sx * 1.4, 19.5, -11.48), (0.85, 0.85, 0.3), BLACK),
               ("Ball", (sx * 1.2, 19.8, -11.6), (0.25, 0.25, 0.1), (255, 255, 255)), ("Block", (sx * 0.6, 17.6, -11.23), (0.4, 0.3, 0.1), (40, 70, 40)),
               ("Block", (sx * 3.0, 12.6, -4.4), (1.0, 2.6, 1.0), G), ("Block", (sx * 3.0, 11.5, -5.6), (1.1, 0.7, 1.1), G)]
        for zz in (-10.6, -9.5, -8.4, -7.3, -6.2):
            up.append(("Block", (sx * 2.05, 16.3, zz), (0.35, 0.45, 0.35), (250, 250, 245)))
    for zz in (-2.6, -0.4, 1.8, 4.0, 6.2):
        up.append(("Block", (0, 14.75, zz), (0.5, 1.3, 1.3), SPK))
    up += [("Block", (0, 20.75, -8.6), (0.5, 0.9, 0.9), SPK), ("Block", (0, 20.75, -6.4), (0.5, 0.9, 0.9), SPK)]
    p += [(sh, (pos[0], pos[1] + dy, pos[2]), size, c) for sh, pos, size, c in up]
    rot = {}
    for i, q in enumerate(p):
        if q[3] == SPK:
            rot[i] = (45, 0, 0)
    out = [(sh, tuple(v * s for v in pos), tuple(v * s for v in size), c, "SmoothPlastic", rot.get(i, (0, 0, 0))) for i, (sh, pos, size, c) in enumerate(p)]
    t = trex_tail(s, dy if not sit else -6.0)
    return out + (t if tail else [])


def trex_tail(s=1.0, dy=0.0):
    segs = [((0, 10.8, 8.6), (4.6, 4.4, 5.5)), ((0, 9.4, 13.4), (3.4, 3.2, 5.5)), ((0, 8.0, 17.8), (2.2, 2.0, 5.0)), ((0, 7.0, 21.4), (1.2, 1.1, 3.2))]
    out = []
    for (x, y, z), size in segs:
        yy = max(size[1] / 2 + 0.05, y + dy)
        out.append(("Block", (x * s, yy * s, z * s), tuple(v * s for v in size), G, "SmoothPlastic", (0, 0, 0)))
    return out


def cupcake_parts(s=1.1):
    WR, FR = (250, 150, 180), (255, 236, 242)
    p = [("Cylinder", (0, 1.3, 0), (1.6, 2.6, 2.6), WR, (0, 0, 90)), ("Ball", (0, 2.5, 0), (2.9, 1.8, 2.9), FR, (0, 0, 0)),
         ("Ball", (0, 3.3, 0), (2.0, 1.4, 2.0), FR, (0, 0, 0)), ("Ball", (0, 3.95, 0), (1.2, 1.0, 1.2), FR, (0, 0, 0)),
         ("Ball", (0, 4.6, 0), (0.6, 0.6, 0.6), (220, 30, 40), (0, 0, 0)), ("Block", (0, 1.05, -1.32), (0.5, 0.1, 0.3), PINK, (25, 0, 0))]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.45, 1.6, -1.3), (0.4, 0.46, 0.14), BLACK, (0, 0, 0)), ("Ball", (sx * 0.4, 1.68, -1.38), (0.12, 0.12, 0.05), (255, 255, 255), (0, 0, 0)),
              ("Block", (sx * 1.55, 2.6, -0.2), (0.4, 1.2, 0.8), (150, 95, 55), (0, 0, sx * 20))]
        for lz in (-0.6, 0.6):
            p.append(("Block", (sx * 0.6, 0.25, lz), (0.4, 0.5, 0.4), (150, 95, 55), (0, 0, 0)))
    for k in range(8):
        a = k * 2 * math.pi / 8
        p.append(("Block", (math.cos(a) * 1.0, 2.95 + (k % 2) * 0.35, math.sin(a) * 1.0 - 0.2), (0.12, 0.12, 0.35),
                  [(80, 180, 250), (250, 220, 60), (120, 220, 120), (240, 90, 90)][k % 4], (0, k * 40, 0)))
    return [(sh, tuple(v * s for v in pos), tuple(v * s for v in size), c, "SmoothPlastic", r) for sh, pos, size, c, r in p]


# ================================================================== ground + street
block((0, -0.5, 0), (520, 1, 400), (96, 165, 72), "Grass")
block((KITCHEN, -0.5, 0), (200, 1, 200), (96, 165, 72), "Grass")
block((BATH, -0.5, 0), (200, 1, 200), (96, 165, 72), "Grass")
for i in range(18):
    cloud(random.uniform(-200, 200), random.uniform(70, 110), random.uniform(-200, -60) if i % 3 else random.uniform(80, 200), random.uniform(0.9, 1.5))
block((0, 0.035, 0), (400, 0.07, 7.0), (215, 205, 185), "Concrete")
for k in range(100):
    block((-198 + k * 4.0, 0.071, 0), (0.12, 0.01, 7.0), (190, 180, 160), "SmoothPlastic")
block((0, 0.045, 9.0), (400, 0.09, 11.0), (70, 70, 75), "Asphalt")
for k in range(46):
    block((-196 + k * 8.6, 0.10, 9.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((0, 0.04, 17.0), (400, 0.08, 5.0), (215, 205, 185), "Concrete")
for lx in (-150, -110, -64, -20, 20, 100, 140):
    lamp(lx, 19.2, 8)
for tx in (-140, -86, -30, 12, 40, 84, 118):
    plain_tree(tx, 26.0, 1.0)
for hx in (-160, -112, -88, 110, 158):
    nice_house(hx, random.choice([(250, 220, 200), (200, 220, 250), (230, 240, 200)]), random.choice([(120, 60, 50), (60, 70, 120)]), z=40.0)

HOUSES = [(-168, (240, 190, 200), (150, 60, 90)), (-144, (130, 190, 240), (40, 80, 150)), (-120, (250, 210, 120), (190, 80, 50)),
          (-96, (170, 220, 160), (60, 110, 70)), (-72, (220, 200, 240), (110, 80, 160)), (-24, (180, 220, 230), (50, 110, 140)),
          (24, (245, 200, 160), (160, 90, 60)), (48, (200, 230, 190), (80, 130, 80)), (72, (240, 190, 200), (150, 60, 90)),
          (96, (250, 230, 150), (70, 95, 150))]
for hx, wall, roof in HOUSES:
    nice_house(hx, wall, roof)
    block((hx, 0.03, -6.2), (2.6, 0.05, 5.4), (215, 205, 185), "Concrete")
    yard(hx)

# ------------------------------------------------------------------ hydrant
vcyl(HYD[0], SW, HYD[1], 1.5, 1.0, (220, 40, 40), "SmoothPlastic")
ball((HYD[0], SW + 1.55, HYD[1]), 1.0, (220, 40, 40))
for sx in (-1, 1):
    part("Cylinder", (HYD[0] + sx * 0.6, SW + 1.0, HYD[1]), (0.4, 0.45, 0.45), (230, 200, 60), "Metal")
vcyl(HYD[0], SW, HYD[1], 0.25, 1.3, (220, 40, 40), "SmoothPlastic")

# ------------------------------------------------------------------ rule sign
RS = -3.0
for px in (RULE_X - 4.2, RULE_X + 4.2):
    block((px, 3.6, RS - 0.35), (0.3, 7.2, 0.3), (90, 90, 95), "Metal")
sign((RULE_X, 7.6, RS), (6.0, 1.3, 0.25), "TOWN RULE #1", (255, 255, 255), (210, 50, 50), yaw=180)
block((RULE_X, 4.9, RS - 0.02), (8.0, 3.9, 0.2), (250, 245, 230), "SmoothPlastic")
sign((RULE_X, 6.0, RS + 0.12), (7.6, 1.1, 0.05), "NEVER LET A", (30, 30, 30), (250, 245, 230), yaw=180)
sign((RULE_X, 4.9, RS + 0.12), (7.6, 1.1, 0.05), "5-YEAR-OLD", (210, 40, 40), (250, 245, 230), yaw=180)
sign((RULE_X, 3.8, RS + 0.12), (7.6, 1.1, 0.05), "NAME THE DOG!", (30, 30, 30), (250, 245, 230), yaw=180)

# ------------------------------------------------------------------ grandma's house + porch
nice_house(GMA_X, (250, 225, 235), (130, 70, 120))
yard(GMA_X, mailbox=False)
PZ0, PZ1 = -9.0, -4.0
block((GMA_X, PORCH_Y - 0.15, (PZ0 + PZ1) / 2), (13.0, 0.3, PZ1 - PZ0), (180, 130, 90), "WoodPlanks")
for px in (GMA_X - 6.3, GMA_X + 6.3):
    block((px, PORCH_Y + 2.85, PZ1 - 0.2), (0.35, 5.7, 0.35), TRIM, "SmoothPlastic")
    block((px, PORCH_Y / 2 - 0.15, PZ1 - 0.2), (0.35, PORCH_Y - 0.3, 0.35), TRIM, "SmoothPlastic")
block((GMA_X, PORCH_Y + 5.85, (PZ0 + PZ1) / 2), (13.6, 0.3, PZ1 - PZ0 + 0.6), (130, 70, 120), "SmoothPlastic")
block((GMA_X - 4.4, PORCH_Y + 1.2, PZ1 - 0.2), (3.5, 0.18, 0.18), TRIM, "SmoothPlastic")
for k in range(5):
    block((GMA_X, PORCH_Y - 0.6 - k * 0.55, PZ1 + 0.45 + k * 0.6), (3.2, 0.25, 0.6), (190, 140, 95), "Wood")
# lattice skirt with a dark gap (grandpa hides under the porch)
HOLE = (GMA_X + 3.0, 1.8)
for k in range(13):
    lx = GMA_X - 6.0 + k * 1.0
    if abs(lx - HOLE[0]) < 1.1:
        continue
    block((lx, (PORCH_Y - 0.3) / 2, PZ1 + 0.02), (0.14, PORCH_Y - 0.3, 0.1), TRIM, "SmoothPlastic", (0, 0, 35))
block((GMA_X - 2.15, (PORCH_Y - 0.3) / 2, PZ1 - 0.15), (8.1, PORCH_Y - 0.3, 0.1), (45, 35, 30), "SmoothPlastic")
block((GMA_X + 5.1, (PORCH_Y - 0.3) / 2, PZ1 - 0.15), (2.2, PORCH_Y - 0.3, 0.1), (45, 35, 30), "SmoothPlastic")
# rocking chair
CX, CZ = CHAIR
block((CX, PORCH_Y + 1.35, CZ), (2.2, 0.25, 2.0), (150, 95, 55), "Wood")
block((CX, PORCH_Y + 2.7, CZ - 1.0), (2.2, 2.6, 0.25), (150, 95, 55), "Wood")
for sx in (-1, 1):
    block((CX + sx * 1.0, PORCH_Y + 0.6, CZ), (0.2, 1.3, 0.2), (130, 80, 45), "Wood")
    block((CX + sx * 1.0, PORCH_Y + 0.1, CZ), (0.2, 0.2, 2.8), (130, 80, 45), "Wood", (0, 0, 0))
    block((CX + sx * 1.15, PORCH_Y + 2.0, CZ), (0.2, 0.15, 2.0), (130, 80, 45), "Wood")
ball((GMA_X + 5.0, PORCH_Y + 0.5, -8.2), 1.0, (90, 160, 80))
vcyl(GMA_X + 5.0, PORCH_Y, -8.2, 0.6, 0.9, (190, 90, 60))
block((GMA_X - 2.0, PORCH_Y + 0.03, -6.0), (3.0, 0.04, 2.0), (200, 70, 80), "Fabric")

# ------------------------------------------------------------------ our house (the T-Rex breaks the roof)
nice_house(OUR_X, (255, 235, 170), (200, 70, 60), roof_group="ourroof")
GROUPS["ourroof"] = {"type": "move", "track": [[0, [0, 0, 0]], [T_ROOF - 0.001, [0, 0, 0]], [T_ROOF, HIDE], [END, HIDE]], "jitter": [T_THEN2, T_ROOF, 0.18]}
yard(OUR_X)
block((OUR_X, 0.03, -6.2), (2.6, 0.05, 5.4), (215, 205, 185), "Concrete")


def broken_roof():
    for side in (1, -1):
        block((OUR_X - 4.5, 11.3, -16 + side * 5.6), (6.4, 0.5, 4.0), (200, 70, 60), "SmoothPlastic", (side * 45, 0, 8))
        block((OUR_X + 5.0, 11.0, -16 + side * 5.9), (5.0, 0.5, 3.4), (200, 70, 60), "SmoothPlastic", (side * 45, 0, -10))
    for k, (x, h) in enumerate(((-7.0, 1.6), (-4.0, 0.7), (3.5, 1.2), (6.5, 2.2))):
        block((OUR_X + x, 10.0 + h / 2, -9.6), (2.4, h, 0.6), (255, 235, 170), "SmoothPlastic")
    block((OUR_X, 10.05, -9.1), (17.4, 0.35, 0.35), TRIM, "SmoothPlastic")


group_parts("roofbroken", broken_roof)
shown("roofbroken", T_ROOF)
for k in range(10):
    gid = f"debris{k}"
    a = k * 2 * math.pi / 10
    sx, sz = math.cos(a), math.sin(a)
    group_parts(gid, lambda sx=sx, sz=sz, k=k: block((OUR_X + sx * 3, 15.5, -16 + sz * 3), (random.uniform(1.5, 3.0), 0.5, random.uniform(1.2, 2.4)), (200, 70, 60), "SmoothPlastic", (random.uniform(-40, 40), random.uniform(0, 90), random.uniform(-40, 40))))
    smooth(gid, [(0, None), (T_ROOF - 0.001, None), (T_ROOF, (0, 0, 0)), (T_ROOF + 0.45, (sx * 9, 7 + (k % 3) * 2, sz * 6 + 4)), (T_ROOF + 1.1, (sx * 15, -12, sz * 9 + 7)), (T_ROOF + 1.11, None)])

# T-Rex standing inside our house, head through the roof
group_parts("trex_h", lambda: place(trex_parts(1.0), OUR_X, 0.4, -21.0, 180))
smooth("trex_h", [(0, None), (T_ROOF - 0.001, None), (T_ROOF, (0, -6, 0)), (T_ROOF + 0.22, (0, 0.6, 0)), (T_ROOF + 0.34, (0, 0, 0)), (T_HE - 0.001, (0, 0, 0)), (T_HE, None)])

# ------------------------------------------------------------------ school
SX = SCHOOL_X
block((SX, 0.4, -24), (42, 0.8, 30), (200, 195, 190), "Concrete")
block((SX, 8.4, -24), (40, 15.4, 28), (190, 80, 65), "Brick")
block((SX, 16.3, -24), (41, 0.5, 29), TRIM, "SmoothPlastic")
block((SX, 18.0, -10.2), (14, 3.4, 0.3), TRIM, "SmoothPlastic")
sign((SX, 18.0, -9.95), (13, 2.6, 0.2), "SCHOOL", (255, 255, 255), (40, 80, 160), yaw=180)
for wx in (-15, -9, 9, 15):
    for wy in (5.0, 11.5):
        block((SX + wx, wy, -9.9), (3.6, 3.0, 0.12), TRIM, "SmoothPlastic")
        block((SX + wx, wy, -9.78), (3.0, 2.4, 0.06), GLASS, "Glass")
block((SX, 3.8, -9.9), (6.0, 6.0, 0.2), TRIM, "SmoothPlastic")
block((SX, 3.6, -9.72), (5.0, 5.6, 0.12), (60, 110, 180), "SmoothPlastic")
for k in range(4):
    block((SX, 0.45 - k * 0.0 + 0.0, -8.4 + k * 0.8), (8.0, 0.9 - k * 0.2, 0.8), (210, 205, 200), "Concrete")
vcyl(SX - 14, 0.8, -6.5, 14, 0.3, (200, 200, 205), "Metal")
block((SX - 12.6, 13.6, -6.5), (2.6, 1.6, 0.06), (60, 90, 200), "SmoothPlastic")

# ------------------------------------------------------------------ the limo (flattened into a skateboard)
group_parts("limo", lambda: place(limo_parts(), LIMO[0], ROAD, LIMO[1], -90))
smooth("limo", [(0, (0, 0, 0)), (T_SITHIT - 0.001, (0, 0, 0)), (T_SITHIT, None)])
group_parts("board", lambda: place(board_parts(), LIMO[0], ROAD, LIMO[1], -90))
RIDE0, RIDE1 = -16.0, -27.0
smooth("board", [(0, None), (T_SITHIT - 0.001, None), (T_SITHIT, (0, 0, 0)), (T_NOW2 - 0.001, (0, 0, 0)), (T_NOW2, (RIDE0, 0, 2.6)), (T_CHEW, (RIDE1, 0, 2.6)), (T_CHEW + 0.001, None)])

# the T-Rex in the street: sitting on the limo, then standing and chewing the sports car
group_parts("trex_sit", lambda: place(trex_parts(1.0, sit=True), TREX[0], ROAD, TREX[1] - 1.4, 180))
smooth("trex_sit", [(0, None), (T_HE - 0.001, None), (T_HE, (0, 7, 0)), (T_SAT, (0, 7, 0)), (T_SITHIT, (0, 0, 0)), (T_CHEW - 0.001, (0, 0, 0)), (T_CHEW, None)])
group_parts("trex_st", lambda: place(trex_parts(1.0, tail=False), TREX[0], ROAD, TREX[1], 180))
shown("trex_st", T_CHEW, T_MPOOF)
wag("trex_tail", lambda: place(trex_tail(1.0), TREX[0], ROAD, TREX[1], 180), (TREX[0], 10.8, TREX[1] - 6.0), T_CHEW, T_MPOOF, amp=22, freq=2.4)
group_parts("lambo_chew", lambda: place(lambo_parts(), TREX[0], 14.9, TREX[1] + 9.6, -90))
shown("lambo_chew", T_CHEW, T_AND, jitter=[T_CHEW, T_AND, 0.22])

# ------------------------------------------------------------------ the mountain on Main Street (with a face, ears, collar, tail)
MX, MZ = TREX


def mountain():
    rings = [(15.0, (125, 118, 108)), (13.0, (135, 126, 115)), (11.0, (128, 120, 110)), (9.0, (140, 132, 120)), (7.0, (135, 128, 118)), (5.0, (240, 245, 250)), (3.2, (250, 252, 255))]
    for i, (r, c) in enumerate(rings):
        vcyl(MX, ROAD + i * 5.0, MZ, 5.02, r * 2, c, "Slate" if i < 5 else "SmoothPlastic")
    for k in range(10):
        a = k * 2 * math.pi / 10 + 0.2
        ball((MX + math.cos(a) * 14.5, ROAD + 1.6, MZ + math.sin(a) * 14.5), random.uniform(2.5, 4.0), (115, 110, 100), "Slate")
    for sx in (-1, 1):
        ball((MX + sx * 3.4, 13.0, MZ + 11.3), 3.4, (255, 255, 255))
        ball((MX + sx * 3.2, 12.8, MZ + 12.6), 1.7, BLACK)
        ball((MX + sx * 2.8, 13.4, MZ + 13.3), 0.5, (255, 255, 255))
        block((MX + sx * 8.2, 26.0, MZ), (2.6, 9.0, 4.4), (120, 80, 45), "SmoothPlastic", (0, 0, sx * 22))
    block((MX, 6.4, MZ + 13.2), (3.0, 4.2, 0.4), PINK, "SmoothPlastic", (-12, 0, 0))
    vcyl(MX, ROAD + 20.4, MZ, 1.5, 15.0, RED, "SmoothPlastic")
    ball((MX, 20.6, MZ + 7.6), 1.8, GOLD, "Metal")
    for k in range(6):
        a = k * 1.05
        plain_tree(MX + math.cos(a) * 16.5, MZ + math.sin(a) * 16.5 if math.sin(a) < 0.3 else MZ - 16.5, 0.7)


group_parts("mountain", mountain)
shown("mountain", T_MPOOF, T_POOF + 0.06, wobble=None)
GROUPS["mountain"]["jitter"] = [T_ANDW, T_SMALLER, 0.25]


def mtail():
    for k in range(4):
        block((MX + 13.0 + k * 2.2, 12.0 + k * 4.6, MZ - 3.0), (3.2 - k * 0.5, 5.4, 3.2 - k * 0.5), (120, 80, 45), "SmoothPlastic", (0, 0, -25))


wag("mtail", mtail, (MX + 12.0, 10.0, MZ - 3.0), T_MPOOF, T_POOF + 0.06, amp=24, freq=2.2, axis="z")

# ------------------------------------------------------------------ hook: the girl's puppy becomes a cupcake
wag("cupcake", lambda: place(cupcake_parts(), CUP[0], SW, CUP[1], 160), (CUP[0], SW, CUP[1]), T_BECOMES, T_NOW, amp=6, freq=5.0)
wag("cup_tail", lambda: place([("Block", (0, 1.8, 1.55), (0.28, 1.1, 0.28), (250, 150, 180), "SmoothPlastic", (-35, 0, 0))], CUP[0], SW, CUP[1], 160),
    (CUP[0] + 0.5, SW + 1.4, CUP[1] - 1.4), T_BECOMES, T_NOW, amp=35, freq=4.0)
poof("p_cup", CUP[0] - 1.0, SW, CUP[1] + 0.3, T_BECOMES, 0.8)

# the mayor's small dog becomes a tiger; then they walk
group_parts("mdog", lambda: place(dog_parts(0.8, 0), TIGER0[0] - 0.8, SW, TIGER0[1], 150))
shown("mdog", 0, T_TIGER)
group_parts("tiger", lambda: place(tiger_parts(), TIGER0[0], SW, TIGER0[1], 150))
shown("tiger", T_TIGER, T_NOW)
poof("p_tiger", TIGER0[0], SW, TIGER0[1], T_TIGER, 1.0)
WZ = -1.6
group_parts("tiger_w", lambda: (place(tiger_parts(), WALK0 + 2.6, SW, WZ, -90), seg((WALK0 + 0.15, 2.45, 0.7), (WALK0 + 4.9, 4.4, WZ), 0.14, (200, 40, 40))))
smooth("tiger_w", [(0, None), (T_NOW - 0.001, None), (T_NOW, (0, 0, 0)), (T_MY, (WALK1 - WALK0, 0, 0)), (T_MY + 0.001, None)])
# the tiger at the rule sign, sitting next to the mayor
group_parts("tiger_r", lambda: place(tiger_parts(1.1), RULE_X - 9.6, SW, 1.6, 160))
shown("tiger_r", T_SO, T_THEN)

# the sports car-dog: parked, then driving to school; at the hydrant (tilted); in the T-Rex's mouth (above)
LZ = 7.0
group_parts("lambo", lambda: place(lambo_parts(), LAMBO_P, ROAD, LZ, -90))
DK = [(0, None), (T_MY - 0.001, None), (T_MY, (0, 0, 0)), (T_DRIVE - 0.001, (0, 0, 0)), (T_DRIVE, (DRIVE0 - LAMBO_P, 0, 0)), (T_IT, (DRIVE1 - LAMBO_P, 0, 0)), (T_IT + 0.001, None)]
smooth("lambo", DK)
wag("lambo_tail", lambda: place(lambo_tail(), LAMBO_P, ROAD, LZ, -90), (LAMBO_P - 4.6, 2.9, LZ), 0, keys=DK, amp=30, freq=3.5)
ROLL = -11.0
group_parts("lambo_h", lambda: place(lambo_parts(ROLL), LAMBO_H[0], ROAD + 0.45, LAMBO_H[1], -90))
shown("lambo_h", T_IT, T_GMA)
wag("lambo_h_tail", lambda: place(lambo_tail(ROLL), LAMBO_H[0], ROAD + 0.45, LAMBO_H[1], -90), (LAMBO_H[0] - 4.6, 3.6, LAMBO_H[1] - 0.6), T_IT, T_GMA, amp=30, freq=3.5)


def stream():  # noqa
    pts = [(LAMBO_H[0] - 3.3, 2.1, LAMBO_H[1] - 2.2), (LAMBO_H[0] - 4.2, 2.3, LAMBO_H[1] - 2.6), (LAMBO_H[0] - 5.1, 2.0, LAMBO_H[1] - 3.0), (HYD[0] + 0.4, 1.4, HYD[1] + 0.3)]
    for (x0, y0, z0), (x1, y1, z1) in zip(pts, pts[1:]):
        L = math.dist((x0, y0, z0), (x1, y1, z1))
        yaw = math.degrees(math.atan2(x1 - x0, z1 - z0))
        pitch = -math.degrees(math.asin((y1 - y0) / L))
        block(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (0.22, 0.22, L + 0.1), (255, 222, 40), "SmoothPlastic", (pitch, yaw, 0), t=0.15)
    block((HYD[0] + 0.6, SW + 0.02, HYD[1] + 0.8), (1.4, 0.02, 1.1), (240, 220, 110), "Glass", t=0.4)


group_parts("pee", stream)
shown("pee", T_IT + 0.25, T_GMA, jitter=[T_IT, T_GMA, 0.03])

# ------------------------------------------------------------------ speech bubbles
bubble("b_cup", LILY[0] + 1.9, 6.4, LILY[1] + 0.5, "CUPCAKE!", 0.15, T_BECOMES, wd=4.4, tail=-1)
bubble("b_tiger", MAYOR0[0] + 0.4, 7.6, MAYOR0[1] + 0.6, "TIGER!", T_TIGER_N, T_TIGER + 0.25, wd=4.2, tail=-1)
bubble("b_gpa", -49.0, 6.7, -4.3, "GRANDPA!", T_GMA + 0.3, T_GPA, wd=3.6, tail=-1)
bubble("b_rename", 0.0, 6.2, -0.4, "RENAME HIM!", T_BENNY, T_THINK, wd=6.0, tail=1)
bubble("b_trex", 597.4, 5.0, 3.6, "T-REX!", T_TREXW - 0.15, T_BOOM, wd=3.2, tail=-1)
bubble("b_think", -4.0, 4.6, -0.2, ". . .", T_THINK + 0.2, T_MOUNT, wd=3.0, tail=-1)
bubble("b_mount", -4.0, 4.6, -0.2, "MOUNTAIN!", T_MOUNT, T_NOW3, wd=4.2, tail=-1)
bubble("b_smaller", 0.8, 6.0, -0.4, "SMALLER!", T_SMALLER, T_MOM, wd=4.2, tail=-1)
bubble("b_mom", -4.0, 4.6, -0.2, "...MOM?", T_MOM, T_POOF, wd=4.0, tail=-1)

# ------------------------------------------------------------------ poofs
poof("p_trex", KITCHEN, 0.0, -1.0, T_BOOM, 2.0, 0.6)
poof("p_mount", MX, ROAD, MZ + 4.0, T_MOUNT + 0.05, 5.0, 0.6)
poof("p_mom", MX, ROAD, MZ + 4.0, T_POOF, 6.0, 0.6)

# ================================================================== KITCHEN set (open top)
KX = KITCHEN
for i in range(15):
    for j in range(10):
        block((KX - 14 + i * 2.0, 0.05 + ((i + j) % 2) * 0.004, -9 + j * 2.0), (2.0, 0.1, 2.0), (245, 245, 240) if (i + j) % 2 else (60, 60, 70), "SmoothPlastic")
block((KX, 5.5, -10.25), (30.5, 11, 0.5), (250, 235, 200), "SmoothPlastic")
for sx in (-1, 1):
    block((KX + sx * 15.25, 5.5, 0.0), (0.5, 11, 21), (250, 235, 200), "SmoothPlastic")
block((KX, 1.6, -9.98), (30, 0.3, 0.06), (200, 150, 110), "Wood")
# window with curtains (back wall, left)
block((KX - 8.0, 6.6, -9.98), (5.4, 3.8, 0.06), TRIM, "SmoothPlastic")
block((KX - 8.0, 6.6, -9.92), (4.8, 3.2, 0.06), (150, 210, 250), "Glass")
for sx in (-1, 1):
    block((KX - 8.0 + sx * 2.9, 6.8, -9.85), (1.1, 4.6, 0.1), (220, 60, 60), "Fabric")
# counters + sink
block((KX - 7.0, 1.5, -8.9), (14.0, 3.0, 2.2), (170, 115, 70), "Wood")
block((KX - 7.0, 3.12, -8.9), (14.4, 0.25, 2.5), (240, 240, 245), "Marble")
for k in range(5):
    block((KX - 12.6 + k * 2.8, 1.6, -7.78), (2.4, 2.2, 0.06), (190, 135, 85), "Wood")
    ball((KX - 12.6 + k * 2.8, 2.3, -7.72), 0.25, (220, 200, 120), "Metal")
block((KX - 3.0, 3.27, -8.9), (2.6, 0.06, 1.6), (180, 185, 195), "Metal")
block((KX - 3.0, 4.2, -9.7), (0.3, 1.8, 0.3), (190, 190, 200), "Metal")
block((KX - 7.0, 7.4, -9.4), (12.0, 2.6, 1.2), (170, 115, 70), "Wood")
for k in range(4):
    block((KX - 11.5 + k * 3.0, 7.4, -8.78), (2.6, 2.2, 0.06), (190, 135, 85), "Wood")
# stove + pot + hood
STX = KX + 5.0
block((STX, 1.6, -8.9), (4.0, 3.2, 2.2), (70, 70, 78), "Metal")
block((STX, 1.4, -7.78), (3.0, 1.8, 0.06), (40, 40, 45), "Glass")
for bx in (-1.0, 1.0):
    for bz in (-9.4, -8.4):
        vcyl(STX + bx, 3.2, bz, 0.06, 1.0, (30, 30, 30))
for k in range(4):
    ball((STX - 1.4 + k * 0.95, 2.75, -7.76), 0.28, (220, 220, 225), "Metal")
vcyl(STX - 1.0, 3.26, -8.4, 1.4, 1.6, (190, 190, 200), "Metal")
vcyl(STX - 1.0, 4.62, -8.4, 0.06, 1.4, (240, 140, 50))
block((STX, 8.0, -9.3), (4.4, 1.2, 1.8), (190, 190, 200), "Metal")
# fridge
block((KX + 11.6, 3.8, -8.7), (3.6, 7.6, 2.6), (225, 225, 230), "Metal")
block((KX + 11.6, 5.4, -7.38), (3.5, 0.06, 0.06), (150, 150, 155), "Metal")
block((KX + 10.2, 4.4, -7.36), (0.18, 1.8, 0.12), (160, 160, 165), "Metal")
for k, c in enumerate(((240, 80, 80), (80, 160, 240), (250, 210, 60))):
    block((KX + 11.2 + k * 0.6, 6.4 - k * 0.5, -7.38), (0.4, 0.4, 0.05), c)
# clock + picture
vcyl(KX + 3.0, 8.6, -9.9, 0.1, 1.6, (255, 255, 255))
block((KX - 13.0, 6.0, 0.0), (0.06, 2.4, 3.0), (200, 160, 80), "Wood")
# table at the left
block((KX - 11.0, 2.4, -2.0), (4.0, 0.3, 3.0), (170, 115, 70), "Wood")
for sx in (-1.6, 1.6):
    for sz in (-1.2, 1.2):
        block((KX - 11.0 + sx, 1.15, -2.0 + sz), (0.3, 2.2, 0.3), (150, 100, 60), "Wood")
ball((KX - 11.0, 3.0, -2.0), 0.9, (240, 90, 60))
block((KX + 9.0, 0.11, 2.5), (4.0, 0.03, 2.6), (90, 140, 200), "Fabric")

group_parts("trex_k", lambda: place(trex_parts(TS_K), KX, 0.1, -2.8, 180))
shown("trex_k", T_BOOM + 0.05, T_THEN2)

# ================================================================== BATHROOM set (open top)
BX = BATH
for i in range(20):
    for j in range(14):
        block((BX - 9.5 + i * 1.0, 0.05 + ((i + j) % 2) * 0.004, -6.5 + j * 1.0), (1.0, 0.1, 1.0), (235, 240, 245) if (i + j) % 2 else (200, 215, 230), "SmoothPlastic")
block((BX, 5.5, -7.25), (20.5, 11, 0.5), (215, 235, 245), "SmoothPlastic")
for sx in (-1, 1):
    block((BX + sx * 10.25, 5.5, 0.0), (0.5, 11, 15), (215, 235, 245), "SmoothPlastic")
block((BX, 3.4, -6.98), (20, 0.3, 0.06), (90, 140, 200), "SmoothPlastic")
block((BX + 9.98, 3.4, 0.0), (0.06, 0.3, 14), (90, 140, 200), "SmoothPlastic")
# bathtub (left, back)
block((BX - 5.5, 1.3, -4.8), (8.0, 2.6, 4.2), (250, 250, 250), "SmoothPlastic")
block((BX - 5.5, 2.56, -4.8), (7.2, 0.06, 3.4), (120, 190, 240), "Glass")
block((BX - 5.5, 7.6, -2.8), (8.4, 0.15, 0.15), (200, 200, 210), "Metal")
block((BX - 9.0, 5.0, -2.8), (1.4, 5.0, 0.1), (250, 200, 80), "Fabric")
# sink + mirror (back wall, centre-right)
block((BX + 2.5, 1.6, -6.4), (1.0, 3.2, 1.0), (250, 250, 250), "SmoothPlastic")
block((BX + 2.5, 3.35, -6.1), (2.8, 0.4, 1.8), (250, 250, 250), "SmoothPlastic")
block((BX + 2.5, 3.9, -6.9), (0.25, 0.8, 0.25), (200, 200, 210), "Metal")
block((BX + 2.5, 6.4, -6.96), (3.4, 3.4, 0.06), (200, 220, 235), "Glass")
block((BX + 2.5, 6.4, -6.99), (3.8, 3.8, 0.02), (200, 160, 80), "Wood")
block((BX - 1.5, 5.6, -6.94), (2.0, 0.15, 0.15), (200, 200, 210), "Metal")
block((BX - 1.5, 4.8, -6.92), (1.6, 1.6, 0.08), (240, 120, 150), "Fabric")
# toilet (bowl faces -X), paper roll, rug, plant
TX_, TZ_ = TOILET
place([("Block", (0, 0.7, -0.3), (1.3, 1.4, 1.6), (252, 252, 252), "SmoothPlastic", (0, 0, 0)),
       ("Cylinder", (0, 1.75, -0.9), (0.7, 2.4, 2.4), (252, 252, 252), "SmoothPlastic", (0, 0, 90)),
       ("Cylinder", (0, 2.11, -0.9), (0.04, 1.9, 1.9), (110, 180, 240), "Glass", (0, 0, 90)),
       ("Block", (0, 3.15, 0.35), (2.3, 2.4, 0.15), (245, 245, 248), "SmoothPlastic", (0, 0, 0)),
       ("Block", (0, 3.0, 0.95), (2.5, 2.2, 1.0), (252, 252, 252), "SmoothPlastic", (0, 0, 0)),
       ("Block", (0.9, 3.85, 0.43), (0.5, 0.15, 0.12), (200, 200, 210), "Metal", (0, 0, 0))], TX_, 0.1, TZ_, 90)
part("Cylinder", (BX + 9.6, 2.6, -0.4), (0.7, 0.7, 0.7), (250, 250, 250), "Fabric", (0, 90, 0))
block((BX + 2.0, 0.12, -1.0), (3.2, 0.03, 2.2), (120, 180, 230), "Fabric")
vcyl(BX - 8.6, 0.1, 4.0, 1.0, 1.2, (190, 90, 60))
ball((BX - 8.6, 1.8, 4.0), 1.6, (90, 160, 80))

save(__file__)
