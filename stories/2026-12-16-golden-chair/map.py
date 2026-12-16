import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1818)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_MAYOR, T_GRANDPA, T_MAYOR2, T_LOWKEY, T_SO, T_THEN = w(10), w(12), w(18), w(22), w(24), w(33)
T_BATH, T_AND, T_MAYORBO, T_LAW, T_NAP, T_THE, T_LAW2, T_POLICE, T_LAW3, T_DESSERT, T_BRO = w(39), w(40), w(48), w(49), w(51), w(52), w(60), w(62), w(65), w(67), w(71)
T_SO2, T_HELD, T_BO, T_HE, T_SHE, T_SAT, T_MAYORR, T_EVERY, T_HUGE, T_THEN2, T_STOOD = w(79), w(87), w(92), w(98), w(101), w(102), w(104), w(106), w(109), w(111), w(113)
T_AND2, T_JUMPED, T_CHAIR, T_LAWF, T_FETCH = w(117), w(121), w(124), w(125), w(128)

GOLD2, GLOW = (245, 200, 60), (255, 230, 120)
SX_, SZ_ = STREET
CFX, CFZ = CAFE
BDX, BDZ = BOARD
RSX, RSZ = RULESIGN
RRX, RRZ = RESTROOM
HX_, HZ_ = HIGH

# ================================================================== ground + plaza
block((150, -0.5, 0), (700, 1, 400), (98, 165, 72), "Grass")
block((0, 0.05, -2), (70, 0.1, 52), (215, 205, 190), "Concrete")         # plaza tiles, top 0.1
for k in range(12):
    block((-33 + k * 6, 0.11, -2), (0.15, 0.02, 52), (195, 185, 170))
road(-120, 32, 120, 32, 14)
sidewalk(-120, 25, 120, 25, 4)

# platform + carpet
block((0, PLAT_Y / 2, -8), (10, PLAT_Y, 8), (240, 240, 235))
block((0, 0.15, -3.5), (5, 0.3, 1.0), (240, 240, 235))
block((0, PLAT_Y + 0.02, -8.0), (3.6, 0.04, 8.0), (200, 30, 40))
block((0, 0.12, 4.0), (3.6, 0.04, 14.0), (200, 30, 40))
for sx_ in (-1, 1):
    for zz in (-11.4, -4.6):
        vcyl(sx_ * 4.6, PLAT_Y, zz, 1.4, 0.35, GOLD2, "Metal")
        ball((sx_ * 4.6, PLAT_Y + 1.6, zz), 0.6, GLOW, "Neon")

# the GOLDEN CHAIR (seat centre (0, -9), faces +Z)
for lx in (-1.4, 1.4):
    for lz in (-10.2, -7.8):
        block((lx, PLAT_Y + 0.85, lz), (0.4, 1.7, 0.4), GOLD2, "Metal")
block((0, 2.55, -9.0), (3.4, 0.5, 3.0), GOLD2, "Metal")
block((0, 2.86, -9.0), (3.0, 0.12, 2.6), (200, 30, 40))
block((0, 5.3, -10.75), (3.4, 5.0, 0.5), GOLD2, "Metal")
block((0, 5.0, -10.45), (2.8, 3.8, 0.1), (200, 30, 40))
for sx_ in (-1, 1):
    ball((sx_ * 1.7, 8.0, -10.75), 0.7, GLOW, "Neon")
    block((sx_ * 1.75, 3.65, -9.0), (0.4, 0.35, 3.0), GOLD2, "Metal")
    block((sx_ * 1.75, 3.1, -7.75), (0.4, 0.8, 0.4), GOLD2, "Metal")
block((0, 8.3, -10.75), (1.6, 1.0, 0.5), GOLD2, "Metal")
for k in range(3):
    block((-0.55 + k * 0.55, 9.0, -10.75), (0.3, 0.5, 0.3), GLOW, "Neon")
for (x, y, z) in ((-3.2, 6.6, -10.0), (3.1, 7.4, -10.2), (-2.6, 3.9, -7.0), (2.9, 4.6, -7.2), (0.0, 10.1, -10.6)):
    block((x, y, z), (0.35, 0.35, 0.35), GLOW, "Neon", (45, 45, 0))

