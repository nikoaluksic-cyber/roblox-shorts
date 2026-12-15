import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=3315)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_ASK, T_CHOC, T_STRAW, T_MOO, T_MY, T_COFFEE, T_NOW, T_SO = w(8), w(10), w(13), w(14), w(15), w(19), w(20), w(25)
T_MONEY, T_BERTHA2, T_CHING, T_COINS, T_BARN, T_THE, T_ONE, T_YACHT, T_GOLD, T_WY3 = w(52), w(53), w(55), w(56), w(64), w(66), w(70), w(74), w(75), w(85)
T_LEM, T_SPLASH, T_A, T_RIVER, T_THE2, T_WY4, T_YEST, T_SODA, T_SHE, T_THE3, T_FELL = w(95), w(96), w(97), w(105), w(106), w(110), w(120), w(126), w(127), w(131), w(133)

WOOD_R, BARN_R = (150, 40, 35), (185, 45, 40)
COIN = (250, 200, 50)


# ================================================================== cows (local: head toward -Z)
def cow_parts(s=1.0, body=(250, 250, 250), spot=(30, 30, 30), bell=False, big_eyes=False):
    pink, horn = (245, 165, 175), (240, 230, 200)
    p = [("Block", (0, 2.7, 0), (2.2, 1.8, 3.6), body), ("Block", (0, 3.4, -2.3), (1.4, 1.3, 1.4), body),
         ("Block", (0, 3.0, -3.1), (1.2, 0.65, 0.4), pink),
         ("Ball", (-0.3, 3.05, -3.32), (0.18, 0.18, 0.06), (120, 60, 70)), ("Ball", (0.3, 3.05, -3.32), (0.18, 0.18, 0.06), (120, 60, 70)),
         ("Block", (0, 1.6, 0.6), (1.0, 0.6, 1.0), pink), ("Block", (0, 2.65, 1.95), (0.15, 1.6, 0.15), body), ("Ball", (0, 1.8, 1.98), (0.35, 0.5, 0.35), spot)]
    e = 0.62 if big_eyes else 0.4
    for sx in (-1, 1):
        p += [("Block", (sx * 0.38, 3.7, -3.0), (e, e, 0.06), (255, 255, 255)), ("Block", (sx * 0.38, 3.68, -3.04), (e * 0.45, e * 0.5, 0.06), (25, 25, 25)),
              ("Block", (sx * 0.55, 4.25, -2.2), (0.2, 0.5, 0.2), horn), ("Block", (sx * 0.9, 3.8, -2.1), (0.5, 0.25, 0.35), body)]
        for lz in (-1.4, 1.4):
            p += [("Block", (sx * 0.7, 0.9, lz), (0.6, 1.8, 0.6), body), ("Block", (sx * 0.7, 0.15, lz), (0.62, 0.3, 0.62), (60, 50, 45))]
        for tz in (0.4, 0.8):
            p.append(("Block", (sx * 0.22, 1.15, tz), (0.15, 0.4, 0.15), pink))
        for sy, sz, sh in ((2.9, -0.8, (0.06, 0.8, 1.0)), (2.4, 0.9, (0.06, 0.7, 0.8)), (3.2, 1.2, (0.06, 0.5, 0.6))):
            p.append(("Block", (sx * 1.13, sy, sz), sh, spot))
    p += [("Block", (0.3, 3.63, 0.3), (0.9, 0.06, 1.1), spot)]
    if bell:
        p += [("Block", (0, 2.95, -2.3), (1.5, 0.25, 1.5), (200, 40, 40)), ("Ball", (0, 2.55, -3.05), (0.55, 0.6, 0.55), (240, 200, 60))]
    return [(sh, tuple(v * s for v in pos), tuple(v * s for v in size), c, "Metal" if c == (240, 200, 60) else "SmoothPlastic", (0, 0, 0)) for sh, pos, size, c in p]


def L(bx, bz, yaw, px, pz):
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return bx + px * cy + pz * sy, bz - px * sy + pz * cy


def udder(bx, bz, yaw, s):
    x, z = L(bx, bz, yaw, 0, 0.6 * s)
    return x, 1.15 * s, z


