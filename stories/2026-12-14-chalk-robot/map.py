import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=77)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
HIDE = [0, -400, 0]


def smooth(gid, keys, **extra):
    tr = [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys]
    tr.append([99, tr[-1][1]])
    GROUPS[gid] = dict({"type": "move", "track": tr}, **extra)


def static(gid):
    GROUPS[gid] = {"type": "move", "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]]}


def shown(t0, t1=None, off=(0, 0, 0)):
    k = [(0, None), (t0 - 0.001, None), (t0, off)]
    if t1 is not None:
        k += [(t1 - 0.001, off), (t1, None)]
    return k


# ------------------------------------------------------------------ timing
T_COMES, T_DRAW1, T_CUP, T_EAT, T_DRAW2, T_SKATE, T_RIDE, T_BUT = w(8), w(11), w(13), w(14), w(16), w(18), w(19), w(22)
T_NEVER, T_EVERY, T_UNTIL, T_LEO2, T_ROBOT, T_A, T_GIANT, T_STOMP = w(26), w(32), w(35), w(37), w(40), w(41), w(42), w(44)
T_IT, T_KICK, T_SKY, T_IT2, T_PICK, T_BUS, T_NOBODY, T_THEN = w(45), w(46), w(53), w(54), w(55), w(59), w(60), w(64)
T_RUBY, T_GRAB, T_AND, T_ERASER, T_SHE, T_ERASED, T_POOF, T_CHEER = w(68), w(69), w(72), w(76), w(77), w(78), w(81), w(82)
T_BUT2, T_LEFT, T_SO, T_UNI, T_A2, T_REALLY2, T_BIG = w(84), w(91), w(92), w(96), w(97), w(99), w(100)

ground(patches=0)
for i in range(120):
    gx, gz = random.uniform(-170, 170), random.uniform(-170, 170)
    if not (-45 < gx < 45 and -60 < gz < 36):
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)), random.choice([(92, 158, 68), (104, 172, 78)]),
              "Grass", (0, random.uniform(0, 90), 0))
TRIM, GLASS = (250, 250, 250), (160, 210, 240)

# ================================================================== blacktop playground
block((0, 0.07, -19.0), (72, 0.1, 66), (62, 64, 70), "Asphalt")                                         # top 0.12
block((0, 0.08, -19.0), (73, 0.1, 67), (225, 220, 205), "Concrete")                                    # curb rim (top 0.13 under? no: see below)
P.pop()                                                                                                 # (rim removed: would z-fight the blacktop)
for sx in (-1, 1):                                                                                      # painted court lines
    block((sx * 20, 0.125, -30), (0.3, 0.01, 26), (240, 240, 240), "SmoothPlastic")
block((0, 0.125, -43), (40.3, 0.01, 0.3), (240, 240, 240), "SmoothPlastic")
part("Cylinder", (0, 0.124, -30), (0.01, 10, 10), (240, 240, 240), "SmoothPlastic", (0, 0, 90))
part("Cylinder", (0, 0.126, -30), (0.01, 9.4, 9.4), (62, 64, 70), "SmoothPlastic", (0, 0, 90))
for k in range(8):                                                                                      # hopscotch
    hx, hz = 27.0 + (1.3 if k in (3, 6) else (-1.3 if k in (2, 5) else 0)), -18 - k * 2.2 + (2.2 if k in (3, 6) else 0)
    if k in (2, 5):
        hz -= 0.0
    block((hx, 0.125, hz), (2.1, 0.01, 2.1), [(250, 150, 190), (150, 210, 250), (250, 230, 120), (170, 240, 170)][k % 4], "SmoothPlastic")