# rule sign
block((RSX, 4.2, RSZ), (5.6, 4.6, 0.2), (40, 60, 140))
for i, (txt, h) in enumerate((("RULE:", 1.1), ("NEVER LEAVE", 1.0), ("THE CHAIR EMPTY!", 1.0))):
    sign((RSX, 5.6 - i * 1.3, RSZ + 0.13), (5.0, h, 0.04), txt, (255, 230, 120) if i == 0 else (255, 255, 255), (40, 60, 140), yaw=180)
for sx_ in (-1, 1):
    block((RSX + sx_ * 2.4, 1.0, RSZ - 0.3), (0.3, 2.0, 0.3), (80, 80, 85), "Metal")

# law board
block((BDX, 5.0, BDZ), (6.4, 4.2, 0.2), (250, 245, 230))
block((BDX, 7.4, BDZ), (6.8, 0.6, 0.3), GOLD2, "Metal")
for sx_ in (-1, 1):
    block((BDX + sx_ * 2.8, 1.45, BDZ - 0.3), (0.3, 2.9, 0.3), (120, 80, 50))
LAWS = [("law1", "LAW 1:", "NAP TIME", T_LAW, T_THE), ("law2", "LAW 2:", "POLICE RIDE TRICYCLES", T_LAW2, T_LAW3), ("law3", "LAW 3:", "DESSERT EVERY MEAL", T_LAW3, T_BRO),
        ("lawx", "ALL LAWS:", "GONE!", T_EVERY, T_THEN2), ("lawf", "LAW 1:", "EVERYBODY FETCH", T_LAWF, END)]
for gid, a, b, t0, t1 in LAWS:
    group_parts(gid, lambda a=a, b=b: [sign((BDX, 6.0, BDZ + 0.13), (5.0, 1.3, 0.04), a, (200, 30, 40), (250, 245, 230), yaw=180),
                                         sign((BDX, 4.5, BDZ + 0.13), (5.8, 1.4, 0.04), b, (30, 30, 30), (250, 245, 230), yaw=180)])
    shown(gid, t0, t1)

# town hall
block((0, 7.4, -32), (40, 14, 14), (240, 235, 220))
for k in range(3):
    block((0, 0.25 + k * 0.3, -24.0 + k * 0.6), (26, 0.3, 2.4 - k * 0.6), (225, 220, 210))
for k in range(6):
    vcyl(-12.5 + k * 5, 1.0, -23.0, 11.8, 1.4, (250, 250, 245))
block((0, 13.4, -23.0), (30, 1.2, 4.0), (240, 235, 220))
sign((0, 13.4, -20.94), (12, 1.0, 0.06), "TOWN HALL", (60, 50, 40), (240, 235, 220), yaw=180)
block((0, 15.2, -23.0), (21.5, 2.4, 3.8), (240, 235, 220), "SmoothPlastic", (0, 0, 0))
ball((0, 18.0, -32.0), 13.0, (120, 180, 170))
vcyl(0, 24.0, -32, 3.5, 0.3, GOLD2, "Metal")
for wx in (-15.0, -10.0, -5.0, 5.0, 10.0, 15.0):
    block((wx, 6.0, -24.94), (2.2, 3.6, 0.1), (250, 250, 250))
    block((wx, 6.0, -24.88), (1.8, 3.2, 0.06), GLASS, "Glass")
block((0, 3.4, -24.94), (3.6, 5.6, 0.1), (250, 250, 250))
block((0, 3.3, -24.88), (3.0, 5.2, 0.06), (110, 70, 45))
for sx_ in (-1, 1):
    vcyl(sx_ * 18, 0.1, -21.0, 14.0, 0.25, (220, 220, 225), "Metal")
    block((sx_ * 18 + 1.3, 13.0, -21.0), (2.6, 1.6, 0.08), (60, 90, 200) if sx_ < 0 else (220, 40, 40))

# restroom
block((RRX, 3.5, RRZ), (6, 7, 5), (190, 215, 230))
block((RRX, 7.15, RRZ), (6.4, 0.3, 5.4), (90, 110, 140))
block((RRX, 2.3, RRZ + 2.54), (2.4, 4.4, 0.08), (250, 250, 250))
block((RRX, 2.2, RRZ + 2.6), (2.0, 4.2, 0.06), (80, 120, 170))
sign((RRX, 5.6, RRZ + 2.58), (4.4, 1.0, 0.04), "RESTROOM", (255, 255, 255), (60, 80, 120), yaw=180)

