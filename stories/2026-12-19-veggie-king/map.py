import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1921)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_ALIVE, T_HUNT, T_MY, T_IT, T_GMA, T_ATTIC, T_AND, T_ME, T_SO, T_THREE, T_THEN, T_SHAKING, T_NAH = \
    w(11), w(13), w(16), w(24), w(35), w(48), w(49), w(63), w(71), w(84), w(89), w(95), w(96)
T_AND2, T_MOVED, T_OUT, T_SPROUT, T_FIFTY, T_FINISH, T_WE, T_SO2, T_BLENDER, T_ONE, T_THE, T_HUGE, T_THE2, T_FINISHED, T_THEN2, T_I, T_AND3, T_BLINKED = \
    w(108), w(112), w(113), w(116), w(117), w(123), w(126), w(142), w(151), w(152), w(155), w(160), w(162), w(165), w(166), w(172), w(180), w(184)
OX, OY, OZ = ROOM
BX, BY, BZ = BED
FZ = HZ + 7.0
ORANGE, LEAF, PEA = (245, 130, 30), (70, 160, 50), (110, 190, 60)
WHITE, BLACK = (250, 250, 250), (20, 20, 25)


def norm(p):
    return [(q[0], q[1], q[2], q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


def eyes(x, y, z, s=1.0, angry=True, glow=False, gap=0.42):
    """two eyes facing +Z, centred at (x, y, z)"""
    for sx in (-1, 1):
        ex = x + sx * gap * s
        if glow:
            ball((ex, y, z), 0.42 * s, (255, 235, 90), "Neon")
            continue
        ball((ex, y, z), 0.46 * s, WHITE)
        ball((ex - sx * 0.03 * s, y - 0.02 * s, z + 0.17 * s), 0.22 * s, BLACK)
        if angry:
            block((ex, y + 0.33 * s, z + 0.12 * s), (0.5 * s, 0.11 * s, 0.08 * s), BLACK, "SmoothPlastic", (0, 0, -sx * 22))


def carrot(x, y, z, s=1.0, alive=True, lying=False):
    if lying:   # lying along X (a cut carrot on a plate / in the pot)
        for k, (d, L) in enumerate(((0.7, 0.8), (0.55, 0.7), (0.38, 0.6))):
            part("Cylinder", (x + (k * 0.7 - 0.7) * s, y + 0.3 * s, z), (L * s, d * s, d * s), ORANGE)
        seg((x - 1.1 * s, y + 0.3 * s, z), (x - 1.6 * s, y + 0.6 * s, z), 0.15 * s, LEAF)
        return
    for k, (d, h) in enumerate(((0.32, 0.6), (0.55, 0.7), (0.78, 0.8))):
        vcyl(x, y + k * 0.62 * s, z, h * s, d * s, ORANGE)
    for a in (-25, 0, 25):
        seg((x, y + 2.0 * s, z), (x + 0.5 * s * math.sin(math.radians(a)), y + 2.8 * s, z), 0.16 * s, LEAF)
    if alive:
        eyes(x, y + 1.55 * s, z + 0.33 * s, 0.6 * s, gap=0.36)


def pea(x, y, z, d, alive=True, look=(0, 1)):
    ball((x, y + d / 2, z), d, PEA)
    if alive:
        eyes(x + look[0] * d * 0.3, y + d * 0.62, z + look[1] * d * 0.3, d * 0.42)


def broccoli(x, y, z, s=1.0, alive=True):
    vcyl(x, y, z, 1.2 * s, 0.7 * s, (150, 200, 110))
    for dx, dy, dz, d in ((0, 1.6, 0, 1.4), (-0.6, 1.4, 0.2, 1.0), (0.6, 1.4, 0.2, 1.0), (0, 1.3, -0.5, 1.0), (-0.35, 2.05, 0.1, 0.9), (0.35, 2.05, 0.1, 0.9)):
        ball((x + dx * s, y + dy * s, z + dz * s), d * s, (40, 120, 45) if d > 1.2 else (55, 140, 55))
    if alive:
        eyes(x, y + 1.55 * s, z + 0.75 * s, 0.7 * s, glow=False)


def plate(x, z, d=2.2):
    part("Cylinder", (x, TOP + 0.06, z), (0.08, d, d), WHITE, "SmoothPlastic", (0, 0, 90))
    part("Cylinder", (x, TOP + 0.1, z), (0.04, d * 0.7, d * 0.7), (235, 235, 240), "SmoothPlastic", (0, 0, 90))


def corn(x, z, h):
    vcyl(x, 0, z, h, 0.32, (110, 160, 60))
    seg((x, h * 0.45, z), (x + 0.9, h * 0.62, z + 0.3), 0.18, (90, 150, 50))
    ball((x - 0.25, h * 0.72, z + 0.1), 0.42, (245, 210, 70))


# ================================================================== ground, street, sidewalks
ground(GRASS, patches=0)
road(-90, 0, 120, 0, w=12)
for k in range(-9, 12):
    block((k * 10.0, 0.13, 0.0), (4.0, 0.02, 0.3), (250, 210, 60))
sidewalk(-90, -8.5, 120, -8.5, w=5)
sidewalk(-90, 8.5, 120, 8.5, w=5)
for lx in (-66, -18, 16, 48):
    lamp(lx, 11.6, 9)
for tx in range(-88, 120, 14):
    plain_tree(tx + random.uniform(-3, 3), 30 + random.uniform(0, 8), 1.2)
sky_clouds(22)

# ================================================================== houses
nice_house(GMA_X, (245, 225, 200), (150, 90, 60), z=HZ)
yard(GMA_X)
# grandma's attic dormer (open window, the 1985 broccoli peeks out)
dx, dy, dz = GMA_X - 2.0, 12.6, -18.2
block((dx, dy, dz - 0.6), (6.0, 4.8, 3.0), (245, 225, 200))
block((dx, dy + 2.6, dz - 0.6), (6.8, 0.4, 3.6), (150, 90, 60))
block((dx, dy - 0.1, dz + 0.92), (4.4, 3.6, 0.04), (25, 20, 20))
block((dx, dy - 0.1, dz + 0.9), (5.0, 4.1, 0.02), (250, 250, 250))
group_parts("attic_broc", broccoli, dx, dy - 1.9, dz + 0.6, 1.25)
GROUPS["attic_broc"] = {"type": "wag", "base": [dx, dy - 1.9, dz + 0.6], "axis": "z", "amp": 9, "freq": 2.4,
                        "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]], "on": [T_ATTIC - 0.3, T_AND + 0.2]}

nice_house(JAY_X, (205, 230, 245), (60, 110, 170), z=HZ)
yard(JAY_X)
nice_house(DALE_X, (230, 240, 215), (100, 140, 80), z=HZ)
yard(DALE_X)

# ================================================================== the cornfield (x 56..112, z -60..-12)
def field():
    rnd = random.Random(7)
    for ix in range(19):
        for iz in range(15):
            x = 56 + ix * 3.0 + rnd.uniform(-0.5, 0.5)
            z = -58 + iz * 3.2 + rnd.uniform(-0.5, 0.5)
            if math.hypot(x - KING[0], z - KING[2]) < 13.5:
                continue   # the Sprout King's hole (corn grows around it)
            corn(x, z, 6.5 + rnd.uniform(-0.8, 0.8))
group_parts("corn", field)
GROUPS["corn"] = {"type": "wag", "base": [84.0, 0.0, -35.0], "axis": "x", "amp": 2.2, "freq": 6.0,
                  "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]], "on": [T_MOVED - 0.5, T_SPROUT + 0.3]}
block((84, 0.06, -35), (58, 0.08, 50), (120, 90, 55), "Grass")
# glowing eyes deep in the corn (the mystery shot)
group_parts("field_eyes", eyes, KING[0], 3.8, -16.6, 2.2, False, True)
shown("field_eyes", T_AND, T_ME)
# fence + sign in front of the field
for k in range(14):
    block((57 + k * 4.0, 1.1, -10.6), (0.3, 2.2, 0.3), (140, 100, 60), "Wood")
block((83, 1.7, -10.6), (54, 0.25, 0.15), (140, 100, 60), "Wood")
sign((70, 2.6, -10.3), (6.0, 1.7, 0.2), "KEEP OUT", (180, 30, 30), (250, 240, 220), yaw=180)


# ================================================================== the Sprout King
def king():
    x, y, z = KING
    ball((x, y, z), 30, (120, 180, 70))
    rnd = random.Random(3)
    for k in range(11):
        a = k * 2 * math.pi / 11
        ball((x + 11 * math.cos(a), y + 9 * math.sin(a) * 0.9, z + 6.5), 12, (95, 160, 55) if k % 2 else (130, 190, 80))
    ball((x, y - 6, z + 9), 14, (100, 165, 60))
    # face
    for sx in (-1, 1):
        ball((x + sx * 4.4, y + 3.2, z + 13.2), 5.2, WHITE)
        ball((x + sx * 4.0, y + 2.9, z + 15.3), 2.6, (200, 20, 20), "Neon")
        ball((x + sx * 4.0, y + 2.9, z + 15.9), 1.2, BLACK)
        block((x + sx * 4.2, y + 6.4, z + 14.2), (5.4, 1.1, 1.0), (30, 50, 20), "SmoothPlastic", (0, 0, -sx * 24))
    block((x, y - 3.6, z + 14.6), (9.0, 2.6, 1.0), (40, 10, 10))
    for k in range(5):
        block((x - 3.6 + k * 1.8, y - 2.6, z + 15.15), (1.1, 0.9, 0.2), WHITE)
    # crown
    crown(x, y + 14.2, z, 1.0)


def crown(x, y, z, s=1.0, tilt=0):
    GOLD = (250, 200, 50)
    part("Cylinder", (x, y, z), (3.2 * s, 13 * s, 13 * s), GOLD, "Metal", (tilt, 0, 90))
    for k in range(8):
        a = k * 2 * math.pi / 8
        block((x + 6.0 * s * math.cos(a), y + 2.6 * s, z + 6.0 * s * math.sin(a)), (1.6 * s, 3.0 * s, 1.6 * s), GOLD, "Metal", (0, -math.degrees(a), 0))
        ball((x + 6.3 * s * math.cos(a), y + 4.4 * s, z + 6.3 * s * math.sin(a)), 1.2 * s, (230, 40, 60), "Neon")


group_parts("king", king)
smooth("king", [(0, None), (T_OUT - 0.001, None), (T_OUT, (0, -44, 0)), (T_FIFTY + 0.2, (0, 0, 0)), (T_ONE - 0.15, (0, 0, 0)), (T_ONE - 0.149, None)], ease="out")
# the copy that gets sucked into the blender (scales down about the tank top)
TX, TZ = WT
group_parts("king_suck", king)
GROUPS["king_suck"] = {"type": "scale", "base": [TX, TANK_Y + 13.0, TZ], "track": [[0, 0], [T_ONE - 0.151, 0], [T_ONE - 0.15, 1.0], [T_ONE + 0.55, 0.02], [T_ONE + 0.56, 0]]}

# ================================================================== the water tower -> blender
for sx in (-1, 1):
    for sz in (-1, 1):
        seg((TX + sx * 6.5, 0, TZ + sz * 6.5), (TX + sx * 5.0, 22, TZ + sz * 5.0), 0.9, (120, 120, 130), "Metal")
block((TX, 11, TZ), (14, 0.5, 0.5), (120, 120, 130), "Metal")
block((TX, 11, TZ), (0.5, 0.5, 14), (120, 120, 130), "Metal")
def tank():
    vcyl(TX, 22, TZ, 12, 15, (90, 150, 210), "Metal")
    part("Cylinder", (TX, 34.6, TZ), (1.2, 16, 16), (70, 120, 180), "Metal", (0, 0, 90))
    sign((TX, 28.4, TZ + 7.55), (8.0, 2.4, 0.2), "WATER", WHITE, (60, 110, 170), yaw=180)
group_parts("tank", tank)
shown("tank", 0, T_BLENDER - 0.35)
def blender():
    vcyl(TX, 22, TZ, 12, 15.5, (40, 40, 48), "Metal")                       # motor base 22..34
    block((TX, 28, TZ + 7.6), (3.4, 1.6, 0.4), (230, 40, 40), "Neon")        # the ON button
    sign((TX, 31.6, TZ + 7.8), (8.0, 1.8, 0.2), "BLENDER", WHITE, (40, 40, 48), yaw=180)
    vcyl(TX, 34, TZ, 13, 14, (200, 230, 255), "Glass")                       # jar 34..47
    vcyl(TX, 47, TZ, 0.8, 14.6, (40, 40, 48), "Metal")                       # lid
group_parts("blender", blender)
shown("blender", T_BLENDER - 0.35, 99)
poof("bl_poof", TX, 30, TZ + 6, T_BLENDER - 0.4, size=3.0, dur=0.6)
group_parts("blade", lambda: [block((TX, 35.0, TZ), (11, 0.4, 1.4), (210, 210, 220), "Metal"), block((TX, 35.4, TZ), (1.4, 0.4, 11), (210, 210, 220), "Metal")])
GROUPS["blade"] = {"type": "wag", "base": [TX, 35.0, TZ], "axis": "y", "amp": 85, "freq": 5.0,
                   "track": [[0, HIDE], [T_BLENDER - 0.36, HIDE], [T_BLENDER - 0.35, [0, 0, 0]], [99, [0, 0, 0]]], "on": [T_ONE - 0.2, T_HUGE]}
# the smoothie fills the jar (hidden inside the motor base until then)
group_parts("fill", lambda: vcyl(TX, 34.2, TZ, 11.5, 13.4, (120, 200, 60)))
smooth("fill", [(0, None), (T_ONE - 0.001, None), (T_ONE, (0, -11.6, 0)), (T_THE - 0.1, (0, 0, 0)), (99, (0, 0, 0))])

# the crown left in the empty field (FINISHED)
group_parts("crown_drop", crown, KING[0] - 3, WY + 0.8, -7.0, 0.45, 14)
shown("crown_drop", T_THE2, 99)

# ================================================================== the pea chase (Main Street sidewalk z 8.5)
P0X, P1X = -12.8, 9.2
group_parts("chase_pea", pea, P0X, WY, 8.6, 1.8, True, (0.8, 0.6))
CH = [(0, None), (T_IT - 0.001, None)]
n = 10
for k in range(n + 1):
    u = k / n
    CH.append((T_IT + u * (T_GMA - T_IT), (u * (P1X - P0X), 0.9 if k % 2 else 0.0, 0)))
CH.append((T_GMA + 0.001, None))
smooth("chase_pea", CH, ease="linear")

# ================================================================== kitchen (ROOM)
block((OX, 0.05, OZ - 1), (22, 0.1, 14), (215, 205, 190), "WoodPlanks")
for k in range(7):
    block((OX - 9 + k * 3, 0.105 + 0.002 * k, OZ - 1), (1.5, 0.01, 14), (200, 190, 175))
block((OX, 5.5, OZ - 7.2), (22, 11, 0.4), (250, 235, 200))
block((OX - 11.2, 5.5, OZ - 1), (0.4, 11, 14), (240, 225, 190))
block((OX + 11.2, 5.5, OZ - 1), (0.4, 11, 14), (240, 225, 190))
block((OX, 11.1, OZ - 1), (22.6, 0.3, 14.4), (250, 250, 250))
# counter + cabinets on the back wall
block((OX + 6.5, 1.6, OZ - 6.1), (8.0, 3.0, 1.8), (120, 170, 160))
block((OX + 6.5, 3.15, OZ - 6.1), (8.2, 0.2, 2.0), (235, 235, 235), "Marble")
for k in range(3):
    block((OX + 3.9 + k * 2.6, 1.6, OZ - 5.18), (2.3, 2.6, 0.06), (135, 185, 175))
    block((OX + 3.9 + k * 2.6, 7.2, OZ - 6.6), (2.3, 2.4, 1.0), (120, 170, 160))
# window (day / night swap)
block((OX - 4.5, 6.0, OZ - 6.98), (5.0, 3.6, 0.04), (250, 250, 250))
group_parts("win_day", lambda: block((OX - 4.5, 6.0, OZ - 6.94), (4.4, 3.0, 0.04), (150, 205, 250), "Neon"))
shown("win_day", 0, T_THEN)
group_parts("win_night", lambda: [block((OX - 4.5, 6.0, OZ - 6.94), (4.4, 3.0, 0.04), (20, 25, 60)), ball((OX - 3.2, 6.8, OZ - 6.9), 0.6, (240, 240, 220), "Neon")])
shown("win_night", T_THEN, T_THEN2)
group_parts("win_day2", lambda: block((OX - 4.5, 6.0, OZ - 6.94), (4.4, 3.0, 0.04), (150, 205, 250), "Neon"))
shown("win_day2", T_THEN2, 99)
block((OX - 4.5, 6.0, OZ - 6.9), (0.15, 3.0, 0.03), (250, 250, 250))
# table + 2 chairs (behind it, facing +Z)
block((OX, TOP - 0.15, OZ - 1.2), (7.0, 0.3, 3.6), (150, 100, 60), "Wood")
for lx in (-3.1, 3.1):
    for lz in (-1.4, 1.4):
        block((OX + lx, (TOP - 0.3) / 2, OZ - 1.2 + lz), (0.3, TOP - 0.3, 0.3), (130, 85, 50), "Wood")
block((OX, TOP + 0.005, OZ - 1.2), (5.6, 0.01, 0.8), (230, 80, 80), "Fabric")
SEAT_Y = 1.55
for cx in (OX - 1.6, OX + 1.6):
    cz = OZ - 4.0
    block((cx, SEAT_Y - 0.1, cz), (2.0, 0.2, 2.0), (200, 160, 110), "Wood")
    block((cx, SEAT_Y + 1.2, cz - 1.0), (2.0, 2.6, 0.2), (200, 160, 110), "Wood")
    for lx in (-0.8, 0.8):
        for lz in (-0.8, 0.8):
            block((cx + lx, (SEAT_Y - 0.2) / 2, cz + lz), (0.2, SEAT_Y - 0.2, 0.2), (170, 130, 90), "Wood")
# hook plate (front right): plain veggies, then they come alive and hop at you
HP = (OX + 1.6, OZ - 0.5)
plate(*HP, d=2.6)
def plain_veg():
    carrot(HP[0] - 0.4, TOP + 0.1, HP[1] - 0.2, 0.45, alive=False, lying=True)
    for k in range(4):
        ball((HP[0] + 0.5 + 0.3 * (k % 2), TOP + 0.3, HP[1] + 0.1 - 0.3 * (k // 2)), 0.4, PEA)
    broccoli(HP[0] + 0.2, TOP + 0.12, HP[1] - 0.6, 0.38, alive=False)
group_parts("veg_plain", plain_veg)
shown("veg_plain", 0, T_ALIVE)
def alive_veg():
    carrot(HP[0] - 0.7, TOP + 0.12, HP[1] + 0.1, 0.42)
    pea(HP[0] + 0.15, TOP + 0.12, HP[1] + 0.35, 0.65)
    broccoli(HP[0] + 0.8, TOP + 0.12, HP[1] - 0.1, 0.42)
group_parts("veg_alive", alive_veg)
HOP = [(0, None), (T_ALIVE - 0.001, None), (T_ALIVE, (0, 0, 0))]
for k in range(1, 7):
    tk = T_ALIVE + 0.17 * k
    HOP.append((tk, (0, 0.55 if k % 2 else 0.0, min(0.7, 0.12 * k))))
HOP += [(T_MY - 0.001, (0, 0, 0.7)), (T_MY, None)]
smooth("veg_alive", HOP, ease="linear")
# dad's plate with the one pea (seat left)
DP = (OX - 1.6, OZ - 1.9)
plate(*DP)
group_parts("dad_pea", pea, DP[0] + 0.3, TOP + 0.12, DP[1] + 0.1, 0.42, False)
shown("dad_pea", T_MY, T_IT)
# Jay's plate of carrots (same seat), later the cake plate
group_parts("jay_carrots", lambda: [carrot(DP[0] - 0.2 + 0.25 * k, TOP + 0.12, DP[1] - 0.3 + 0.3 * k, 0.38, alive=False, lying=True) for k in range(3)])
shown("jay_carrots", T_ME, T_THEN)
# the flower pot (left of the table)
PT = (OX - 6.0, OZ - 3.0)
def pot_base():
    vcyl(PT[0], 0.1, PT[1], 2.6, 2.6, (190, 100, 60))
    vcyl(PT[0], 2.5, PT[1], 0.4, 2.9, (170, 85, 50))
    vcyl(PT[0], 2.4, PT[1], 0.3, 2.3, (90, 60, 40))
    vcyl(PT[0], 2.6, PT[1], 2.4, 0.2, (60, 130, 50))
    for a in range(5):
        ball((PT[0] + 0.7 * math.cos(a * 1.3), 4.8 + 0.4 * math.sin(a), PT[1] + 0.7 * math.sin(a * 1.3)), 0.8, (240, 90, 140))
group_parts("pot", pot_base)
shown("pot", 0, T_THREE)
def pot_full():
    pot_base()
    rnd = random.Random(5)
    for k in range(9):
        a = k * 2 * math.pi / 9
        x, z = PT[0] + 0.75 * math.cos(a), PT[1] + 0.75 * math.sin(a)
        part("Cylinder", (x, 2.95, z), (0.8, 0.45, 0.45), ORANGE, "SmoothPlastic", (rnd.uniform(-30, 30), rnd.uniform(0, 180), 70))
        seg((x, 3.2, z), (x + 0.2, 3.9, z), 0.12, LEAF)
group_parts("pot_full", pot_full)
GROUPS["pot_full"] = {"type": "wag", "base": [PT[0], 0.1, PT[1]], "axis": "x", "amp": 9, "freq": 9.0,
                      "track": [[0, HIDE], [T_THREE - 0.001, HIDE], [T_THREE, [0, 0, 0]], [99, [0, 0, 0]]], "on": [T_SHAKING - 0.35, T_NAH + 0.3]}
# wall calendar "DAY 365"
group_parts("cal", lambda: sign((OX - 9.0, 6.4, OZ - 6.98), (3.0, 2.2, 0.06), "DAY 365", (200, 30, 30), WHITE, yaw=180))
shown("cal", T_THREE, T_THEN2)
# the cake (mom) and Jay's last bite
group_parts("cake", lambda: [vcyl(OX + 1.6, TOP + 0.12, OZ - 1.0, 1.6, 2.6, (250, 240, 230)), vcyl(OX + 1.6, TOP + 1.72, OZ - 1.0, 0.25, 2.7, (240, 120, 160)),
                             ball((OX + 1.6, TOP + 2.2, OZ - 1.0), 0.5, (220, 30, 40))])
shown("cake", T_THEN2, T_I)
CB = (OX - 1.6, OZ - 0.9)   # last bite, on Jay's plate (front left)
plate(*CB, d=2.0)
group_parts("bite", lambda: [block((CB[0], TOP + 0.45, CB[1]), (0.9, 0.7, 0.7), (250, 240, 230)), block((CB[0], TOP + 0.85, CB[1]), (0.92, 0.14, 0.72), (240, 120, 160))])
shown("bite", T_I, 99)
EYE_ON, BL0, BL1 = T_AND3 + 0.25, T_BLINKED + 0.12, T_BLINKED + 0.3
group_parts("bite_eyes", eyes, CB[0], TOP + 0.5, CB[1] + 0.37, 0.42, False, False, 0.42)
smooth("bite_eyes", [(0, None), (EYE_ON - 0.001, None), (EYE_ON, (0, 0, 0)), (BL0, (0, 0, 0)), (BL0 + 0.001, None), (BL1, None), (BL1 + 0.001, (0, 0, 0)), (99, (0, 0, 0))])
group_parts("bite_shut", lambda: [block((CB[0] + sx * 0.18, TOP + 0.5, CB[1] + 0.37), (0.2, 0.04, 0.03), BLACK) for sx in (-1, 1)])
smooth("bite_shut", [(0, None), (BL0, None), (BL0 + 0.001, (0, 0, 0)), (BL1, (0, 0, 0)), (BL1 + 0.001, None)])

# ================================================================== Jay's bedroom (BED)
block((BX, 0.05, BZ - 1), (18, 0.1, 14), (150, 120, 90), "WoodPlanks")
block((BX, 5.5, BZ - 7.2), (18, 11, 0.4), (120, 150, 200))
block((BX - 9.2, 5.5, BZ - 1), (0.4, 11, 14), (110, 140, 190))
block((BX + 9.2, 5.5, BZ - 1), (0.4, 11, 14), (110, 140, 190))
block((BX, 11.1, BZ - 1), (18.6, 0.3, 14.4), (235, 235, 240))
block((BX + 4.5, 6.5, BZ - 6.98), (4.0, 3.0, 0.04), (20, 25, 60))
ball((BX, 10.6, BZ - 1), 1.2, (255, 240, 200), "Neon")
bx, bz = BX - 3.5, BZ - 3.6
block((bx, 0.7, bz), (4.0, 1.2, 6.0), (240, 240, 245))
block((bx, 1.4, bz + 0.6), (3.9, 0.25, 4.6), (240, 160, 60), "Fabric")
block((bx, 2.4, bz - 3.05), (4.4, 4.6, 0.3), (110, 80, 60), "Wood")
block((bx, 1.6, bz - 2.2), (2.6, 0.45, 1.0), WHITE)
group_parts("bed_carrots", lambda: [carrot(bx - 1.2 + (k % 3) * 1.2, 1.55, bz - 1.2 + (k // 3) * 2.0, 0.55) for k in range(6)])
GROUPS["bed_carrots"] = {"type": "wag", "base": [bx, 1.55, bz], "axis": "z", "amp": 4, "freq": 5.0, "track": [[0, HIDE], [T_THEN - 0.001, HIDE], [T_THEN, [0, 0, 0]], [99, [0, 0, 0]]]}
# sneakers with carrots
for sx in (-0.7, 0.7):
    x, z = BX + 3.0 + sx, BZ - 2.2
    block((x, 0.4, z), (1.1, 0.6, 2.2), (240, 60, 60))
    block((x, 0.72, z + 0.3), (1.0, 0.06, 1.5), WHITE)
    block((x, 0.15, z), (1.2, 0.12, 2.3), WHITE)
group_parts("shoe_carrots", lambda: [carrot(BX + 3.0 + sx, 0.65, BZ - 2.6, 0.5) for sx in (-0.7, 0.7)])
GROUPS["shoe_carrots"] = {"type": "wag", "base": [BX + 3.0, 0.65, BZ - 2.6], "axis": "z", "amp": 6, "freq": 6.0, "track": [[0, HIDE], [T_THEN - 0.001, HIDE], [T_THEN, [0, 0, 0]], [99, [0, 0, 0]]]}
save(__file__)
