import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1225)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_HOOK = 1.25
T_ALIVE, T_BUT, T_GPA, T_MAYORS, T_MAYOR, T_MINE, T_HES, T_THEN, T_SUNNY, T_CHUNK, T_FOREVER, T_TRY1, T_HE, T_HEAD, T_TRY2, T_HE2, T_SANK, T_TRY3, T_IT, T_FIRST = \
    w(8), w(9), w(15), w(20), w(25), w(27), w(30), w(36), w(41), w(46), w(50), w(51), w(55), w(60), w(62), w(70), w(71), w(72), w(79), w(81)
T_MORNING, T_CHUNK2, T_DRIP, T_THEN2, T_SNOW, T_I, T_STUFF, T_TOUCH, T_CHUNK3, T_BOOTS, T_JULY, T_BUT2, T_RED, T_CHERRY = \
    w(82), w(87), w(89), w(90), w(97), w(102), w(108), w(113), w(116), w(121), w(122), w(128), w(132), w(138)
WHITE, BLACK = (250, 250, 250), (20, 20, 25)
SNOWC = (245, 248, 255)
ORANGE, BROWN = (250, 140, 40), (110, 75, 45)


def snowman_parts(s=1.0, body=SNOWC, scarf=(220, 40, 45), hat=None, cherry=False, shades=False, eyes=True):
    """local +Z is the front, base at y 0"""
    p = [("Ball", (0, 1.15, 0), (2.5, 2.3, 2.5), body), ("Ball", (0, 2.85, 0), (1.9, 1.8, 1.9), body), ("Ball", (0, 4.2, 0), (1.45, 1.4, 1.45), body),
         ("Cylinder", (0, 3.6, 0), (0.35, 1.6, 1.6), scarf, (0, 0, 90)), ("Block", (0.45, 3.1, 0.75), (0.35, 0.9, 0.15), scarf, (0, 0, 10)),
         ("Block", (0, 4.12, 0.95), (0.18, 0.18, 0.7), ORANGE)]
    if eyes:
        p += [("Ball", (-0.28, 4.42, 0.62), (0.2, 0.22, 0.12), BLACK), ("Ball", (0.28, 4.42, 0.62), (0.2, 0.22, 0.12), BLACK)]
    for k in range(5):
        a = (k - 2) * 0.28
        p.append(("Ball", (math.sin(a) * 0.45, 3.85 - abs(k - 2) * -0.06 + (0.06 if k in (0, 4) else 0), 0.62 + 0.05 * math.cos(a)), (0.1, 0.1, 0.1), BLACK))
    for k in range(3):
        p.append(("Ball", (0, 2.4 + k * 0.45, 0.93), (0.16, 0.16, 0.1), BLACK))
    for sx in (-1, 1):
        p.append(("Block", (sx * 1.45, 3.15, 0), (1.3, 0.12, 0.12), BROWN, (0, 0, sx * 25)))
        p.append(("Block", (sx * 2.0, 3.55, 0), (0.45, 0.08, 0.08), BROWN, (0, 0, sx * 70)))
    if hat:
        p += [("Cylinder", (0, 4.95, 0), (0.12, 1.8, 1.8), hat, (0, 0, 90)), ("Cylinder", (0, 5.5, 0), (1.0, 1.15, 1.15), hat, (0, 0, 90))]
    if cherry:
        p += [("Ball", (0, 5.1, 0), (0.6, 0.6, 0.6), (200, 20, 40)), ("Block", (0.1, 5.55, 0), (0.06, 0.45, 0.06), (60, 120, 40), (0, 0, 20))]
    if shades:
        p += [("Block", (0, 4.42, 0.7), (1.0, 0.25, 0.08), BLACK)]
    out = []
    for q in p:
        out.append((q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)))
    return out


def cone_parts(c, s=1.0):
    return [("Block", (0, 0.55 * s, 0), (0.9 * s, 1.1 * s, 0.9 * s), (225, 175, 105), "SmoothPlastic", (0, 45, 0)),
            ("Ball", (0, 1.35 * s, 0), (1.25 * s, 1.0 * s, 1.25 * s), c, "SmoothPlastic", (0, 0, 0))]


CONEC = [(240, 60, 80), (80, 160, 240), (250, 220, 60), (120, 220, 100), (240, 120, 200)]


def snowman(gid, x, y, z, yaw, s=0.8, **kw):
    group_parts(gid, lambda: place(snowman_parts(s, **kw), x, y, z, yaw))