# fountain, benches, lamps, trees
vcyl(-20, 0.1, 12, 1.2, 7.0, (200, 200, 205))
vcyl(-20, 0.12, 12, 1.25, 6.2, (80, 170, 230))
vcyl(-20, 0.1, 12, 4.0, 0.8, (200, 200, 205))
ball((-20, 4.2, 12), 1.6, (120, 200, 250))
for (bx, bz) in ((18, 12), (-26, 0)):
    block((bx, 1.0, bz), (5, 0.3, 1.6), (140, 90, 50))
    block((bx, 1.8, bz - 0.7), (5, 1.2, 0.2), (140, 90, 50))
    for sx_ in (-1, 1):
        block((bx + sx_ * 2.2, 0.5, bz), (0.3, 1.0, 1.4), (50, 50, 55), "Metal")
for lx in (-30, 30):
    for lz in (-14, 14):
        lamp(lx, lz)
for k in range(10):
    plain_tree(-70 + k * 16 + random.uniform(-3, 3), random.uniform(-58, -44), random.uniform(1.1, 1.5))
for i in range(14):
    cloud(random.uniform(-150, 500), random.uniform(60, 90), random.uniform(-200, -80), random.uniform(1.0, 1.6))

# gold high chair (appears when Ruby puts it down)


def high_chair():
    y0 = PLAT_Y
    for lx in (-0.6, 0.6):
        for lz in (-0.6, 0.6):
            block((HX_ + lx, y0 + 0.8, HZ_ + lz), (0.25, 1.6, 0.25), GOLD2, "Metal")
    block((HX_, HIGH_TOP - 0.15, HZ_), (1.8, 0.3, 1.8), GOLD2, "Metal")
    block((HX_, HIGH_TOP + 0.9, HZ_ - 0.85), (1.8, 1.9, 0.2), GOLD2, "Metal")
    block((HX_, HIGH_TOP + 0.6, HZ_ + 0.95), (1.8, 0.2, 0.6), GOLD2, "Metal")
    for (x, y) in ((-0.5, 3.6), (0.6, 3.0)):
        block((HX_ + x, y, HZ_ - 0.7), (0.25, 0.25, 0.25), GLOW, "Neon", (45, 45, 0))


group_parts("high", high_chair)
shown("high", T_HE, END)
poof("p_high", HX_, PLAT_Y, HZ_ + 0.4, T_HE, 0.5, 0.4)

# poofs + bubbles on the chair
for gid, t, s in (("p_m", T_MAYOR, 0.8), ("p_g", w(13) + 0.25, 0.8), ("p_bo", T_MAYORBO, 0.7), ("p_r", T_SAT, 0.8), ("p_dog", T_CHAIR, 0.7)):
    poof(gid, 0, PLAT_Y + 1.0, -8.0, t, s, 0.5)
bubble("b_gpa", -0.2, 9.4, -8.6, "MAYOR GRANDPA!", T_MAYOR2, T_LOWKEY, wd=5.8, tail=-1)
bubble("b_brb", -0.6, 7.2, -6.0, "BRB!", T_THEN + 0.1, T_BATH - 0.08, wd=2.8, tail=-1)
bubble("b_bo", 0.0, 7.0, -8.6, "MAYOR BO!", T_MAYORBO, T_LAW, wd=4.2, tail=-1)
bubble("b_golder", 4.0, 6.6, -1.0, "EVEN GOLDER!", T_BO, T_HE, wd=5.0, tail=-1)
bubble("b_ruby", 0.0, 7.6, -8.6, "MAYOR RUBY!", T_MAYORR, T_EVERY, wd=4.8, tail=-1)

# Biscuit the dog
DC, DC2 = (215, 160, 80), (250, 235, 205)


def dog_parts(s=1.0):
    c, c2 = DC, DC2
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


DOG_S = 1.3
D0, D1, D2 = (-7.0, 0.1, 3.0), (-1.0, PLAT_Y, -5.4), (0.0, SEAT_TOP, -9.0)
group_parts("dog_run", lambda: place(dog_parts(DOG_S), D0[0], D0[1], D0[2], -36))
JP = (D2[0] - D0[0] - 0.4, D2[1] - D0[1] + 1.4, D2[2] - D0[2] + 2.0)
smooth("dog_run", [(0, None), (T_AND2 - 0.001, None), (T_AND2, (0, 0, 0)), (T_JUMPED, (D1[0] - D0[0], D1[1] - D0[1], D1[2] - D0[2])),
                   (T_JUMPED + 0.16, JP), (T_CHAIR - 0.121, JP), (T_CHAIR - 0.12, None)])