for k, (sx, sz, col) in enumerate([(-30, -12, (250, 220, 90)), (31, -40, (250, 150, 190)), (-28, 9, (150, 210, 250)), (6, 10, (170, 240, 170)), (-6, -44, (250, 190, 120))]):
    part("Cylinder", (sx, 0.125 + k * 0.004, sz), (0.01, 2.6, 2.6), col, "SmoothPlastic", (0, 0, 90))  # small chalk suns
    for a in range(8):
        r = math.radians(a * 45)
        block((sx + 2.0 * math.cos(r), 0.125 + k * 0.004, sz + 2.0 * math.sin(r)), (0.9, 0.01, 0.25), col, "SmoothPlastic", (0, -a * 45, 0))
# basketball hoop
vcyl(-30, 0.12, -47, 11, 0.5, (90, 90, 95), "Metal")
block((-30, 11.0, -46.0), (0.4, 0.4, 2.4), (90, 90, 95), "Metal")
block((-30, 12.0, -44.7), (6.0, 3.6, 0.2), (250, 250, 250), "SmoothPlastic")
block((-30, 11.6, -44.55), (2.2, 1.6, 0.06), (220, 60, 50), "SmoothPlastic")
part("Cylinder", (-30, 10.6, -43.6), (0.15, 2.0, 2.0), (240, 110, 40), "Metal", (0, 0, 90))
# fence along the back
for k in range(13):
    x = -35 + 6 * k
    vcyl(x, 0.12, -53.0, 7.5, 0.3, (150, 155, 160), "Metal")
for y in (0.6, 7.4):
    block((0, y, -53.0), (72, 0.2, 0.2), (150, 155, 160), "Metal")
block((0, 4.0, -53.2), (72, 6.6, 0.05), (170, 175, 180), "SmoothPlastic", t=0.55)                      # chain-link mesh
sign((SIGN[0], 5.0, SIGN[1]), (8.4, 2.6, 0.25), "NO CHALK BIGGER THAN YOU!", (255, 255, 255), (200, 50, 60), yaw=180)
# benches + trees at the sides
def bench(x, z, yaw):
    place([("Block", (0, 1.4, 0), (5.0, 0.25, 1.6), (90, 140, 200), "SmoothPlastic", (0, 0, 0)),
           ("Block", (0, 2.5, 0.75), (5.0, 1.4, 0.22), (90, 140, 200), "SmoothPlastic", (0, 0, 0)),
           ("Block", (-2.1, 0.7, 0), (0.3, 1.4, 1.4), (60, 60, 65), "Metal", (0, 0, 0)),
           ("Block", (2.1, 0.7, 0), (0.3, 1.4, 1.4), (60, 60, 65), "Metal", (0, 0, 0))], x, 0.12, z, yaw)
for bz in (-40, -28, -16):
    bench(-39.5, bz, 90)
    bench(39.5, bz, -90)
for (tx, tz) in ((-42, -50), (42, -50), (-42, -4), (42, -4), (-44, 10), (44, 10)):
    plain_tree(tx, tz, 1.2)
for k in range(10):
    bush(-46 + k * 10.2, -57, 1.1)
