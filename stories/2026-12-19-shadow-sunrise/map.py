import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2219)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_SHADOW, T_DAD, T_FRIDGE, T_BUT, T_SUNRISE, T_OR = w(8), w(16), w(40), w(41), w(49), w(50)
T_MENACE, T_WOKE, T_GONE, T_MILOS2, T_SO, T_BOOM, T_SKY, T_EVERY, T_MILO3, T_HUGE, T_AND, T_GRIMM_OUT, T_BUT2 = \
    w(89), w(96), w(106), w(120), w(150), w(158), w(159), w(165), w(171), w(178), w(180), w(186), w(192)
OX, OY, OZ = ROOM
FZ = HZ + 7.0
SHADE = (14, 14, 20)
WARM = (255, 220, 140)


def norm(p):
    return [(q[0], q[1], q[2], q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


def flat_shadow(x, y, z, s=1.0, axis="z", lying=False):
    """a flat black person silhouette: on a wall facing +Z (axis z) or lying on the ground (lying=True)"""
    def B(cx, cy, sx, sy):
        if lying:
            block((x + cx, y, z - cy), (sx, 0.03, sy), SHADE)
        else:
            block((x + cx, y + cy, z), (sx, sy, 0.04), SHADE)
    B(0, 4.5 * s, 1.1 * s, 1.0 * s)
    B(0, 3.0 * s, 2.0 * s, 2.0 * s)
    B(-1.5 * s, 3.0 * s, 1.0 * s, 2.0 * s)
    B(1.5 * s, 3.0 * s, 1.0 * s, 2.0 * s)
    B(-0.5 * s, 1.0 * s, 0.95 * s, 2.0 * s)
    B(0.5 * s, 1.0 * s, 0.95 * s, 2.0 * s)


def glow_windows(hx, on=True):
    c = WARM if on else (25, 25, 35)
    for wx in (-4.5, 4.5):
        block((hx + wx, 4.4, FZ + 0.18), (2.5, 2.3, 0.06), c, "Neon" if on else "SmoothPlastic")


# ================================================================== ground, street, sidewalks
ground(GRASS, patches=0)
road(-80, 0, 110, 0, w=12)
for k in range(-8, 11):
    block((k * 10.0, 0.13, 0.0), (4.0, 0.02, 0.3), (250, 210, 60))
sidewalk(-80, -8.5, 110, -8.5, w=5)
sidewalk(-80, 8.5, 110, 8.5, w=5)
for lx in (-62, -14, 22, 54, 90):
    lamp(lx, 11.6, 9)
for tx in range(-78, 110, 13):
    plain_tree(tx + random.uniform(-3, 3), 25 + random.uniform(0, 8), 1.2)
for k in range(9):
    plain_tree(-75 + k * 22, -46 - (k % 2) * 6, 1.4)
sky_clouds(20)

# the moon (night shots)
ball((-120, 120, -380), 26, (240, 240, 225), "Neon")
for dx, dy, d in ((-5, 4, 6), (6, -5, 5), (2, 7, 3)):
    ball((-120 + dx, 120 + dy, -368), d, (210, 210, 200))
# the sun on the horizon (sunrise rule shot)
group_parts("sunrise", lambda: [ball((150, 6, -250), 46, (255, 170, 60), "Neon")])
shown("sunrise", T_BUT, T_OR)

# ================================================================== houses (fronts at z -17)
nice_house(GMA_X, (250, 225, 230), (170, 80, 110), z=HZ)
glow_windows(GMA_X)
# grandma's flat-roof garage
gx, gz = GAR
block((gx, GAR_TOP / 2 + 0.05, gz), (9.0, GAR_TOP - 0.1, 9.0), (240, 215, 220))
block((gx, GAR_TOP + 0.1, gz), (9.6, 0.3, 9.6), (170, 80, 110))
block((gx, 2.2, gz + 4.52), (6.0, 4.0, 0.06), (220, 220, 225))
for k in range(4):
    block((gx, 0.8 + k * 1.0, gz + 4.57), (5.8, 0.06, 0.04), (180, 180, 190))

nice_house(KAI_X, (200, 225, 250), (70, 100, 170), z=HZ)
glow_windows(KAI_X)
block((KAI_X, 0.07, -14.0), (3.0, 0.1, 6.0), (200, 195, 190), "Concrete")
# dad's lawn: half mowed stripes + lawn chair (dad sleeps in it)
for k in range(5):
    block((KAI_X + 2.5 + k * 1.2, 0.035 + 0.003 * k, -13.5), (1.1, 0.05, 5.0), (90, 170, 70) if k % 2 else (110, 190, 80), "Grass")
cx, cz = KAI_X - 5.5, -12.6
place(norm([("Block", (0, 1.2, 0), (1.8, 0.2, 1.8), (60, 150, 200)), ("Block", (0, 2.3, -0.95), (1.8, 2.0, 0.2), (60, 150, 200), "SmoothPlastic", (-12, 0, 0))]
           + [("Block", (lx, 0.6, lz), (0.15, 1.2, 0.15), (200, 200, 205), "Metal") for lx in (-0.8, 0.8) for lz in (-0.8, 0.8)]), cx, 0, cz, 0)
T_GRANDMA = w(27)
MOW0, MOW1 = (KAI_X + 3.6, 0.1, -13.3), (KAI_X + 9.6, 0.1, -13.3)
def mower():
    x, y, z = MOW0
    block((x, 0.75, z), (1.6, 0.7, 1.4), (200, 50, 40))
    block((x, 1.15, z), (0.9, 0.2, 0.9), (40, 40, 45))
    for dx in (-0.6, 0.6):
        for dz in (-0.75, 0.75):
            part("Cylinder", (x + dx, 0.35, z + dz), (0.2, 0.6, 0.6), (30, 30, 35), "SmoothPlastic", (0, 90, 0))
    seg((x - 0.7, 1.0, z), (x - 1.7, 2.6, z), 0.12, (60, 60, 65), "Metal")
    block((x - 1.75, 2.65, z), (0.14, 0.14, 1.2), (30, 30, 35))
group_parts("mower", mower)
smooth("mower", [(0, None), (T_DAD - 0.001, None), (T_DAD, (0, 0, 0)), (T_GRANDMA, (MOW1[0] - MOW0[0], 0, 0)), (T_GRANDMA + 0.001, None)])
group_parts("dad_flat", flat_shadow, cx + 0.2, 0.1, cz + 1.4, 0.95, "z", True)
shown("dad_flat", 0, T_SHADOW)

nice_house(RON_X, (225, 240, 210), (90, 140, 80), z=HZ)
glow_windows(RON_X)
# Ron's fridge in the front yard (gets eaten)
fx, fz = RON_X + 3.2, -12.4
def fridge():
    block((fx, 2.6, fz), (2.4, 5.0, 2.0), (240, 240, 245))
    block((fx + 1.25, 3.5, fz), (0.1, 1.2, 0.2), (180, 180, 190), "Metal")
    block((fx, 3.6, fz + 1.02), (2.3, 0.06, 0.05), (190, 190, 200))
    block((fx - 2.4, 2.6, fz + 1.0), (2.2, 4.6, 0.12), (230, 230, 240), "SmoothPlastic", (0, -60, 0))
    for k in range(3):
        block((fx, 1.4 + k * 1.3, fz + 0.2), (2.0, 0.08, 1.4), (200, 230, 255), "Glass")
        block((fx - 0.5 + 0.5 * k, 1.75 + k * 1.3, fz + 0.3), (0.6, 0.6, 0.6), random.choice([(240, 80, 70), (250, 210, 60), (120, 200, 90)]))
group_parts("fridge", fridge)
GROUPS["fridge"] = {"type": "scale", "base": [fx, 0.1, fz], "track": [[0, 1], [T_FRIDGE - 0.35, 1], [T_FRIDGE, 0.25], [T_FRIDGE + 0.1, 0]]}
# the body-swap demo: a man flat on Ron's wall (left of the door)
def wallman():
    wx, wz = RON_X - 5.0, -13.8
    block((wx, 3.2, wz - 0.3), (6.0, 6.2, 0.5), (230, 225, 215), "Brick")
    flat_shadow(wx, 0.5, wz - 0.02, 0.95)
    for ex in (-0.25, 0.25):
        block((wx + ex, 0.5 + 4.6 * 0.95, wz + 0.02), (0.2, 0.32, 0.03), (235, 238, 255), "Neon")
    block((wx, 0.5 + 4.15 * 0.95, wz + 0.02), (0.22, 0.26, 0.03), (235, 238, 255), "Neon")
group_parts("wallman", wallman)
shown("wallman", T_OR, w(61))

# Mr. Grimm's house: dark, boarded, dead tree
def grimm_house(lit):
    nice_house(GRIMM_X, (120, 115, 130), (55, 50, 65), z=HZ)
    for wx in (-4.5, 4.5):
        block((GRIMM_X + wx, 4.4, FZ + 0.2), (2.5, 2.3, 0.06), WARM if lit else (20, 20, 28), "Neon" if lit else "SmoothPlastic")
        if not lit:
            for k in (-1, 1):
                block((GRIMM_X + wx, 4.4 + k * 0.5, FZ + 0.28), (3.0, 0.35, 0.08), (110, 80, 55), "Wood", (0, 0, 12 * k))
group_parts("grimm_dark", grimm_house, False)
shown("grimm_dark", 0, T_GRIMM_OUT - 1.4)
group_parts("grimm_lit", grimm_house, True)
shown("grimm_lit", T_GRIMM_OUT - 1.4, 99)
# silhouette with a top hat in the dark window (until the end)
def grimm_window():
    flat_shadow(GRIMM_X - 4.5, 3.0, FZ + 0.27, 0.42)
    block((GRIMM_X - 4.5, 5.25, FZ + 0.27), (0.5, 0.45, 0.04), SHADE)
    for ex in (-0.12, 0.12):
        block((GRIMM_X - 4.5 + ex, 3.0 + 4.6 * 0.42, FZ + 0.31), (0.09, 0.13, 0.03), (235, 238, 255), "Neon")
group_parts("grimm_win", grimm_window)
shown("grimm_win", 0, T_EVERY)
def dead_tree(x, z):
    vcyl(x, 0, z, 9, 0.9, (70, 55, 45), "Wood")
    for a, h in ((30, 6.0), (150, 7.5), (260, 5.0), (80, 8.2)):
        seg((x, h, z), (x + 3.2 * math.cos(math.radians(a)), h + 2.2, z + 1.5 * math.sin(math.radians(a))), 0.35, (70, 55, 45), "Wood")
dead_tree(GRIMM_X - 12, -13.0)
for k in range(9):
    block((GRIMM_X - 8 + k * 2.0, 1.0, -11.2), (0.25, 2.0, 0.25), (40, 40, 45), "Metal")
block((GRIMM_X, 1.8, -11.2), (16.2, 0.2, 0.2), (40, 40, 45), "Metal")

# ================================================================== the parade: Kai's bike (Milo's shadow rides it)
BIKE0, BIKE1 = (40.0, 0.1, 6.4), (22.0, 0.1, 6.4)
def bike():
    x, y, z = BIKE0
    for dx in (-1.3, 1.3):
        part("Cylinder", (x + dx, 0.85, z), (0.25, 1.5, 1.5), (235, 235, 240), "SmoothPlastic", (0, 90, 0))
        part("Cylinder", (x + dx, 0.85, z), (0.27, 0.5, 0.5), (255, 80, 80), "Neon", (0, 90, 0))
    seg((x - 1.3, 0.85, z), (x, 1.6, z), 0.2, (255, 70, 70), "Neon")
    seg((x + 1.3, 0.85, z), (x, 1.6, z), 0.2, (255, 70, 70), "Neon")
    seg((x - 1.3, 0.85, z), (x - 1.1, 2.4, z), 0.15, (40, 40, 45))
    block((x - 1.1, 2.45, z), (0.15, 0.15, 1.4), (40, 40, 45))
    block((x + 0.4, 1.75, z), (1.0, 0.2, 0.6), (30, 30, 35))
group_parts("bike", bike)
smooth("bike", [(0, None), (T_MILOS2 - 0.001, None), (T_MILOS2, (0, 0, 0)), (T_MILOS2 + 2.6, (BIKE1[0] - BIKE0[0], 0, 0)), (T_SO, None)])

# ================================================================== fireworks
PX, PY, PZ = PILE
def pile():
    block((PX, 0.5, PZ), (3.0, 0.8, 2.0), (180, 60, 50))
    for k in range(9):
        vcyl(PX - 1.0 + (k % 3) * 1.0, 0.9, PZ - 0.6 + (k // 3) * 0.6, 1.6 + (k % 2) * 0.6, 0.35, random.choice([(230, 50, 50), (60, 120, 230), (250, 210, 60)]))
    block((PX - 0.8, 0.5, PZ + 1.02), (1.2, 0.5, 0.04), (250, 250, 250))
group_parts("pile", pile)
shown("pile", T_SO, T_BOOM + 0.05)
BURSTS = [(-6, 48, -30, (255, 80, 80)), (14, 58, -40, (90, 200, 255)), (32, 50, -28, (255, 220, 70)), (2, 66, -50, (180, 110, 255)),
          (24, 70, -55, (120, 255, 140)), (-16, 60, -45, (255, 150, 60))]
for k, (bx, by, bz, col) in enumerate(BURSTS):
    t0 = T_BOOM - 0.45 + 0.05 * k
    gid = f"rocket{k}"
    group_parts(gid, lambda bx=bx, col=col: [vcyl(PX, 0.9, PZ, 1.4, 0.3, col, "Neon"), ball((PX, 0.6, PZ), 0.6, (255, 230, 150), "Neon")])
    smooth(gid, [(0, None), (t0 - 0.001, None), (t0, (0, 0, 0)), (T_BOOM + 0.05 * k, (bx - PX, by, bz - PZ)), (T_BOOM + 0.05 * k + 0.001, None)])
    def burst(bx=bx, by=by, bz=bz, col=col):
        ball((bx, by, bz), 3.0, (255, 255, 230), "Neon")
        for j in range(14):
            a = j * 2 * math.pi / 14
            for r in (4.0, 7.0):
                ball((bx + r * math.cos(a), by + r * math.sin(a), bz), 1.4 if r < 5 else 1.0, col, "Neon")
    tb = T_BOOM + 0.05 * k
    group_parts(f"burst{k}", burst)
    GROUPS[f"burst{k}"] = {"type": "scale", "base": [bx, by, bz], "track": [[0, 0], [tb - 0.001, 0], [tb, 0.3], [tb + 0.25, 1.2], [T_EVERY, 1.35], [T_EVERY + 0.3, 0]]}

# dark puffs where the shadows get sucked back into the houses
for k, hx in enumerate((GMA_X, KAI_X, RON_X, GRIMM_X)):
    poof(f"suck{k}", hx, 0.4, FZ + 1.5, T_EVERY + 0.55 + 0.08 * k, size=1.0, dur=0.6)

# ================================================================== Kai & Milo's bedroom (at ROOM)
block((OX, 0.05, OZ - 1), (16, 0.1, 12), (170, 130, 95), "WoodPlanks")
block((OX - 3, 0.12, OZ - 1.5), (6.0, 0.04, 4.0), (90, 120, 200), "Fabric")
block((OX, 4.5, OZ - 6.1), (16, 9, 0.4), (110, 130, 190))
block((OX - 8.1, 4.5, OZ - 1), (0.4, 9, 12), (100, 120, 180))
block((OX + 8.1, 4.5, OZ - 1), (0.4, 9, 12), (100, 120, 180))
block((OX, 9.1, OZ - 1), (16.6, 0.3, 12.4), (235, 235, 240))
# Milo's bed (head at the back wall)
bx, bz = OX - 2.8, OZ - 3.4
block((bx, 0.6, bz), (3.2, 1.0, 5.2), (240, 240, 245))
block((bx, 1.2, bz), (3.0, 0.2, 5.0), (250, 250, 250))
block((bx, 2.0, bz - 2.55), (3.4, 3.8, 0.25), (150, 100, 60), "Wood")
block((bx, 1.4, bz + 1.2), (3.1, 0.3, 2.6), (240, 120, 80), "Fabric")
block((bx, 1.45, bz - 1.8), (2.0, 0.4, 0.9), (255, 255, 255))
# Milo's own shadow on the wall (gone at GONE, back when it flies home)
group_parts("milo_wall", flat_shadow, OX - 0.9, 1.5, OZ - 5.88, 0.55)
smooth("milo_wall", [(0, (0, 0, 0)), (T_GONE - 0.02, (0, 0, 0)), (T_GONE, None), (T_MILO3 + 0.75, None), (T_MILO3 + 0.751, (0, 0, 0))])
# scribbles (the menace)
for k in range(7):
    block((OX + 1.0 + (k % 4) * 1.1, 2.2 + (k // 4) * 1.6 + 0.3 * math.sin(k), OZ - 5.86 - 0.004 * k), (1.0, 0.12, 0.03), random.choice([(20, 20, 25), (230, 60, 60), (40, 160, 80)]),
          "SmoothPlastic", (0, 0, random.uniform(-40, 40)))
# window (closed until GONE: then open + curtains flap)
WX = OX + 4.2
block((WX, 5.0, OZ - 5.86), (3.6, 3.2, 0.1), (250, 250, 250))
block((WX, 5.0, OZ - 5.8), (3.2, 2.8, 0.05), (20, 30, 70), "Neon")
group_parts("glass", lambda: block((WX, 5.0, OZ - 5.74), (3.2, 2.8, 0.06), (150, 190, 230), "Glass"))
shown("glass", 0, T_GONE)
for sx in (-1, 1):
    gid = f"curtain{sx}"
    wag(gid, lambda sx=sx: block((WX + sx * 2.1, 5.0, OZ - 5.6), (0.9, 3.6, 0.1), (240, 200, 80), "Fabric"), (WX + sx * 2.1, 6.8, OZ - 5.6), 0, amp=14, freq=1.4, axis="x")
    GROUPS[gid]["on"] = [T_GONE, T_MILO3 + 0.8]
# Kai's chair + desk lamp + the clock
cx, cz = OX + 3.6, OZ - 1.0
place(norm([("Block", (0, 1.5, 0), (2.0, 0.2, 2.0), (60, 60, 70)), ("Block", (0, 2.7, -1.0), (2.0, 2.2, 0.25), (60, 60, 70))]
           + [("Block", (lx, 0.75, lz), (0.2, 1.5, 0.2), (40, 40, 45), "Metal") for lx in (-0.8, 0.8) for lz in (-0.8, 0.8)]), cx, 0, cz, -25)
block((OX + 6.2, 1.5, OZ - 4.0), (2.4, 0.2, 2.4), (150, 100, 60), "Wood")
block((OX + 6.2, 0.75, OZ - 4.0), (0.3, 1.5, 0.3), (150, 100, 60), "Wood")
sign((OX + 6.2, 2.25, OZ - 4.0), (1.8, 0.9, 0.5), "11:59", (255, 60, 60), (20, 20, 25), yaw=180)
group_parts("clock2", lambda: sign((OX + 6.2, 2.25, OZ - 3.73), (1.8, 0.9, 0.06), "5:58", (255, 60, 60), (20, 20, 25), yaw=180))
shown("clock2", T_WOKE - 0.1, 99)
block((OX - 6.0, 6.0, OZ - 5.88), (2.2, 2.8, 0.04), (230, 70, 70))
block((OX - 6.0, 6.0, OZ - 5.84), (1.4, 1.4, 0.03), (250, 220, 70))
ball((OX, 8.7, OZ - 1), 1.4, (255, 240, 200), "Neon")
# Kai's own shadow lying behind him at the end (stands up at "shadow")
group_parts("kai_flat", flat_shadow, KAI_X + 2.2, 0.32, -7.4, 0.75, "z", True)
shown("kai_flat", w(192), w(201))
save(__file__)