group_parts("dog_chair", lambda: place(dog_parts(DOG_S), D2[0], D2[1], D2[2] + 0.6, 180))
shown("dog_chair", T_CHAIR - 0.12, END)


def dog_crown():
    y = D2[1] + 2.6 * DOG_S + 0.15
    z = D2[2] + 0.6 + 1.25 * DOG_S
    block((0, y, z), (1.0, 0.3, 1.0), GOLD2, "Metal")
    for sx_ in (-0.38, 0.38):
        for sz_ in (-0.38, 0.38):
            block((sx_, y + 0.28, z + sz_), (0.2, 0.3, 0.2), GOLD2, "Metal")


group_parts("dog_crown", dog_crown)
shown("dog_crown", T_CHAIR, END)
# the stick everybody fetches
group_parts("stick", lambda: block((0, 4.0, -7.0), (0.3, 0.3, 2.4), (130, 85, 45), "Wood", (0, 60, 30)))
smooth("stick", [(0, None), (T_LAWF - 0.001, None), (T_LAWF, (0, 0, 0)), (T_LAWF + 0.5, (2.0, 7.0, 6.0)), (T_FETCH + 0.3, (4.0, 3.0, 16.0)), (END - 1, (4.0, -3.5, 17.0))])

# ================================================================== the street (nap time, tricycles)
road(SX_ - 90, 0, SX_ + 90, 0, 16)
sidewalk(SX_ - 90, -10.5, SX_ + 90, -10.5, 5)
sidewalk(SX_ - 90, 10.5, SX_ + 90, 10.5, 5)
for k, (x, wall, roof) in enumerate(((SX_ - 22, (240, 220, 180), (150, 80, 60)), (SX_, (190, 220, 240), (60, 80, 120)), (SX_ + 22, (230, 200, 220), (120, 60, 90)))):
    nice_house(x, wall, roof, z=-22.0)


def car(x, z, c, yaw=0):
    place([("Block", (0, 1.3, 0), (6.6, 1.6, 3.4), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.6, 1.4, 3.0), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.2, 1.1, 3.06), (150, 200, 230), "Glass", (0, 0, 0))]
          + [("Cylinder", (wx, 0.6, wz), (0.6, 1.2, 1.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)) for wx in (-2.2, 2.2) for wz in (-1.75, 1.75)], x, 0.1, z, yaw)


car(SX_ - 16, -4.0, (230, 60, 50))
car(SX_ + 17, 4.0, (60, 120, 220), 180)
for i, (x, z) in enumerate(((SX_ - 7.5, -1.0), (SX_ - 2.5, 2.5), (SX_ + 2.5, -1.5), (SX_ + 7.5, 2.0), (SX_ + 12.0, -2.5))):
    block((x, 0.25, z - 1.0), (1.6, 0.3, 1.0), (250, 250, 250))            # pillows behind the sleepers
    bubble("zz%d" % i, x + 0.4, 5.0 + (i % 2) * 0.6, z + 0.2, "Z z z", T_THE, T_LAW2, wd=2.6, tail=-1)


def trike(x, z):
    place([("Cylinder", (0.9, 0.7, 0), (0.25, 1.4, 1.4), (230, 40, 40), "SmoothPlastic", (0, 0, 0)),
           ("Cylinder", (-0.8, 0.45, 0.65), (0.2, 0.9, 0.9), (30, 30, 30), "SmoothPlastic", (0, 0, 0)),
           ("Cylinder", (-0.8, 0.45, -0.65), (0.2, 0.9, 0.9), (30, 30, 30), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.8, 0.5, 0), (0.25, 0.25, 1.4), (230, 40, 40), "SmoothPlastic", (0, 0, 0)),
           ("Block", (0.0, 0.9, 0), (1.8, 0.25, 0.25), (230, 40, 40), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.5, 1.2, 0), (0.9, 0.2, 0.8), (40, 40, 40), "SmoothPlastic", (0, 0, 0)),
           ("Block", (0.9, 1.7, 0), (0.15, 1.2, 0.15), (200, 200, 205), "SmoothPlastic", (0, 0, 0)),
           ("Block", (0.9, 2.3, 0), (0.15, 0.15, 1.4), (200, 200, 205), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-1.2, 1.6, 0.45), (0.1, 0.9, 0.1), (200, 200, 205), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-1.2, 2.2, 0.45), (0.5, 0.35, 0.05), (40, 90, 220), "Neon", (0, 0, 0))], x, 0.1, z, 0)


