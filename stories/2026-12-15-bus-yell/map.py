import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1515)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_LOUD, T_PIZZA, T_PARKS, T_POOLW, T_SPLASH, T_SO, T_WHISPER, T_THEN, T_WHEN, T_BIRDS, T_SKY = w(9), w(13), w(14), w(22), w(23), w(24), w(32), w(33), w(43), w(46), w(51)
T_MON, T_SPACE, T_THEBUS, T_UP, T_PAST, T_PAST2, T_PLANE, T_PILOT, T_THEN2, T_MOON, T_ALIEN = w(52), w(61), w(62), w(65), w(66), w(69), w(71), w(72), w(75), w(77), w(78)
T_IT, T_TICKETS, T_WE, T_EXCEPT, T_MISS, T_SHE, T_HOME, T_BOOM, T_RIGHT, T_PERFECT, T_THEN3 = w(84), w(89), w(90), w(100), w(104), w(114), w(120), w(121), w(122), w(126), w(128)
T_AH, T_OZ, T_NOW = w(131), w(133), w(134)

YEL, BLK, WHT, SEAT_C = (250, 195, 30), (32, 32, 36), (245, 245, 240), (60, 125, 85)


# ================================================================== the bus (hollow, so the camera and kids can be inside)
def bus_parts(rule=False):
    g = (150, 205, 240)
    p = [("Block", (0, 1.35, 0), (6.0, 0.5, 18.0), (95, 95, 100)), ("Block", (0, 0.85, 0), (6.1, 0.5, 18.1), BLK),
         ("Block", (0, 7.6, 0), (6.2, 0.4, 18.2), WHT),
         ("Block", (0, 2.4, -8.9), (6.0, 1.6, 0.2), YEL), ("Block", (0, 6.9, -8.9), (6.0, 1.0, 0.2), YEL),
         ("Block", (0, 4.8, -8.9), (5.4, 3.2, 0.08), g, "Glass"),
         ("Block", (0, 2.1, -10.1), (5.6, 2.2, 2.2), YEL), ("Block", (0, 3.25, -10.1), (5.2, 0.1, 2.0), (230, 175, 20)),
         ("Block", (0, 0.95, -11.3), (6.2, 0.5, 0.4), BLK), ("Block", (0, 2.2, -11.22), (2.4, 1.2, 0.06), (60, 60, 65)),
         ("Block", (0, 2.6, 8.9), (6.0, 2.0, 0.2), YEL), ("Block", (0, 6.6, 8.9), (6.0, 1.6, 0.2), YEL),
         ("Block", (0, 4.7, 8.9), (5.4, 2.2, 0.08), g, "Glass"),
         ("Block", (0, 1.625, 0), (1.2, 0.02, 15.0), (70, 70, 76)),
         ("Block", (0, 3.0, -8.35), (5.6, 1.0, 0.7), (50, 50, 56)),
         ("Cylinder", (-1.8, 3.75, -7.55), (0.15, 1.3, 1.3), BLK, "SmoothPlastic", (0, 90, 0))]
    for sx in (-1, 1):
        p += [("Block", (sx * 2.9, 2.6, 0), (0.2, 2.0, 18.0), YEL), ("Block", (sx * 2.9, 6.6, 0), (0.2, 1.6, 18.0), YEL),
              ("Block", (sx * 2.9, 4.7, 0), (0.08, 2.2, 17.6), g, "Glass"),
              ("Block", (sx * 3.03, 3.7, 0), (0.06, 0.25, 17.6), BLK),
              ("Block", (sx * 2.85, 4.8, -8.9), (0.3, 3.2, 0.26), YEL),
              ("Ball", (sx * 2.0, 2.4, -11.27), (0.8, 0.8, 0.2), (255, 250, 220), "Neon"),
              ("Block", (sx * 2.4, 2.6, 9.03), (0.5, 0.7, 0.06), (230, 40, 40), "Neon")]
        for k in range(8):
            p.append(("Block", (sx * 2.9, 4.7, -8.6 + k * 2.457), (0.22, 2.2, 0.35), YEL))
        for wz in (-6.4, 6.0):
            p += [("Cylinder", (sx * 2.85, 1.1, wz), (0.8, 2.2, 2.2), BLK), ("Cylinder", (sx * 2.88, 1.1, wz), (0.82, 1.0, 1.0), (200, 200, 210))]
        for rz in ROWS:
            p += [("Block", (sx * 1.7, 2.15, rz), (2.0, 0.5, 1.4), SEAT_C), ("Block", (sx * 1.7, 3.3, rz + 0.85), (2.0, 1.8, 0.3), SEAT_C),
                  ("Block", (sx * 1.7, 1.75, rz), (0.3, 0.3, 0.3), (60, 60, 65))]
    p += [("Block", (0, 2.15, BACK_Z), (5.6, 0.5, 1.4), SEAT_C), ("Block", (0, 3.6, BACK_Z + 0.65), (5.6, 2.4, 0.3), SEAT_C),
          ("Block", (DRIVER[0], 2.15, DRIVER[1]), (1.6, 0.5, 1.4), BLK), ("Block", (DRIVER[0], 3.3, DRIVER[1] + 0.85), (1.6, 1.8, 0.3), BLK),
          ("Block", (-3.06, 4.8, -6.8), (0.06, 1.1, 1.1), (220, 40, 40)), ("Block", (3.03, 3.9, -7.6), (0.06, 4.4, 1.9), (70, 70, 80))]
    out = []
    for q in p:
        sh, pos, size, c = q[:4]
        m = q[4] if len(q) > 4 else "SmoothPlastic"
        r = q[5] if len(q) > 5 else (0, 0, 0)
        out.append((sh, pos, size, c, m, r))
    return out