def bucket(x, z, milk, y=0.0):
    vcyl(x, y, z, 1.4, 1.6, (170, 170, 180), "Metal")
    vcyl(x, y + 1.4, z, 0.06, 1.4, milk)
    part("Ball", (x, y + 1.5, z), (1.55, 0.6, 1.55), milk)
    for k in range(3):
        block((x + math.cos(k * 2.1) * 0.8, y + 1.15, z + math.sin(k * 2.1) * 0.8), (0.25, 0.6, 0.25), milk)


def stream(gid, x0, y0, z0, x1, y1, z1, c, t0, t1):
    def b():
        seg((x0, y0, z0), (x1, y1, z1), 0.22, c)
    group_parts(gid, b)
    shown(gid, t0, t1)


# ================================================================== ground, sky, fences
block((0, -0.5, 0), (420, 1, 320), (110, 175, 70), "Grass")
for i in range(18):
    cloud(random.uniform(-200, 200), random.uniform(70, 110), random.uniform(-200, -80), random.uniform(1.0, 1.6))
for i in range(26):                                   # hills on the horizon
    ball((-200 + i * 16, -6, -150 - (i % 3) * 10), random.uniform(40, 60), (95, 160, 65) if i % 2 else (100, 168, 70))
for i in range(30):
    plain_tree(random.uniform(-120, 110), random.uniform(-110, -70), random.uniform(1.0, 1.4))


def fence(x0, z0, x1, z1):
    n = max(2, int(math.dist((x0, z0), (x1, z1)) / 3.0))
    for k in range(n + 1):
        f = k / n
        block((x0 + (x1 - x0) * f, 1.3, z0 + (z1 - z0) * f), (0.4, 2.6, 0.4), (240, 240, 235))
    for y in (1.0, 2.1):
        seg((x0, y, z0), (x1, y, z1), 0.2, (240, 240, 235))


# ================================================================== barn (+ rubble)
def barn(x, z, sign_new=False):
    wd, dp, h = 16.0, 12.0, 11.0
    fz = z + dp / 2
    block((x, h / 2, z), (wd, h, dp), BARN_R)
    s_ = wd / math.sqrt(2) * 0.72
    for side in (1, -1):
        block((x + side * wd * 0.25, h + 2.0, z), (wd * 0.58, 0.5, dp + 1.0), (70, 70, 80), "SmoothPlastic", (0, 0, -side * 32))
    block((x, h + 1.4, fz - 0.05), (wd - 3.0, 3.4, 0.4), BARN_R)
    for dx in (-wd / 2 + 0.2, wd / 2 - 0.2):
        block((x + dx, h / 2, fz + 0.12), (0.4, h, 0.2), (250, 250, 250))
    block((x, h - 0.2, fz + 0.12), (wd, 0.4, 0.2), (250, 250, 250))
    block((x, 3.5, fz + 0.12), (7.0, 7.0, 0.16), (130, 30, 28))
    block((x, 3.5, fz + 0.22), (7.4, 0.4, 0.06), (250, 250, 250))
    for a in (45, -45):
        block((x, 3.5, fz + 0.27), (9.2, 0.35, 0.06), (250, 250, 250), "SmoothPlastic", (0, 0, a))
    block((x, 8.8, fz + 0.12), (3.2, 2.4, 0.16), (130, 30, 28))
    block((x, 8.8, fz + 0.22), (3.6, 0.3, 0.06), (250, 250, 250))
    sign((x, 12.6, fz + 0.18), (6.5, 1.2, 0.1), "FARM RULE:", (255, 255, 255), (60, 40, 30), yaw=180)
    if sign_new:
        sign((x + 5.0, 8.6, fz + 0.22), (4.6, 1.2, 0.1), "NEW BARN!", (40, 40, 40), (250, 230, 120), yaw=180)
    else:
        sign((x, 11.15, fz + 0.2), (11.0, 1.4, 0.1), "ONLY ASK FOR DRINKS!", (255, 255, 255), (200, 40, 40), yaw=180)


