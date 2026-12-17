import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1717)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_DOUBLES, T_COOKIES, T_TWO, T_SAW, T_BRO, T_TWO2, T_FOUR, T_LIONS, T_A, T_PENG = w(10), w(16), w(23), w(40), w(46), w(53), w(55), w(62), w(63), w(65)
T_POP, T_WHOLE, T_SO2, T_THOUS, T_DRIVING, T_EVERY, T_INSIDE, T_GIVE, T_AND, T_FIFTY = w(68), w(73), w(79), w(87), w(91), w(96), w(100), w(109), w(114), w(121)

KX, KZ = KITCHEN
SX, SZ = STREET
GX = SX + GATE_DX


def pop(gid, fn, base, t, t1=None):
    """the group pops in (scale 0 -> 1.15 -> 1) at t; hidden again at t1"""
    group_parts(gid, fn)
    tr = [[0, 0], [t - 0.001, 0], [t, 0.3], [t + 0.12, 1.15], [t + 0.24, 1.0]]
    if t1 is not None:
        tr += [[t1 - 0.001, 1.0], [t1, 0]]
    GROUPS[gid] = {"type": "scale", "base": list(base), "track": tr}


# ================================================================== models (local: facing +X unless noted)
def seal_parts(s=1.0):
    g, d = (110, 118, 130), (80, 86, 98)
    p = [("Ball", (0, 0.7, 0), (3.2, 1.3, 1.4), g), ("Ball", (1.5, 1.35, 0), (1.15, 1.05, 1.05), g), ("Ball", (2.05, 1.28, 0), (0.45, 0.4, 0.5), d),
         ("Ball", (2.28, 1.34, 0), (0.18, 0.18, 0.18), (20, 20, 20)), ("Block", (-1.7, 0.35, 0), (0.9, 0.2, 1.4), d, (0, 0, 15)),
         ("Block", (0.6, 0.35, 0.8), (0.9, 0.2, 0.5), d, (0, 30, 0)), ("Block", (0.6, 0.35, -0.8), (0.9, 0.2, 0.5), d, (0, -30, 0))]
    for sz in (-1, 1):
        p.append(("Ball", (1.85, 1.6, sz * 0.32), (0.2, 0.2, 0.2), (15, 15, 15)))
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


def lion_parts(s=1.0):
    tan, mane, dk = (225, 175, 95), (175, 95, 40), (40, 25, 20)
    p = [("Block", (0, 2.0, 0), (3.2, 1.5, 1.5), tan), ("Ball", (1.85, 2.75, 0), (1.3, 2.2, 2.2), mane), ("Ball", (2.3, 2.75, 0), (1.1, 1.3, 1.3), tan),
         ("Ball", (2.82, 2.55, 0), (0.35, 0.3, 0.4), dk), ("Block", (2.75, 2.25, 0), (0.25, 0.12, 0.5), dk),
         ("Ball", (2.6, 3.55, 0.55), (0.4, 0.4, 0.4), mane), ("Ball", (2.6, 3.55, -0.55), (0.4, 0.4, 0.4), mane),
         ("Block", (-2.0, 2.4, 0), (1.4, 0.25, 0.25), tan, (0, 0, -35)), ("Ball", (-2.6, 2.9, 0), (0.6, 0.6, 0.6), mane)]
    for lx in (-1.1, 1.1):
        for lz in (-0.45, 0.45):
            p.append(("Block", (lx, 0.7, lz), (0.5, 1.4, 0.5), tan))
            p.append(("Block", (lx + 0.12, 0.1, lz), (0.7, 0.2, 0.55), (235, 195, 125)))
    for sz in (-1, 1):
        p.append(("Ball", (2.8, 3.0, sz * 0.32), (0.22, 0.22, 0.22), (15, 15, 15)))
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


