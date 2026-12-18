import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1813)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_DEAR, T_DING, T_GRANDMA, T_LLAMA, T_THEN, T_I, T_BRO = w(13), w(17), w(19), w(23), w(35), w(40), w(43)
T_COUCH, T_CAR, T_SHARK, T_PLANE, T_LANDED, T_HOUSE, T_HIS, T_MOUNTAIN = w(48), w(50), w(52), w(54), w(55), w(66), w(71), w(75)
T_SHE, T_MOON, T_WHOOSH, T_EVERY3, T_HUGE, T_THEN4, T_FROM, T_RETURN, T_SENDER, T_MASSIVE = w(83), w(91), w(92), w(93), w(97), w(99), w(109), w(114), w(116), w(117)
END = 99
BX, BZ = BENNY_HOUSE
YX, YZ = YARD
SPX, SPY, SPZ = SPACE


def drop(gid, fn, t_land, h=40.0, fall=0.35):
    """falls from the sky at t_land, launches to the moon at WHOOSH, falls back at SENDER"""
    group_parts(gid, fn)
    smooth(gid, [(0, None), (t_land - fall - 0.001, None), (t_land - fall, (0, h, 0)), (t_land, (0, 0, 0)), (T_WHOOSH + 0.05, (0, 0, 0)),
                 (T_WHOOSH + 0.45, (0, 6, 0)), (T_WHOOSH + 1.0, (0, 160, 0)), (T_WHOOSH + 1.001, None), (T_SENDER - 0.001, None), (T_SENDER, (0, 46, 0)), (T_MASSIVE, (0, 0, 0))])


# ================================================================== models
def couch(x, y, z, yaw=0, s=1.0):
    C, C2 = (200, 80, 70), (170, 60, 55)
    place([("Block", (0, 0.9, 0), (6.0, 1.0, 2.6), C, "SmoothPlastic", (0, 0, 0)), ("Block", (0, 2.1, 1.0), (6.0, 2.0, 0.7), C2, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-2.75, 1.7, 0), (0.7, 1.6, 2.6), C2, "SmoothPlastic", (0, 0, 0)), ("Block", (2.75, 1.7, 0), (0.7, 1.6, 2.6), C2, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-1.2, 1.5, -0.1), (2.2, 0.3, 2.2), (220, 110, 95), "SmoothPlastic", (0, 0, 0)), ("Block", (1.2, 1.5, -0.1), (2.2, 0.3, 2.2), (220, 110, 95), "SmoothPlastic", (0, 0, 0))]
          + [("Block", (sx * 2.7, 0.2, sz * 1.1), (0.4, 0.4, 0.4), (90, 60, 40), "SmoothPlastic", (0, 0, 0)) for sx in (-1, 1) for sz in (-1, 1)], x, y, z, yaw)


def car(x, y, z, c, yaw=0):
    place([("Block", (0, 1.3, 0), (6.6, 1.6, 3.4), c, "SmoothPlastic", (0, 0, 0)), ("Block", (-0.3, 2.8, 0), (3.6, 1.4, 3.0), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.2, 1.1, 3.06), (150, 200, 230), "Glass", (0, 0, 0)),
           ("Ball", (3.32, 1.4, 1.1), (0.2, 0.45, 0.6), (255, 245, 190), "SmoothPlastic", (0, 0, 0)), ("Ball", (3.32, 1.4, -1.1), (0.2, 0.45, 0.6), (255, 245, 190), "SmoothPlastic", (0, 0, 0))]
          + [("Cylinder", (wx, 0.6, wz), (0.6, 1.2, 1.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)) for wx in (-2.2, 2.2) for wz in (-1.75, 1.75)], x, y + 0.1, z, yaw)


