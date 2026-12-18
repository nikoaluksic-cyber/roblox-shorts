import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1812)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_FOR, T_PUPPY, T_PIZZA_AD, T_PIZZA, T_THEN, T_PLAY, T_STOMP, T_A = w(10), w(17), w(20), w(23), w(33), w(39), w(44), w(45)
T_IT, T_POPCORN, T_THEN2, T_SNACK, T_NAH, T_STOMPED, T_MALL, T_CHAT = w(53), w(57), w(58), w(62), w(63), w(67), w(76), w(77)
T_REWIND, T_THE3, T_RIGHT, T_SCREEN2, T_RUBY2, T_NOW = w(89), w(90), w(94), w(97), w(98), w(113)
END = 99
SX, SZ = STREET
MX = SX + MALL_DX
G, BEL, SPK = (95, 175, 85), (205, 225, 150), (60, 130, 60)
RED, GOLD, PINK, BLACK, WHITE_ = (220, 50, 50), (240, 190, 40), (240, 120, 150), (20, 20, 22), (250, 250, 250)


# ================================================================== models
def trex_parts(s=1.0, sit=False):
    """faces -Z (local)"""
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
          ("Block", (0.6, 16.25, -11.55), (1.2, 0.25, 1.8), PINK)]
    for sx in (-1, 1):
        up += [("Ball", (sx * 1.5, 19.6, -11.25), (1.7, 1.7, 0.5), (255, 255, 255)), ("Ball", (sx * 1.4, 19.5, -11.48), (0.85, 0.85, 0.3), BLACK),
               ("Ball", (sx * 1.2, 19.8, -11.6), (0.25, 0.25, 0.1), (255, 255, 255)), ("Block", (sx * 1.6, 21.0, -10.6), (2.0, 0.5, 0.6), (60, 120, 55), (0, 0, sx * -14)),
               ("Block", (sx * 3.0, 12.6, -4.4), (1.0, 2.6, 1.0), G), ("Block", (sx * 3.0, 11.5, -5.6), (1.1, 0.7, 1.1), G)]
        for zz in (-10.6, -9.5, -8.4, -7.3, -6.2):
            up.append(("Block", (sx * 2.05, 16.3, zz), (0.35, 0.45, 0.35), (250, 250, 245)))
    for zz in (-2.6, -0.4, 1.8, 4.0, 6.2):
        up.append(("Block", (0, 14.75, zz), (0.5, 1.3, 1.3), SPK))
    up += [("Block", (0, 20.75, -8.6), (0.5, 0.9, 0.9), SPK), ("Block", (0, 20.75, -6.4), (0.5, 0.9, 0.9), SPK)]
    p += [(sh, (pos[0], pos[1] + dy, pos[2]), size, c, r[0] if r else (0, 0, 0)) for sh, pos, size, c, *r in up]
    segs = [((0, 10.8, 8.6), (4.6, 4.4, 5.5)), ((0, 9.4, 13.4), (3.4, 3.2, 5.5)), ((0, 8.0, 17.8), (2.2, 2.0, 5.0)), ((0, 7.0, 21.4), (1.2, 1.1, 3.2))]
    for (x, y, z), size in segs:
        p.append(("Block", (x, max(size[1] / 2 + 0.05, y + dy), z), size, G))
    out = []
    for q in p:
        r = q[4] if len(q) > 4 else (0, 0, 0)
        if q[3] == SPK:
            r = (45, 0, 0)
        out.append((q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", r))
    return out


def rex(x, y, z, yaw, sit=False):
    place(trex_parts(REX_S, sit), x, y, z, yaw)


def dog_parts(s=1.0):
    c, c2 = (215, 160, 80), (250, 235, 205)
    parts = [("Block", (0, 1.3 * s, 0.1 * s), (1.2 * s, 1.0 * s, 2.2 * s), c), ("Block", (0, 2.1 * s, -1.25 * s), (1.0 * s, 1.0 * s, 1.0 * s), c),
             ("Block", (0, 1.88 * s, -1.95 * s), (0.62 * s, 0.5 * s, 0.5 * s), c2), ("Ball", (0, 2.05 * s, -2.22 * s), (0.28 * s, 0.24 * s, 0.2 * s), BLACK),
             ("Block", (-0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), (150, 100, 50)), ("Block", (0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), (150, 100, 50)),
             ("Ball", (-0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22)), ("Ball", (0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22)),
             ("Block", (0, 1.95 * s, 1.35 * s), (0.22 * s, 0.9 * s, 0.22 * s), c, (-35, 0, 0)), ("Block", (0, 1.72 * s, -0.86 * s), (1.04 * s, 0.22 * s, 0.24 * s), (60, 120, 220)),
             ("Block", (0, 1.58 * s, -2.05 * s), (0.26 * s, 0.06 * s, 0.34 * s), PINK, (25, 0, 0))]
    for lx in (-0.38, 0.38):
        for lz in (-0.7, 0.85):
            parts.append(("Block", (lx * s, 0.42 * s, lz * s), (0.34 * s, 0.84 * s, 0.34 * s), c))
    return [(q[0], q[1], q[2], q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in parts]


def car(x, z, c, yaw=90):
    """local +X is the front; yaw 90 faces -Z (the screen)"""
    place([("Block", (0, 1.3, 0), (6.6, 1.6, 3.4), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.6, 1.4, 3.0), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.2, 1.1, 3.06), (150, 200, 230), "Glass", (0, 0, 0)),
           ("Ball", (3.32, 1.4, 1.1), (0.2, 0.45, 0.6), (255, 245, 190), "SmoothPlastic", (0, 0, 0)),
           ("Ball", (3.32, 1.4, -1.1), (0.2, 0.45, 0.6), (255, 245, 190), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-3.32, 1.5, 0), (0.1, 0.4, 2.6), (200, 40, 40), "SmoothPlastic", (0, 0, 0))]
          + [("Cylinder", (wx, 0.6, wz), (0.6, 1.2, 1.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)) for wx in (-2.2, 2.2) for wz in (-1.75, 1.75)], x, 0.1, z, yaw)