def penguin_parts(s=1.0):
    """faces +Z"""
    bk, wh, org = (30, 32, 40), (245, 245, 245), (245, 150, 40)
    p = [("Ball", (0, 0.85, 0), (1.05, 1.55, 0.95), bk), ("Ball", (0, 0.8, 0.22), (0.8, 1.2, 0.6), wh), ("Ball", (0, 1.8, 0), (0.85, 0.8, 0.8), bk),
         ("Block", (0, 1.7, 0.45), (0.25, 0.15, 0.35), org), ("Block", (0.25, 0.06, 0.2), (0.35, 0.12, 0.5), org), ("Block", (-0.25, 0.06, 0.2), (0.35, 0.12, 0.5), org),
         ("Block", (0.55, 1.0, 0), (0.15, 0.9, 0.4), bk, (0, 0, 20)), ("Block", (-0.55, 1.0, 0), (0.15, 0.9, 0.4), bk, (0, 0, -20))]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.17, 1.9, 0.33), (0.22, 0.22, 0.14), wh), ("Ball", (sx * 0.17, 1.9, 0.39), (0.11, 0.11, 0.06), (10, 10, 10))]
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


def truck(x, z, yaw=0):
    """ice cream truck; local +X is the front"""
    W, PK, DK = (250, 250, 250), (250, 130, 175), (60, 60, 70)
    p = [("Block", (-0.6, 2.9, 0), (6.4, 4.2, 3.6), W), ("Block", (3.4, 2.1, 0), (1.8, 2.8, 3.4), W), ("Block", (4.33, 2.8, 0), (0.06, 1.2, 2.8), (150, 200, 235)),
         ("Block", (-0.6, 1.0, 0), (6.5, 0.5, 3.65), PK), ("Block", (-0.6, 5.07, 0), (6.5, 0.14, 3.7), PK),
         ("Block", (-0.8, 3.2, 1.83), (3.0, 1.5, 0.06), DK), ("Block", (-0.8, 3.2, -1.83), (3.0, 1.5, 0.06), DK),
         ("Block", (-0.8, 2.3, 2.1), (3.2, 0.2, 0.6), PK), ("Block", (-0.8, 2.3, -2.1), (3.2, 0.2, 0.6), PK),
         ("Block", (-1.0, 6.2, 0), (1.3, 1.3, 1.3), (230, 180, 110), (45, 0, 0)), ("Ball", (-1.0, 7.3, 0), (1.9, 1.7, 1.9), PK), ("Ball", (-1.0, 8.2, 0), (0.5, 0.5, 0.5), (220, 40, 50)),
         ("Ball", (4.35, 1.4, 1.2), (0.3, 0.5, 0.5), (255, 240, 180)), ("Ball", (4.35, 1.4, -1.2), (0.3, 0.5, 0.5), (255, 240, 180))]
    for wx in (-2.6, 2.6):
        for wz in (-1.75, 1.75):
            p.append(("Cylinder", (wx, 0.75, wz), (0.6, 1.5, 1.5), (30, 30, 32), (0, 90, 0)))
    place([(q[0], q[1], q[2], q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p], x, 0, z, yaw)
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for side in (1, -1):
        lx, lz = -0.8, side * 1.9
        sign((x + lx * cy + lz * sy, 4.35, z - lx * sy + lz * cy), (3.2, 0.7, 0.06), "ICE CREAM", (220, 60, 120), (255, 255, 255), yaw=yaw + (180 if side > 0 else 0))


# ================================================================== KITCHEN
block((KX, -0.5, KZ), (40, 1, 30), (220, 205, 180))
for i in range(-6, 7):
    for j in range(-2, 4):
        if (i + j) % 2 == 0:
            block((KX + i * 2.5, 0.02, KZ + j * 2.5), (2.5, 0.04, 2.5), (240, 235, 225))
block((KX, 8.0, KZ - 8.3), (40, 16, 0.6), (250, 225, 170))
block((KX, 1.6, KZ - 7.95), (40, 3.2, 0.1), (190, 130, 90))
block((KX, 3.3, KZ - 7.85), (40, 0.25, 0.1), TRIM)
for wx in (-9.0, 13.0):
    block((KX + wx, 7.6, KZ - 7.9), (5.2, 4.2, 0.12), TRIM)
    block((KX + wx, 7.6, KZ - 7.78), (4.4, 3.4, 0.06), (170, 215, 245), "Glass")
    block((KX + wx, 7.6, KZ - 7.70), (0.2, 3.4, 0.06), TRIM)
    for sx in (-3.0, 3.0):
        block((KX + wx + sx, 7.6, KZ - 7.75), (0.8, 4.2, 0.12), (120, 170, 210))
block((KX - 15.0, 4.5, KZ - 6.6), (4.0, 9.0, 2.6), (235, 235, 240))      # fridge
block((KX - 15.0, 5.5, KZ - 5.25), (3.9, 0.08, 0.1), (200, 200, 205))
block((KX - 13.6, 6.8, KZ - 5.22), (0.2, 1.6, 0.2), (150, 150, 155), "Metal")
for k, c in enumerate([(240, 90, 90), (90, 160, 240), (250, 210, 60)]):
    block((KX - 15.6 + k * 0.6, 7.6 + (k % 2) * 0.4, KZ - 5.24), (0.4, 0.4, 0.06), c)
block((KX + 1.0, 1.8, KZ - 6.8), (8.0, 3.6, 2.4), (130, 170, 140))      # counter
block((KX + 1.0, 3.7, KZ - 6.8), (8.4, 0.2, 2.6), (240, 240, 235))
for k in range(3):
    block((KX - 1.6 + k * 2.6, 1.9, KZ - 5.58), (2.2, 2.8, 0.06), (150, 190, 160))
    block((KX - 1.6 + k * 2.6, 2.9, KZ - 5.52), (0.8, 0.14, 0.06), (220, 200, 90), "Metal")
ball((KX + 3.6, 4.4, KZ - 7.0), 1.2, (230, 120, 60))
block((KX + 3.6, 4.0, KZ - 7.0), (1.4, 0.4, 1.4), (90, 60, 40))
tx, tz = KX + TABLE[0], KZ + TABLE[1]
block((tx, 1.55, tz), (6.2, 0.3, 2.8), (250, 250, 250))
block((tx, 1.73, tz), (6.4, 0.04, 3.0), (240, 120, 120))
for lx in (-2.8, 2.8):
    for lz in (-1.1, 1.1):
        block((tx + lx, 0.7, tz + lz), (0.3, 1.4, 0.3), (190, 140, 90))
block((tx - 1.2, 1.82, tz + 0.2), (1.8, 0.1, 1.8), (240, 240, 245))       # plate

def cookie(x, y, z):
    part("Cylinder", (x, y, z), (0.24, 0.9, 0.9), (205, 150, 80), "SmoothPlastic", (0, 0, 90))
    for dx, dz in ((-0.2, -0.15), (0.18, 0.1), (0.0, 0.25), (0.15, -0.22)):
        block((x + dx, y + 0.13, z + dz), (0.14, 0.06, 0.14), (90, 50, 30))

def fishbowl(x, z):
    ball((x, 2.38, z), 1.25, (150, 210, 245), "Glass")
    block((x, 1.83, z), (0.7, 0.1, 0.7), (130, 190, 230))
    block((x + 0.1, 2.38, z), (0.45, 0.3, 0.14), (255, 140, 30))
    block((x - 0.22, 2.38, z), (0.2, 0.3, 0.1), (255, 140, 30), "SmoothPlastic", (0, 0, 45))

fishbowl(tx + 1.4, tz)
pop("bowl2", lambda: fishbowl(tx + 2.75, tz + 0.2), (tx + 2.75, 1.8, tz + 0.2), T_DOUBLES)
poof("pf_bowl", tx + 2.75, 1.7, tz + 0.2, T_DOUBLES, 0.22)
cookie(tx - 1.6, 1.99, tz + 0.2)
pop("cookie2", lambda: cookie(tx - 0.8, 1.99, tz + 0.2), (tx - 0.8, 1.9, tz + 0.2), T_COOKIES)
poof("pf_cookie", tx - 0.8, 1.7, tz + 0.2, T_COOKIES, 0.2)
dx_, dz_ = KX + DESK[0], KZ + DESK[1]
block((dx_, 1.55, dz_), (5.0, 0.3, 2.6), (150, 100, 60))
for lx in (-2.2, 2.2):
    block((dx_ + lx, 0.7, dz_), (0.4, 1.4, 2.2), (130, 85, 50))
def papers(x, z, h=1.1):
    for k in range(int(h / 0.1)):
        block((x + random.uniform(-0.06, 0.06), 1.76 + k * 0.1, z), (1.5, 0.08, 1.9), (250, 250, 248) if k % 4 else (230, 235, 250), "SmoothPlastic", (0, random.uniform(-4, 4), 0))
    sign((x, 1.76 + h + 0.04, z), (1.4, 0.04, 1.6), "", (40, 40, 40), (250, 250, 248))
papers(dx_ - 1.5, dz_ + 0.1, 0.7)
pop("papers2", lambda: papers(dx_ + 1.5, dz_ + 0.2, 0.9), (dx_ + 1.5, 1.7, dz_ + 0.2), T_TWO)
poof("pf_papers", dx_ + 1.5, 1.6, dz_ + 0.2, T_TWO, 0.25)

# ================================================================== ZOO
block((0, -0.5, 0), (200, 1, 160), GRASS, "Grass")
for i in range(40):
    x, z = random.uniform(-90, 90), random.uniform(-70, 70)
    if abs(z) > 8 and not (-26 < x < 26 and z > 0):
        block((x, 0.02 + (i % 5) * 0.004, z), (random.uniform(5, 12), 0.04, random.uniform(5, 12)), random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
block((0, 0.12, -0.5), (80, 0.2, 7.0), (215, 195, 160), "Concrete")         # visitor path
for k in range(-6, 7):
    block((k * 6.0, 0.24, -4.1), (5.6, 0.12, 0.25), (180, 165, 130))
# seal pool
block((SEAL_X, 0.35, 11), (13, 0.7, 11), (200, 195, 185), "Concrete")
block((SEAL_X, 0.75, 11), (11.6, 0.2, 9.6), (70, 160, 220), "Glass")
block((SEAL_X + 0.5, 1.2, 12.0), (3.6, 1.0, 2.6), (150, 145, 140), "Slate")
for k in range(7):
    vcyl(SEAL_X - 6 + k * 2.0, 0.7, 5.3, 1.6, 0.18, (90, 90, 95), "Metal")
block((SEAL_X, 2.3, 5.3), (12.4, 0.2, 0.2), (90, 90, 95), "Metal")
sign((SEAL_X, 4.6, 17.0), (4.4, 1.2, 0.2), "SEALS", (255, 255, 255), (40, 120, 200), yaw=0)
vcyl(SEAL_X - 2.6, 0.2, 17.3, 5.0, 0.2, (90, 90, 95), "Metal")
vcyl(SEAL_X + 2.6, 0.2, 17.3, 5.0, 0.2, (90, 90, 95), "Metal")
# the show-off seal: jumps and spins on its rock
SEAL0 = (SEAL_X + 0.0, 1.7, 12.0)
k0 = [(0, (0, 0, 0)), (T_SAW + 0.1, (0, 0, 0)), (T_SAW + 0.35, (0, 1.8, 0)), (T_BRO - 0.05, (0, 1.8, 0)), (T_BRO + 0.2, (0, 0, 0))]
wag("seal0", lambda: place(seal_parts(1.0), *SEAL0, 0), (SEAL0[0] + 0.3, SEAL0[1] + 0.9, SEAL0[2]), 0, None, amp=40, freq=1.6, axis="z", keys=k0)
GROUPS["seal0"]["on"] = [T_SAW + 0.1, T_BRO + 0.2]
SEALS = [(T_TWO2, (SEAL_X - 3.6, 0.85, 9.0), 180), (T_FOUR, (SEAL_X + 3.4, 0.85, 8.4), 0), (T_FOUR + 0.12, (SEAL_X - 3.0, 0.85, 14.2), 200)]
for i, (t, p, yw) in enumerate(SEALS):
    pop(f"seal{i + 1}", lambda p=p, yw=yw: place(seal_parts(0.95), *p, yw), (p[0], p[1], p[2]), t)
    poof(f"pf_seal{i + 1}", p[0], p[1] - 0.6, p[2], t, 0.5)
# lion cage
block((LION_X, 0.3, 11), (15, 0.6, 12), (205, 185, 140), "Sand")
block((LION_X - 7.6, 4.3, 11), (0.8, 8.6, 12), (160, 150, 135), "Slate")
block((LION_X + 7.6, 4.3, 11), (0.8, 8.6, 12), (160, 150, 135), "Slate")
block((LION_X, 4.3, 17.2), (16, 8.6, 0.8), (160, 150, 135), "Slate")
block((LION_X + 3.5, 1.4, 14.0), (4.6, 2.2, 3.2), (150, 130, 110), "Slate")
block((LION_X, 8.75, 5.0), (15.4, 0.5, 0.5), (60, 60, 65), "Metal")
sign((LION_X, 10.0, 5.0), (5.0, 1.4, 0.2), "LIONS", (255, 255, 255), (200, 120, 40), yaw=180)
def bars():
    for k in range(15):
        vcyl(LION_X - 7.0 + k * 1.0, 0.6, 5.0, 8.0, 0.22, (60, 60, 65), "Metal")
group_parts("bars", bars)
smooth("bars", [(0, (0, 0, 0)), (T_POP, (0, 0, 0)), (T_POP + 0.5, (0, 30, -6)), (T_POP + 0.501, None)])
poof("pf_bars", LION_X, 4.0, 5.5, T_POP, 1.4)
LIONS = [((LION_X - 2.0, 0.6, 9.0), 0)]
rr = random.Random(5)
for i in range(7):
    LIONS.append(((LION_X - 5.0 + (i % 4) * 3.4, 0.6, 8.0 + (i // 4) * 4.4 + rr.uniform(-0.3, 0.3)), rr.choice([0, 180, 20, 160])))
place(lion_parts(1.0), *LIONS[0][0], LIONS[0][1])
def more_lions():
    for p, yw in LIONS[1:]:
        place(lion_parts(0.95), *p, yw)
pop("lions", more_lions, (LION_X, 0.6, 10.0), T_LIONS)
for i, (p, yw) in enumerate(LIONS[1:]):
    poof(f"pf_lion{i}", p[0], 1.0, p[2], T_LIONS + 0.03 * i, 0.55)
# penguin pen
block((PENG_X, 0.3, 11), (13, 0.6, 11), (235, 245, 250), "Ice")
block((PENG_X + 3.0, 0.62, 13.5), (5.0, 0.1, 4.0), (90, 170, 225), "Glass")
block((PENG_X - 3.5, 1.3, 14.5), (3.0, 1.4, 2.4), (250, 250, 255), "Ice")
sign((PENG_X, 4.6, 17.0), (5.4, 1.2, 0.2), "PENGUINS", (255, 255, 255), (60, 90, 160), yaw=0)
vcyl(PENG_X - 3.1, 0.2, 17.3, 5.0, 0.2, (90, 90, 95), "Metal")
vcyl(PENG_X + 3.1, 0.2, 17.3, 5.0, 0.2, (90, 90, 95), "Metal")
def pfence():
    for k in range(7):
        vcyl(PENG_X - 6 + k * 2.0, 0.6, 5.3, 1.5, 0.18, (250, 250, 255), "SmoothPlastic")
    block((PENG_X, 2.0, 5.3), (12.4, 0.25, 0.2), (80, 150, 230))
group_parts("pfence", pfence)
smooth("pfence", [(0, (0, 0, 0)), (T_POP, (0, 0, 0)), (T_POP + 0.5, (4, 24, -4)), (T_POP + 0.501, None)])
poof("pf_pfence", PENG_X, 1.0, 5.5, T_POP + 0.05, 1.1)
place(penguin_parts(1.0), PENG_X - 1.0, 0.6, 8.0, 0)
PENGS = []
for i in range(46):
    PENGS.append((PENG_X - 5.8 + (i % 9) * 1.45 + rr.uniform(-0.2, 0.2), 0.6 + (0.5 if i >= 36 else 0), 6.6 + (i // 9) * 2.0 + rr.uniform(-0.3, 0.3), rr.uniform(-25, 25)))
def more_pengs():
    for x, y, z, yw in PENGS:
        if abs(x - (PENG_X - 1.0)) < 1.0 and abs(z - 8.0) < 1.0:
            continue
        place(penguin_parts(0.9), x, y, z, yw)
pop("pengs", more_pengs, (PENG_X, 0.6, 11.0), T_PENG)
poof("pf_peng", PENG_X, 1.0, 11.0, T_PENG, 0.8)
# zoo scenery
for x in (-30, -26, 26, 30):
    plain_tree(x, 12 + (x % 3), 1.1)
for k in range(9):
    plain_tree(-36 + k * 9.0, 26 + (k % 2) * 3, 1.25)
for x in (-34, -28, 28, 34):
    bush(x, -7.5, 1.0)
for k in range(5):
    plain_tree(-40 + k * 20, -30 - (k % 2) * 4, 1.2)
block((-8.0, 0.9, -6.0), (4.6, 0.3, 1.4), (160, 110, 70))
for lx in (-1.9, 1.9):
    block((-8.0 + lx, 0.45, -6.0), (0.3, 0.9, 1.2), (60, 60, 65), "Metal")
block((-8.0, 1.6, -6.75), (4.6, 1.2, 0.2), (160, 110, 70))
block((9.0, 1.6, -6.0), (1.4, 3.2, 1.4), (60, 140, 80))                     # trash can
block((9.0, 3.3, -6.0), (1.6, 0.3, 1.6), (40, 110, 60))
for cx in (-60, -20, 25, 70):
    cloud(cx, 70 + (cx % 7), -120, 1.0)

# ================================================================== MAIN STREET
block((SX, -0.5, SZ), (200, 1, 160), GRASS, "Grass")
road(SX - 90, SZ, SX + 70, SZ, w=14)
sidewalk(SX - 90, SZ - 9.5, SX + 28, SZ - 9.5, w=5)
sidewalk(SX - 90, SZ + 9.5, SX + 28, SZ + 9.5, w=5)
SHOPS = [(-60, "BAKERY", (250, 210, 170), (200, 80, 60)), (-42, "TOYS", (180, 210, 245), (60, 100, 180)), (-24, "PIZZA", (250, 235, 190), (210, 60, 50)),
         (-6, "BOOKS", (210, 235, 200), (70, 130, 80)), (12, "CANDY", (250, 200, 225), (210, 80, 150))]
for dx, name, wall, aw in SHOPS:
    x = SX + dx
    block((x, 6.5, SZ - 19), (16, 13, 10), wall, "SmoothPlastic")
    block((x, 13.3, SZ - 19), (16.6, 0.6, 10.6), TRIM)
    block((x, 3.5, SZ - 13.92), (5.0, 7.0, 0.12), TRIM)
    block((x, 3.3, SZ - 13.78), (4.0, 6.4, 0.12), (150, 200, 230), "Glass")
    for sx_ in (-5.4, 5.4):
        block((x + sx_, 4.0, SZ - 13.92), (4.0, 4.0, 0.12), TRIM)
        block((x + sx_, 4.0, SZ - 13.78), (3.4, 3.4, 0.06), (160, 210, 240), "Glass")
    for k in range(8):
        block((x - 7.0 + k * 2.0, 8.0, SZ - 13.2), (2.0, 0.3, 2.4), aw if k % 2 == 0 else (250, 250, 250), "SmoothPlastic", (-20, 0, 0))
    sign((x, 10.6, SZ - 13.8), (9.0, 2.0, 0.2), name, (255, 255, 255), aw, yaw=180)
for dx in (-70, -51, -33, -15, 3, 21):
    lamp(SX + dx, SZ - 12.4, 8)
for dx in (-80, -60, -40, -20, 0, 18):
    plain_tree(SX + dx, SZ + 20 + (dx % 4), 1.15)
    bush(SX + dx + 9, SZ + 14.0, 0.9)
# zoo gate (arch over the road, text faces -X)
for gz in (-9.5, 9.5):
    block((GX, 6.5, SZ + gz), (2.4, 13, 2.4), (150, 110, 70), "SmoothPlastic")
    block((GX, 13.4, SZ + gz), (3.0, 0.8, 3.0), (110, 80, 50))
block((GX, 12.2, SZ), (2.2, 2.6, 21.4), (40, 140, 80))
sign((GX - 1.3, 12.2, SZ), (14.0, 2.2, 0.2), "CITY ZOO", (255, 255, 255), (40, 140, 80), yaw=90)
for k in range(3):
    ball((GX - 0.4, 14.2, SZ - 4 + k * 4), 1.6, (240, 200, 60))
vcyl(GX - 3.0, 0.2, SZ - 12.5, 5.6, 0.3, (60, 60, 65), "Metal")
sign((GX - 3.45, 5.0, SZ - 12.5), (5.0, 2.4, 0.2), "NO CLAPPING!", (255, 255, 255), (210, 40, 45), yaw=90)
for gz in (-1, 1):
    for k in range(6):
        block((GX + 1.0, 3.0, SZ + gz * (13 + k * 4)), (0.6, 6.0, 4.0), (120, 90, 60))
for k in range(8):
    plain_tree(GX + 12 + (k % 3) * 8, SZ - 20 + k * 6, 1.2)
for cx in (-60, -10, 40):
    cloud(SX + cx, 70 + (cx % 5), SZ - 120, 1.0)

# the ice cream truck (north lane) and the thousand trucks
group_parts("truck0", truck, SX + TRUCK_DX, SZ - 3.5)
shown("truck0", 0, T_THOUS)
TRUCKS = []
for i in range(12):
    lane = -3.5 if i % 2 == 0 else 3.5
    TRUCKS.append((SX + TRUCK_DX + (i // 2) * 8.5 + (0 if lane < 0 else 4.0), SZ + lane))
group_parts("trucks", lambda: [truck(x, z) for x, z in TRUCKS])
smooth("trucks", [(0, None), (T_THOUS - 0.001, None), (T_THOUS, (0, 0, 0)), (T_DRIVING, (0, 0, 0)), (T_INSIDE + 0.3, (95, 0, 0)), (T_INSIDE + 0.301, None)])
for i, (x, z) in enumerate(TRUCKS[::2]):
    poof(f"pf_tr{i}", x, 1.0, z, T_THOUS + 0.04 * i, 1.0)

# the herd: storms west down the street, then chases the trucks east into the zoo
HERD = [("lion", 0, 3.0), ("lion", 5, 5.5), ("lion", 10, 2.5), ("seal", 3, 1.0), ("seal", 8, 6.0)] + [("peng", 1 + k * 1.3, 0.5 + (k % 4) * 1.6) for k in range(10)]
def herd(face):
    for kind, hx, hz in HERD:
        if kind == "lion":
            place(lion_parts(0.95), hx, 0.1, hz, 0 if face > 0 else 180)
        elif kind == "seal":
            place(seal_parts(1.0), hx, 0.2, hz, 0 if face > 0 else 180)
        else:
            place(penguin_parts(1.0), hx, 0.1, hz, -90 + (0 if face > 0 else 180))
HW0, HW1 = GX + 4, SX - 37
group_parts("herdW", herd, -1)
smooth("herdW", [(0, None), (T_WHOLE - 0.001, None), (T_WHOLE, (HW0, 0, SZ)), (T_SO2 + 0.2, (HW1, 0, SZ)), (T_DRIVING - 0.001, (HW1, 0, SZ)), (T_DRIVING, None)])
GROUPS["herdW"]["jitter"] = [T_WHOLE, T_SO2 + 0.2, 0.35]
group_parts("herdE", herd, 1)
smooth("herdE", [(0, None), (T_DRIVING - 0.001, None), (T_DRIVING, (HW1, 0, SZ)), (T_DRIVING + 0.25, (HW1, 0, SZ)), (T_INSIDE + 0.5, (GX + 25, 0, SZ)), (T_INSIDE + 0.501, None)])
GROUPS["herdE"]["jitter"] = [T_DRIVING + 0.25, T_INSIDE + 0.5, 0.35]
GROUPS["herdE"]["jphase"] = 2.0

# the keeper's bubble
bubble("b_keep", SX + 18.0, 8.4, SZ - 6.6, "GIVE IT UP!", T_GIVE - 0.2, T_AND, tail=1)
CLONES = []
for row, rz in enumerate((0.0, -3.6, 3.6, -7.2)):
    for i in range(-3, 4):
        x = SX + 5 + i * 3.6
        if (row == 0 and i == 0) or (row == 3 and i > 2):
            continue
        CLONES.append((x, rz))
for k in range(0, len(CLONES), 2):
    poof(f"pf_cl{k}", CLONES[k][0], 0.6, CLONES[k][1], T_FIFTY + 0.01 * k, 0.6)

save(__file__)