def rubble(x, z, seed):
    rr = random.Random(seed)
    block((x - 1.0, 1.2, z - 1.0), (13.0, 0.5, 10.0), (70, 70, 80), "SmoothPlastic", (8, 12, 4))
    for k in range(14):
        block((x + rr.uniform(-8, 8), rr.uniform(0.3, 1.8), z + rr.uniform(-5, 6)), (rr.uniform(4, 9), 0.4, 1.2), BARN_R, "SmoothPlastic",
              (rr.uniform(-25, 25), rr.uniform(0, 180), rr.uniform(-20, 20)))
    for k in range(5):
        block((x + rr.uniform(-7, 7), 0.5, z + rr.uniform(-4, 6)), (rr.uniform(3, 6), 0.3, 0.4), (250, 250, 250), "SmoothPlastic", (0, rr.uniform(0, 180), rr.uniform(-15, 15)))
    block((x + 3.0, 0.9, z + 5.5), (6.5, 0.2, 1.4), (60, 40, 30), "SmoothPlastic", (0, 12, 10))


BX_, BZ_ = BARN
group_parts("barn1", barn, BX_, BZ_)
GROUPS["barn1"] = {"type": "move", "track": [[0, [0, 0, 0]], [T_BARN - 0.001, [0, 0, 0]], [T_BARN, HIDE], [99, HIDE]], "jitter": [T_COINS + 0.6, T_BARN, 0.25]}
group_parts("rubble1", rubble, BX_, BZ_, 4)
shown("rubble1", T_BARN, T_WY4)
group_parts("barn2", barn, BX_, BZ_, True)
GROUPS["barn2"] = {"type": "move", "track": [[0, HIDE], [T_WY4 - 0.001, HIDE], [T_WY4, [0, 0, 0]], [T_FELL - 0.001, [0, 0, 0]], [T_FELL, HIDE], [99, HIDE]],
                   "jitter": [T_SHE + 0.1, T_FELL, 0.3]}
group_parts("rubble2", rubble, BX_, BZ_, 9)
shown("rubble2", T_FELL)
poof("p_barn1", BX_, 0, BZ_ + 3, T_BARN, 3.0, 0.8)
poof("p_barn2", BX_, 0, BZ_ + 3, T_FELL, 3.0, 0.8)
for k in range(5):                                    # hay bales by the barn + grandpa's stack
    block((BX_ - 12 + k * 2.6, 0.9, BZ_ + 9), (2.4, 1.8, 1.6), (230, 200, 110))
for dx in (-1.4, 1.4):
    block((BALE[0] + dx, 0.75, BALE[1]), (2.6, 1.5, 2.6), (230, 200, 110))
block((BALE[0], 2.25, BALE[1]), (2.8, 1.5, 2.6), (225, 195, 105))
fence(-48, 22, 40, 22)
fence(40, 22, 40, -40)

# ================================================================== Big Bertha
BEX, BEZ = BERTHA
place(cow_parts(BERTHA_S, bell=True), BEX, 0, BEZ, BERTHA_YAW)
UX, UY, UZ = udder(BEX, BEZ, BERTHA_YAW, BERTHA_S)
HX_, HZ_ = L(BEX, BEZ, BERTHA_YAW, 0, -3.3 * BERTHA_S)


def coin(x, y, z, rr, tilt=True):
    part("Cylinder", (x, y, z), (0.18, 0.9, 0.9), COIN, "Metal", (rr.uniform(-40, 40), rr.uniform(0, 180), 90 + (rr.uniform(-60, 60) if tilt else 0)))


# coin stream: clusters fly from the udder to the barn front
TX, TY, TZ = BX_ - 4.0, 6.0, BZ_ + 6.5
for c in range(18):
    gid = "cs%d" % c

    def cl(seed=c):
        rr = random.Random(seed)
        for n in range(22):
            coin(UX + rr.uniform(-1.6, 1.6), UY - 0.6 + rr.uniform(-1.4, 1.4), UZ + rr.uniform(-1.6, 1.6), rr)
    group_parts(gid, cl)
    t0 = T_CHING + c * 0.12
    keys = [(0, None), (t0 - 0.001, None)]
    for f in range(7):
        u = f / 6
        keys.append((t0 + 0.7 * u, ((TX - UX) * u, (TY - UY) * u + 5.0 * math.sin(math.pi * u), (TZ - UZ) * u)))
    keys += [(t0 + 0.701, None)]
    smooth(gid, keys)
group_parts("coinpile", lambda: [coin(BX_ + random.uniform(-9, 9), 0.2 + random.uniform(0, 0.8), BZ_ + 6 + random.uniform(0, 6), random.Random(n)) for n in range(70)])
shown("coinpile", T_BARN, T_A)

