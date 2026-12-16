import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1616)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_SKY, T_HE, T_SHAMPOO, T_HE2, T_BOWL, T_SO, T_THEN, T_LIVE, T_TOM, T_PIZZA, T_PIZZA2, T_BUT = w(11), w(12), w(15), w(17), w(20), w(23), w(33), w(40), w(43), w(49), w(50), w(54)
T_AND, T_BOUNCY, T_BOING, T_AND2, T_SHARKS, T_SHARKS2, T_OKAY, T_MY, T_BREAK, T_UMB, T_BOOM, T_THE = w(58), w(59), w(60), w(61), w(62), w(63), w(69), w(72), w(78), w(82), w(83), w(84)
T_OCEAN, T_THEO, T_SO2, T_A, T_SCHOOL, T_AND3, T_FELL, T_HOUSE = w(92), w(93), w(99), w(108), w(114), w(115), w(118), w(121)

SX, SZ = STUDIO
RX, RZ = BEDROOM
DX, DZ = HALLWAY
SIDE_Y = 0.3

# ================================================================== props
def shark_parts(s=1.0):
    g, wb = (120, 135, 150), (240, 240, 245)
    p = [("Block", (0, 0, 0), (6.0, 2.0, 2.0), g), ("Block", (-0.2, -0.6, 0), (5.2, 0.8, 1.9), wb), ("Ball", (-3.0, 0.0, 0), (2.0, 1.9, 1.9), g),
         ("Block", (0.4, 1.5, 0), (1.6, 1.6, 0.3), g, (0, 0, -30)), ("Block", (3.6, 0.6, 0), (1.4, 0.4, 0.3), g, (0, 0, 40)),
         ("Block", (3.6, -0.5, 0), (1.2, 0.4, 0.3), g, (0, 0, -40)), ("Block", (0, -0.6, 1.0), (1.2, 0.3, 0.8), g, (30, 0, 0))]
    for sz in (-1, 1):
        p += [("Ball", (-2.9, 0.4, sz * 0.95), (0.35, 0.35, 0.1), (20, 20, 20)), ("Block", (-3.0, -0.35, sz * 0.9), (1.6, 0.2, 0.12), (60, 20, 25))]
        for k in range(4):
            p.append(("Block", (-3.6 + k * 0.38, -0.2, sz * 0.97), (0.16, 0.22, 0.06), (255, 255, 255), (0, 0, 45)))
    out = []
    for q in p:
        r = q[4] if len(q) > 4 else (0, 0, 0)
        out.append((q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", r))
    return out


def pizza(x, y, z, a):
    block((x, y, z), (1.6, 0.12, 1.6), (245, 200, 80), "SmoothPlastic", (0, a, 0))
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    block((x + 0.8 * sa, y + 0.05, z + 0.8 * ca), (1.7, 0.3, 0.35), (200, 130, 60), "SmoothPlastic", (0, a, 0))
    for dx, dz in ((-0.3, -0.2), (0.35, 0.1), (0.0, 0.45)):
        part("Cylinder", (x + dx * ca + dz * sa, y + 0.08, z - dx * sa + dz * ca), (0.05, 0.42, 0.42), (200, 40, 40), "SmoothPlastic", (0, 0, 90))


def bottle(x, y, z, c, a):
    block((x, y, z), (0.7, 1.4, 0.45), c, "SmoothPlastic", (a, 0, a * 0.5))
    block((x, y + 0.85, z), (0.35, 0.3, 0.3), (250, 250, 250), "SmoothPlastic", (a, 0, a * 0.5))


def bowl_ball(x, y, z):
    ball((x, y, z), 1.3, (35, 35, 70), "Metal")
    for k in range(3):
        ball((x - 0.2 + k * 0.2, y + 0.45, z + 0.45 - abs(k - 1) * 0.1), 0.2, (10, 10, 15))


def rain_column(gid, t0, t1, builder, n, x0, x1, z0, z1, h0, h1, drop, seed):
    """a tall column of falling things; the group slides down `drop` studs between t0 and t1 (things sink into the ground)."""
    rr = random.Random(seed)

    def b():
        for k in range(n):
            builder(rr.uniform(x0, x1), rr.uniform(h0, h1), rr.uniform(z0, z1), rr, k)
    group_parts(gid, b)
    smooth(gid, [(0, None), (t0 - 0.001, None), (t0, (0, 0, 0)), (t1, (0, -drop, 0)), (t1 + 0.001, None)])


# ================================================================== TV STUDIO
block((SX, -0.5, SZ), (40, 1, 30), (60, 60, 70))
block((SX, 0.02, SZ - 2), (30, 0.04, 18), (45, 45, 55))
block((SX, 12.0, SZ - 10.3), (44, 24, 0.6), (70, 85, 140))
block((SX, 15.0, SZ - 9.98), (44, 0.5, 0.04), (120, 140, 200))
block((SX, 0.9, SZ - 9.98), (44, 1.8, 0.04), (50, 60, 100))
block((SX + 3.0, 6.2, SZ - 9.9), (14.0, 8.0, 0.2), (40, 120, 220), "Neon")      # weather screen
for bx, bz, sx_, sz_ in ((-2.5, 0, 4.5, 2.6), (2.2, 1.0, 3.6, 3.0), (6.4, -1.0, 3.0, 2.0)):
    block((SX + 3.0 + bx, 6.0 + bz, SZ - 9.75), (sx_, sz_, 0.06), (80, 190, 90))
ball((SX + 7.6, 9.0, SZ - 9.7), 1.8, (255, 220, 60), "Neon")
for k in range(3):
    ball((SX - 0.8 + k * 0.9, 8.8 + (k % 2) * 0.3, SZ - 9.7), 1.3, (250, 250, 250))
sign((SX + 3.0, 11.2, SZ - 9.85), (8.0, 1.4, 0.1), "WEATHER", (255, 255, 255), (220, 60, 40), yaw=180)
block((SX - 9.5, 7.6, SZ - 9.95), (7.4, 5.0, 0.1), (200, 40, 40))
sign((SX - 9.5, 9.2, SZ - 9.86), (3.6, 1.3, 0.04), "RULE:", (255, 240, 120), (200, 40, 40), yaw=180)
sign((SX - 9.5, 7.7, SZ - 9.86), (6.8, 1.2, 0.04), "ONLY DAD DOES", (255, 255, 255), (200, 40, 40), yaw=180)
sign((SX - 9.5, 6.4, SZ - 9.86), (6.8, 1.2, 0.04), "THE WEATHER!", (255, 255, 255), (200, 40, 40), yaw=180)
group_parts("onair", lambda: sign((SX - 6.5, 13.4, SZ - 9.95), (4.2, 1.3, 0.1), "ON AIR", (255, 255, 255), (230, 30, 30), yaw=180))
shown("onair", 0)
for sx_ in (-1, 1):                                   # lights on stands
    vcyl(SX + sx_ * 13.0, 0.0, SZ + 4.0, 9.0, 0.3, (40, 40, 45), "Metal")
    block((SX + sx_ * 13.0, 9.4, SZ + 4.0), (1.6, 1.2, 1.2), (30, 30, 35), "Metal")
    block((SX + sx_ * 13.0, 9.4, SZ + 3.38), (1.3, 0.9, 0.05), (255, 250, 220), "Neon")
block((SX - 7.0, 1.6, SZ - 3.0), (6.0, 3.2, 2.4), (200, 205, 215))                     # news desk
block((SX - 7.0, 3.25, SZ - 3.0), (6.4, 0.1, 2.8), (40, 110, 200))
sign((SX - 7.0, 1.7, SZ - 1.78), (5.0, 1.2, 0.06), "TOWN NEWS", (255, 255, 255), (40, 110, 200), yaw=180)

# ================================================================== banned door (hallway)
block((DX, -0.5, DZ), (20, 1, 20), (180, 180, 185))
block((DX, 6.0, DZ - 4.25), (20, 12, 0.5), (215, 210, 200))
block((DX, 3.6, DZ - 3.95), (4.2, 7.4, 0.12), (250, 250, 250))
block((DX, 3.5, DZ - 3.8), (3.6, 7.0, 0.12), (120, 80, 50))
ball((DX + 1.4, 3.4, DZ - 3.65), 0.3, (230, 200, 70), "Metal")
sign((DX, 5.2, DZ - 3.7), (3.0, 1.6, 0.06), "NO THEO!", (220, 30, 30), (255, 255, 255), yaw=180)
sign((DX + 5.0, 8.0, DZ - 3.95), (5.0, 1.2, 0.1), "STUDIO A", (255, 255, 255), (35, 40, 60), yaw=180)

# ================================================================== THEO'S BEDROOM
block((RX, -0.5, RZ), (24, 1, 20), (170, 120, 80))
block((RX, 0.02, RZ - 1), (12, 0.04, 8), (90, 150, 220))
block((RX, 7.0, RZ - 7.25), (24, 14, 0.5), (150, 200, 240))
for sx_ in (-1, 1):
    block((RX + sx_ * 11.75, 7.0, RZ - 1.0), (0.5, 14, 13), (150, 200, 240))
block((RX - 6.5, 1.0, RZ - 4.5), (6.0, 1.6, 4.0), (220, 60, 60))                        # bed
block((RX - 6.5, 1.9, RZ - 6.3), (6.0, 2.6, 0.5), (130, 80, 50))
block((RX - 7.8, 2.0, RZ - 4.5), (2.2, 0.5, 2.6), (250, 250, 250))
block((RX + 6.0, 6.5, RZ - 6.95), (5.0, 4.2, 0.1), (250, 250, 250))
block((RX + 6.0, 6.5, RZ - 6.86), (4.4, 3.6, 0.06), (170, 215, 245), "Glass")
sign((RX + 0.5, 7.8, RZ - 6.95), (5.6, 2.0, 0.1), "THEO'S WEATHER", (40, 40, 40), (230, 200, 140), yaw=180)
sign((RX - 6.0, 8.0, RZ - 6.95), (3.0, 3.6, 0.08), "GAME ON", (255, 255, 255), (130, 60, 200), yaw=180)
for a in (0, 120, 240):                              # tablet on a tripod
    seg((RX + 4.6, 2.6, RZ + 3.5), (RX + 4.6 + 0.9 * math.sin(math.radians(a)), 0.05, RZ + 3.5 + 0.9 * math.cos(math.radians(a))), 0.1, (40, 40, 45))
block((RX + 4.6, 3.3, RZ + 3.5), (1.4, 1.0, 0.12), (30, 30, 35))
block((RX + 4.6, 3.3, RZ + 3.43), (1.25, 0.85, 0.02), (90, 160, 230), "Neon")

# ================================================================== TOWN
block((0, -0.5, 0), (400, 1, 300), (98, 165, 72), "Grass")
road(-80, 0, 50, 0, 14)
sidewalk(-80, -10, 50, -10, 5)
sidewalk(-80, 10, 50, 10, 5)
for hx, wall, roof in ((HOME_X, (110, 160, 230), (60, 70, 90)), (2.0, (250, 230, 170), (170, 80, 60)), (24.0, (190, 230, 190), (80, 110, 70)), (-42.0, (240, 200, 210), (120, 60, 80))):
    nice_house(hx, wall, roof, z=-20.0)
    for side in (-1, 1):
        bush(hx + side * 9.5, -13.6, 0.9)
for lx in (-55, -31, -9, 36):
    lamp(lx, -12.6)
for i in range(14):
    cloud(random.uniform(-120, 120), random.uniform(60, 90), random.uniform(-160, -40), random.uniform(1.0, 1.6))
# beach + ocean to the east
block((OCEAN_X - 6, 0.05, 0), (14, 0.2, 300), (240, 220, 160))
block((OCEAN_X + 70, 0.08, 0), (130, 0.3, 300), (60, 140, 220))
for k in range(8):
    block((OCEAN_X + 2 + k * 9, 0.26, random.uniform(-40, 20)), (5, 0.05, 1.0), (240, 250, 255))
for k in range(5):
    plain_tree(random.uniform(-90, 40), random.uniform(-60, -36), random.uniform(1.0, 1.4))

# showers = shampoo (bottles + bubbles), around the lady
LX_, LZ_ = LADY
rain_column("shampoo", T_SKY, T_HE2, lambda x, y, z, rr, k: bottle(x, y, z, [(250, 120, 180), (60, 190, 200), (250, 200, 60)][k % 3], rr.uniform(-40, 40)),
            70, LX_ - 10, LX_ + 10, LZ_ - 6, LZ_ + 8, 8, 34, 26, 1)


def foam():
    rr = random.Random(2)
    for k in range(60):
        ball((LX_ + rr.uniform(-9, 9), SIDE_Y + rr.uniform(0, 0.8), LZ_ + rr.uniform(-2, 12)), rr.uniform(0.8, 1.8), (255, 255, 255))
    for k in range(9):                                # suds on her head (above the face)
        a = k * 2 * math.pi / 9
        ball((LX_ + math.cos(a) * 0.7, SIDE_Y + 5.4 + (k % 3) * 0.25, LZ_ + math.sin(a) * 0.7), 0.9, (255, 255, 255))


group_parts("foam", foam)
shown("foam", T_SHAMPOO, T_HE2)
# hail = bowling balls, around the man
MX_, MZ_ = MAN
rain_column("hail", T_BOWL - 0.3, T_SO, lambda x, y, z, rr, k: bowl_ball(x, y, z) if (abs(x - MX_) > 2.6 or abs(z - MZ_) > 2.6) else None, 40, MX_ - 9, MX_ + 9, MZ_ - 4, MZ_ + 4, 6, 36, 30, 3)
group_parts("hail_ground", lambda: [bowl_ball(MX_ + random.uniform(-8, 8), 0.75, MZ_ + random.uniform(1.5, 6)) for k in range(14)])
shown("hail_ground", T_BOWL + 0.25, T_SO)
# pizza rain over the kids
K1X = (KID1[0] + KID2[0]) / 2
rain_column("pizza", T_PIZZA - 0.1, T_BUT, lambda x, y, z, rr, k: pizza(x, y, z, rr.uniform(0, 180)), 70, K1X - 11, K1X + 11, -14, -3, 4, 34, 28, 5)
group_parts("pizza_ground", lambda: [pizza(K1X + random.uniform(-10, 10), 0.4, random.uniform(-8.5, -2), random.uniform(0, 180)) for k in range(24)])
shown("pizza_ground", T_PIZZA2, T_OKAY)
# bouncy balls: each bounces along the street
for k in range(16):
    gid = "bb%d" % k
    bx, bz = -16 + k * 2.6 + random.uniform(-1, 1), random.uniform(-6, 6)
    c = [(250, 60, 60), (60, 160, 250), (250, 210, 50), (90, 220, 90), (240, 110, 220)][k % 5]
    group_parts(gid, lambda bx=bx, bz=bz, c=c: ball((bx, 1.3, bz), 2.4, c))
    keys = [(0, None), (T_AND - 0.001, None)]
    t, h, ph = T_AND, 18.0 + random.uniform(0, 8), random.uniform(0, 0.3)
    keys.append((t, (0, h, 0)))
    t += 0.35 + ph
    while t < T_AND2 + 1.0:
        keys.append((t, (0, 0, 0)))
        hh = h * 0.6
        keys.append((t + 0.22, (random.uniform(-1, 1), hh, 0)))
        t += 0.44
        h = max(4.0, hh)
    keys += [(T_SHARKS2, (0, 0, 0)), (T_OKAY, (0, 0, 0)), (T_OKAY + 0.001, None)]
    smooth(gid, keys)
group_parts("balls_ground", lambda: [ball((random.uniform(-20, 25), 1.3, random.uniform(-7, 7)), 2.4, [(250, 60, 60), (60, 160, 250), (250, 210, 50)][k % 3]) for k in range(14)])
shown("balls_ground", T_SHARKS2, T_OKAY)

# sharks: fall slowly over the town, bounce off the umbrella into the ocean
SHARKS = [(-14, 40, -6), (-3, 46, 3), (9, 38, -9), (17, 48, 4), (-21, 52, 7), (4, 54, -3), (23, 42, -5)]
for k, (x, y, z) in enumerate(SHARKS):
    gid = "sh%d" % k
    group_parts(gid, lambda x=x, y=y, z=z: place(shark_parts(1.7), x, y, z, 0))
    top = CANOPY_Y + 5.0 - 0.29 * math.hypot(x, z) - y
    smooth(gid, [(0, None), (T_SHARKS - 0.001, None), (T_SHARKS, (0, 0, 0)), (T_BOOM + 0.15, (0, -(y - 34), 0)),
                 (T_BOOM + 0.45 + 0.05 * k, (2.0, top, 0)), (T_BOOM + 0.95 + 0.05 * k, (14.0, top + 10.0, 0)),
                 (T_OCEAN + 0.1, (OCEAN_X + 25 - x + k * 3, -y + 0.4, z * 0.5)), (T_OCEAN + 0.101, None)], wobble=0.25)


def splashes():
    rr = random.Random(8)
    for k in range(7):
        x, z = OCEAN_X + 22 + k * 3 + rr.uniform(-2, 2), rr.uniform(-6, 6)
        for j in range(6):
            a = j * math.pi / 3
            ball((x + math.cos(a) * 1.5, 1.2 + (j % 2), z + math.sin(a) * 1.5), 1.4, (240, 250, 255))


group_parts("splash", splashes)
GROUPS["splash"] = {"type": "scale", "base": [OCEAN_X + 30, 0.5, 0], "track": [[0, 0], [T_OCEAN - 0.15, 0], [T_OCEAN, 0.6], [T_OCEAN + 0.25, 1.1], [T_THEO, 0.9], [T_THEO + 0.01, 0]]}


def umbrella():
    for k in range(12):
        c = (220, 40, 40) if k % 2 == 0 else (250, 250, 250)
        place([("Block", (0, 0, -13.5), (12.0, 0.5, 27.0), c, "SmoothPlastic", (-16, 0, 0))], 0, CANOPY_Y, 0, k * 30)
    ball((0, CANOPY_Y + 4.2, 0), 2.2, (220, 40, 40))
    vcyl(0, 0.1, 0, CANOPY_Y + 4, 1.0, (60, 60, 65), "Metal")
    part("Cylinder", (0, 0.6, 0), (0.4, 3.0, 3.0), (60, 60, 65), "Metal", (0, 0, 90))


group_parts("umbrella", umbrella)
smooth("umbrella", [(0, None), (T_BOOM - 0.25, None), (T_BOOM - 0.249, (0, 40, 0)), (T_BOOM, (0, 0, 0)), (T_THEO, (0, 0, 0)), (T_THEO + 0.001, None)])
poof("p_umb", 0, 0, 0, T_BOOM, 3.0, 0.7)

# the school falls on our house


def school():
    x, z, y = HOME_X, -20.0, 0.0
    block((x, y + 7.0, z), (24, 10, 16), (190, 80, 60), "Brick")
    block((x, y + 12.3, z), (25, 0.8, 17), (230, 230, 230))
    sign((x, y + 10.6, z + 8.06), (9.0, 1.6, 0.1), "SCHOOL", (255, 255, 255), (40, 90, 170), yaw=180)
    for k in range(4):
        block((x - 9 + k * 6, y + 6.4, z + 8.04), (3.0, 2.6, 0.1), (170, 215, 245), "Glass")
    block((x, y + 3.2, z + 8.04), (3.6, 3.6, 0.1), (110, 70, 45))
    vcyl(x + 9, y + 12.7, z + 4, 3.0, 0.2, (200, 200, 200), "Metal")
    block((x + 9.9, y + 15.0, z + 4), (1.6, 1.0, 0.08), (220, 40, 40))


group_parts("school", school)
T_LAND = T_FELL + 0.25
smooth("school", [(0, None), (T_AND3 - 0.001, None), (T_AND3, (0, 60, 0)), (T_LAND, (0, 2.5, 0)), (T_LAND + 0.12, (0, 1.6, 0)), (T_LAND + 0.25, (0, 2.0, 0))],
       jitter=[T_LAND, T_LAND + 0.4, 0.4])
poof("p_school", HOME_X, 0, -11.0, T_LAND, 2.4, 0.9)

# ================================================================== speech bubbles (studio + bedroom)
DAX, DAZ = SX + DAD[0], SZ + DAD[1]
THX, THZ = SX + THEO[0], SZ + THEO[1]
bubble("b_show", DAX + 0.5, 7.6, DAZ + 0.8, "SHOWERS!", T_HE, T_SHAMPOO, wd=4.0, tail=-1)
bubble("b_hail", DAX + 0.5, 7.6, DAZ + 0.8, "HAIL!", T_HE2, T_BOWL, wd=3.0, tail=-1)
bubble("b_pizza", THX, 5.8, THZ + 0.8, "100% PIZZA!", T_TOM, T_PIZZA2, wd=4.8, tail=1)
bubble("b_bouncy", THX, 5.8, THZ + 0.8, "BOUNCY BALLS!", T_AND, T_BOING, wd=5.2, tail=1)
bubble("b_sharks", THX, 5.8, THZ + 0.8, "...SHARKS!", T_AND2, T_SHARKS2, wd=4.4, tail=1)
bubble("b_umb", DAX + 0.3, 7.8, DAZ + 0.8, "ONE GIANT UMBRELLA!", T_BREAK, T_BOOM, wd=6.4, tail=-1)
bubble("b_school", RX + 0.6, 5.6, RZ - 0.6, "NO SCHOOL!", T_A, T_AND3, wd=4.2, tail=-1)
bubble("b_boing", 2.0, 9.0, 2.0, "BOING!", T_BOING, T_AND2, wd=3.6, tail=1)

save(__file__)