def L(bx, bz, yaw, px, pz):
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return bx + px * cy + pz * sy, bz - px * sy + pz * cy


def bus(bx, by, bz, yaw, rule=False):
    place(bus_parts(), bx, by, bz, yaw)
    for px, pz, yl, wd in ((-3.06, 0.0, 90, 9.0), (3.06, 1.0, -90, 9.0)):
        x, z = L(bx, bz, yaw, px, pz)
        sign((x, by + 6.6, z), (wd, 0.9, 0.06), "SCHOOL BUS", BLK, YEL, yaw=yaw + yl)
    x, z = L(bx, bz, yaw, 0, -9.06)
    sign((x, by + 6.9, z), (4.2, 0.7, 0.06), "SCHOOL BUS", BLK, YEL, yaw=yaw)
    if rule:
        x, z = L(bx, bz, yaw, 0, -8.72)
        sign((x, by + 6.85, z), (5.2, 0.85, 0.06), "BUS RULE: WHISPER!", (255, 255, 255), (200, 40, 40), yaw=yaw + 180)


def bus_group(gid, bx, by, bz, yaw, rule=False):
    group_parts(gid, bus, bx, by, bz, yaw, rule)


def seat(bx, by, bz, yaw, side, rz, s=0.75):
    x, z = L(bx, bz, yaw, side * 1.7, rz)
    return (x, by + SEAT_TOP - 0.5 * s, z)


# ================================================================== props
def bird_parts(c=(250, 250, 250)):
    return [("Ball", (0, 0.5, 0), (0.9, 0.8, 1.2), c, "SmoothPlastic", (0, 0, 0)), ("Ball", (0, 1.0, -0.55), (0.6, 0.6, 0.6), c, "SmoothPlastic", (0, 0, 0)),
            ("Block", (0, 0.95, -0.95), (0.18, 0.16, 0.35), (250, 160, 40), "SmoothPlastic", (0, 0, 0)),
            ("Ball", (-0.2, 1.1, -0.8), (0.12, 0.12, 0.06), BLK, "SmoothPlastic", (0, 0, 0)), ("Ball", (0.2, 1.1, -0.8), (0.12, 0.12, 0.06), BLK, "SmoothPlastic", (0, 0, 0)),
            ("Block", (-0.6, 0.6, 0.1), (0.7, 0.12, 0.8), tuple(int(v * 0.8) for v in c), "SmoothPlastic", (0, 0, 25)),
            ("Block", (0.6, 0.6, 0.1), (0.7, 0.12, 0.8), tuple(int(v * 0.8) for v in c), "SmoothPlastic", (0, 0, -25)),
            ("Block", (0, 0.55, 0.75), (0.5, 0.1, 0.5), tuple(int(v * 0.8) for v in c), "SmoothPlastic", (0, 0, 0))]


