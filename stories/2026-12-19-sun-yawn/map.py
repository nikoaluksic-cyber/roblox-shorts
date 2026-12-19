import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1919)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_DOWN, T_INST, T_BUS, T_NIGHT, T_GRANDMA, T_AGAIN, T_BUT = w(10), w(11), w(12), w(16), w(17), w(21), w(25)
T_IT, T_SKY, T_CRASH, T_ROLLING, T_MELTED, T_TOAST = w(56), w(61), w(62), w(72), w(80), w(84)
T_DUMPED, T_HEAD, T_SHOT, T_SKY2, T_POP, T_YAWNED, T_OVER = w(97), w(105), w(113), w(118), w(125), w(131), w(132)

SUN_Y, SUN_O = (255, 215, 40), (255, 150, 30)
SX, SY, SZ = SKY_SUN
CX, CY, CZ = SUNC


def norm(p):
    return [(q[0], q[1], q[2], q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


def sun_face(x, y, z, r, sleepy=False):
    """a sun ball of radius r centred at (x, y, z) with its face on +Z and rays in the XY plane"""
    ball((x, y, z), 2 * r, SUN_Y, "Neon")
    for sx in (-1, 1):
        ball((x + sx * 0.34 * r, y + 0.2 * r, z + 0.9 * r), 0.22 * r, (40, 25, 10))
        ball((x + sx * 0.3 * r, y + 0.27 * r, z + 0.95 * r), 0.07 * r, (255, 255, 255))
        ball((x + sx * 0.58 * r, y - 0.12 * r, z + 0.78 * r), 0.2 * r, (255, 140, 120))
    for k in range(5):
        a = math.radians(200 + k * 35)
        block((x + 0.42 * r * math.cos(a), y - 0.05 * r + 0.42 * r * math.sin(a), z + 0.9 * r), (0.16 * r, 0.09 * r, 0.06 * r), (40, 25, 10),
              "SmoothPlastic", (0, 0, math.degrees(a) + 90))
    for k in range(11):
        a = math.radians(-10 + k * 20)
        block((x + 1.28 * r * math.cos(a), y + 1.28 * r * math.sin(a), z), (0.42 * r, 0.16 * r, 0.16 * r), SUN_O, "Neon", (0, 0, math.degrees(a)))


# ================================================================== the sun in the sky (drops below the horizon on every yawn)
group_parts("sun_sky", sun_face, SX, SY, SZ, 20)
DROP = (0, -200, 0)
smooth("sun_sky", [(0, (0, 0, 0)), (T_DOWN, (0, 0, 0)), (T_DOWN + 0.35, DROP), (T_DOWN + 0.351, None),
                   (T_BUS - 0.001, None), (T_BUS, (0, 0, 0)), (T_NIGHT - 0.34, (0, 0, 0)), (T_NIGHT - 0.02, DROP), (T_NIGHT, None),
                   (T_GRANDMA - 0.001, None), (T_GRANDMA, (0, 0, 0)), (T_AGAIN - 0.36, (0, 0, 0)), (T_AGAIN - 0.03, DROP), (T_AGAIN, None),
                   (T_BUT - 0.001, None), (T_BUT, (0, 0, 0)), (T_IT, (0, 0, 0)), (T_IT + 0.001, None),
                   (T_SKY2 + 0.3 - 0.001, None), (T_SKY2 + 0.3, (0, 0, 0)), (T_YAWNED, (0, 0, 0)), (T_YAWNED + 0.4, DROP), (T_YAWNED + 0.401, None)])
# the moon + night windows
NIGHTS = [(T_INST, T_BUS), (T_NIGHT - 0.02, T_GRANDMA), (T_AGAIN - 0.03, T_BUT), (T_OVER - 0.03, 99)]
def moon():
    ball((-70, 115, -400), 24, (235, 235, 220), "Neon")
    for dx, dy, d in ((-4, 3, 5), (5, -4, 4), (2, 6, 3)):
        ball((-70 + dx, 115 + dy, -389), d, (205, 205, 195))
group_parts("moon", moon)
mk = [(0, None)]
for a, b in NIGHTS:
    mk += [(a - 0.001, None), (a, (0, 0, 0)), (b - 0.001, (0, 0, 0)), (b, None)]
smooth("moon", mk)

# the fallen sun (falls into the schoolyard, rolls down Main Street, shoots back up)
FALL0 = (-50.0, 55.0, -10.0)
T_R0 = T_ROLLING - 0.35
T_STOP = T_TOAST + 1.1
SUNK = [(0, None), (T_IT - 0.001, None), (T_IT, FALL0), (T_CRASH, (0, 0, 0)), (T_CRASH + 0.15, (0, 1.4, 0)), (T_CRASH + 0.3, (0, 0, 0)),
        (T_R0, (0, 0, 0)), (T_R0 + 0.6, (0, 0, 22)), (T_MELTED - 0.05, (ICE[0] - CX, 0, 22)), (T_TOAST, (CAR[0] - CX, 0, 22)),
        (T_STOP, (SUN_END_X - CX, 0, 22)), (T_SHOT - 0.001, (SUN_END_X - CX, 0, 22)), (T_SKY2 + 0.3, (SUN_END_X - CX, 170, 22)), (T_SKY2 + 0.301, None)]
f = round(0.6 * 2 * T_STOP) / (2 * T_STOP)
wag("sun_big", lambda: sun_face(CX, CY, CZ, 5.0), (CX, CY, CZ), 0, amp=30, freq=f, axis="z", keys=SUNK)
GROUPS["sun_big"]["on"] = [T_R0, T_STOP]
poof("crash_poof", CX, 0.2, CZ + 3.0, T_CRASH, size=1.3, dur=0.6)
group_parts("crater", lambda: [block((CX + math.cos(a) * 6.0, 0.16, CZ + math.sin(a) * 6.0), (3.4, 0.12, 1.0), (60, 55, 50), "SmoothPlastic",
                                     (0, -math.degrees(a) + 90, 0)) for a in [k * math.pi / 5 for k in range(10)]])
shown("crater", T_CRASH, 99)

# ================================================================== ground, street, sidewalks
ground(GRASS, patches=0)
for i in range(50):
    x, z = random.uniform(-150, 110), random.uniform(18, 70)
    block((x, 0.02 + (i % 5) * 0.004, z), (random.uniform(5, 12), 0.04, random.uniform(5, 12)), random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
road(-150, 0, 120, 0, w=12)
block((-15, 0.06, 8.5), (270, 0.12, 5.0), (75, 75, 80), "Asphalt")
for k in range(-14, 12):
    block((k * 10.0, 0.13, 6.2), (0.25, 0.02, 0.6), (240, 240, 240))
sidewalk(-150, -8.5, 120, -8.5, w=5)
sidewalk(-150, 13.5, 120, 13.5, w=5)
for lx in range(-140, 120, 24):
    lamp(lx, -10.5, 9)
for tx in range(-145, 115, 18):
    plain_tree(tx + random.uniform(-3, 3), 24 + random.uniform(0, 6), 1.2)
    bush(tx + 8, 17.5, 0.8)
sky_clouds(30)

# houses on the north side (fronts at z -17)
for hx, wall, roof in ((-130.0, (250, 230, 200), (180, 90, 70)), (-50.0, (200, 225, 250), (70, 110, 170)), (EARL_X, (240, 245, 210), (90, 150, 90)),
                       (-4.0, (250, 215, 225), (170, 80, 110))):
    nice_house(hx, wall, roof, z=-24.0)
    for side in (-1, 1):
        for k in range(2):
            bush(hx + side * 10.0, -15.2 + k * 2.6, 0.85)
    block((hx, 0.07, -14.0), (3.0, 0.1, 6.0), (200, 195, 190), "Concrete")
for k in range(10):
    plain_tree(-150 + k * 26, -48 - (k % 2) * 6, 1.4)

# ---------------------------------------------------------------- bus at the stop (local +X is the front)
def bus_model(x, z):
    Y, B, G = (250, 200, 40), (35, 35, 40), (150, 205, 240)
    p = [("Block", (0, 3.4, 0), (16.0, 5.2, 5.0), Y), ("Block", (0, 0.95, 0), (16.1, 0.5, 5.1), B), ("Block", (0, 6.1, 0), (16.2, 0.25, 5.2), (250, 250, 250)),
         ("Block", (8.02, 4.4, 0), (0.08, 2.0, 4.2), G, "Glass"), ("Block", (8.1, 2.0, 1.6), (0.1, 0.5, 0.7), (255, 250, 210), "Neon"),
         ("Block", (8.1, 2.0, -1.6), (0.1, 0.5, 0.7), (255, 250, 210), "Neon"), ("Block", (5.6, 2.9, 2.52), (2.0, 4.0, 0.06), (60, 60, 65)),
         ("Block", (5.6, 3.6, 2.56), (1.7, 2.2, 0.04), G, "Glass")]
    for k in range(5):
        p += [("Block", (-6.0 + k * 2.6, 4.5, 2.52), (2.0, 1.6, 0.06), G, "Glass"), ("Block", (-6.0 + k * 2.6, 4.5, -2.52), (2.0, 1.6, 0.06), G, "Glass")]
    for wx in (-5.0, 5.0):
        for wz in (-2.45, 2.45):
            p.append(("Cylinder", (wx, 0.95, wz), (0.6, 1.9, 1.9), B, "SmoothPlastic", (0, 90, 0)))
    place(norm(p), x, 0, z, 0)
    sign((x - 1.0, 2.3, z + 2.56), (8.0, 0.9, 0.06), "TOWN BUS", B, Y, yaw=180)


bus_model(*BUS)
block((BUS[0] - 2, 4.0, -10.6), (0.25, 7.6, 0.25), (60, 60, 65), "Metal")
sign((BUS[0] - 2, 7.6, -10.45), (2.4, 1.0, 0.1), "BUS", (255, 255, 255), (40, 110, 200), yaw=180)
block((BUS[0] - 7, 1.4, -10.0), (5.0, 0.3, 1.2), (150, 95, 55), "Wood")
block((BUS[0] - 7, 2.3, -10.6), (5.0, 1.6, 0.25), (150, 95, 55), "Wood")

# ---------------------------------------------------------------- bingo park
BX_, BZ_ = BINGO
block((BX_, 0.06, BZ_), (22, 0.1, 16), (110, 180, 85), "Grass")
block((BX_, 2.3, BZ_), (6.0, 0.24, 3.0), (250, 250, 250))
for lx in (-2.7, 2.7):
    for lz in (-1.3, 1.3):
        block((BX_ + lx, 1.1, BZ_ + lz), (0.25, 2.2, 0.25), (120, 120, 125), "Metal")
for k in range(3):
    block((BX_ - 1.6 + k * 1.6, 2.44, BZ_ - 0.4), (1.1, 0.04, 1.1), (255, 250, 220))
    for a in range(3):
        block((BX_ - 1.6 + k * 1.6 - 0.3 + a * 0.3, 2.47, BZ_ - 0.4), (0.12, 0.02, 0.12), (220, 50, 60))
def chair(x, z, yaw):
    place(norm([("Block", (0, 1.7, 0), (1.6, 0.2, 1.6), (240, 120, 70)), ("Block", (0, 2.8, 0.75), (1.6, 2.0, 0.2), (240, 120, 70))]
               + [("Block", (lx, 0.8, lz), (0.15, 1.6, 0.15), (90, 90, 95)) for lx in (-0.65, 0.65) for lz in (-0.65, 0.65)]), x, 0, z, yaw)
chair(BX_ - 1.0, BZ_ - 2.6, 180)        # grandma (north side, faces +Z)
chair(BX_ + 4.2, BZ_ - 0.2, 90)         # Earl (east end, faces -X)
sign((BX_, 6.4, BZ_ - 6.0), (7.0, 1.6, 0.2), "BINGO NIGHT", (255, 255, 255), (200, 50, 120), yaw=180)
for sx in (-1, 1):
    block((BX_ + sx * 3.85, 3.0, BZ_ - 6.1), (0.3, 6.0, 0.3), (90, 90, 95), "Metal")

# ---------------------------------------------------------------- ice cream shop (melts when the sun rolls past)
IX, IZ = ICE
def shop():
    block((IX, 3.5, IZ), (10, 7, 8), (250, 225, 235))
    block((IX, 7.2, IZ), (10.6, 0.5, 8.6), (240, 130, 170))
    for k in range(5):
        block((IX - 4 + k * 2, 6.2, IZ + 4.3), (1.9, 1.0, 0.6), [(240, 130, 170), (250, 250, 250)][k % 2], "SmoothPlastic", (20, 0, 0))
    block((IX - 2.2, 3.0, IZ + 4.06), (3.6, 3.0, 0.1), (160, 210, 240), "Glass")
    block((IX + 2.6, 2.6, IZ + 4.06), (2.2, 4.6, 0.1), (150, 95, 60))
    sign((IX, 8.6, IZ + 3.0), (7.0, 1.4, 0.2), "SCOOPS", (255, 255, 255), (240, 110, 160), yaw=180)
    block((IX + 3.5, 8.6, IZ - 1.0), (1.4, 2.4, 1.4), (230, 180, 110), "SmoothPlastic", (180, 0, 0))
    ball((IX + 3.5, 10.4, IZ - 1.0), 2.4, (250, 190, 210))
    ball((IX + 3.5, 11.6, IZ - 1.0), 0.6, (220, 40, 50))
group_parts("shop_ok", shop)
shown("shop_ok", 0, T_MELTED - 0.05)
def shop_melt():
    for k in range(9):
        ball((IX - 4.5 + k * 1.1, 1.2 + (k % 3) * 0.5, IZ + random.uniform(-2, 2)), random.uniform(3.0, 4.2), [(250, 225, 235), (240, 150, 185)][k % 2])
    block((IX, 0.2, IZ + 2.0), (14, 0.3, 9), (245, 175, 200))
    for k in range(6):
        ball((IX - 6 + k * 2.4, 0.4, IZ + 5.6 + (k % 2) * 0.8), 1.6, (250, 230, 240))
    block((IX + 3.0, 2.6, IZ + 1.0), (1.2, 2.4, 1.2), (230, 180, 110), "SmoothPlastic", (0, 0, 80))
    sign((IX - 1.0, 3.4, IZ + 3.2), (6.0, 1.3, 0.2), "SCOOPS", (255, 255, 255), (240, 110, 160), yaw=170)
group_parts("shop_melt", shop_melt)
shown("shop_melt", T_MELTED - 0.05, 99)

# ---------------------------------------------------------------- the mayor's car (toasted when the sun rolls past)
def car_model(c, burnt=False):
    x, z = CAR
    k = (40, 38, 36) if burnt else c
    place(norm([("Block", (0, 1.3, 0), (6.6, 1.6, 3.4), k), ("Block", (-0.3, 2.8, 0), (3.6, 1.4, 3.0), k),
                ("Block", (-0.3, 2.8, 0), (3.2, 1.1, 3.06), (60, 60, 60) if burnt else (150, 200, 230), "Glass"),
                ("Block", (3.32, 1.4, 1.0), (0.05, 0.5, 0.7), (255, 250, 200), "Neon"), ("Block", (3.32, 1.4, -1.0), (0.05, 0.5, 0.7), (255, 250, 200), "Neon")]
               + [("Cylinder", (wx, 0.6, wz), (0.6, 1.2, 1.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)) for wx in (-2.2, 2.2) for wz in (-1.75, 1.75)]), x, 0, z, 0)
    if not burnt:
        sign((x - 0.3, 1.5, z + 1.73), (2.6, 0.6, 0.06), "MAYOR 1", (255, 230, 120), (40, 40, 45), yaw=180)
group_parts("car_ok", car_model, (40, 40, 45))
shown("car_ok", 0, T_TOAST)
group_parts("car_toast", car_model, (40, 40, 45), True)
shown("car_toast", T_TOAST, 99)
def smoke():
    for k in range(6):
        ball((CAR[0] - 1.5 + k * 0.6, 4.2 + k * 0.9, CAR[1] + (k % 2) * 0.4), 1.4 + k * 0.3, (90, 90, 95))
group_parts("smoke", smoke)
smooth("smoke", [(0, None), (T_TOAST - 0.001, None), (T_TOAST, (0, 0, 0)), (T_TOAST + 3.0, (0, 3.0, 0)), (T_TOAST + 3.001, None)])
poof("toast_poof", CAR[0], 0.5, CAR[1] + 1.5, T_TOAST, size=0.8, dur=0.5)
poof("melt_poof", IX - 2.0, 0.5, IZ + 6.0, T_MELTED - 0.05, size=0.9, dur=0.5)

# ---------------------------------------------------------------- school + schoolyard
SCX, SCZ = SCHOOL
BRICK, CREAM = (190, 90, 70), (245, 235, 210)
block((SCX, 0.05, -22.5), (32, 0.1, 23), (95, 95, 100), "Asphalt")
block((SCX, 7.0, SCZ), (32, 14, 12), BRICK, "Brick")
block((SCX, 14.3, SCZ), (33, 0.8, 13), CREAM)
block((SCX, 16.0, SCZ), (6, 3, 6), CREAM)
block((SCX, 17.8, SCZ), (7, 0.6, 7), (60, 90, 160))
fz = SCZ + 6.0
sign((SCX, 11.8, fz + 0.06), (10.0, 1.8, 0.1), "TOWN SCHOOL", (255, 255, 255), (40, 90, 170), yaw=180)
for wx in (-12.0, -7.5, 7.5, 12.0):
    for wy in (3.6, 8.2):
        block((SCX + wx, wy, fz + 0.05), (3.0, 2.6, 0.1), (250, 250, 250))
        block((SCX + wx, wy, fz + 0.12), (2.5, 2.1, 0.06), GLASS, "Glass")
block((SCX, 2.6, fz + 0.05), (5.0, 5.2, 0.1), (250, 250, 250))
block((SCX, 2.5, fz + 0.12), (4.4, 4.9, 0.06), (90, 55, 35))
block((SCX, 2.5, fz + 0.17), (0.1, 4.9, 0.04), (60, 35, 20))
vcyl(SCX + 14.0, 0.1, -30.0, 16.0, 0.3, (210, 210, 215), "Metal")
block((SCX + 15.3, 15.0, -30.0), (2.4, 1.5, 0.08), (220, 50, 50))
# fence along the street (gate gap x 41..51)
for fx in [x * 2.0 for x in range(17, 34)]:
    if 40.0 < fx < 52.0:
        continue
    block((fx, 1.6, -11.2), (0.2, 3.0, 0.2), (220, 220, 225), "Metal")
for x0, x1 in ((34.0, 40.6), (51.4, 66.0)):
    block(((x0 + x1) / 2, 2.8, -11.2), (x1 - x0, 0.18, 0.12), (220, 220, 225), "Metal")
    block(((x0 + x1) / 2, 1.2, -11.2), (x1 - x0, 0.18, 0.12), (220, 220, 225), "Metal")
for k in range(6):
    block((58 + (k % 2) * 1.4, 0.12, -16 - k * 1.4), (1.2, 0.02, 1.2), (250, 250, 250))
vcyl(63.5, 0.1, -27.0, 9.0, 0.3, (60, 60, 65), "Metal")
block((63.5, 9.4, -26.2), (3.0, 2.0, 0.15), (250, 250, 250))
part("Cylinder", (63.5, 8.6, -25.4), (0.1, 1.2, 1.2), (240, 120, 40), "SmoothPlastic", (0, 0, 90))

# ---------------------------------------------------------------- rule board (south sidewalk, text faces -Z)
RX, RZ = RULE
for sx in (-1, 1):
    vcyl(RX + sx * 5.4, 0.3, RZ + 0.3, 7.4, 0.4, (90, 90, 100), "Metal")
block((RX, 5.2, RZ), (10.0, 5.0, 0.3), (250, 245, 230))
sign((RX, 6.7, RZ - 0.2), (9.4, 1.3, 0.1), "TOWN RULE:", (200, 40, 45), (250, 245, 230))
sign((RX, 5.2, RZ - 0.2), (9.4, 1.2, 0.1), "NEVER DO A", (40, 40, 50), (250, 245, 230))
sign((RX, 3.7, RZ - 0.2), (9.4, 1.3, 0.1), "MEGA YAWN!", (40, 40, 50), (250, 245, 230))
sign((SUN_END_X - 8, 8.2, -10.0), (6.0, 1.2, 0.2), "MAIN ST", (255, 255, 255), (40, 120, 70), yaw=180)
block((SUN_END_X - 8, 4.0, -10.5), (0.25, 8.0, 0.25), (60, 60, 65), "Metal")

# ---------------------------------------------------------------- Noah's gaming room
OX, OY, OZ = ROOM
block((OX, -0.5, OZ), (18, 1, 18), (90, 70, 120))
block((OX, 0.02, OZ), (10, 0.04, 8), (60, 180, 200))
block((OX, 6, OZ - 7.5), (18, 12, 0.5), (60, 60, 110))
block((OX - 7.5, 6, OZ), (0.5, 12, 18), (70, 70, 125))
block((OX + 7.5, 6, OZ), (0.5, 12, 18), (70, 70, 125))
block((OX, 12.2, OZ), (18, 0.4, 18), (50, 50, 90))
block((OX - 3.5, 6.5, OZ - 7.2), (4.0, 3.0, 0.1), (20, 25, 60), "Glass")
ball((OX - 2.6, 7.3, OZ - 7.1), 0.8, (240, 240, 220), "Neon")
for k, c in enumerate([(240, 80, 120), (80, 200, 240), (250, 210, 60)]):
    block((OX + 1.0 + k * 2.2, 7.5 + (k % 2) * 0.6, OZ - 7.2), (1.6, 2.2, 0.06), c)
block((OX + 3.6, 1.0, OZ - 3.6), (3.0, 2.0, 1.6), (40, 40, 45), "SmoothPlastic", (0, 40, 0))
block((OX + 3.6, 3.6, OZ - 3.6), (4.6, 2.8, 0.3), (25, 25, 30), "SmoothPlastic", (0, 40, 0))
block((OX + 3.48, 3.6, OZ - 3.46), (4.2, 2.4, 0.06), (70, 160, 255), "Neon", (0, 40, 0))
ball((OX - 0.4, 0.8, OZ + 0.5), 2.2, (230, 60, 60))
block((OX - 6.0, 1.0, OZ + 2.0), (2.6, 2.0, 5.0), (240, 240, 250))
block((OX - 6.0, 2.2, OZ + 2.0), (2.6, 0.4, 5.0), (90, 130, 230))
for k in range(4):
    block((OX - 5 + k * 0.9, 0.06, OZ + 4.5), (0.6, 0.04, 0.4), [(240, 200, 60), (90, 200, 120)][k % 2], "SmoothPlastic", (0, k * 30, 0))

# water from Lola's bucket onto Noah's head
NOAH_P = (38.0, 0.1, -20.0)
def water():
    for k in range(7):
        block((NOAH_P[0] + 0.6 + random.uniform(-0.5, 0.5), 5.2 + k * 0.35, NOAH_P[2] + random.uniform(-0.4, 0.4)), (0.4, 0.5, 0.4), (90, 180, 255), "Glass")
group_parts("water", water)
smooth("water", [(0, None), (T_DUMPED + 0.15, None), (T_DUMPED + 0.151, (0.8, 0.6, 0)), (T_HEAD + 0.05, (0, -1.6, 0)), (T_HEAD + 0.2, (0, -3.5, 0)), (T_HEAD + 0.201, None)])
def splash():
    for k in range(10):
        a = k * math.pi / 5
        ball((NOAH_P[0] + math.cos(a) * 1.1, 3.9 + (k % 3) * 0.25, NOAH_P[2] + math.sin(a) * 1.1), 0.45, (120, 200, 255), "Glass")
pop("splash", splash, (NOAH_P[0], 3.9, NOAH_P[2]), T_HEAD, T_HEAD + 0.5)
bubble("quiz", SCHOOL[0] + 10.0, 7.4, -28.6, "POP QUIZ!", T_POP - 0.2, T_YAWNED - 0.6, wd=5.4, tail=-1)

save(__file__)