def palm(x, z, h=10.0, y=0.0):
    for k in range(5):
        block((x + k * 0.12, y + 0.9 + k * (h / 5), z), (0.9, h / 5 + 0.1, 0.9), (150, 110, 70), "Wood", (0, 0, -3 * k))
    for k in range(6):
        place([("Block", (0, 0, 2.2), (1.0, 0.2, 4.6), (70, 170, 70), "SmoothPlastic", (22, 0, 0))], x + 0.6, y + h + 1.0, z, k * 60)
    ball((x + 0.6, y + h + 0.8, z), 1.0, (120, 80, 40))


# ================================================================== DRIVE-IN
block((0, -0.5, 0), (700, 1, 500), GRASS, "Grass")
for i in range(40):
    x, z = random.uniform(-120, 120), random.uniform(24, 120)
    block((x, 0.02 + (i % 5) * 0.004, z), (random.uniform(5, 12), 0.04, random.uniform(5, 12)), random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
block((0, 0.05, -5), (70, 0.1, 50), (78, 78, 86), "Asphalt")
for x in (-19, -9, 9, 19):
    for z in (-8, 4):
        block((x, 0.11, z), (0.3, 0.02, 6.0), (245, 245, 245))
for x, z in CARS:
    pass
COLS = [(230, 60, 50), (60, 120, 220), (250, 200, 60), (90, 180, 110), (160, 90, 200), (250, 140, 60), (240, 240, 240), (60, 200, 210)]
for (x, z), c in zip(CARS, COLS):
    car(x, z, c)
    vcyl(x - 2.6, 0.1, z + 3.9, 3.0, 0.25, (70, 70, 78), "Metal")          # speaker post
    block((x - 2.6, 3.2, z + 3.9), (0.7, 0.9, 0.5), (200, 200, 205), "Metal")

# the screen frame (front face z SCR_Z)
FZ = SCR_Z - 1.0
FR, FR2 = (238, 238, 242), (200, 200, 210)
block((-17.8, 12.5, FZ), (3.6, 25, 2.0), FR)
block((17.8, 12.5, FZ), (3.6, 25, 2.0), FR)
block((0, 23.0, FZ), (39.2, 4.0, 2.0), FR)
block((0, 0.5, FZ), (32.0, 1.0, 2.0), FR2)
for sx in (-1, 1):
    block((sx * 15.9, 11.0, SCR_Z + 0.06), (0.2, 20.0, 0.12), (40, 40, 45))
block((0, 21.0, SCR_Z + 0.06), (32.0, 0.2, 0.12), (40, 40, 45))
block((0, 26.5, FZ), (26.0, 3.4, 1.4), (200, 40, 50))
sign((0, 26.5, FZ + 0.76), (24.4, 2.8, 0.12), "STAR DRIVE-IN", (255, 220, 70), (200, 40, 50), yaw=180)
for k in range(9):
    ball((-12 + k * 3, 28.6, FZ), 0.8, (255, 230, 120), "Neon")
for sx in (-1, 1):                                                             # back scaffold
    for k in range(3):
        block((sx * (6 + k * 5.5), 12.0, -72.0), (0.8, 24, 0.8), (120, 120, 130), "Metal")

# the jungle set behind the screen (the "movie")
block((0, 0.5, -51), (34, 1.0, 40), (90, 160, 70), "Grass")
SKY = (120, 195, 245)
block((0, 17, -71.2), (40, 34, 1.0), SKY)
for sx in (-1, 1):
    block((sx * 17.6, 17, -50.5), (1.0, 34, 41), SKY)
block((0, 34.5, -50.5), (36, 1.0, 41), SKY)
for k in range(5):
    block((10.0, 1.0 + 1.6 * k + 0.8, -64.0), (14 - 2.6 * k, 1.6, 9 - 1.6 * k), (130, 95, 70))
block((10.0, 9.6, -64.0), (2.2, 0.6, 1.6), (255, 110, 30), "Neon")
for x, z, h in ((-13.5, -36.0, 11.0), (-11.0, -52.0, 13.0), (13.0, -40.0, 10.0), (-4.0, -66.0, 12.0)):
    palm(x, z, h, JUNGLE_Y)
for x, z in ((-15.0, -46.0), (9.0, -33.5), (14.0, -55.0), (-14.0, -62.0), (5.0, -58.0)):
    bush(x, z, 1.3)
for x, y, z in ((-12, 26, -70.6), (6, 28, -70.6), (-2, 24, -70.6)):
    block((x, y, z), (6, 2.4, 0.2), (250, 250, 255))

# what's on the screen before PLAY: flat glowing pictures just behind the opening
PZ = SCR_Z - 1.4


def scr_puppy():
    block((0, 11.0, PZ), (31.8, 19.8, 0.2), (150, 210, 250), "Neon")
    block((0, 4.0, PZ + 0.15), (31.8, 5.8, 0.1), (110, 200, 90))
    block((0, 12.0, PZ + 0.15), (8.0, 7.0, 0.1), (215, 160, 80))
    for sx in (-1, 1):
        block((sx * 4.6, 13.0, PZ + 0.2), (1.8, 5.0, 0.1), (150, 100, 50))
        ball((sx * 1.6, 13.4, PZ + 0.25), 1.3, (20, 20, 22))
    block((0, 10.4, PZ + 0.2), (3.0, 1.6, 0.1), (250, 235, 205))
    ball((0, 11.0, PZ + 0.28), 1.0, (20, 20, 22))
    block((0, 9.2, PZ + 0.24), (1.0, 1.2, 0.1), PINK)
    sign((0, 18.5, PZ + 0.2), (14, 2.2, 0.1), "PUPPY PARTY", (255, 255, 255), (60, 120, 220), yaw=180)


def scr_pizza():
    block((0, 11.0, PZ), (31.8, 19.8, 0.2), (230, 70, 50), "Neon")
    part("Cylinder", (0, 10.0, PZ + 0.2), (0.12, 12, 12), (240, 190, 90), "SmoothPlastic", (0, 90, 0))
    part("Cylinder", (0, 10.0, PZ + 0.3), (0.12, 10.4, 10.4), (250, 210, 80), "SmoothPlastic", (0, 90, 0))
    for a in range(0, 360, 60):
        x, y = 3.2 * math.cos(math.radians(a)), 10.0 + 3.2 * math.sin(math.radians(a))
        part("Cylinder", (x, y, PZ + 0.4), (0.12, 1.6, 1.6), (200, 40, 40), "SmoothPlastic", (0, 90, 0))
    sign((0, 18.5, PZ + 0.2), (14, 2.2, 0.1), "FREE PIZZA!", (255, 255, 255), (40, 150, 70), yaw=180)


def scr_title():
    block((0, 11.0, PZ), (31.8, 19.8, 0.2), (40, 110, 60), "Neon")
    sign((0, 13.5, PZ + 0.2), (24, 4.0, 0.1), "DINO RAMPAGE", (255, 220, 60), (40, 110, 60), yaw=180)
    sign((0, 8.5, PZ + 0.2), (10, 1.8, 0.1), "PRESS PLAY", (255, 255, 255), (40, 110, 60), yaw=180)


group_parts("scr_puppy", scr_puppy)
shown("scr_puppy", 0, T_PIZZA_AD)
group_parts("scr_pizza", scr_pizza)
shown("scr_pizza", T_PIZZA_AD, T_THEN)
group_parts("scr_title", scr_title)
shown("scr_title", T_THEN, T_PLAY)
poof("pf_play", 0, 8, SCR_Z - 1.2, T_PLAY, 1.6)

# overlay signs on the screen
group_parts("s_rewind", lambda: sign((0, 18.6, SCR_Z + 0.3), (13, 2.4, 0.2), "<< REWIND", (255, 255, 255), (40, 60, 160), yaw=180))
shown("s_rewind", T_REWIND, T_RUBY2)
group_parts("s_star", lambda: sign((0, 18.6, SCR_Z + 0.3), (15, 2.4, 0.2), "STARRING: MILO", (255, 230, 80), (180, 40, 50), yaw=180))
shown("s_star", T_NOW, END)

# the puppy (comes out of the screen at FOR REAL and lands by Lily)
PUP0 = (-4.0, JUNGLE_Y, SCR_Z - 1.0)
PUP1 = (-4.6, 0.1, -22.0)
group_parts("pup", lambda: place(dog_parts(1.3), PUP0[0], PUP0[1], PUP0[2], 180))
smooth("pup", [(0, None), (T_FOR - 0.001, None), (T_FOR, (0, 0, 0)), (T_FOR + 0.25, (0, 2.2, 3.5)), (T_FOR + 0.45, (PUP1[0] - PUP0[0], PUP1[1] - PUP0[1], PUP1[2] - PUP0[2])), (T_PIZZA_AD, (PUP1[0] - PUP0[0], PUP1[1] - PUP0[1], PUP1[2] - PUP0[2])), (T_PIZZA_AD + 0.001, None)])
poof("pf_pup", PUP0[0], 2.0, PUP0[2] + 1.6, T_FOR, 0.9)

# the rule board
RX, RZ = RULE
for sx in (-1, 1):
    vcyl(RX + sx * 6.4, 0.1, RZ - 0.3, 7.4, 0.4, (90, 90, 100), "Metal")
block((RX, 5.2, RZ), (12.0, 5.2, 0.3), (250, 245, 230))
sign((RX, 6.8, RZ + 0.2), (11.2, 1.3, 0.1), "DRIVE-IN RULE:", (200, 40, 45), (250, 245, 230), yaw=180)
sign((RX, 5.2, RZ + 0.2), (11.2, 1.2, 0.1), "NEVER WATCH THE", (40, 40, 50), (250, 245, 230), yaw=180)
sign((RX, 3.7, RZ + 0.2), (11.2, 1.3, 0.1), "DINOSAUR MOVIE!", (40, 40, 50), (250, 245, 230), yaw=180)

# the snack shack with the giant popcorn bucket
HX, HZ = SHACK
SH_W, SH_D, SH_H = 10.0, 8.0, 6.0


def shack():
    block((HX, SH_H / 2, HZ), (SH_W, SH_H, SH_D), (250, 235, 200))
    block((HX, SH_H + 0.2, HZ), (SH_W + 0.6, 0.4, SH_D + 0.6), (200, 50, 50))
    block((HX, 2.6, HZ + SH_D / 2 + 0.06), (6.0, 2.4, 0.12), (60, 60, 70))
    block((HX, 1.35, HZ + SH_D / 2 + 0.5), (6.6, 0.25, 1.0), (200, 50, 50))
    for k in range(5):
        block((HX - 4.0 + k * 2.0, 4.6, HZ + SH_D / 2 + 0.8), (2.0, 0.25, 1.8), (200, 50, 50) if k % 2 == 0 else WHITE_, "SmoothPlastic", (-20, 0, 0))
    sign((HX, 5.6, HZ + SH_D / 2 + 0.09), (7.0, 0.9, 0.1), "SNACK BAR", (255, 255, 255), (200, 50, 50), yaw=180)


def bucket():
    for k in range(5):
        c = (220, 40, 45) if k % 2 == 0 else WHITE_
        block((HX, SH_H + 0.9 + k * 1.0, HZ), (4.2 + k * 0.25, 1.0, 4.2 + k * 0.25), c)
    for i in range(14):
        a, r = i * 2.4, 0.6 + (i % 4) * 0.5
        ball((HX + r * math.cos(a), SH_H + 5.9 + (i % 3) * 0.5, HZ + r * math.sin(a)), 1.3, (255, 245, 200) if i % 3 else (250, 220, 120))


def rubble():
    for i in range(16):
        x, z = HX + random.uniform(-5, 5), HZ + random.uniform(-4, 4)
        block((x, 0.35 + (i % 3) * 0.3, z), (random.uniform(1, 2.6), 0.6, random.uniform(1, 2.4)), random.choice([(250, 235, 200), (200, 50, 50), (60, 60, 70)]), "SmoothPlastic", (random.uniform(-20, 20), random.uniform(0, 90), random.uniform(-20, 20)))


group_parts("shack", shack)
shown("shack", 0, T_SNACK)
group_parts("bucket", bucket)
shown("bucket", 0, T_POPCORN)
group_parts("rubble", rubble)
shown("rubble", T_SNACK, END)
poof("pf_pop", HX, SH_H + 4, HZ, T_POPCORN, 1.2)
poof("pf_shack", HX, 3, HZ + 1, T_SNACK, 1.6)

# the T-rex
REX0 = (0.0, JUNGLE_Y, -46.0)     # in the movie, facing +Z
REX1 = (0.0, 0.0, -21.0)          # out in the lot
group_parts("rex_out", lambda: rex(REX0[0], REX0[1], REX0[2], 180))
d01 = (REX1[0] - REX0[0], REX1[1] - REX0[1], REX1[2] - REX0[2])
smooth("rex_out", [(0, (0, 0, 0)), (T_A, (0, 0, 0)), (T_A + 0.55, (0, 0, 12.0)), (T_IT - 0.05, d01), (T_IT, None),
                   (T_RIGHT - 0.12, None), (T_RIGHT - 0.119, d01), (T_SCREEN2 + 0.2, (0, 0, 0)), (T_NOW - 0.001, (0, 0, 0)), (T_NOW, None)])
GROUPS["rex_out"]["jitter"] = [T_A, T_IT, 0.25]
group_parts("rex_eat", lambda: rex(12.0, 0.0, HZ, -90))
shown("rex_eat", T_IT, T_NAH)
GROUPS["rex_eat"]["jitter"] = [T_IT, T_NAH, 0.18]
# Main Street: stomps east (+X), sits on the mall; rewind walks it back west
RS0, RS1 = SX - 40.0, MX - 14.0
group_parts("rex_st", lambda: rex(RS0, 0.0, SZ, -90))
smooth("rex_st", [(0, None), (T_STOMPED - 0.001, None), (T_STOMPED, (0, 0, 0)), (T_MALL - 0.1, (RS1 - RS0, 0, 0)), (T_MALL - 0.099, None),
                  (T_THE3 - 0.001, None), (T_THE3, (RS1 - RS0 + 6, 0, 0)), (T_RIGHT, (0, 0, 0)), (T_RIGHT + 0.001, None)])
GROUPS["rex_st"]["jitter"] = [T_STOMPED, T_RIGHT, 0.3]
group_parts("rex_sit", lambda: rex(MX, MALL_TOP - 0.4, SZ - 22.0, 180, sit=True))
shown("rex_sit", T_MALL - 0.1, T_THE3)
poof("pf_mall", MX, MALL_TOP + 0.5, SZ - 15.0, T_MALL - 0.05, 1.3, 0.35)
# the chase inside the movie (facing -X)
group_parts("rex_chase", lambda: rex(15.0, JUNGLE_Y, -47.0, 90))
smooth("rex_chase", [(0, None), (T_NOW - 0.001, None), (T_NOW, (0, 0, 0)), (T_NOW + 3.6, (-13.0, 0, 0))])
GROUPS["rex_chase"]["jitter"] = [T_NOW, T_NOW + 3.6, 0.25]
poof("pf_in", -6.0, 4.0, SCR_Z - 6.0, w(112), 0.8)

# ================================================================== MAIN STREET + MALL
road(SX - 90, SZ, SX + 80, SZ, w=14)
sidewalk(SX - 90, SZ - 9.5, SX + 80, SZ - 9.5, w=5)
sidewalk(SX - 90, SZ + 9.5, SX + 80, SZ + 9.5, w=5)
SHOPS = [(-60, "BAKERY", (250, 210, 170), (200, 80, 60)), (-42, "TOYS", (180, 210, 245), (60, 100, 180)), (-24, "PIZZA", (250, 235, 190), (210, 60, 50)),
         (-6, "BOOKS", (210, 235, 200), (70, 130, 80))]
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
# the mall
block((MX, MALL_TOP / 2, SZ - 24), (40, MALL_TOP, 18), (235, 225, 245))
block((MX, MALL_TOP + 0.3, SZ - 24), (40.8, 0.6, 18.8), (150, 120, 200))
for k in range(5):
    block((MX - 14 + k * 7, 5.0, SZ - 14.92), (5.0, 7.0, 0.12), TRIM)
    block((MX - 14 + k * 7, 5.0, SZ - 14.78), (4.2, 6.2, 0.1), (150, 200, 235), "Glass")
block((MX, 4.0, SZ - 14.7), (8.0, 8.0, 0.2), (150, 120, 200))
block((MX, 3.6, SZ - 14.55), (6.4, 7.2, 0.12), (160, 210, 240), "Glass")
sign((MX, 12.2, SZ - 14.8), (16, 3.0, 0.2), "MEGA MALL", (255, 255, 255), (150, 120, 200), yaw=180)
for dx in (-70, -51, -33, -15, 3):
    lamp(SX + dx, SZ - 12.4, 8)
for dx in (-80, -60, -40, -20, 0, 20, 40, 60):
    plain_tree(SX + dx, SZ + 20 + (dx % 4), 1.15)
    bush(SX + dx + 9, SZ + 14.0, 0.9)
for k in range(6):
    plain_tree(MX + 26 + (k % 2) * 6, SZ - 30 + k * 6, 1.2)
for cx in (-60, -10, 40):
    cloud(SX + cx, 70 + (cx % 5), SZ - 120, 1.0)
for cx in (-60, 0, 60):
    cloud(cx, 75, 120, 1.0)
for x in (-40, -34, 34, 40):
    plain_tree(x, -30 + (x % 5), 1.3)
for k in range(8):
    plain_tree(-50 + k * 14, 46 + (k % 2) * 4, 1.2)

save(__file__)