TRIKES = {"p0": (SX_ - 14.0, 2.5), "p1": (SX_ - 20.0, -0.5)}
TRIKE_RUN = 9.0
for nm, (x, z) in TRIKES.items():
    group_parts("trike_" + nm, trike, x, z)
    smooth("trike_" + nm, [(0, None), (T_POLICE - 0.001, None), (T_POLICE, (0, 0, 0)), (T_LAW3, (TRIKE_RUN, 0, 0)), (T_LAW3 + 0.001, None)])

# ================================================================== dessert cafe
block((CFX, 0.05, CFZ), (60, 0.1, 40), (215, 205, 190), "Concrete")
block((CFX, 5.0, CFZ - 12.0), (30, 10, 8), (250, 200, 210))
block((CFX, 8.9, CFZ - 7.6), (30, 1.4, 2.6), (240, 90, 130), "SmoothPlastic", (-20, 0, 0))
sign((CFX, 6.7, CFZ - 7.94), (12, 1.6, 0.1), "SWEET CAFE", (255, 255, 255), (240, 90, 130), yaw=180)
for wx in (-9.0, 9.0):
    block((CFX + wx, 3.2, CFZ - 7.94), (5.0, 3.6, 0.1), (250, 250, 250))
    block((CFX + wx, 3.2, CFZ - 7.88), (4.4, 3.0, 0.06), GLASS, "Glass")
block((CFX, 2.8, CFZ - 7.94), (3.2, 5.4, 0.1), (250, 250, 250))
block((CFX, 2.7, CFZ - 7.88), (2.6, 5.0, 0.06), (130, 80, 50))
sign((CFX - 9.0, 1.6, CFZ - 4.0), (3.4, 1.2, 0.08), "BREAKFAST:", (255, 255, 255), (40, 40, 45), yaw=200)
sign((CFX - 9.0, 0.6 + 0.0, CFZ - 4.0), (3.4, 0.9, 0.08), "CAKE", (255, 230, 120), (40, 40, 45), yaw=200)
block((CFX, 2.4, CFZ), (6.0, 0.25, 3.0), (250, 250, 250))                   # table, top 2.52
vcyl(CFX, 0.1, CFZ, 2.2, 0.6, (60, 60, 65), "Metal")
for sx_ in (-1, 1):
    block((CFX + sx_ * 4.6, 1.5, CFZ), (1.6, 0.2, 1.6), (240, 90, 130))      # stools, top 1.6
    vcyl(CFX + sx_ * 4.6, 0.1, CFZ, 1.3, 0.3, (60, 60, 65), "Metal")


def cake(x, y, z, s=1.0, c=(250, 180, 200)):
    vcyl(x, y, z, 0.8 * s, 2.2 * s, (250, 240, 220))
    vcyl(x, y + 0.8 * s, z, 0.7 * s, 1.7 * s, c)
    vcyl(x, y + 1.5 * s, z, 0.6 * s, 1.2 * s, (250, 240, 220))
    ball((x, y + 2.25 * s, z), 0.4 * s, (220, 30, 40))


cake(CFX, 2.52, CFZ - 0.2, 0.85)
cake(CFX + 2.6, 2.52, CFZ + 0.6, 0.6, (140, 90, 60))
for k in range(4):
    vcyl(CFX - 2.6, 2.52 + k * 0.32, CFZ + 0.9, 0.3, 0.9, [(250, 120, 160), (250, 200, 80), (150, 90, 60), (120, 200, 250)][k])
block((CFX + 8.0, 1.2, CFZ - 3.0), (3.0, 2.4, 1.6), (250, 250, 250))
for k in range(3):
    ball((CFX + 7.0 + k, 2.8, CFZ - 3.0), 0.9, [(250, 200, 220), (200, 140, 90), (250, 250, 210)][k])
    block((CFX + 7.0 + k, 2.35, CFZ - 3.0), (0.4, 0.7, 0.4), (220, 170, 110), "SmoothPlastic", (0, 45, 0))

save(__file__)