def shark_parts(s=1.0):
    g, wb = (120, 135, 150), (240, 240, 245)
    p = [("Block", (0, 0, 0), (6.0, 2.0, 2.0), g), ("Block", (-0.2, -0.6, 0), (5.2, 0.8, 1.9), wb), ("Ball", (-3.0, 0.0, 0), (2.0, 1.9, 1.9), g),
         ("Block", (0.4, 1.5, 0), (1.6, 1.6, 0.3), g, (0, 0, -30)), ("Block", (3.6, 0.6, 0), (1.4, 0.4, 0.3), g, (0, 0, 40)),
         ("Block", (3.6, -0.5, 0), (1.2, 0.4, 0.3), g, (0, 0, -40)), ("Block", (0, -0.6, 1.0), (1.2, 0.3, 0.8), g, (30, 0, 0))]
    for sz in (-1, 1):
        p += [("Ball", (-2.9, 0.4, sz * 0.95), (0.35, 0.35, 0.1), (20, 20, 20)), ("Block", (-3.0, -0.35, sz * 0.9), (1.6, 0.2, 0.12), (60, 20, 25))]
        for k in range(4):
            p.append(("Block", (-3.6 + k * 0.38, -0.2, sz * 0.97), (0.16, 0.22, 0.06), (255, 255, 255), (0, 0, 45)))
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


def plane_parts(s=1.0):
    B, Wt, G2 = (40, 90, 200), (248, 248, 250), (120, 125, 135)
    p = [("Block", (0, 0, 2.5), (5.0, 5.0, 21.0), Wt), ("Ball", (0, 0, -12.6), (5.0, 5.0, 5.0), Wt),
         ("Block", (0, 0, 14.5), (3.6, 3.6, 3.0), Wt), ("Block", (0, 4.4, 13.5), (0.4, 5.0, 4.0), B),
         ("Block", (0, 0.8, 14.0), (10.0, 0.4, 3.0), Wt), ("Block", (0, -1.2, 2.0), (26.0, 0.6, 6.0), Wt),
         ("Block", (0, -0.9, 2.5), (5.06, 0.6, 21.02), B)]
    for sx in (-1, 1):
        p += [("Block", (sx * 6.5, -2.5, 1.0), (1.8, 1.8, 4.0), G2), ("Block", (sx * 2.45, 1.4, -9.5), (0.1, 1.4, 4.0), (140, 200, 240), "Glass")]
        for k in range(8):
            p.append(("Block", (sx * 2.53, 0.8, -5.0 + k * 2.2), (0.06, 0.9, 0.9), (60, 80, 110)))
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], q[4] if len(q) > 4 else "SmoothPlastic", (0, 0, 0)) for q in p]


def llama_parts(s=1.0):
    """faces -Z"""
    c, c2, dk = (245, 238, 225), (225, 210, 190), (60, 45, 40)
    p = [("Block", (0, 2.6, 0), (1.8, 1.6, 3.2), c), ("Block", (0, 4.4, -1.3), (0.9, 2.6, 0.9), c), ("Block", (0, 5.9, -1.6), (1.1, 1.0, 1.6), c),
         ("Block", (0, 5.75, -2.5), (0.7, 0.6, 0.4), c2), ("Ball", (0, 5.85, -2.72), (0.3, 0.2, 0.1), dk),
         ("Block", (-0.35, 6.75, -1.4), (0.22, 0.7, 0.22), c, (0, 0, 10)), ("Block", (0.35, 6.75, -1.4), (0.22, 0.7, 0.22), c, (0, 0, -10)),
         ("Ball", (0, 2.9, 1.7), (0.6, 0.6, 0.6), c), ("Block", (0, 3.45, -0.9), (1.0, 0.6, 0.4), (230, 70, 120)),
         ("Block", (0, 3.2, 0.5), (1.9, 0.25, 1.4), (60, 170, 200))]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.36, 6.05, -2.42), (0.24, 0.24, 0.1), (20, 20, 22)), ("Ball", (sx * 0.3, 6.12, -2.46), (0.08, 0.08, 0.04), (255, 255, 255))]
        for lz in (-1.2, 1.2):
            p.append(("Block", (sx * 0.6, 0.95, lz), (0.45, 1.9, 0.45), c))
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