# sidewalk + road + houses across the road
block((0, 0.06, 17.5), (300, 0.1, 5.0), (215, 205, 185), "Concrete")                                    # top 0.11
block((0, 0.05, 26.0), (300, 0.08, 10.0), (70, 70, 75), "Asphalt")                                      # top 0.09
for k in range(34):
    block((-145 + k * 8.8, 0.10, 26.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
for x in (-110, -82, -54, 54, 82, 110):
    house(x, -14, 16, 14, random.uniform(9, 11))
for x in range(-120, 121, 26):
    house(x, 46, 16, 12, random.uniform(9, 12), yaw=180)
for lx in (-48, 48):
    lamp(lx, 15.4, 8)
# school behind the fence
S = -78.0
block((0, 0.4, S), (64.4, 0.8, 26.4), (200, 195, 190), "Concrete")
block((0, 9.0, S), (64, 17, 26), (250, 215, 110), "SmoothPlastic")
block((0, 17.9, S), (65, 0.9, 27), (240, 240, 235), "SmoothPlastic")
block((0, 20.8, S + 6), (10, 5.0, 6), (250, 215, 110), "SmoothPlastic")                                  # clock tower
part("Cylinder", (0, 21.0, S + 9.05), (0.12, 3.6, 3.6), (250, 250, 250), "SmoothPlastic", (0, 90, 0))
block((0, 21.4, S + 9.15), (0.2, 1.4, 0.06), (30, 30, 35), "SmoothPlastic")
block((0.5, 21.0, S + 9.2), (1.1, 0.2, 0.06), (30, 30, 35), "SmoothPlastic")
sign((0, 14.4, S + 13.15), (16, 2.6, 0.25), "ELM SCHOOL", (255, 255, 255), (60, 110, 190), yaw=180)
block((0, 4.0, S + 13.1), (6.0, 7.2, 0.14), (250, 250, 250), "SmoothPlastic")
block((0, 3.9, S + 13.25), (5.0, 6.8, 0.12), (60, 110, 190), "SmoothPlastic")
for wx in (-24, -16, -8, 8, 16, 24):
    for wy in (4.6, 11.0):
        block((wx, wy, S + 13.08), (4.2, 3.6, 0.12), TRIM, "SmoothPlastic")
        block((wx, wy, S + 13.2), (3.6, 3.0, 0.08), GLASS, "Glass")
vcyl(36, 0.12, -62, 18, 0.3, (210, 210, 215), "Metal")
block((37.5, 16.8, -62), (2.8, 1.8, 0.06), (220, 40, 50), "Fabric")
for x in range(-140, 141, 28):
    plain_tree(x, -110, random.uniform(1.4, 1.9))
tree_ring(70, 380, 440)
sky_clouds(30)


# ================================================================== drawings: one profile -> flat chalk drawing or 3D object
def pastel(c):
    return tuple(int(v + (255 - v) * 0.35) for v in c)


def draw_flat(rects, bx, bz, s, h0, lift):
    """profile rects (x0,x1,y0,y1,col,...) lying on the blacktop: x -> x, y -> -z (drawn 'standing' toward -Z)"""
    for i, r in enumerate(rects):
        x0, x1, y0, y1, col = r[:5]
        X0, X1, Y0, Y1 = bx + x0 * s, bx + x1 * s, y0 * s, y1 * s
        y = h0 + i * lift
        cx, cz, wx, wz = (X0 + X1) / 2, bz - (Y0 + Y1) / 2, X1 - X0, Y1 - Y0
        block((cx, y, cz), (wx, 0.012, wz), pastel(col), "SmoothPlastic")
        L = 0.28 if s > 0.5 else 0.12
        for (px, pz, sx, sz) in ((cx, bz - Y0, wx + L, L), (cx, bz - Y1, wx + L, L), (X0, cz, L, wz + L), (X1, cz, L, wz + L)):
            block((px, y + lift * 0.5, pz), (sx, 0.012, sz), (250, 250, 250), "SmoothPlastic")


def build_3d(rects, bx, by, bz, s, mat="SmoothPlastic"):
    for r in rects:
        x0, x1, y0, y1, col = r[:5]
        zc, d = (r[5], r[6]) if len(r) > 6 else (0.0, 1.0)
        m = r[7] if len(r) > 7 else mat
        block((bx + (x0 + x1) / 2 * s, by + (y0 + y1) / 2 * s, bz + zc * s), ((x1 - x0) * s, (y1 - y0) * s, d * s), col, m)


# ---- robot (front view, faces +Z).  rect: x0,x1,y0,y1,colour,zc,depth[,mat]
RB, RW, RP, RD = (150, 200, 245), (245, 245, 250), (250, 150, 190), (90, 120, 170)
ROBOT_BODY = [(-6, 6, 13, 16, RD, 0, 6), (-7, 7, 16, 28, RB, 0, 8), (-4, 4, 20.5, 25.5, RW, 4.1, 0.3), (-1.5, 1.5, 28, 29.5, RD, 0, 3),
              (-4.5, 4.5, 29.5, 36.5, RB, 0, 8), (-3.2, -1.2, 32.9, 34.3, (90, 240, 255), 4.1, 0.3, "Neon"), (1.2, 3.2, 32.9, 34.3, (90, 240, 255), 4.1, 0.3, "Neon"),
              (-2.5, 2.5, 30.9, 31.7, RD, 4.1, 0.3), (-5.5, -4.5, 31.5, 34.5, RP, 0, 3), (4.5, 5.5, 31.5, 34.5, RP, 0, 3),
              (-0.2, 0.2, 36.5, 39.5, RD, 0, 0.4), (-0.8, 0.8, 39.3, 40.9, (255, 70, 90), 0, 1.6, "Neon"),
              (-11.25, -7.75, 20.5, 26.5, RB, 0, 3.5), (7.75, 11.25, 20.5, 26.5, RB, 0, 3.5), (-10.5, -7.0, 25, 28, RP, 0, 4), (7.0, 10.5, 25, 28, RP, 0, 4),
              (-2.6, -1.4, 22.2, 23.4, (255, 220, 80), 4.35, 0.2, "Neon"), (-0.6, 0.6, 22.2, 23.4, (255, 90, 120), 4.35, 0.2, "Neon"), (1.4, 2.6, 22.2, 23.4, (90, 240, 160), 4.35, 0.2, "Neon")]
ROBOT_RLEG = [(-6, -2, 2, 13, RB, 0, 4), (-6.5, -1.5, 0, 2, RD, 0.8, 6)]
ROBOT_LLEG = [(2, 6, 2, 13, RB, 0, 4), (1.5, 6.5, 0, 2, RD, 0.8, 6)]
ROBOT_RARM = [(-11.1, -7.9, 14.5, 20.5, RB, 0, 3.2), (-11.6, -7.4, 12.1, 14.5, RD, 0, 4.2)]
ROBOT_LARM = [(7.9, 11.1, 14.5, 20.5, RB, 0, 3.2), (7.4, 11.6, 12.1, 14.5, RD, 0, 4.2)]
ROBOT_ALL = ROBOT_RLEG + ROBOT_LLEG + ROBOT_BODY[:2] + ROBOT_BODY[4:5] + ROBOT_BODY[12:14] + ROBOT_RARM + ROBOT_LARM + ROBOT_BODY[2:4] + ROBOT_BODY[5:12]
for gid, rects in (("r_body", ROBOT_BODY), ("r_rleg", ROBOT_RLEG), ("r_lleg", ROBOT_LLEG), ("r_rarm", ROBOT_RARM), ("r_larm", ROBOT_LARM)):
    group_parts(gid, build_3d, rects, RX, TOP, RZ, 1.0)
group_parts("robot_flat", draw_flat, ROBOT_ALL, RX, RZ, 1.0, 0.13, 0.02)

# ---- unicorn (side view, head at +X)
UW, GOLD = (250, 250, 252), (255, 205, 60)
RAIN = [(240, 70, 80), (250, 150, 50), (250, 225, 70), (90, 200, 100), (80, 150, 240), (160, 100, 230)]
UNI = [(-13, 13, 16, 27, UW, 0, 10), (9, 15, 24, 35, UW, 0, 6), (11, 22, 32, 39, UW, 0, 7),
       (-11, -7, 0, 16, UW, 3, 3.5), (-11, -7, 0, 16, UW, -3, 3.5), (7, 11, 0, 16, UW, 3, 3.5), (7, 11, 0, 16, UW, -3, 3.5),
       (-11.3, -6.7, 0, 1.6, GOLD, 3, 3.9), (-11.3, -6.7, 0, 1.6, GOLD, -3, 3.9), (6.7, 11.3, 0, 1.6, GOLD, 3, 3.9), (6.7, 11.3, 0, 1.6, GOLD, -3, 3.9),
       (14.8, 16.8, 39, 41.5, GOLD, 0, 2.0, "Neon"), (15.1, 16.5, 41.5, 43.5, GOLD, 0, 1.4, "Neon"), (15.4, 16.2, 43.5, 45.2, GOLD, 0, 0.8, "Neon"),
       (12.2, 13.6, 39, 41, UW, 1.8, 1.0), (12.2, 13.6, 39, 41, UW, -1.8, 1.0),
       (18.2, 19.4, 36.0, 37.2, (30, 30, 40), 3.55, 0.2), (18.2, 19.4, 36.0, 37.2, (30, 30, 40), -3.55, 0.2),
       (20.6, 22.2, 33.0, 34.4, (250, 160, 190), 0, 7.2)]
for k, c in enumerate(RAIN):                                                                             # mane (down the neck) + tail
    UNI.append((7.2, 9.4, 37.5 - k * 2.2, 39.7 - k * 2.2, c, 0, 6.6))
    UNI.append((-17.5, -13, 25 - k * 2.4, 27.4 - k * 2.4, c, 0, 3.0))
group_parts("unicorn", build_3d, UNI, UX, TOP, UZ, US)
group_parts("uni_flat", draw_flat, UNI, UX, UZ, US, 0.13, 0.018)

# ---- eraser
EP, EB = (250, 150, 170), (60, 100, 210)
ERA = [(-8, 8, 0, 7, EP, 0, 9), (-8.05, 1, -0.05, 7.05, EB, 0, 9.1), (-6.5, -1.0, 2.6, 4.4, (250, 250, 250), 4.6, 0.12)]
group_parts("eraser", build_3d, ERA, ERASER[0], TOP, ERASER[1], 1.0)
for p in P:
    if p.get("g") == "eraser" and p["c"] == [250, 250, 250]:
        p["txt"] = {"text": "ERASER", "color": [60, 100, 210]}
group_parts("eraser_flat", draw_flat, ERA[:2], ERASER[0], ERASER[1] + 4.5, 1.0, 0.13, 0.02)

# ---- small drawings (hook dog, cupcake, skateboard)
DOGP = [(-1.1, 1.1, 0.9, 2.0, (240, 170, 90)), (0.6, 1.6, 1.6, 2.6, (240, 170, 90)), (-0.9, -0.5, 0, 1.0, (240, 170, 90)), (0.5, 0.9, 0, 1.0, (240, 170, 90)),
        (-1.6, -1.0, 1.8, 2.1, (240, 170, 90))]
CUPP = [(-0.6, 0.6, 0, 0.9, (240, 140, 180)), (-0.75, 0.75, 0.9, 1.6, (250, 245, 250)), (-0.2, 0.2, 1.6, 2.0, (230, 40, 60))]
BRDP = [(-1.7, 1.7, 0.25, 0.5, (90, 200, 120)), (-1.3, -0.8, 0, 0.3, (250, 220, 80)), (0.8, 1.3, 0, 0.3, (250, 220, 80))]
DOG_FLAT = (AVA[0], AVA[1] - 2.4)
group_parts("dog_flat", draw_flat, DOGP, DOG_FLAT[0], DOG_FLAT[1], 1.0, 0.13, 0.02)
group_parts("cup_flat", draw_flat, CUPP, DOG_FLAT[0], DOG_FLAT[1], 1.0, 0.13, 0.02)
group_parts("board_flat", draw_flat, BRDP, BOARD[0], BOARD[1] + 0.4, 1.4, 0.13, 0.02)
DOGC = ((240, 170, 90), (250, 225, 190))


def dog(x, y, z, s=1.0, yaw=0.0):
    c, c2 = DOGC
    parts = [("Block", (0, 1.3 * s, 0.1 * s), (1.2 * s, 1.0 * s, 2.2 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 2.1 * s, -1.25 * s), (1.0 * s, 1.0 * s, 1.0 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.88 * s, -1.95 * s), (0.62 * s, 0.5 * s, 0.5 * s), c2, "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0, 2.05 * s, -2.22 * s), (0.28 * s, 0.24 * s, 0.2 * s), (25, 25, 28), "SmoothPlastic", (0, 0, 0)),
             ("Block", (-0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, 12)),
             ("Block", (0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, -12)),
             ("Ball", (-0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.95 * s, 1.35 * s), (0.22 * s, 0.9 * s, 0.22 * s), c, "SmoothPlastic", (-35, 0, 0)),
             ("Block", (0, 1.58 * s, -2.05 * s), (0.26 * s, 0.06 * s, 0.34 * s), (240, 110, 130), "SmoothPlastic", (25, 0, 0))]
    for lx in (-0.38, 0.38):
        for lz in (-0.7, 0.85):
            parts.append(("Block", (lx * s, 0.42 * s, lz * s), (0.34 * s, 0.84 * s, 0.34 * s), c, "SmoothPlastic", (0, 0, 0)))
    place(parts, x, y, z, yaw)


group_parts("dog3d", dog, DOG_FLAT[0], TOP, DOG_FLAT[1] - 1.0, 0.8, 0)
def cupcake3d(x, z):
    block((x, TOP + 0.45, z), (1.1, 0.9, 1.1), (240, 140, 180), "SmoothPlastic")
    ball((x, TOP + 1.2, z), 1.3, (250, 245, 250), "SmoothPlastic")
    ball((x, TOP + 1.95, z), 0.45, (230, 40, 60), "SmoothPlastic")
group_parts("cup3d", cupcake3d, DOG_FLAT[0], DOG_FLAT[1] - 1.0)
def board3d(x, z):
    block((x, TOP + 0.42, z), (3.6, 0.16, 1.1), (90, 200, 120), "SmoothPlastic")
    for wx in (-1.1, 1.1):
        for wz in (-0.38, 0.38):
            part("Cylinder", (x + wx, TOP + 0.17, z + wz), (0.22, 0.34, 0.34), (250, 220, 80), "SmoothPlastic", (0, 90, 0))
        block((x + wx, TOP + 0.3, z), (0.3, 0.12, 0.9), (170, 170, 180), "Metal")
group_parts("board3d", board3d, BOARD[0], BOARD[1])
# little 'everybody followed it' things: a balloon and a kitten next to their drawings
group_parts("balloon", lambda: (ball((12.9, 5.6, 3.0), 1.6, (240, 70, 80), "SmoothPlastic"), block((12.9, 2.6, 3.0), (0.06, 4.4, 0.06), (250, 250, 250), "SmoothPlastic"),
                                part("Cylinder", (12.9, 0.125, 3.0), (0.01, 1.4, 1.4), (240, 150, 160), "SmoothPlastic", (0, 0, 90))))
smooth("balloon", [(0, (0, 0, 0)), (T_UNTIL - 0.001, (0, 0, 0)), (T_UNTIL, None)], wobble=0.15)
# chalk lying where Leo dropped it
group_parts("chalk_ground", lambda: block((RUBY[0] + 1.2, TOP + 0.15, RUBY[1] - 1.6), (0.9, 0.3, 0.3), (250, 150, 190), "SmoothPlastic", (0, 30, 0)))

# ================================================================== vehicles
def truck(cx, cz):
    x, z = cx, cz
    block((x - 1.0, 3.2, z), (8.0, 5.0, 4.8), (250, 250, 250), "SmoothPlastic")                        # box
    block((x + 4.0, 2.5, z), (2.2, 3.6, 4.6), (250, 250, 250), "SmoothPlastic")                        # cab
    block((x + 5.12, 3.2, z), (0.06, 1.4, 3.6), (150, 200, 240), "Glass")
    block((x - 1.0, 5.8, z), (8.2, 0.3, 5.0), (250, 150, 190), "SmoothPlastic")
    block((x - 1.0, 1.0, z), (8.1, 0.6, 4.9), (250, 150, 190), "SmoothPlastic")
    block((x - 1.0, 3.4, z + 2.43), (4.0, 2.0, 0.06), (60, 60, 70), "SmoothPlastic")                   # serving window
    sign((x - 1.0, 5.0, z + 2.5), (6.0, 0.9, 0.06), "ICE CREAM", (230, 60, 110), (255, 250, 235), yaw=180)
    block((x - 1.0, 7.0, z), (1.6, 2.2, 1.6), (240, 180, 110), "SmoothPlastic", (0, 0, 180))           # giant cone on the roof
    ball((x - 1.0, 8.5, z), 2.2, (250, 170, 200), "SmoothPlastic")
    for wx in (-3.6, 3.8):
        for wz in (-2.3, 2.3):
            part("Cylinder", (x + wx, 0.9, z + wz), (0.6, 1.6, 1.6), (30, 30, 35), "SmoothPlastic", (0, 90, 0))
def bus(cx, cz):
    x, z = cx, cz
    Y = (250, 200, 40)
    block((x, 3.6, z), (4.6, 5.0, 12.0), Y, "SmoothPlastic")
    block((x, 1.25, z), (4.7, 0.5, 12.1), (30, 30, 35), "SmoothPlastic")
    block((x, 6.2, z), (4.3, 0.3, 11.6), (240, 240, 235), "SmoothPlastic")
    for k in range(5):
        for sx in (-1, 1):
            block((x + sx * 2.33, 4.6, z - 4.5 + k * 2.1), (0.06, 1.4, 1.6), (150, 200, 240), "Glass")
    block((x, 4.6, z + 6.03), (3.8, 1.6, 0.06), (150, 200, 240), "Glass")
    block((x, 2.2, z + 6.05), (4.2, 0.4, 0.1), (30, 30, 35), "SmoothPlastic")
    block((x + 2.33, 3.0, z - 1.0), (0.06, 1.0, 6.0), (30, 30, 35), "SmoothPlastic")
    for wz in (-4.0, 4.0):
        for sx in (-1, 1):
            part("Cylinder", (x + sx * 2.1, 1.0, z + wz), (0.6, 1.8, 1.8), (30, 30, 35), "SmoothPlastic")
group_parts("truck", truck, TRUCK[0], TRUCK[1])
group_parts("bus", bus, BUS[0], BUS[1])
for p in P:                                                                                               # bus 'SCHOOL BUS' label on the -X side, facing the camera side? (front -Z face)
    pass

# ================================================================== tracks
RISE = 0.36
def robot_keys(extra):
    """robot rises out of its drawing, stands, (limb extras), then POOF"""
    k = [(0, None), (T_STOMP - RISE - 0.001, None), (T_STOMP - RISE, (0, -42, 0)), (T_STOMP, (0, 0, 0))]
    k += extra
    k += [(T_POOF - 0.001, k[-1][1]), (T_POOF, None)]
    return k
smooth("r_body", robot_keys([]), jitter=[T_STOMP, T_STOMP + 0.45, 0.35])
smooth("r_lleg", robot_keys([]), jitter=[T_STOMP, T_STOMP + 0.45, 0.35])
smooth("r_rleg", robot_keys([(T_KICK - 0.05, (0, 0, 0)), (T_KICK + 0.18, (0, 4.0, 7.0)), (T_KICK + 0.6, (0, 4.0, 7.0)), (T_KICK + 0.95, (0, 0, 0))]),
       jitter=[T_STOMP, T_STOMP + 0.45, 0.35])
smooth("r_rarm", robot_keys([]), jitter=[T_STOMP, T_STOMP + 0.45, 0.35])
GRAB, LIFT0, LIFT1 = T_PICK - 0.15, T_PICK + 0.25, T_BUS + 0.2
smooth("r_larm", robot_keys([(GRAB - 0.3, (0, 0, 0)), (GRAB, (0, -6.0, 0)), (LIFT0, (0, -6.0, 0)), (LIFT1, (0, 10.0, 0))]),
       jitter=[T_STOMP, T_STOMP + 0.45, 0.35])
smooth("robot_flat", [(0, None), (T_LEO2 - 0.001, None), (T_LEO2, (0, 0, 0)), (T_STOMP - RISE, (0, 0, 0)), (T_STOMP - RISE + 0.001, None)])
HIT = T_KICK + 0.18
smooth("truck", [(0, (0, 0, 0)), (HIT, (0, 0, 0)), (HIT + 0.35, (-2, 9, 8)), (HIT + 0.9, (-6, 30, 4)), (T_IT2 - 0.001, (-12, 75, -20)), (T_IT2, None)])
smooth("bus", [(0, (0, 0, 0)), (LIFT0, (0, 0, 0)), (LIFT1, (0, 16.0, 0)), (T_POOF, (0, 16.0, 0)), (T_POOF + 0.45, (0, 0, 0))])
# eraser: drawn, pops up, slides over and rubs the robot's foot, poof
smooth("eraser_flat", [(0, None), (T_AND - 0.001, None), (T_AND, (0, 0, 0)), (T_ERASER - 0.1, (0, 0, 0)), (T_ERASER - 0.099, None)])
EK = [(0, None), (T_ERASER - 0.101, None), (T_ERASER - 0.1, (0, -7.5, 0)), (T_ERASER + 0.15, (0, 0, 0)), (T_ERASED - 0.1, (0, 0, 0)),
      (T_ERASED + 0.25, (ERASE_DX, 0, 0))]
t, sgn = T_ERASED + 0.25, -1
while t + 0.18 < T_POOF:
    EK.append((t + 0.18, (ERASE_DX - (2.5 if sgn < 0 else 0), 0, 0)))
    t, sgn = t + 0.18, -sgn
EK += [(T_POOF - 0.001, EK[-1][1]), (T_POOF, None)]
smooth("eraser", EK)
# dust puffs at the poof
def dust():
    r = random.Random(5)
    for k in range(34):
        ball((RX + r.uniform(-14, 6), r.uniform(1, 38), RZ + r.uniform(-4, 4)), r.uniform(4, 9), r.choice([(250, 250, 250), (250, 200, 220), (200, 225, 250)]), "SmoothPlastic", t=0.15)
group_parts("dust", dust)
GROUPS["dust"] = {"type": "scale", "base": [RX - 4, 18, RZ], "track": [[0, 0], [T_POOF - 0.001, 0], [T_POOF, 0.3], [T_POOF + 0.25, 1.0], [T_CHEER - 0.15, 1.1], [T_CHEER, 0]]}
# unicorn
smooth("uni_flat", [(0, None), (T_SO - 0.001, None), (T_SO, (0, 0, 0)), (T_A2 - 0.001, (0, 0, 0)), (T_A2, None)])
smooth("unicorn", [(0, None), (T_A2 - 0.001, None), (T_A2, (0, -46, 0)), (T_A2 + 0.45, (0, 0, 0))], jitter=[T_A2 + 0.45, T_A2 + 0.8, 0.3])
# hook drawings
smooth("dog_flat", shown(0.0, T_COMES))
smooth("dog3d", [(0, None), (T_COMES - 0.001, None), (T_COMES, (0, 0, 0)), (T_COMES + 0.35, (0, 0, 0)), (T_DRAW1 - 0.001, (-9, 0, 0)), (T_DRAW1, None)],
       jitter=[T_COMES, T_COMES + 0.35, 0.12])
smooth("cup_flat", shown(T_DRAW1, T_CUP + 0.25))
smooth("cup3d", shown(T_CUP + 0.25, T_EAT))
smooth("board_flat", shown(T_DRAW2, T_SKATE + 0.3))
smooth("board3d", [(0, None), (T_SKATE + 0.3 - 0.001, None), (T_SKATE + 0.3, (0, 0, 0)), (T_RIDE, (0, 0, 0)), (T_BUT, (RIDE_DX, 0, 0)), (T_BUT + 0.001, None)])
smooth("chalk_ground", [(0, None), (T_THEN - 0.001, None), (T_THEN, (0, 0, 0)), (T_GRAB - 0.001, (0, 0, 0)), (T_GRAB, None)])
save(__file__)
