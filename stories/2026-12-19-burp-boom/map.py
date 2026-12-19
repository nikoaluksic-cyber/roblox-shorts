import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1219)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_PIZZA = w(9)              # EXPLODES (hook)
T_DINER = w(15)             # BOOM
T_BANK = w(24) + 0.12       # the baby's burp hits the bank
T_GAS = w(54)               # KABOOM
T_WASH = T_GAS + 0.18
T_DENT = w(98)              # BOOM at the dentist
T_WRONG = w(109)            # "Wrong end."
T_TOWN = w(111)             # "The whole town?"
T_GONE = w(114)

FZ = BZ + 7.0               # building fronts (z -17)
SOOT, ASH = (45, 40, 38), (90, 85, 80)


def norm(p):
    return [(q[0], q[1], q[2], q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


# ================================================================== effects
def fireball(gid, x, y, z, t, size=1.0, dur=0.9, hold=None):
    def b():
        for k in range(10):
            a = k * 2 * math.pi / 10
            ball((x + math.cos(a) * 2.4 * size, y + 2.0 * size + (k % 3) * 1.0 * size, z + math.sin(a) * 2.4 * size), random.uniform(2.6, 3.6) * size,
                 random.choice([(255, 120, 20), (255, 70, 20), (255, 170, 30)]), "Neon")
        ball((x, y + 3.0 * size, z), 4.6 * size, (255, 230, 90), "Neon")
        for k in range(7):
            a = k * 2 * math.pi / 7 + 0.4
            ball((x + math.cos(a) * 3.4 * size, y + 4.6 * size + (k % 2) * 1.2 * size, z + math.sin(a) * 3.4 * size), random.uniform(2.4, 3.4) * size, (70, 64, 60))
        for k in range(10):
            a = k * 2 * math.pi / 10 + 0.2
            block((x + math.cos(a) * 5.0 * size, y + 1.5 * size + (k % 4) * 1.3 * size, z + math.sin(a) * 5.0 * size), (0.6 * size,) * 3, (255, 225, 80), "Neon", (45, 45, 0))
    group_parts(gid, b)
    tr = [[0, 0], [t - 0.001, 0], [t, 0.3], [t + 0.12, 1.3], [t + dur * 0.6, 1.1]]
    if hold:
        tr += [[hold, 1.05]]
        tr += [[hold + 0.3, 0]]
    else:
        tr += [[t + dur, 0]]
    GROUPS[gid] = {"type": "scale", "base": [x, y, z], "track": tr}


def stink(gid, x, y, z, t, dur=0.75):
    def b():
        for k in range(8):
            a = k * 2 * math.pi / 8
            ball((x + math.cos(a) * 1.4, y + 1.0 + (k % 3) * 0.55, z + math.sin(a) * 1.4), random.uniform(1.5, 2.1), random.choice([(190, 230, 50), (160, 210, 40)]), "Neon")
        ball((x, y + 1.5, z), 2.4, (210, 240, 80), "Neon")
        for k in range(5):
            for j in range(3):
                block((x - 2.0 + k * 1.0 + 0.25 * (j % 2), y + 3.3 + j * 0.55, z + 0.4), (0.14, 0.5, 0.14), (120, 170, 30), "Neon", (0, 0, 25 if j % 2 else -25))
    group_parts(gid, b)
    GROUPS[gid] = {"type": "scale", "base": [x, y, z], "track": [[0, 0], [t - 0.001, 0], [t, 0.4], [t + 0.1, 1.2], [t + dur * 0.6, 1.0], [t + dur, 0]]}


def debris(name, x, y, z, t, cols):
    """four clumps of wall pieces fly out of a building in arcs"""
    dirs = [(-14, 0, 6), (13, 0, 8), (-4, 0, 16), (6, 0, 2)]
    for k, (dx, _, dz) in enumerate(dirs):
        gid = f"{name}_deb{k}"
        def b(k=k):
            for j in range(4):
                block((x + random.uniform(-1.5, 1.5), y + random.uniform(-1, 1.5), z + random.uniform(-1, 1)), (random.uniform(0.9, 2.0), random.uniform(0.6, 1.6), 0.5),
                      cols[(j + k) % len(cols)], "SmoothPlastic", (random.uniform(0, 90), random.uniform(0, 90), random.uniform(0, 90)))
        group_parts(gid, b)
        top = 16 + 5 * (k % 2)
        smooth(gid, [(0, None), (t - 0.001, None), (t, (0, 0, 0)), (t + 0.35, (dx * 0.45, top * 0.8, dz * 0.45)), (t + 0.75, (dx * 0.85, top, dz * 0.85)),
                     (t + 1.25, (dx * 1.2, top * 0.45, dz * 1.2)), (t + 1.55, (dx * 1.35, -2, dz * 1.35)), (t + 1.56, None)])


def smoke_col(x, z, h=10):
    for k in range(4):
        ball((x + 0.6 * math.sin(k * 1.7), 1.5 + k * h / 4, z + 0.6 * math.cos(k * 2.1)), 2.4 + k * 0.6, (95 - k * 6, 90 - k * 6, 88 - k * 6))


def rubble(x, wall, accent, wdt=16.0, dpt=14.0, z=BZ):
    block((x, 0.16, z), (wdt + 2.0, 0.22, dpt + 2.0), SOOT, "Slate")
    for k in range(9):
        side = k % 4
        h = random.uniform(1.2, 4.5)
        if side == 0:
            p = (x - wdt / 2 + 0.4, h / 2 + 0.27, z + random.uniform(-dpt / 2, dpt / 2))
            sz = (0.8, h, random.uniform(2, 4))
        elif side == 1:
            p = (x + wdt / 2 - 0.4, h / 2 + 0.27, z + random.uniform(-dpt / 2, dpt / 2))
            sz = (0.8, h, random.uniform(2, 4))
        else:
            p = (x + random.uniform(-wdt / 2, wdt / 2), h / 2 + 0.27, z - dpt / 2 + 0.4)
            sz = (random.uniform(2, 4), h, 0.8)
        block(p, sz, wall if k % 3 else ASH, "SmoothPlastic")
    for k in range(10):
        block((x + random.uniform(-wdt / 2 + 1.5, wdt / 2 - 1.5), 0.6 + (k % 3) * 0.32, z + random.uniform(-dpt / 2 + 1.5, dpt / 2 - 2)),
              (random.uniform(1.2, 2.6), 0.7, random.uniform(1.0, 2.2)), random.choice([wall, accent, ASH, (70, 60, 55)]), "SmoothPlastic",
              (random.uniform(-15, 15), random.uniform(0, 90), random.uniform(-15, 15)))
    smoke_col(x - 3, z + 1)
    smoke_col(x + 4, z - 2, 13)


def windows_row(x0, x1, y, z, n, frame=(250, 250, 250), glass=(150, 205, 240), wd=2.2, ht=2.2):
    for k in range(n):
        wx = x0 + (x1 - x0) * (k + 0.5) / n
        block((wx, y, z + 0.06), (wd + 0.4, ht + 0.4, 0.1), frame)
        block((wx, y, z + 0.14), (wd, ht, 0.08), glass, "Glass")


# ================================================================== the buildings (front faces +Z at FZ)
def pizza(x):
    wall, red = (250, 240, 225), (215, 50, 40)
    block((x, 0.42, BZ), (16.4, 0.7, 14.4), (200, 195, 190), "Concrete")
    block((x, 4.8, BZ), (16, 8.8, 14), wall)
    block((x, 9.4, BZ), (16.6, 0.6, 14.6), red)
    for k in range(8):
        block((x - 7.0 + k * 2.0, 6.6, FZ + 0.9), (2.0, 0.25, 1.8), red if k % 2 == 0 else (250, 250, 250), "SmoothPlastic", (-20, 0, 0))
    windows_row(x - 7, x - 1, 3.6, FZ, 1, wd=4.6, ht=3.4)
    windows_row(x + 1, x + 7, 3.6, FZ, 1, wd=4.6, ht=3.4)
    block((x, 2.6, FZ + 0.1), (2.6, 4.2, 0.12), (120, 70, 40))
    sign((x, 8.0, FZ + 0.25), (9.0, 1.7, 0.2), "PIZZA", (255, 255, 255), red, yaw=180)
    ball((x + 6.3, 11.2, BZ + 4), 3.0, (240, 180, 60))
    ball((x + 6.3, 11.6, BZ + 4), 2.4, (220, 70, 40))


def diner(x):
    wall, teal, red = (225, 230, 235), (60, 190, 180), (225, 60, 70)
    block((x, 0.42, BZ), (16.4, 0.7, 14.4), (200, 195, 190), "Concrete")
    block((x, 4.4, BZ), (16, 8.0, 14), wall, "SmoothPlastic")
    block((x, 2.2, FZ + 0.08), (16.2, 0.8, 0.1), red)
    block((x, 8.6, BZ), (16.6, 0.5, 14.6), teal)
    windows_row(x - 7.5, x + 7.5, 4.6, FZ, 4, frame=(200, 205, 210), wd=2.6, ht=2.4)
    block((x + 6.0, 2.8, FZ + 0.1), (2.2, 4.4, 0.12), (90, 90, 100))
    sign((x, 10.4, BZ + 5.5), (9.0, 2.2, 0.3), "DINER", (255, 255, 255), red, yaw=180)
    for sx in (-3.5, 3.5):
        block((x + sx, 9.6, BZ + 5.5), (0.25, 1.5, 0.25), (90, 90, 95), "Metal")


def bank(x):
    stone, gold = (215, 210, 200), (230, 190, 60)
    for k in range(3):
        block((x, 0.3 + k * 0.4, FZ + 1.8 - k * 0.7), (12 - k * 0.6, 0.4, 1.0), (190, 185, 178), "Concrete")
    block((x, 5.6, BZ), (16, 10.4, 14), stone, "SmoothPlastic")
    for k in range(4):
        vcyl(x - 5.4 + k * 3.6, 1.2, FZ + 0.9, 8.4, 1.2, (240, 238, 232))
    block((x, 10.2, FZ + 0.9), (14.0, 0.9, 1.6), (240, 238, 232))
    for k in range(3):
        block((x, 11.0 + k * 0.55, FZ + 0.9), (12.0 - k * 4.0, 0.55, 1.4), (240, 238, 232))
    sign((x, 8.6, FZ + 0.18), (6.4, 1.4, 0.16), "BANK", gold, (60, 70, 90), yaw=180)
    block((x, 3.2, FZ + 0.1), (3.0, 4.4, 0.12), (120, 95, 60))
    block((x - 0.1, 3.2, FZ + 0.18), (0.08, 4.2, 0.06), gold)


def gas(x):
    red, white = (210, 40, 40), (250, 250, 250)
    block((x, 0.08, PUMP_Z - 1.0), (20.0, 0.1, 13.0), (85, 85, 90), "Asphalt")
    block((x, 3.9, BZ - 3.0), (16, 7.0, 8), (240, 235, 225))
    windows_row(x - 7, x + 3, 3.6, BZ + 1.0, 2, wd=3.6, ht=3.0)
    block((x + 5.0, 2.6, BZ + 1.1), (2.2, 4.2, 0.12), (80, 120, 160), "Glass")
    sign((x, 6.4, BZ + 1.2), (6.0, 1.2, 0.16), "MART", white, (40, 90, 170), yaw=180)
    block((x, 7.9, PUMP_Z), (18.0, 0.5, 9.0), white)
    block((x, 8.6, PUMP_Z + 4.55), (18.0, 1.0, 0.2), red)
    block((x, 8.6, PUMP_Z - 4.55), (18.0, 1.0, 0.2), red)
    for px in (-7.5, 7.5):
        block((x + px, 3.9, PUMP_Z), (0.6, 7.6, 0.6), white)
    sign((x, 8.6, PUMP_Z + 4.72), (4.0, 0.9, 0.08), "GAS", white, red, yaw=180)
    for px in (-4.0, 4.0):
        block((x + px, 0.3, PUMP_Z), (2.0, 0.3, 1.4), (190, 190, 190), "Concrete")
        block((x + px, 1.9, PUMP_Z), (1.2, 2.9, 0.9), red)
        block((x + px, 2.6, PUMP_Z + 0.47), (0.8, 0.6, 0.06), (30, 30, 35), "Neon")
        block((x + px + 0.68, 1.8, PUMP_Z), (0.16, 1.0, 0.16), (40, 40, 40))
    # warning sign on its own post (west of the pumps, toward the street)
    block((x - 10.6, 2.1, -10.8), (0.25, 4.2, 0.25), (90, 90, 95), "Metal")
    sign((x - 10.6, 4.8, -10.62), (4.6, 1.6, 0.12), "NO BURPING!", (255, 255, 255), (220, 40, 40), yaw=180)


def carwash(x):
    blue, white = (60, 130, 220), (250, 250, 250)
    block((x, 0.42, BZ), (16.4, 0.7, 14.4), (200, 195, 190), "Concrete")
    block((x - 5.5, 4.4, BZ), (5, 8.0, 14), white)
    block((x + 5.5, 4.4, BZ), (5, 8.0, 14), white)
    block((x, 7.4, BZ), (6, 2.0, 14), white)
    block((x, 3.2, BZ - 1.0), (6, 6.4, 12), (40, 45, 60))
    for bx in (-1.8, 1.8):
        vcyl(x + bx, 0.8, BZ + 2.5, 5.4, 1.6, blue)
    block((x, 8.7, BZ), (16.4, 0.6, 14.4), blue)
    sign((x, 9.9, BZ + 5.0), (9.0, 1.8, 0.3), "CAR WASH", white, blue, yaw=180)
    for k in range(9):
        ball((x - 6 + k * 1.5, 9.4 + (k % 3) * 0.6, BZ - 3 + (k % 2)), 1.4 + (k % 3) * 0.4, (235, 245, 255))


def dentist(x):
    wall, mint = (245, 250, 252), (110, 210, 190)
    block((x, 0.42, BZ), (16.4, 0.7, 14.4), (200, 195, 190), "Concrete")
    block((x, 4.8, BZ), (16, 8.8, 14), wall)
    block((x, 9.4, BZ), (16.6, 0.6, 14.6), mint)
    windows_row(x - 7, x - 1.5, 4.6, FZ, 2, frame=mint, wd=2.0, ht=2.6)
    windows_row(x + 2.5, x + 7.5, 4.6, FZ, 2, frame=mint, wd=2.0, ht=2.6)
    block((x + 0.5, 2.8, FZ + 0.1), (2.4, 4.6, 0.12), (150, 210, 230), "Glass")
    sign((x, 8.1, FZ + 0.18), (8.0, 1.5, 0.16), "DENTIST", (255, 255, 255), mint, yaw=180)
    # big tooth on the roof
    tx, ty, tz = x, 13.0, BZ + 3
    block((tx, ty, tz), (4.0, 3.2, 1.6), (255, 255, 255))
    ball((tx - 1.1, ty + 1.6, tz), 2.2, (255, 255, 255))
    ball((tx + 1.1, ty + 1.6, tz), 2.2, (255, 255, 255))
    block((tx - 1.1, ty - 2.2, tz), (1.4, 1.8, 1.4), (255, 255, 255))
    block((tx + 1.1, ty - 2.2, tz), (1.4, 1.8, 1.4), (255, 255, 255))
    block((tx, 10.2, tz), (0.4, 1.6, 0.4), (90, 90, 95), "Metal")


BUILD = [("pizza", PIZZA_X, pizza, T_PIZZA, (250, 240, 225), (215, 50, 40)),
         ("diner", DINER_X, diner, T_DINER, (225, 230, 235), (60, 190, 180)),
         ("bank", BANK_X, bank, T_BANK, (215, 210, 200), (240, 238, 232)),
         ("gas", GAS_X, gas, T_GAS, (240, 235, 225), (210, 40, 40)),
         ("wash", WASH_X, carwash, T_WASH, (250, 250, 250), (60, 130, 220)),
         ("dent", DENT_X, dentist, T_DENT, (245, 250, 252), (110, 210, 190))]
for name, x, fn, t, wall, acc in BUILD:
    group_parts(name + "_ok", fn, x)
    shown(name + "_ok", 0, t + 0.05)
    group_parts(name + "_rub", rubble, x, wall, acc)
    shown(name + "_rub", t + 0.05, 99)
    big = 2.2 if name == "gas" else 1.5
    fireball(name + "_fire", x, 1.0, BZ + 2.0, t, size=big, dur=1.1 if name == "gas" else 0.8)
    debris(name, x, 6.0, FZ, t, [wall, acc, ASH])

# Dex's house: survives until the whole town goes
group_parts("house_ok", lambda: nice_house(HOUSE_X, (210, 230, 250), (70, 100, 170), z=BZ))
shown("house_ok", 0, T_TOWN + 0.05)
group_parts("house_rub", rubble, HOUSE_X, (210, 230, 250), (70, 100, 170))
shown("house_rub", T_TOWN + 0.05, 99)
for k, (bx, bz) in enumerate(((-6.5, -15.6), (16.5, -15.6))):
    group_parts(f"hbush{k}", bush, HOUSE_X + bx, bz, 0.9)
    shown(f"hbush{k}", 0, T_TOWN + 0.05)
group_parts("hpath", lambda: block((HOUSE_X, 0.07, -14.0), (3.0, 0.1, 6.0), (200, 195, 190), "Concrete"))
shown("hpath", 0, 99)

# money rain over the bank (each little cluster flutters down)
for k in range(18):
    mx = BANK_X + random.uniform(-8, 9)
    mz = random.uniform(-14, 3)
    my = random.uniform(3.0, 8.0)
    def bills(mx=mx, my=my, mz=mz):
        for j in range(3):
            block((mx + random.uniform(-1.0, 1.0), my + j * 0.6, mz + random.uniform(-0.7, 0.7)), (2.0, 0.08, 1.0), (100, 190, 90), "SmoothPlastic",
                  (random.uniform(-25, 25), random.uniform(0, 90), 0))
            block((mx, my + j * 0.6 + 0.05, mz), (0.5, 0.02, 0.5), (60, 140, 60), "SmoothPlastic")
    t0 = T_BANK + 0.1 + 0.05 * k
    hi = random.uniform(14, 22)
    wag(f"money{k}", bills, (mx, my, mz), 0, amp=35, freq=1.6 + 0.2 * (k % 3), axis="z",
        keys=[(0, None), (t0 - 0.001, None), (t0, (0, 3, 0)), (t0 + 0.3, (0, hi, 0)), (t0 + 3.0, (0, -my + 0.5, 0))])

# Dex's soda cans pile at the pump + a can in his hand (cast extras)
def cans():
    for k in range(12):
        a = k * 2 * math.pi / 7
        r = 0.6 if k < 7 else 0.25
        cx, cz = GAS_X + 1.9 + r * math.cos(a), PUMP_Z + 1.2 + r * math.sin(a)
        cy = 0.5 + (0 if k < 7 else 0.75) + (0.75 if k == 11 else 0)
        part = (random.choice([(220, 40, 40), (40, 150, 230), (90, 200, 80)]))
        vcyl(cx, cy - 0.37, cz, 0.74, 0.5, part, "Metal")
group_parts("cans", cans)
shown("cans", w(41), T_GAS + 0.05)

# Dex's eyebrows fly off (two little dark bars)
def brows_fly():
    block((GAS_X - 0.25, 3.6, PUMP_Z + 0.4), (0.4, 0.1, 0.1), (30, 20, 15))
    block((GAS_X + 0.25, 3.6, PUMP_Z + 0.4), (0.4, 0.1, 0.1), (30, 20, 15))

# the fart and the whole town
GMA = (DENT_X - 10.0, WY, -9.0)
stink("fart", GMA[0] - 2.2, 0.3, GMA[2] - 0.6, T_WRONG, dur=0.7)
fireball("mega", GMA[0], 0.0, GMA[2] - 8.0, T_TOWN, size=6.0, dur=1.2, hold=T_GONE - 0.31)


def mushroom():
    cx, cz = GMA[0], -60.0
    for k in range(6):
        ball((cx + 0.6 * math.sin(k), 6 + k * 7, cz), 9 + k * 0.4, (110 - k * 4, 100 - k * 4, 95 - k * 4))
    for k in range(12):
        a = k * 2 * math.pi / 12
        ball((cx + math.cos(a) * 14, 50 + (k % 3) * 3, cz + math.sin(a) * 8), 16, random.choice([(120, 110, 105), (255, 140, 50), (140, 128, 120)]),
             "Neon" if k % 4 == 1 else "SmoothPlastic")
    ball((cx, 56, cz), 22, (150, 138, 130))


group_parts("mushroom", mushroom)
GROUPS["mushroom"] = {"type": "scale", "base": [GMA[0], 0, -60], "track": [[0, 0], [T_TOWN + 0.4, 0], [T_TOWN + 0.45, 0.3], [T_GONE + 0.2, 1.0], [99, 1.15]]}

# ================================================================== ground, street, sidewalks, scenery
ground(GRASS, patches=0)
road(-175, 0, 70, 0, w=12)
for k in range(-17, 7):
    block((k * 10.0, 0.13, 0.0), (4.0, 0.02, 0.3), (250, 210, 60))
sidewalk(-175, -8.5, 70, -8.5, w=5)
sidewalk(-175, 8.5, 70, 8.5, w=5)
# scorched ground revealed when the town goes
group_parts("scorch", lambda: [block((-55 + k * 26, 0.135 + 0.002 * k, -26 + (k % 2) * 6), (24, 0.02, 30), (60, 55, 52), "Slate") for k in range(5)])
shown("scorch", T_TOWN + 0.05, 99)


def town_scenery():
    for lx in range(-170, 70, 24):
        lamp(lx, 11.5, 9)
    for tx in range(-170, 70, 14):
        plain_tree(tx + random.uniform(-3, 3), 25 + random.uniform(0, 8), 1.2)
        bush(tx + 7, 13.2, 0.8)
    for k in range(12):
        plain_tree(-172 + k * 21, -44 - (k % 2) * 7, 1.5)
    for k in range(7):
        bx = PIZZA_X + 15.0 + k * 30.0
        if abs(bx - GAS_X) > 6:
            bush(bx, -15.5, 0.8)


group_parts("town", town_scenery)
shown("town", 0, T_TOWN + 0.05)


def burnt():
    for k in range(14):
        x = -170 + k * 17
        block((x, 1.6, 20 + (k % 3) * 4), (0.9, 3.2, 0.9), (50, 40, 35), "Wood")
    for k in range(6):
        smoke_col(-150 + k * 36, -40, 14)


group_parts("burnt", burnt)
shown("burnt", T_TOWN + 0.05, 99)
sky_clouds(30)
save(__file__)