# ================================================================== pig pen (plain -> rich -> furious)
PX, PZ = PEN
fence(PX - 8, PZ - 5, PX + 8, PZ - 5)
fence(PX - 8, PZ + 5, PX + 8, PZ + 5)
fence(PX - 8, PZ - 5, PX - 8, PZ + 5)
block((PX, 0.03, PZ), (15.0, 0.06, 9.0), (120, 85, 55))
PIGS = [(-4.5, 0.0), (0.0, 1.2), (4.5, 0.0)]


def pig(x, z, kind):
    pk, dk = (245, 165, 175), (225, 135, 150)
    block((x, 1.3, z), (2.0, 1.6, 2.8), pk)
    block((x, 1.6, z + 1.8), (1.5, 1.4, 1.0), pk)
    block((x, 1.4, z + 2.4), (0.8, 0.6, 0.3), dk)
    for sx in (-1, 1):
        block((x + sx * 0.18, 1.4, z + 2.56), (0.15, 0.2, 0.04), (120, 60, 70))
        block((x + sx * 0.35, 1.95, z + 2.32), (0.3, 0.3, 0.06), (255, 255, 255))
        block((x + sx * 0.35, 1.93, z + 2.36), (0.15, 0.17, 0.04), (25, 25, 25))
        block((x + sx * 0.55, 2.45, z + 1.6), (0.4, 0.4, 0.15), dk, "SmoothPlastic", (20, 0, sx * -20))
        for lz in (-0.9, 0.9):
            block((x + sx * 0.6, 0.3, z + lz), (0.5, 0.6, 0.5), dk)
    if kind == "rich":
        vcyl(x, 2.3, z + 1.7, 1.2, 1.0, (25, 25, 28))
        vcyl(x, 2.3, z + 1.7, 0.1, 1.6, (25, 25, 28))
        vcyl(x, 2.42, z + 1.7, 0.2, 1.05, (200, 40, 40))
        block((x, 1.95, z + 2.38), (1.1, 0.32, 0.04), (20, 20, 25))      # sunglasses
        block((x, 0.95, z + 2.31), (1.4, 0.15, 0.06), (240, 200, 60), "Metal")   # gold chain
        ball((x, 0.82, z + 2.36), 0.35, (240, 200, 60), "Metal")
    if kind == "mad":
        for sx in (-1, 1):
            block((x + sx * 0.35, 2.22, z + 2.34), (0.45, 0.1, 0.05), (40, 25, 25), "SmoothPlastic", (0, 0, sx * 25))
        block((x, 1.12, z + 2.32), (0.5, 0.08, 0.04), (90, 40, 40))
        for k in range(3):
            ball((x - 0.6 + k * 0.6, 2.45, z + 0.4), 0.35, (250, 235, 120))    # lemonade drips


for kind, t0, t1 in (("plain", 0, T_THE), ("rich", T_THE, T_THE2), ("mad", T_THE2, None)):
    gid = "pigs_" + kind
    group_parts(gid, lambda kind=kind: [pig(PX + dx, PZ + dz, kind) for dx, dz in PIGS])
    shown(gid, t0, t1)
group_parts("pigcoins", lambda: [coin(PX + random.uniform(-6, 6), 0.15 + random.uniform(0, 0.4), PZ + random.uniform(-3.5, 3.5), random.Random(n + 300)) for n in range(40)])
shown("pigcoins", T_THE, T_A)
bubble("b_hmph", PX + 0.5, 5.2, PZ + 2.2, "HMPH!", T_THE2, T_WY4, wd=3.0, tail=1)

# ================================================================== pond + yacht
QX, QZ = POND
vcyl(QX, 0.0, QZ, 0.3, 20.0, (70, 150, 220))
vcyl(QX, 0.0, QZ, 0.26, 21.0, (120, 100, 70))