def mail_truck(x, z, yaw=0):
    """local +X is the front"""
    Wt, Bl, Rd = (250, 250, 250), (40, 80, 170), (210, 40, 50)
    p = [("Block", (-1.0, 3.3, 0), (7.6, 5.4, 4.0), Wt), ("Block", (3.6, 2.4, 0), (2.0, 3.6, 3.8), Wt), ("Block", (4.62, 3.2, 0), (0.06, 1.4, 3.0), (150, 200, 235)),
         ("Block", (-1.0, 1.0, 0), (7.7, 0.6, 4.05), Bl), ("Block", (-1.0, 4.4, 2.03), (7.0, 0.5, 0.06), Rd), ("Block", (-1.0, 4.4, -2.03), (7.0, 0.5, 0.06), Rd),
         ("Ball", (4.65, 1.6, 1.3), (0.3, 0.5, 0.5), (255, 240, 180)), ("Ball", (4.65, 1.6, -1.3), (0.3, 0.5, 0.5), (255, 240, 180))]
    for wx in (-3.2, 3.2):
        for wz in (-1.95, 1.95):
            p.append(("Cylinder", (wx, 0.8, wz), (0.6, 1.6, 1.6), (30, 30, 32), (0, 90, 0)))
    place([(q[0], q[1], q[2], q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p], x, 0, z, yaw)
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for side in (1, -1):
        lx, lz = -1.0, side * 2.08
        sign((x + lx * cy + lz * sy, 2.8, z - lx * sy + lz * cy), (4.2, 1.1, 0.06), "MAIL", (40, 80, 170), (255, 255, 255), yaw=yaw + (180 if side > 0 else 0))


JUNK = [(230, 80, 70), (80, 140, 230), (250, 200, 60), (90, 190, 110), (170, 100, 210), (250, 140, 60), (240, 240, 240), (60, 60, 70), (200, 150, 100)]


def pile():
    random.seed(77)
    for i in range(150):
        r = random.uniform(0, 1) ** 0.7
        a = random.uniform(0, 2 * math.pi)
        hmax = 22.0 * (1 - r) + 1.0
        x, z = YX + 11.5 * r * math.cos(a), YZ + 8.5 * r * math.sin(a)
        y = random.uniform(0.6, hmax)
        sz = (random.uniform(1.4, 3.4), random.uniform(1.2, 3.0), random.uniform(1.4, 3.4))
        sh = "Ball" if i % 9 == 0 else "Block"
        part(sh, (x, y, z), sz, random.choice(JUNK), "SmoothPlastic", (random.uniform(-25, 25), random.uniform(0, 90), random.uniform(-25, 25)))
    block((YX - 2.0, 22.5, YZ + 1.0), (3.0, 2.0, 0.4), (30, 30, 35), "SmoothPlastic", (0, 20, 8))     # a TV on top
    block((YX - 2.0, 22.5, YZ + 1.22), (2.6, 1.6, 0.06), (120, 200, 250), "Neon", (0, 20, 8))
    random.seed()


def space_stuff():
    couch(SPX - 5, SPY + 2, SPZ - 14, 30)
    car(SPX + 6, SPY - 3, SPZ - 22, (60, 120, 220), 60)
    place(shark_parts(1.0), SPX - 2, SPY - 5, SPZ - 8, 120)
    place(plane_parts(0.5), SPX + 4, SPY + 6, SPZ - 30, 40)
    for i in range(10):
        block((SPX + random.uniform(-10, 10), SPY + random.uniform(-8, 8), SPZ - random.uniform(6, 34)), (2.0, 2.0, 2.0), random.choice(JUNK), "SmoothPlastic", (random.uniform(0, 90), random.uniform(0, 90), 0))


# ================================================================== street + houses
block((0, -0.5, -20), (420, 1, 300), GRASS, "Grass")
road(-140, 0, 140, 0, w=12)
sidewalk(-140, -8.5, 140, -8.5, w=5)
sidewalk(-140, 8.5, 140, 8.5, w=5)
for i in range(30):
    x, z = random.uniform(-120, 120), random.uniform(14, 70)
    block((x, 0.02 + (i % 5) * 0.004, z), (random.uniform(5, 12), 0.04, random.uniform(5, 12)), random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
nice_house(JAY_X, (180, 215, 245), (70, 110, 170), z=-18)
yard(JAY_X)
nice_house(GRAN_X, (250, 215, 225), (170, 80, 110), z=-18)
yard(GRAN_X)
nice_house(-96.0, (215, 240, 205), (80, 140, 90), z=-18)
nice_house(56.0, (250, 235, 190), (190, 110, 60), z=-18)
yard(56.0)
nice_house(80.0, (225, 220, 250), (110, 90, 170), z=-18)
# post office
block((POST_X, 6.0, -19), (18, 12, 10), (235, 230, 220))
block((POST_X, 12.3, -19), (18.6, 0.6, 10.6), (40, 80, 170))
block((POST_X, 3.5, -13.92), (5.0, 7.0, 0.12), TRIM)
block((POST_X, 3.3, -13.78), (4.0, 6.4, 0.12), (150, 200, 230), "Glass")
sign((POST_X, 9.8, -13.85), (12, 2.0, 0.2), "POST OFFICE", (255, 255, 255), (40, 80, 170), yaw=180)
vcyl(POST_X + 7.5, 0.1, -12.0, 9.0, 0.25, (200, 200, 205), "Metal")
block((POST_X + 8.3, 8.4, -12.0), (1.4, 1.0, 0.06), (220, 50, 50))
# Benny's house and big lawn
nice_house(BX, (250, 245, 230), (60, 150, 140), z=BZ, roof_group=None)
block((BX, 0.06, -20), (3.0, 0.08, 22), (200, 195, 190), "Concrete")
for x in (-8.0, BX + 15):
    for k in range(6):
        bush(x, -12 - k * 3.6, 0.8)
vcyl(BX - 3.5, 0.1, -12.0, 3.4, 0.2, (90, 70, 50), "Wood")
block((BX - 3.5, 3.7, -12.0), (0.9, 0.8, 1.5), (60, 110, 200))
# the rule board (south side, text faces -Z)
RX, RZ = RULE
for sx in (-1, 1):
    vcyl(RX + sx * 5.4, 0.1, RZ + 0.3, 7.4, 0.4, (90, 90, 100), "Metal")
block((RX, 5.2, RZ), (10.0, 5.0, 0.3), (250, 245, 230))
sign((RX, 6.7, RZ - 0.2), (9.4, 1.3, 0.1), "MAIL RULE:", (200, 40, 45), (250, 245, 230))
sign((RX, 5.2, RZ - 0.2), (9.4, 1.2, 0.1), "NEVER WRITE", (40, 40, 50), (250, 245, 230))
sign((RX, 3.7, RZ - 0.2), (9.4, 1.3, 0.1), "\"EVERYTHING\"!", (40, 40, 50), (250, 245, 230))
for dx in (-110, -80, -50, -20, 10, 40, 70, 100):
    plain_tree(dx, 22 + (dx % 4), 1.2)
    bush(dx + 12, 14.5, 0.9)
for k in range(9):
    plain_tree(-100 + k * 25, -50 - (k % 2) * 6, 1.3)
for cx in (-80, -20, 40, 100):
    cloud(cx, 70 + (cx % 7), -140, 1.0)

# ================================================================== the props
pop("llama", lambda: place(llama_parts(0.95), GRAN_X + 4.5, WY, -8.5, 180), (GRAN_X + 4.5, WY, -8.5), T_LLAMA)
poof("pf_llama", GRAN_X + 4.5, 2.0, -8.5, T_LLAMA, 0.6)
bubble("b_jay", JAY_X + 0.2, 6.0, -8.2, "ONE PIZZA!", T_DEAR, T_DING, wd=4.6, tail=-1)
bubble("b_benny", 6.4, 5.6, -21.7, "I WANT EVERYTHING!", T_I, T_BRO, wd=7.2, tail=-1)
bubble("b_nia", 1.4, 5.3, -21.7, "TO THE MOON!", T_SHE, T_WHOOSH, wd=6.0, tail=-1)

drop("couch", lambda: couch(YX - 9, 0, YZ + 3, 0), T_COUCH)
drop("car", lambda: car(YX + 9, 0, YZ + 4, (60, 120, 220), 0), T_CAR)
drop("shark", lambda: place(shark_parts(1.1), YX, 1.1, YZ + 7.5, 25), T_SHARK)
drop("plane", lambda: place(plane_parts(0.7), BX, 19.0, BZ, 90), T_LANDED, h=30, fall=0.4)
drop("house2", lambda: nice_house(YX, (250, 210, 170), (200, 80, 60), z=YZ - 2, w=10, d=8, h=7), T_HOUSE, h=50, fall=0.45)
drop("pile", pile, T_MOUNTAIN, h=45, fall=0.4)
for gid, x, z, t in (("pf_couch", YX - 9, YZ + 3, T_COUCH), ("pf_car", YX + 9, YZ + 4, T_CAR), ("pf_shark", YX, YZ + 7.5, T_SHARK), ("pf_house", YX, YZ - 2, T_HOUSE),
                     ("pf_pile", YX, YZ, T_MOUNTAIN), ("pf_back", YX, YZ + 3, T_MASSIVE)):
    poof(gid, x + 3.0, 0.4, z - 2.0, t, 0.5 if gid not in ("pf_house", "pf_pile", "pf_back") else 1.2)
poof("pf_plane", BX, 18.0, BZ + 2, T_LANDED, 1.4)
group_parts("truck", lambda: mail_truck(YX - 4, 3.0, 0))
shown("truck", T_COUCH - 0.4, T_HIS)
# space
block((SPX, SPY - 20, SPZ - 160), (1, 1, 1), (20, 20, 30))
ball((SPX + 10, SPY + 4, SPZ - 150), 70, (205, 205, 210))
for k in range(9):
    random.seed(k)
    ball((SPX + 10 + random.uniform(-25, 25), SPY + 4 + random.uniform(-25, 25), SPZ - 115.5), random.uniform(4, 9), (170, 170, 178))
random.seed()
group_parts("space", space_stuff)
smooth("space", [(0, None), (T_EVERY3 - 0.001, None), (T_EVERY3, (0, 0, 8)), (T_HUGE, (0, 0, -40)), (T_HUGE + 0.001, None)])
# the next morning: a UFO drops a letter
UFO = (YX - 4, 44.0, YZ + 2)


def ufo():
    ux, uy, uz = UFO
    part("Cylinder", (ux, uy, uz), (1.2, 14, 14), (190, 195, 210), "Metal", (0, 0, 90))
    part("Cylinder", (ux, uy - 0.8, uz), (0.6, 8, 8), (120, 125, 140), "Metal", (0, 0, 90))
    for k in range(10):
        a = 2 * math.pi * k / 10
        ball((ux + 6.4 * math.cos(a), uy - 0.1, uz + 6.4 * math.sin(a)), 0.8, (120, 255, 140) if k % 2 else (255, 230, 90), "Neon")
    ball((ux, uy + 1.8, uz), 3.0, (110, 220, 90))
    for s in (-1, 1):
        ball((ux + s * 0.7, uy + 2.1, uz + 1.2), 1.0, (20, 20, 25))
    ball((ux, uy + 1.8, uz), 6.6, (170, 220, 255), "Glass")


group_parts("ufo", ufo)
smooth("ufo", [(0, None), (T_THEN4 - 0.001, None), (T_THEN4, (0, 0, 0)), (T_SENDER, (0, 6, 0)), (T_SENDER + 0.6, (40, 30, 0)), (T_SENDER + 0.601, None)])
LET = (10.0, 0.3, -8.0)


def letter():
    x, y, z = LET
    block((x, y + 1.6, z), (4.6, 3.0, 0.2), (250, 245, 225))
    for sx in (-1, 1):
        block((x + sx * 1.15, y + 2.4, z + 0.12), (2.6, 0.12, 0.04), (200, 190, 160), "SmoothPlastic", (0, 0, sx * -26))
    block((x + 1.7, y + 2.65, z + 0.13), (0.7, 0.8, 0.04), (110, 220, 90))
    sign((x - 0.4, y + 1.1, z + 0.14), (3.4, 0.7, 0.04), "FROM: ALIENS", (40, 40, 50), (250, 245, 225), yaw=180)


group_parts("letter", letter)
smooth("letter", [(0, None), (T_THEN4 + 0.4 - 0.001, None), (T_THEN4 + 0.4, (0, 40, -2)), (T_FROM - 0.1, (0, 0, 0))])
group_parts("stamp", lambda: sign((LET[0], LET[1] + 1.9, LET[2] + 0.22), (4.0, 1.2, 0.08), "RETURN TO SENDER", (255, 255, 255), (210, 40, 45), yaw=180))
shown("stamp", T_RETURN, END)

save(__file__)