def truck(x, z, yaw=0):
    """ice cream truck; local +X is the front"""
    W, PK, DK = (250, 250, 250), (120, 190, 250), (60, 60, 70)
    p = [("Block", (-0.6, 2.9, 0), (6.4, 4.2, 3.6), W), ("Block", (3.4, 2.1, 0), (1.8, 2.8, 3.4), W), ("Block", (4.33, 2.8, 0), (0.06, 1.2, 2.8), (150, 200, 235)),
         ("Block", (-0.6, 1.0, 0), (6.5, 0.5, 3.65), PK), ("Block", (-0.6, 5.07, 0), (6.5, 0.14, 3.7), PK),
         ("Block", (-0.2, 3.2, 1.83), (2.6, 1.5, 0.06), DK), ("Block", (-0.2, 2.3, 2.1), (2.8, 0.2, 0.6), PK),
         ("Block", (-1.6, 6.2, 0), (1.3, 1.3, 1.3), (230, 180, 110), (45, 0, 0)), ("Ball", (-1.6, 7.3, 0), (1.9, 1.7, 1.9), PK), ("Ball", (-1.6, 8.2, 0), (0.5, 0.5, 0.5), (220, 40, 50))]
    for wx in (-2.6, 2.6):
        for wz in (-1.75, 1.75):
            p.append(("Cylinder", (wx, 0.75, wz), (0.6, 1.5, 1.5), (30, 30, 32), (0, 90, 0)))
    place([(q[0], q[1], q[2], q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p], x, 0, z, yaw)
    sign((x - 0.6, 4.35, z + 1.9), (3.8, 0.7, 0.06), "SNOW CONES", (40, 110, 200), (255, 255, 255), yaw=180)
    for k, c in enumerate(CONEC[:4]):
        place(cone_parts(c, 0.5), x - 1.4 + k * 0.6, 2.4, z + 2.15, 0)


# ================================================================== the snowy yard (YARD)
ground(color=(235, 240, 248))
road(-80, 15, 80, 15, w=12)
sidewalk(-80, 7.0, 80, 7.0, w=4)
nice_house(0.0, (200, 170, 220), (90, 70, 120))
nice_house(-36.0, (180, 210, 170), (80, 110, 80))
nice_house(36.0, (240, 210, 170), (150, 90, 60))
for x, z in ((14.0, -3.0), (-30.0, -2.0), (30.0, 2.0)):
    plain_tree(x, z)
for k in range(30):
    x, z = random.uniform(-60, 60), random.uniform(-30, 6)
    if abs(x) < 12 and z > -10:
        continue
    ball((x, 0.1, z), random.uniform(1.0, 2.4), WHITE)
# grandpa's driveway (left) + his shoveling snowman
block((-27.0, 0.08, -2.0), (6.0, 0.06, 18.0), (90, 90, 95))
group_parts("gpa_sm", lambda: [place(snowman_parts(0.95), -24.0, 0.1, -1.0, 20), seg((-23.0, 2.6, 0.2), (-24.6, 0.4, 2.2), 0.16, BROWN),
                                block((-24.8, 0.3, 2.4), (1.2, 0.1, 0.9), (60, 60, 70), "Metal", (30, 20, 0))])
GROUPS["gpa_sm"] = {"type": "wag", "base": [-24.0, 0.1, -1.0], "axis": "y", "amp": 16, "freq": 2.5, "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]]}
for k in range(4):
    ball((-29.5 + k * 0.3, 0.3, -3.0 + k * 1.4), 1.3, WHITE)
# the mayor's snowman at the town hall (right)
TH = (24.0, -4.0)
block((TH[0], 0.5, TH[1]), (6.0, 1.0, 3.0), (200, 190, 170), "Concrete")
sign((TH[0], 9.2, TH[1] - 3.0), (8.0, 1.6, 0.2), "TOWN HALL", WHITE, (60, 80, 140), yaw=180)
block((TH[0], 4.6, TH[1] - 3.4), (9.0, 8.6, 0.6), (210, 200, 185))
group_parts("mayor_sm", lambda: [place(snowman_parts(1.0, hat=(30, 30, 35)), TH[0], 1.0, TH[1], 0)])
shown("mayor_sm", 0)
sign((TH[0], 3.85, TH[1] + 1.02), (1.7, 0.45, 0.05), "MAYOR", (40, 40, 40), (250, 210, 60), yaw=180)
# Chunk in the yard: comes alive (eyes pop at ALIVE), waves
CX, CZ = CHUNK
group_parts("chunk_y", lambda: place(snowman_parts(0.8, eyes=False), CX, 0.1, CZ, 0))
shown("chunk_y", 0, T_TRY1)
group_parts("chunk_eyes", lambda: place([q for q in snowman_parts(0.8) if q[0] == "Ball" and q[3] == BLACK and abs(q[1][1] - 4.42 * 0.8) < 0.01], CX, 0.1, CZ, 0))
shown("chunk_eyes", T_ALIVE, T_TRY1)
group_parts("chunk_wave", lambda: [block((CX + 1.6 * 0.8 * 1.15, 0.1 + 3.6 * 0.8, CZ), (0.5, 0.08, 0.08), BROWN, r=(0, 0, 60))])
GROUPS["chunk_wave"] = {"type": "wag", "base": [CX + 1.1, 2.6, CZ], "axis": "z", "amp": 25, "freq": 3.0,
                        "track": [[0, HIDE], [T_ALIVE - 0.001, HIDE], [T_ALIVE, [0, 0, 0]], [T_BUT - 0.001, [0, 0, 0]], [T_BUT, HIDE], [99, HIDE]]}
poof("alive_poof", CX, 3.2, CZ, T_ALIVE, size=0.4, dur=0.4)
bubble("b_hug", CX + 0.6, 5.3, CZ + 0.6, "HUG?", T_HES, T_THEN, wd=2.8, h=1.2)
# Try three: the igloo, then it melts
IG = (-7.0, 2.0)
group_parts("igloo", lambda: [part("Ball", (IG[0], 0.1, IG[1]), (6.0, 5.0, 6.0), (230, 240, 252), "Ice"), block((IG[0] + 0.0, 1.0, IG[1] + 2.75), (1.6, 2.0, 0.8), (90, 120, 150))])
GROUPS["igloo"] = {"type": "scale", "base": [IG[0], 0.1, IG[1]], "track": [[0, 0], [T_TRY3 - 0.001, 0], [T_TRY3, 1.0], [T_FIRST - 0.1, 1.0], [T_FIRST + 0.5, 0.25], [T_MORNING, 0]]}
group_parts("chunk_ig", lambda: place(snowman_parts(0.8), IG[0] + 3.6, 0.1, IG[1] + 1.0, -20))
shown("chunk_ig", T_TRY3, T_MORNING)
group_parts("ig_puddle", lambda: vcyl(IG[0], 0.08, IG[1], 0.06, 5.4, (120, 180, 230), "Glass"))
shown("ig_puddle", T_FIRST + 0.2, T_MORNING)
# morning: the sun comes up; Chunk drips (shrinks), a puddle grows
group_parts("sun", lambda: ball((-50.0, 30.0, -120.0), 22.0, (255, 230, 90), "Neon"))
smooth("sun", [(0, None), (T_MORNING - 0.001, None), (T_MORNING, (0, -26.0, 0)), (T_CHUNK2, (0, 0, 0)), (T_JULY, (0, 0, 0)), (T_JULY + 0.001, None)])
group_parts("chunk_d", lambda: place(snowman_parts(0.8), CX, 0.1, CZ, 0))
GROUPS["chunk_d"] = {"type": "scale", "base": [CX, 0.1, CZ], "track": [[0, 0], [T_MORNING - 0.001, 0], [T_MORNING, 1.0], [T_DRIP, 0.96], [T_SNOW, 0.82], [T_CHUNK3 - 0.001, 0.8], [T_CHUNK3, 0]]}
group_parts("puddle", lambda: vcyl(CX, 0.09, CZ, 0.05, 4.2, (120, 180, 230), "Glass"))
GROUPS["puddle"] = {"type": "scale", "base": [CX, 0.09, CZ], "track": [[0, 0], [T_DRIP - 0.001, 0], [T_DRIP, 0.5], [T_SNOW, 1.0], [T_CHUNK3, 1.0], [T_CHUNK3 + 0.001, 0]]}
for k in range(4):
    group_parts(f"drop{k}", lambda k=k: ball((CX - 0.8 + k * 0.5, 2.4, CZ + 0.95), 0.25, (120, 180, 230), "Glass"))
    smooth(f"drop{k}", [(0, None), (T_DRIP + k * 0.12 - 0.001, None), (T_DRIP + k * 0.12, (0, 0, 0)), (T_DRIP + k * 0.12 + 0.5, (0, -2.2, 0)), (T_DRIP + k * 0.12 + 0.501, None)])
# the ice cream truck drives in
TX, TZ = 8.0, 15.0
group_parts("truck", truck, TX, TZ)
smooth("truck", [(0, (0, 0, 0)), (T_HOOK, (0, 0, 0)), (T_HOOK + 0.001, None), (T_THEN2 - 0.001, None), (T_THEN2, (-14.0, 0, 0)), (T_THEN2 + 0.7, (0, 0, 0)), (T_JULY, (0, 0, 0)), (T_JULY + 0.001, None)])
# the pile of snow cones stuffed around Chunk's base, then the snow cone boots (he stands up on them)
def pile():
    for k in range(8):
        a = k * 2 * math.pi / 8
        place(cone_parts(CONEC[k % 5], 0.55), CX + math.cos(a) * 1.3, 0.1, CZ + math.sin(a) * 1.3, 0)
group_parts("pile", pile)
shown("pile", T_STUFF, T_CHUNK3)
def boots_sm(x, z, shades=False):
    def b():
        for sx, c in ((-0.55, CONEC[0]), (0.55, CONEC[1])):
            place([("Block", (sx, 0.75, 0), (0.95, 1.5, 0.95), (225, 175, 105), "SmoothPlastic", (0, 45, 0)), ("Ball", (sx, 1.7, 0), (1.3, 1.0, 1.3), c, "SmoothPlastic", (0, 0, 0))], x, 0.1, z, 0)
        place(snowman_parts(0.8, shades=shades), x, 1.6, z, 0)
    return b
group_parts("chunk_boots", boots_sm(CX, CZ))
smooth("chunk_boots", [(0, (0, 0, 0)), (T_HOOK, (0, 0, 0)), (T_HOOK + 0.001, None), (T_CHUNK3 - 0.001, None), (T_CHUNK3, (0, -1.4, 0)), (T_CHUNK3 + 0.35, (0, 0.2, 0)),
                       (T_CHUNK3 + 0.5, (0, 0, 0)), (T_JULY - 0.001, (0, 0, 0)), (T_JULY, None)])
poof("stand_poof", CX, 0.5, CZ, T_CHUNK3 + 0.2, size=0.5, dur=0.45)
# last night: a RED (cherry) snowman at the front door
group_parts("red_sm", lambda: place(snowman_parts(0.9, body=(230, 50, 70), scarf=(250, 250, 250), cherry=True), -1.5, 0.1, -4.6, 110))
shown("red_sm", T_BUT2)

# ================================================================== inside: kitchen freezer, TV, bathtub (INSIDE)
RX, RY, RZ = INSIDE
block((RX, 0.05, RZ), (34, 0.1, 26), (200, 190, 170), "SmoothPlastic")
block((RX, 7, RZ - 9.2), (34, 14, 0.4), (240, 230, 200))
block((RX - 15.2, 7, RZ), (0.4, 14, 26), (240, 230, 200))
block((RX + 15.2, 7, RZ), (0.4, 14, 26), (190, 220, 235))
# TV with the weatherman
TVX, TVZ = RX - 2.0, RZ - 8.9
block((TVX, 5.5, TVZ), (7.6, 4.6, 0.4), (30, 30, 35))
group_parts("tv1", lambda: [sign((TVX, 6.0, TVZ + 0.25), (7.0, 1.2, 0.06), "WEATHER", WHITE, (40, 80, 160), yaw=180),
                             place(snowman_parts(0.45, hat=(30, 30, 35)), TVX + 2.2, 3.4, TVZ + 0.5, 0)])
shown("tv1", 0, T_SUNNY)
group_parts("tv2", lambda: [sign((TVX - 0.7, 5.5, TVZ + 0.25), (5.4, 3.8, 0.06), "TOMORROW: SUNNY", (40, 40, 40), (250, 220, 90), yaw=180),
                             ball((TVX + 2.6, 6.2, TVZ + 0.5), 1.6, (255, 200, 40), "Neon")])
shown("tv2", T_SUNNY)
block((TVX, 1.5, TVZ + 1.0), (8.0, 3.0, 1.6), (150, 110, 70))
# couch
block((RX - 2.0, 1.0, RZ + 3.0), (8.0, 2.0, 3.0), (90, 120, 180))
block((RX - 2.0, 2.6, RZ + 4.3), (8.0, 2.4, 0.8), (90, 120, 180))
# kitchen corner + the freezer (left), door swung open
FZX, FZZ = RX - 11.0, RZ - 7.0
block((FZX + 5.0, 1.6, FZZ - 0.6), (6.0, 3.2, 2.4), (240, 240, 240))
block((FZX + 5.0, 3.25, FZZ - 0.6), (6.2, 0.1, 2.6), (90, 90, 95))
block((FZX, 3.6, FZZ - 0.6), (3.4, 7.2, 2.6), (235, 245, 250), "Metal")
block((FZX, 3.6, FZZ + 0.72), (2.9, 6.6, 0.05), (130, 180, 210))
block((FZX, 3.2, FZZ + 0.75), (2.9, 0.1, 0.4), WHITE)
block((FZX - 1.55, 3.6, FZZ + 2.2), (0.2, 7.0, 2.8), (235, 245, 250), "Metal")
group_parts("fz_head", lambda: [place([q for q in snowman_parts(0.8) if q[1][1] > 3.8 * 0.8], FZX, 0.47, FZZ + 1.0, 0)])
shown("fz_head", T_HEAD - 0.05, T_TRY2)
group_parts("fz_body", lambda: [place([q for q in snowman_parts(0.8) if q[1][1] < 3.8 * 0.8], FZX + 2.4, 0.1, FZZ + 3.0, -25)])
shown("fz_body", T_HEAD - 0.05, T_TRY2)
group_parts("fz_full", lambda: place(snowman_parts(0.8), FZX + 0.2, 0.1, FZZ + 3.6, 0))
shown("fz_full", T_TRY1, T_HEAD - 0.05)
# the bathtub (right) full of ice
TBX, TBZ = RX + 10.0, RZ - 5.5
block((TBX, 1.2, TBZ - 1.45), (6.0, 2.4, 0.3), WHITE)
block((TBX, 1.2, TBZ + 1.45), (6.0, 2.4, 0.3), WHITE)
block((TBX - 2.85, 1.2, TBZ), (0.3, 2.4, 3.2), WHITE)
block((TBX + 2.85, 1.2, TBZ), (0.3, 2.4, 3.2), WHITE)
block((TBX, 0.25, TBZ), (5.6, 0.3, 2.8), WHITE)
block((TBX, 1.6, TBZ), (5.5, 1.6, 2.7), (170, 220, 245), "Glass", t=0.3)
rnd = random.Random(4)
for k in range(14):
    block((TBX - 2.2 + rnd.uniform(0, 4.4), 2.45, TBZ - 1.0 + rnd.uniform(0, 2.0)), (0.6, 0.5, 0.6), (220, 240, 255), "Ice", r=(rnd.uniform(0, 40), rnd.uniform(0, 90), 0))
group_parts("chunk_tub", lambda: place(snowman_parts(0.8), TBX, 1.0, TBZ, 0))
smooth("chunk_tub", [(0, None), (T_TRY2 - 0.001, None), (T_TRY2, (0, 0, 0)), (T_SANK - 0.05, (0, 0, 0)), (T_SANK + 0.35, (0, -3.2, 0)), (T_TRY3 - 0.001, (0, -3.2, 0)), (T_TRY3, None)])
group_parts("tub_splash", lambda: [ball((TBX + math.cos(a) * 1.8, 3.0 + (k % 2) * 0.7, TBZ + math.sin(a) * 0.9), 0.8, (200, 230, 255)) for k, a in enumerate([j * 0.9 for j in range(7)])])
GROUPS["tub_splash"] = {"type": "scale", "base": [TBX, 2.6, TBZ], "track": [[0, 0], [T_SANK - 0.001, 0], [T_SANK, 0.4], [T_SANK + 0.15, 1.2], [T_SANK + 0.55, 0]]}

# ================================================================== July (SUMMER)
SX, SY, SZ = SUMMER
block((SX, 0.04, SZ), (90, 0.08, 70), (110, 190, 80))
nice_house(SX, (200, 170, 220), (90, 70, 120), z=SZ - 16.0)
for x, z in ((SX + 14.0, SZ - 3.0), (SX - 16.0, SZ - 2.0)):
    plain_tree(x, z)
flowers(SX - 6.0, SZ - 6.6, 6)
vcyl(SX - 5.0, 0.08, SZ + 1.0, 1.0, 6.0, (240, 120, 170))
vcyl(SX - 5.0, 0.12, SZ + 1.0, 0.85, 5.4, (80, 170, 240), "Glass")
ball((SX + 20.0, 34.0, SZ - 80.0), 18.0, (255, 230, 90), "Neon")
group_parts("chunk_july", boots_sm(SX + 2.0, SZ - 0.5, shades=True))
shown("chunk_july", T_JULY, T_BUT2)
sign((SX + 6.5, 3.0, SZ - 2.0), (3.4, 1.2, 0.1), "JULY 4", WHITE, (200, 40, 50), yaw=200)
block((SX + 6.5, 1.2, SZ - 2.1), (0.2, 2.4, 0.2), WHITE)
save(__file__)