def yacht():
    x, z, y = QX, QZ, 0.3
    block((x, y + 0.7, z), (9.0, 1.6, 3.6), (250, 250, 252))
    block((x - 5.2, y + 0.8, z), (2.6, 1.4, 2.6), (250, 250, 252), "SmoothPlastic", (0, 45, 0))
    block((x, y + 0.2, z), (9.2, 0.4, 3.7), (40, 70, 160))
    block((x + 1.0, y + 2.2, z), (4.0, 1.4, 2.6), (250, 250, 252))
    block((x + 1.0, y + 2.2, z + 1.32), (3.4, 0.8, 0.06), (60, 80, 110), "Glass")
    block((x + 1.0, y + 3.0, z), (4.4, 0.2, 3.0), (40, 70, 160))
    block((x + 3.0, y + 4.3, z), (0.2, 2.4, 0.2), (200, 200, 205), "Metal")
    sign((x + 3.0, y + 5.0, z + 0.85), (1.4, 1.0, 0.06), "$", (40, 120, 40), (250, 250, 250), yaw=180)
    sign((x - 1.6, y + 0.9, z + 1.84), (3.6, 0.8, 0.06), "OINK ONE", (40, 70, 160), (250, 250, 252), yaw=180)
    pig(x - 2.6, z - 0.9, "rich")


group_parts("yacht", yacht)
GROUPS["yacht"] = {"type": "move", "track": [[0, HIDE], [T_ONE - 0.001, HIDE], [T_ONE, [0, 0, 0]], [T_GOLD + 0.5, [0, 0, 0]], [T_WY3, [0, 2.1, 0]],
                                              [T_A - 0.001, [0, 2.1, 0]], [T_A, HIDE], [99, HIDE]], "wobble": 0.1}

# ================================================================== the gold flood


def gold():
    block((-25, GOLD_TOP - 2.4, -15), (130, 4.8, 74), COIN, "Metal")
    rr = random.Random(5)
    for n in range(260):
        coin(rr.uniform(-85, 35), GOLD_TOP + 0.12, rr.uniform(-50, 20), rr)
    for n in range(40):
        ball((rr.uniform(-85, 35), GOLD_TOP + 0.3, rr.uniform(-50, 20)), 0.3, (255, 250, 200), "Neon")


group_parts("gold", gold)
smooth("gold", [(0, None), (T_GOLD - 0.001, None), (T_GOLD, (0, -2.6, 0)), (T_WY3, (0, 0, 0)), (T_A - 0.001, (0, 0, 0)), (T_A, None)])
# the udder sprays lemonade, the wave rolls west to the river
stream("lemon_spray", UX, UY - 0.3, UZ, UX - 3.0, 0.2, UZ + 2.0, (250, 235, 110), T_SPLASH - 0.05, T_A + 0.3)


def wave():
    y = (250, 235, 110)
    block((0, 3.0, -15), (7.0, 6.0, 76), y, "SmoothPlastic", (0, 0, 0), t=0.15)
    block((-3.0, 6.4, -15), (4.0, 1.6, 76), y, "SmoothPlastic", (0, 0, 30), t=0.15)
    rr = random.Random(21)
    for k in range(40):
        ball((rr.uniform(-4.5, 1.5), 6.6 + rr.uniform(0, 1.4), -52 + k * 1.85), rr.uniform(1.0, 1.8), (255, 255, 245))
    for k in range(12):
        zc = -48 + k * 6.0 + rr.uniform(-1, 1)
        part("Cylinder", (-3.6, rr.uniform(1.5, 5.0), zc), (0.25, 1.4, 1.4), (250, 220, 40), "SmoothPlastic", (0, 90, 0))
    for n in range(90):
        coin(rr.uniform(-6.5, -3.6), rr.uniform(0.3, 2.6), rr.uniform(-52, 22), rr)


group_parts("wave", wave)
smooth("wave", [(0, None), (T_SPLASH - 0.001, None), (T_SPLASH, (BEX - 6.0, -6.0, 0)), (T_SPLASH + 0.45, (BEX - 8.0, 0, 0)), (T_RIVER, (RIVER_X + 4.0, 0, 0)),
                (T_THE2, (RIVER_X - 2.0, -3.0, 0)), (T_THE2 + 0.001, None)])
# river + coins in it
block((RIVER_X, 0.02, 0), (14.0, 0.2, 300), (60, 140, 215))
for sx in (-1, 1):
    block((RIVER_X + sx * 7.6, 0.25, 0), (1.4, 0.5, 300), (120, 100, 70))


def river_coins():
    rr = random.Random(33)
    for n in range(120):
        coin(RIVER_X + rr.uniform(-6, 6), 0.15 + rr.uniform(0, 0.15), rr.uniform(-40, 20), rr, tilt=False)
    for n in range(30):
        ball((RIVER_X + rr.uniform(-6, 6), 0.5, rr.uniform(-40, 20)), 0.3, (255, 250, 200), "Neon")


