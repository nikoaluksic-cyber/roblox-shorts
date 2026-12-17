"""Shared map helpers for story maps (move/show groups, wag groups, speech bubbles, poofs, rods, finished houses).
Usage in a map.py:  from mapfx import *   (after `from kit import *`)."""
import math, random
from kit import *

HIDE = [0, -400, 0]
END = 99
TRIM, GLASS = (250, 250, 250), (160, 210, 240)
RED, GOLD, PINK, BLACK = (220, 40, 45), (240, 200, 60), (240, 110, 130), (25, 25, 28)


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


def bubble(gid, x, y, z, text, t0, t1, wd=None, tail=-1, yaw=180, h=1.7):
    """speech bubble; text faces (-sin yaw, -cos yaw): yaw 180 = +Z (default), 0 = -Z, -90 = +X, 90 = -X.
    tail -1/+1 puts the pointer on the reader's left/right."""
    wd = wd or max(3.0, 0.62 * len(text) + 1.2)
    # reader's right (looking at the text) in world coordinates
    ry = math.radians(yaw)
    rx, rz = -math.cos(ry), math.sin(ry)
    def b():
        sign((x, y, z), (wd, h, 0.2), text, (25, 25, 25), (255, 255, 255), yaw=yaw)
        o = tail * wd * 0.25
        block((x + rx * o, y - h * 0.59, z + rz * o), (0.55, 0.55, 0.18), (255, 255, 255), "SmoothPlastic", (0, yaw, 45))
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






def pop(gid, fn, base, t, t1=None):
    """the group pops in (scale 0 -> 1.15 -> 1) about base at t; hidden again at t1"""
    group_parts(gid, fn)
    tr = [[0, 0], [t - 0.001, 0], [t, 0.3], [t + 0.12, 1.15], [t + 0.24, 1.0]]
    if t1 is not None:
        tr += [[t1 - 0.001, 1.0], [t1, 0]]
    GROUPS[gid] = {"type": "scale", "base": list(base), "track": tr}