def plane_parts():
    B, Wt, G = (40, 90, 200), (248, 248, 250), (120, 125, 135)
    p = [("Block", (0, 0, 2.5), (5.0, 5.0, 21.0), Wt), ("Ball", (0, 0, -12.6), (5.0, 5.0, 5.0), Wt),
         ("Block", (0, -2.3, -9.5), (5.0, 0.4, 6.0), Wt), ("Block", (0, 2.3, -9.5), (5.0, 0.4, 6.0), Wt),
         ("Block", (0, 0, 14.5), (3.6, 3.6, 3.0), Wt), ("Block", (0, 4.4, 13.5), (0.4, 5.0, 4.0), B),
         ("Block", (0, 0.8, 14.0), (10.0, 0.4, 3.0), Wt), ("Block", (0, -1.2, 2.0), (26.0, 0.6, 6.0), Wt),
         ("Block", (0, -0.9, 2.5), (5.06, 0.6, 21.02), B), ("Block", (0, -1.5, -9.5), (5.06, 0.5, 6.0), B)]
    for sx in (-1, 1):
        p += [("Block", (sx * 6.5, -2.5, 1.0), (1.8, 1.8, 4.0), G), ("Ball", (sx * 6.5, -2.5, -1.05), (1.5, 1.5, 0.2), (60, 60, 65)),
              ("Block", (sx * 2.45, -0.72, -9.5), (0.1, 2.85, 6.0), Wt),
              ("Block", (sx * 2.45, 1.4, -9.5), (0.1, 1.4, 6.0), (140, 200, 240), "Glass")]
        for k in range(8):
            p.append(("Block", (sx * 2.53, 0.8, -5.0 + k * 2.2), (0.06, 0.9, 0.9), (60, 80, 110)))
    p.append(("Block", (0, 0.6, -6.55), (4.8, 4.6, 0.1), Wt))     # cockpit back wall
    p.append(("Block", (-1.1, -1.9, -10.0), (1.6, 0.8, 1.4), (60, 60, 70)))  # pilot seat base
    out = []
    for q in p:
        sh, pos, size, c = q[:4]
        out.append((sh, pos, size, c, q[4] if len(q) > 4 else "SmoothPlastic", (0, 0, 0)))
    return out


def kangaroo_parts(s=1.4, c=(185, 120, 70)):
    lt, dk = (230, 190, 150), (140, 85, 45)
    p = [("Block", (0, 0.2, -0.4), (1.6, 0.4, 2.4), dk, (0, 0, 0)), ("Block", (0, 1.3, 0.2), (1.8, 1.8, 1.8), c, (0, 0, 0)),
         ("Block", (0, 2.9, -0.2), (1.8, 2.4, 2.6), c, (-25, 0, 0)), ("Block", (0, 2.7, -1.45), (1.2, 1.6, 0.2), lt, (-25, 0, 0)),
         ("Block", (0, 4.3, -1.3), (1.0, 1.0, 1.0), c, (0, 0, 0)), ("Block", (0, 4.15, -2.0), (0.6, 0.55, 0.7), c, (0, 0, 0)),
         ("Ball", (0, 4.25, -2.38), (0.22, 0.2, 0.12), BLK, (0, 0, 0)), ("Block", (0, 1.0, 2.4), (0.6, 0.6, 3.4), c, (18, 0, 0))]
    for sx in (-1, 1):
        p += [("Block", (sx * 0.32, 5.15, -1.1), (0.28, 0.9, 0.4), c, (0, 0, sx * -10)), ("Ball", (sx * 0.27, 4.5, -1.82), (0.2, 0.22, 0.08), BLK, (0, 0, 0)),
              ("Block", (sx * 0.55, 3.0, -1.7), (0.28, 0.9, 0.28), c, (35, 0, 0))]
    return [(sh, tuple(v * s for v in pos), tuple(v * s for v in size), col, "SmoothPlastic", r) for sh, pos, size, col, r in p]


def alien_ship():
    pass


# ================================================================== TOWN: street, school, pizza place, pool
block((0, -0.5, 0), (520, 1, 400), (96, 165, 72), "Grass")
for i in range(16):
    cloud(random.uniform(-200, 200), random.uniform(70, 110), random.uniform(-200, -60) if i % 3 else random.uniform(80, 200), random.uniform(0.9, 1.5))
block((0, 0.035, 0), (420, 0.07, 7.0), (215, 205, 185), "Concrete")
for k in range(104):
    block((-206 + k * 4.0, 0.071, 0), (0.12, 0.01, 7.0), (190, 180, 160), "SmoothPlastic")