group_parts("rcoins", river_coins)
shown("rcoins", T_RIVER - 0.15)

# ================================================================== the hook field: chocolate, strawberry and coffee cows
MILK = [(120, 70, 40), (250, 150, 180), (60, 35, 20)]
COWS = [((120, 75, 45), (70, 40, 25)), ((250, 200, 210), (240, 120, 160)), ((70, 50, 40), (30, 20, 15))]
for k, ((fx, fz), (body, spot)) in enumerate(zip(FIELD, COWS)):
    if k < 2:
        place(cow_parts(1.4, body, spot), fx, 0, fz, COW_YAW)
    ux, uy, uz = udder(fx, fz, COW_YAW, 1.4)
    if k < 2:
        bucket(ux, uz, MILK[k])
        stream("st%d" % k, ux, uy - 0.2, uz, ux, 1.45, uz, MILK[k], 0, T_SO)
fx, fz = FIELD[2]
group_parts("coffee_cow", lambda: place(cow_parts(1.4, *COWS[2], big_eyes=True), fx, 0, fz, COW_YAW))
GROUPS["coffee_cow"] = {"type": "move", "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]], "jitter": [T_NOW, T_SO, 0.09]}
fence(36, -2, 76, -2)
for k in range(2):                                   # the other cows sleep at night: closed eyelids + Zzz
    fx2, fz2 = FIELD[k]
    def lids(fx2=fx2, fz2=fz2, body=COWS[k][0]):
        for sx in (-1, 1):
            x, z = L(fx2, fz2, COW_YAW, sx * 0.38 * 1.4, -3.06 * 1.4)
            block((x, 3.7 * 1.4, z), (0.62, 0.62, 0.62), body, "SmoothPlastic", (0, COW_YAW, 0))
    group_parts("lids%d" % k, lids)
    shown("lids%d" % k, T_NOW, T_SO)
    bubble("zz%d" % k, fx2 + 1.5, 7.6, fz2 + 1.0, "Zzz", T_NOW + 0.1 * k, T_SO, wd=2.4, h=1.3, tail=-1)
group_parts("moon", lambda: ball((56, 70, -150), 22, (250, 245, 210), "Neon"))
shown("moon", T_NOW, T_SO)

# ================================================================== bubbles + Bertha's burp
bubble("b_moo", FIELD[1][0] + 3.2, 7.8, FIELD[1][1] + 1.6, "MOO!", T_MOO, T_MY, wd=3.0, tail=-1)
bubble("b_money", WY_ASK[0] + 1.0, 6.2, WY_ASK[1] + 1.2, "MONEY!", T_MONEY, T_BERTHA2 + 0.2, wd=3.6, tail=-1)
bubble("b_ching", UX + 5.0, 10.0, UZ + 7.0, "CHA-CHING!", T_CHING, T_COINS + 0.3, wd=5.6, h=2.0, tail=-1)
bubble("b_soda", WY_ASK[0] + 1.0, 6.2, WY_ASK[1] + 1.2, "SODA, PLEASE!", T_SODA - 0.5, T_SHE, wd=5.0, tail=-1)
bubble("b_lem", BALE[0] + 0.6, 9.8, BALE[1] + 1.4, "BERTHA! LEMONADE!", T_LEM - 0.45, T_SPLASH, wd=5.4, tail=-1)
MX_, MZ_ = L(BEX, BEZ, BERTHA_YAW, 0, -3.45 * BERTHA_S)


def burp():
    for k in range(14):
        a = k * 2 * math.pi / 14
        ball((MX_, 12.0 + math.sin(a) * 3.2, MZ_ + math.cos(a) * 3.2), 1.3, (200, 235, 160), t=0.3)
    ball((MX_, 12.0, MZ_), 2.4, (220, 245, 190), t=0.45)


group_parts("burp", burp)
GROUPS["burp"] = {"type": "scale", "base": [MX_, 12.0, MZ_], "track": [[0, 0], [T_SHE + 0.1, 0], [T_SHE + 0.12, 0.3], [T_SHE + 0.6, 1.4], [T_THE3, 2.0], [T_THE3 + 0.01, 0]]}
bubble("b_burp", MX_ - 1.0, 16.6, MZ_ + 3.0, "BUUURP!", T_SHE + 0.1, T_THE3, wd=4.6, h=2.0, tail=1, yaw=112)

save(__file__)