block((0, 0.045, 9.0), (420, 0.09, 11.0), (70, 70, 75), "Asphalt")
for k in range(48):
    block((-204 + k * 8.6, 0.10, 9.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((0, 0.04, 17.0), (420, 0.08, 5.0), (215, 205, 185), "Concrete")
for lx in (-140, -90, -6, 70, 130):
    lamp(lx, 19.2, 8)
for tx in (-150, -100, -48, 0, 90, 140):
    plain_tree(tx, 26.0, 1.0)
for hx in (-180, -130, -84, 120, 168):
    nice_house(hx, random.choice([(250, 220, 200), (200, 220, 250), (230, 240, 200)]), random.choice([(120, 60, 50), (60, 70, 120)]), z=40.0)
for hx, wall, roof in [(-64, (240, 190, 200), (150, 60, 90)), (-40, (130, 190, 240), (40, 80, 150)), (72, (250, 210, 120), (190, 80, 50)),
                       (96, (170, 220, 160), (60, 110, 70)), (120, (220, 200, 240), (110, 80, 160))]:
    nice_house(hx, wall, roof)
    block((hx, 0.03, -6.2), (2.6, 0.05, 5.4), (215, 205, 185), "Concrete")
    yard(hx)

# ------------------------------------------------------------------ school + bus lot
SX = SCHOOL_X
block((SX, 0.04, -7.5), (46, 0.08, 8.0), (180, 180, 185), "Concrete")
for k in range(5):
    block((SX - 16 + k * 8, 0.085, -7.5), (0.3, 0.01, 7.0), (250, 250, 250), "SmoothPlastic")
block((SX, 0.4, -26), (50, 0.8, 26), (200, 195, 190), "Concrete")
block((SX, 9.4, -26), (46, 17.4, 24), (190, 80, 65), "Brick")
block((SX, 18.3, -26), (47, 0.5, 25), TRIM, "SmoothPlastic")
block((SX, 20.0, -13.9), (16, 3.4, 0.3), TRIM, "SmoothPlastic")
sign((SX, 20.0, -13.65), (15, 2.6, 0.2), "TOWN SCHOOL", (255, 255, 255), (40, 80, 160), yaw=180)
for wx in (-18, -12, -6, 6, 12, 18):
    for wy in (5.5, 12.5):
        block((SX + wx, wy, -13.9), (3.6, 3.0, 0.12), TRIM, "SmoothPlastic")
        block((SX + wx, wy, -13.78), (3.0, 2.4, 0.06), GLASS, "Glass")
block((SX, 4.0, -13.9), (6.0, 6.4, 0.2), TRIM, "SmoothPlastic")
block((SX, 3.8, -13.72), (5.0, 6.0, 0.12), (60, 110, 180), "SmoothPlastic")
for k in range(3):
    block((SX, 0.15 + k * 0.0, -12.9 + k * 0.0), (8.0, 0.3, 1.6), (210, 205, 200), "Concrete")
vcyl(SX - 21, 0.1, -12.0, 14, 0.3, (200, 200, 205), "Metal")
block((SX - 19.6, 13.4, -12.0), (2.6, 1.6, 0.06), (60, 90, 200), "SmoothPlastic")
for bx_ in (SX - 24, SX + 24):
    for k in range(3):
        bush(bx_, -14 + k * 2.8, 1.0)

# school bus on the lot (it leaves at SPACE, comes back at BOOM)
bus_group("bus_lot", LOT[0], 0.08, LOT[1], -90)
LIFT = T_UP - 0.25
smooth("bus_lot", [(0, (0, 0, 0)), (LIFT, (0, 0, 0)), (T_UP + 0.25, (0, 6, 0)), (T_PAST, (0, 22, 0)), (T_PAST + 0.001, None),
                   (T_BOOM - 0.26, None), (T_BOOM - 0.25, (0, 14, 0)), (T_BOOM, (0, 0, 0)), (T_BOOM + 0.06, (0, -0.25, 0)), (T_BOOM + 0.16, (0, 0, 0))],
       jitter=[LIFT - 0.4, T_UP + 0.6, 0.2])
poof("p_lift", LOT[0], 0.0, LOT[1] + 3.0, T_UP - 0.1, 3.2, 0.7)
poof("p_land", LOT[0], 0.0, LOT[1] + 3.0, T_BOOM, 3.6, 0.6)

# hook: the bus drives along the street
bus_group("bus_hook", HOOK0, ROAD, 7.0, -90)
smooth("bus_hook", [(0, (0, 0, 0)), (T_LOUD, (HOOK1 - HOOK0, 0, 0)), (T_LOUD + 0.001, None)])

# ------------------------------------------------------------------ the pizza place (the bus is parked INSIDE)
PX, PZ = PIZZA
for i in range(13):
    for j in range(10):
        block((PX - 12 + i * 2.0, 0.05 + ((i + j) % 2) * 0.004, PZ - 9 + j * 2.0), (2.0, 0.1, 2.0), (250, 250, 245) if (i + j) % 2 else (200, 50, 50), "SmoothPlastic")
block((PX, 6.5, PZ - 10.25), (26.5, 13, 0.5), (245, 225, 190), "SmoothPlastic")
for sx in (-1, 1):
    block((PX + sx * 13.25, 6.5, PZ), (0.5, 13, 21), (245, 225, 190), "SmoothPlastic")
    block((PX + sx * 12.5, 6.5, PZ + 10.1), (1.6, 13, 0.8), (150, 60, 45), "Brick")
block((PX, 12.25, PZ + 10.1), (26.6, 1.5, 0.8), (150, 60, 45), "Brick")
block((PX, 13.2, PZ), (27.5, 0.5, 21.5), (120, 50, 40), "SmoothPlastic")
sign((PX, 15.2, PZ + 9.6), (16, 3.4, 0.4), "TONY'S PIZZA", (255, 255, 255), (200, 40, 40), yaw=180)
for k in range(9):
    block((PX - 12 + k * 3.0, 10.8, PZ + 11.0), (3.0, 0.3, 1.6), (220, 40, 40) if k % 2 == 0 else (250, 250, 250), "Fabric", (20, 0, 0))
# brick oven + fire
OVX, OVZ = PX + 4.0, PZ - 8.2
block((OVX, 1.6, OVZ), (6.0, 3.2, 3.4), (170, 70, 50), "Brick")
ball((OVX, 4.0, OVZ), 5.6, (180, 80, 55), "Brick")
block((OVX, 3.6, OVZ + 1.72), (2.6, 1.6, 0.1), (30, 20, 20), "SmoothPlastic")
ball((OVX, 3.4, OVZ + 1.5), 1.2, (255, 140, 40), "Neon")
vcyl(OVX + 1.5, 5.8, OVZ - 0.8, 6.0, 1.0, (120, 110, 105), "Metal")
sign((PX - 6, 8.6, PZ - 9.95), (8.0, 3.2, 0.12), "MENU: PIZZA $2", (255, 255, 255), (40, 40, 45), yaw=180)
block((PX - 9.0, 1.7, PZ - 8.6), (6.0, 3.4, 2.4), (170, 115, 70), "Wood")
block((PX - 9.0, 3.5, PZ - 8.6), (6.4, 0.2, 2.8), (240, 240, 245), "Marble")
for k, c in enumerate(((240, 180, 60), (220, 60, 50), (240, 200, 90))):
    vcyl(PX - 11.0 + k * 2.0, 3.6, PZ - 8.6, 0.12, 1.6, c)
for tx, tz in ((PX - 9.5, PZ + 6.0), (PX + 9.5, PZ + 6.5), (PX + 10.0, PZ - 1.0)):
    vcyl(tx, 0.1, tz, 2.4, 0.3, (60, 60, 65), "Metal")
    vcyl(tx, 2.5, tz, 0.15, 3.2, (220, 40, 40), "Fabric")
    vcyl(tx, 2.66, tz, 0.08, 1.6, (240, 190, 70))
bus_group("bus_pizza", PX - 1.0, 0.1, PZ - 0.4, -90)
shown("bus_pizza", 0)

# ------------------------------------------------------------------ the pool
QX, QZ = POOL
for (cx, cz, sx_, sz_) in ((QX, QZ - 10, 34, 4), (QX, QZ + 10, 34, 4), (QX - 15, QZ, 4, 16), (QX + 15, QZ, 4, 16)):
    block((cx, 0.15, cz), (sx_, 0.3, sz_), (235, 225, 205), "Concrete")
block((QX, -1.4, QZ), (26.2, 3.2, 16.2), (70, 175, 230), "SmoothPlastic")
for (cx, cz, sx_, sz_) in ((QX, QZ - 8.2, 26.8, 0.6), (QX, QZ + 8.2, 26.8, 0.6), (QX - 13.2, QZ, 0.6, 16.0), (QX + 13.2, QZ, 0.6, 16.0)):
    block((cx, 0.36, cz), (sx_, 0.12, sz_), (250, 250, 250), "SmoothPlastic")
for k in range(3):
    block((QX - 6 + k * 6, 0.22, QZ), (0.25, 0.02, 15.0), (40, 110, 190), "SmoothPlastic")
block((QX + 12.0, 0.6, QZ - 2.0), (3.6, 0.3, 1.2), (250, 250, 250), "SmoothPlastic")
LGX, LGZ = QX - 9.0, QZ + 10.6
for sx in (-0.8, 0.8):
    block((LGX + sx, 2.2, LGZ - 0.3), (0.25, 4.4, 0.25), (250, 250, 250), "SmoothPlastic")
block((LGX, 4.5, LGZ - 0.3), (2.2, 0.3, 1.8), (250, 250, 250), "SmoothPlastic")
block((LGX, 5.6, LGZ - 1.1), (2.2, 2.0, 0.2), (230, 50, 50), "SmoothPlastic")
for k, (ux, uz) in enumerate(((QX + 12.5, QZ + 11.0), (QX - 13.0, QZ - 11.0))):
    vcyl(ux, 0.3, uz, 5.0, 0.2, (240, 240, 240), "Metal")
    ball((ux, 5.3, uz), 4.6, (250, 120, 160) if k else (80, 200, 220))
    block((ux + 1.5, 0.6, uz - 1.0), (1.6, 0.4, 3.6), (250, 250, 250), "SmoothPlastic", (0, 0, 0))
bus_group("bus_pool", QX - 1.0, -2.6, QZ, -78)
shown("bus_pool", T_SPLASH - 0.12)


def splash():
    for k in range(16):
        a = k * 2 * math.pi / 16
        r = random.uniform(6, 11)
        ball((QX - 1 + math.cos(a) * r, random.uniform(1.0, 5.5), QZ + math.sin(a) * r * 0.7), random.uniform(1.4, 2.6), random.choice([(255, 255, 255), (190, 230, 255), (120, 200, 245)]))
    for k in range(10):
        ball((QX - 1 + random.uniform(-6, 6), random.uniform(6, 10), QZ + random.uniform(-4, 4)), random.uniform(0.7, 1.4), (200, 235, 255))


group_parts("splash", splash)
GROUPS["splash"] = {"type": "scale", "base": [QX - 1, 0.0, QZ], "track": [[0, 0], [T_SPLASH - 0.12, 0], [T_SPLASH - 0.04, 0.6], [T_SPLASH + 0.12, 1.15], [T_SPLASH + 0.5, 0.9], [T_SO, 0.0]]}

# ------------------------------------------------------------------ the sneeze tree (birds fall out of the sky)
TX, TZ = TREE
plain_tree(TX, TZ, 1.0)
BIRD_SPOTS = [(-2.4, 9.4, 1.6), (-1.0, 10.6, 2.4), (0.6, 10.9, 2.3), (2.2, 9.6, 1.8), (-3.0, 8.0, 0.8), (3.0, 8.2, 1.0), (0.0, 11.6, 1.0), (1.4, 8.4, 2.9)]
for k, (dx, y, dz) in enumerate(BIRD_SPOTS):
    gid = f"bird{k}"
    c = [(250, 250, 250), (90, 140, 230), (240, 200, 60), (230, 90, 80)][k % 4]
    group_parts(gid, lambda dx=dx, y=y, dz=dz, c=c: place(bird_parts(c), TX + dx, y - 0.5, TZ + dz, 180 + random.uniform(-30, 30)))
    tf = T_BIRDS + 0.05 * k
    land = -(y - 0.5) + 0.12
    smooth(gid, [(0, (0, 0, 0)), (tf, (0, 0, 0)), (tf + 0.18, (dx * 0.3, 0.8, 1.0)), (tf + 0.62, (dx * 0.9, land, 2.6 + dz * 0.3)), (tf + 0.7, (dx * 0.9, land + 0.3, 2.6 + dz * 0.3)),
                (tf + 0.78, (dx * 0.9, land, 2.6 + dz * 0.3))])

# ================================================================== the SKY above the school (birds, a plane)
for i, (cx, cy, cz, s) in enumerate(((-10, 48, -30, 1.1), (45, 52, -36, 1.3), (-20, 66, 10, 1.0), (55, 70, 4, 1.2), (5, 84, -48, 1.4), (50, 92, -30, 1.1), (-25, 95, -10, 1.0))):
    cloud(cx, cy, cz, s)
FLOCK = (LOT[0] + 2.0, 46.0, LOT[1] + 4.0)


def flock():
    rng = random.Random(9)
    for k in range(14):
        place(bird_parts([(250, 250, 250), (220, 225, 235)][k % 2]), FLOCK[0] - 10 + rng.uniform(-4, 22), FLOCK[1] + rng.uniform(-3, 6), FLOCK[2] + rng.uniform(-4, 8), 90)


group_parts("flock", flock)
smooth("flock", [(0, None), (T_PAST - 0.001, None), (T_PAST, (0, 0, 0)), (T_PAST2, (-6, 0, 0)), (T_PAST2 + 0.001, None)], jitter=[T_PAST, T_PAST2, 0.12])
bus_group("bus_sky1", LOT[0], 40.0, LOT[1], -90)
smooth("bus_sky1", [(0, None), (T_PAST - 0.001, None), (T_PAST, (0, 0, 0)), (T_PAST2, (0, 14, 0)), (T_PAST2 + 0.001, None)], jitter=[T_PAST, T_PAST2, 0.08])
PLANE = (LOT[0] + 20.0, 84.0, LOT[1] - 26.0)
group_parts("plane", lambda: (place(plane_parts(), PLANE[0], PLANE[1], PLANE[2], 90),
                              sign((PLANE[0] + 2.5, PLANE[1] + 0.6, PLANE[2] + 2.56), (8, 1.0, 0.06), "TOWN AIR", (40, 90, 200), (248, 248, 250), yaw=180)))
PLANE_DX = -8.0
smooth("plane", [(0, None), (T_PAST2 - 0.001, None), (T_PAST2, (0, 0, 0)), (T_THEN2, (PLANE_DX, 0, 0)), (T_THEN2 + 0.001, None)])
bus_group("bus_sky2", LOT[0], 78.0, LOT[1], -90)
smooth("bus_sky2", [(0, None), (T_PAST2 - 0.001, None), (T_PAST2, (0, 0, 0)), (T_THEN2, (0, 9, 0)), (T_THEN2 + 0.001, None)], jitter=[T_PAST2, T_THEN2, 0.06])

# ================================================================== the bus interior set on Earth (also the launch scenes)
IX, IZ = INT
block((IX, -0.5, IZ), (160, 1, 160), (96, 165, 72), "Grass")
block((IX, 0.045, IZ), (14, 0.09, 160), (70, 70, 75), "Asphalt")
for hz in (-30, -6, 18, 42):
    nice_house(IX - 26, random.choice([(250, 220, 200), (200, 220, 250), (240, 190, 200)]), random.choice([(120, 60, 50), (60, 70, 120)]), z=hz, w=14)
    plain_tree(IX + 20, hz + 6, 1.0)
for i in range(8):
    cloud(IX + random.uniform(-80, 80), random.uniform(60, 90), IZ + random.uniform(-80, 80), 1.2)
bus(IX, ROAD, IZ, 0, rule=True)

# ================================================================== the MOON (the bus there is a set too)
MX, MZ = MOON
block((MX, -0.5, MZ), (320, 1, 320), (175, 175, 182), "Slate")
rng = random.Random(77)
for k in range(46):
    cx, cz = MX + rng.uniform(-120, 120), MZ + rng.uniform(-140, 60)
    if abs(cz - MZ) < 9 and abs(cx - MX) < 16:
        continue
    r = rng.uniform(2.0, 9.0)
    vcyl(cx, 0, cz, 0.18, r * 2.3, (195, 195, 200), "Slate")
    vcyl(cx, 0, cz, 0.24, r * 1.8, (135, 135, 142), "Slate")
for k in range(30):
    cx, cz = MX + rng.uniform(-90, 90), MZ + rng.uniform(-110, 40)
    if abs(cz - MZ) < 8 and abs(cx - MX) < 15:
        continue
    ball((cx, 0.3, cz), rng.uniform(0.8, 2.6), (150, 150, 158), "Slate")
ball((MX + 70, 95, MZ - 260), 70, (60, 120, 225))
for (dx, dy, dz, d) in ((-14, 10, 30, 26), (18, -8, 28, 22), (4, 22, 26, 18)):
    ball((MX + 70 + dx, 95 + dy, MZ - 260 + dz), d, (90, 175, 90))
ball((MX + 64, 116, MZ - 240), 20, (250, 250, 255))
# alien ticket booth
BX_, BZ_ = MX + 15.0, MZ - 9.0
block((BX_, 2.6, BZ_), (4.4, 5.2, 3.4), (200, 200, 215), "Metal")
block((BX_, 3.4, BZ_ + 1.72), (3.0, 1.6, 0.06), (140, 255, 170), "Glass")
block((BX_, 5.4, BZ_), (5.2, 0.4, 4.2), (120, 220, 120), "Neon")
sign((BX_, 7.0, BZ_ + 0.2), (7.4, 1.4, 0.3), "MOON PARKING", (20, 30, 20), (140, 255, 170), yaw=180)
for k in range(3):
    ball((MX - 30 + k * 3, 1.0, MZ - 30), 1.6, (140, 255, 170), "Neon")
bus(MX, 0.0, MZ, -90)

# ================================================================== AUSTRALIA (outback school)
AX, AZ = OZ
block((AX, -0.5, AZ), (320, 1, 320), (205, 115, 60), "Sand")
block((AX, 0.03, AZ - 2), (300, 0.06, 8), (225, 160, 100), "Sand")
ball((AX - 20, -8, AZ - 170), 90, (190, 80, 45), "Slate")
block((AX - 20, 10, AZ - 165), (120, 26, 50), (185, 78, 44), "Slate")
for k in range(5):
    ball((AX - 70 + k * 25, 20, AZ - 160), 34, (195, 85, 50), "Slate")
rng = random.Random(31)
for k in range(26):
    x, z = AX + rng.uniform(-90, 90), AZ + rng.uniform(-70, -10) if k % 2 else AZ + rng.uniform(14, 60)
    if abs(z - AZ) < 10:
        continue
    if k % 3 == 0:
        vcyl(x, 0, z, 7.0, 0.8, (235, 230, 215), "Wood")
        for j in range(4):
            ball((x + rng.uniform(-2, 2), 7.5 + rng.uniform(-0.5, 1.5), z + rng.uniform(-2, 2)), rng.uniform(2.8, 4.0), (120, 150, 80), "Grass")
    else:
        ball((x, 0.5, z), rng.uniform(1.2, 2.2), (190, 170, 80), "Grass")
SCH = (AX + 34.0, AZ - 16.0)
block((SCH[0], 4.0, SCH[1]), (18, 8, 10), (240, 230, 200), "SmoothPlastic")
block((SCH[0], 8.3, SCH[1]), (19, 0.6, 11), (180, 70, 50), "SmoothPlastic")
block((SCH[0], 2.4, SCH[1] + 5.05), (3.0, 4.8, 0.12), (110, 70, 45), "SmoothPlastic")
sign((SCH[0], 10.2, SCH[1] + 4.0), (14, 2.2, 0.3), "OUTBACK SCHOOL", (255, 255, 255), (40, 120, 60), yaw=180)
bus(AX - 20.0, 0.0, AZ - 13.0, -90)

ROOS = [(-9.0, 3.5), (-3.5, -2.0), (2.0, 3.5), (7.5, -2.0)]
HOP_T0 = T_NOW - 0.1


def hop_track(t0, t1, dx_total, period=0.5, h=1.6, phase=0.0):
    keys = [(0, None), (t0 - 0.001, None)]
    n = int((t1 - t0) / 0.05) + 1
    for i in range(n + 1):
        t = t0 + i * 0.05
        u = ((t - t0) / period + phase) % 1.0
        keys.append((t, (dx_total * (t - t0) / (t1 - t0), h * 4 * u * (1 - u), 0)))
    return keys


ROO_KEYS = {}
for k, (rx, rz) in enumerate(ROOS):
    gid = f"roo{k}"
    group_parts(gid, lambda rx=rx, rz=rz: place(kangaroo_parts(), AX + rx, 0.0, AZ + rz, -90))
    keys = hop_track(HOP_T0, 40.0, 12.0 * (40.0 - HOP_T0) / 2.0, phase=k * 0.27)
    ROO_KEYS[gid] = keys
    smooth(gid, keys)
_j.dump({g: [[t, o] for t, o in ks if o is not None] for g, ks in ROO_KEYS.items()}, open(os.path.join(HERE, "roo_keys.json"), "w"))

# ================================================================== bubbles + fx
# inside the Earth bus (cameras look +Z from the front, so the text faces -Z)
bubble("b_pizza", IX + 1.2, 5.75, -2.6, "PIZZA!", T_PIZZA, T_PARKS, wd=2.6, tail=-1, yaw=0, h=1.3)
bubble("b_pool", IX - 1.2, 5.75, -2.6, "POOL!", T_POOLW, T_SPLASH, wd=2.4, tail=1, yaw=0, h=1.3)
bubble("b_space", IX - 1.2, 6.1, 3.0, "SPACE!!!", T_SPACE, T_THEBUS, wd=2.2, tail=-1, yaw=0, h=1.3)
bubble("b_oz", IX - 1.2, 6.1, 3.0, "AUSTRALIA!", T_OZ, T_NOW, wd=2.4, tail=-1, yaw=0, h=1.3)
# inside the moon bus (bus faces +X; the driver shot looks -X, so the text faces +X)
bubble("b_home", MX + 9.8, 7.7, MZ + 0.1, "HOOOOME!!!", T_HOME, T_BOOM, wd=3.0, tail=1, yaw=-90, h=1.4)
bubble("b_tix", MX + 4.4, 4.9, MZ + 5.0, "TICKETS?", T_IT, T_WE, wd=3.0, tail=-1, yaw=0, h=1.3)
bubble("b_achoo", TX + 1.5, 6.4, 3.8, "ACHOO!", T_WHEN + 0.25, T_BIRDS + 0.6, wd=2.8, tail=-1)
poof("p_oz", IX, 1.7, 4.6, T_OZ + 0.1, 1.2, 0.5)

save(__file__)
