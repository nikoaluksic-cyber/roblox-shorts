import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=61)
CAMS = cam_spots(HERE)
ground(patches=0)
for i in range(120):                                       # grass patches, each at its own height (never flicker)
    gx, gz = random.uniform(-120, 360), random.uniform(-140, 140)
    if abs(gz) > 30:
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)),
              random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
WHITE_ = (250, 250, 250)
HIDE = [0, -400, 0]


def track(gid, keys):
    """keys: [(t, (dx, dy, dz) or None)] ; None = hidden.  Jumps are instant (two keys 1 ms apart)."""
    tr, last = [], None
    for t, off in keys:
        o = HIDE if off is None else list(off)
        if last is not None and tr:
            tr.append([round(t - 0.001, 3), last])
        tr.append([round(t, 3), o])
        last = o
    tr.append([99, last])
    GROUPS[gid] = {"type": "move", "track": tr}


def smooth(gid, keys):
    """keys interpolate linearly (for walking / swimming); None = hidden"""
    GROUPS[gid] = {"type": "move", "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys] + [[99, HIDE if keys[-1][1] is None else list(keys[-1][1])]]}


def duck(x, y, z, d=1, body=(250, 250, 250), head=None):
    """a chunky Roblox duck facing +X (d=1) or -X (d=-1)"""
    head = head or body
    block((x, y + 0.5, z), (1.4, 0.75, 0.95), body, "SmoothPlastic")
    block((x - 0.75 * d, y + 0.75, z), (0.35, 0.35, 0.6), body, "SmoothPlastic", (0, 0, -25 * d))          # tail
    for s in (-1, 1):
        block((x - 0.05 * d, y + 0.58, z + s * 0.5), (0.9, 0.45, 0.06), tuple(int(c * 0.86) for c in body), "SmoothPlastic")   # wings
    block((x + 0.45 * d, y + 1.05, z), (0.18, 0.5, 0.3), head, "SmoothPlastic")                             # neck
    ball((x + 0.55 * d, y + 1.4, z), 0.65, head, "SmoothPlastic")
    block((x + 0.98 * d, y + 1.34, z), (0.38, 0.14, 0.3), (250, 150, 30), "SmoothPlastic")                 # beak
    for s in (-1, 1):
        ball((x + 0.75 * d, y + 1.52, z + s * 0.22), 0.13, (20, 20, 25), "SmoothPlastic")                   # eyes
        if y < 0.05:
            block((x, y + 0.06, z + s * 0.22), (0.35, 0.1, 0.22), (250, 150, 30), "SmoothPlastic")         # feet


def bench(x, z, yaw=0, c=(150, 95, 55)):
    parts = [("Block", (0, 1.4, 0), (5.0, 0.25, 1.6), c, "Wood", (0, 0, 0)),
             ("Block", (0, 2.5, -0.75), (5.0, 1.4, 0.22), c, "Wood", (0, 0, 0))]
    for sx in (-2.1, 2.1):
        parts += [("Block", (sx, 0.65, 0.4), (0.3, 1.3, 0.3), (60, 60, 65), "Metal", (0, 0, 0)),
                  ("Block", (sx, 1.2, -0.65), (0.3, 2.4, 0.3), (60, 60, 65), "Metal", (0, 0, 0))]
    place(parts, x, 0, z, yaw)


def tulips(x, z, w, colors):
    block((x, 0.2, z), (w, 0.4, 1.4), (110, 75, 45), "Ground")
    for i in range(int(w / 0.9)):
        c = colors[i % len(colors)]
        block((x - w / 2 + 0.45 + i * 0.9, 0.75, z - 0.25 + (i % 2) * 0.5), (0.12, 0.7, 0.12), (60, 140, 50), "SmoothPlastic")
        ball((x - w / 2 + 0.45 + i * 0.9, 1.2, z - 0.25 + (i % 2) * 0.5), 0.5, c, "SmoothPlastic")


# ================================================================== the duck pond park
cx, cz, pw, pd = POND
block((cx, 0.06, cz), (pw, 0.1, pd), WATER, "SmoothPlastic")                                   # water top y 0.11
for (x, z, sx, sz) in ((cx, cz - pd / 2 - 0.5, pw + 2, 1.0), (cx, cz + pd / 2 + 0.5, pw + 2, 1.0),
                       (cx - pw / 2 - 0.5, cz, 1.0, pd), (cx + pw / 2 + 0.5, cz, 1.0, pd)):
    block((x, 0.3, z), (sx, 0.6, sz), (170, 170, 165), "Slate")                                  # stone rim
for i, (x, z) in enumerate([(-8, -6.5), (-4, -13.5), (6.5, -6.2), (9, -12.8), (-9.5, -12), (3, -14.6)]):
    part("Cylinder", (x, 0.13 + i * 0.004, z), (0.04, 1.8, 1.8), (70, 160, 70), "SmoothPlastic", (0, 0, 90))  # lily pads
    if i % 2 == 0:
        ball((x + 0.3, 0.35, z), 0.45, (255, 160, 200))
for x in (-11.2, -10.6, 10.8, 11.3):                                                                  # reeds / cattails
    for k in range(3):
        block((x + k * 0.25 - 0.25, 1.4, -15.2 + k * 0.3), (0.12, 2.8, 0.12), (70, 130, 60), "SmoothPlastic")
        block((x + k * 0.25 - 0.25, 2.8, -15.2 + k * 0.3), (0.28, 0.7, 0.28), (120, 80, 45), "SmoothPlastic")
# duck house on a little island
block((0, 0.25, -14.0), (3.4, 0.3, 2.6), (150, 100, 60), "Wood")
block((0, 1.35, -14.0), (2.6, 1.9, 2.0), (230, 200, 120), "WoodPlanks")
for s in (1, -1):
    block((0, 2.75, -14.0 + s * 0.55), (3.0, 0.2, 1.5), (200, 60, 50), "SmoothPlastic", (s * 35, 0, 0))
block((0, 1.1, -12.92), (0.9, 1.0, 0.06), (60, 40, 30), "SmoothPlastic")
# the ducks living in the pond
POND_DUCKS = [(-7.5, -8.2, 1), (-3.2, -6.6, -1), (1.8, -7.6, 1), (5.6, -9.2, -1), (8.2, -7.0, -1), (-5.5, -11.4, 1),
              (-1.5, -10.6, 1), (3.8, -12.0, -1), (7.6, -11.2, 1)]
def pond_ducks():
    for i, (x, z, d) in enumerate(POND_DUCKS):
        duck(x, 0.11, z, d, (250, 250, 250) if i % 3 else (150, 110, 70), None if i % 3 else (40, 120, 60))
group_parts("pond_flock", pond_ducks)
# path, benches, lamps, flowers, trees
block((0, 0.05, 1.6), (90, 0.06, 4.0), (215, 205, 185), "Concrete")
for x in (-26, 26):
    bench(x, -1.6)
bench(-17.5, -1.6)
for lx in (-34, 34):
    lamp(lx, -2.0, 8)
tulips(-22, 4.6, 7, [(255, 90, 120), (255, 220, 70), (250, 250, 250)])
tulips(20, 4.6, 7, [(150, 110, 255), (255, 140, 200), (255, 220, 70)])
sign((-14.5, 2.4, -3.0), (4.2, 1.6, 0.25), "DUCK POND", (255, 255, 255), (40, 120, 200), yaw=180)
block((-14.5, 0.8, -3.3), (0.25, 1.6, 0.25), (120, 80, 50), "Wood")
block((-14.5, 2.4, -3.33), (0.25, 1.6, 0.25), (120, 80, 50), "Wood")
for (x, z, s) in [(-20, -12, 1.2), (19, -11, 1.1), (-15, -24, 1.4), (12, -25, 1.5), (-32, -14, 1.3), (32, -16, 1.3), (0, -30, 1.6)]:
    plain_tree(x, z, s)
for x in range(-40, 41, 5):
    bush(x, -20.5 - (x % 3), 1.0)
# ================================================================== school
S = SCHOOL
block((S, 7, -16), (34, 14, 12), (200, 80, 60), "Brick")
block((S, 14.4, -16), (35, 0.8, 12.8), (240, 235, 225), "SmoothPlastic")
block((S, 0.3, -9.6), (12, 0.6, 2.4), (200, 200, 200), "Concrete")                                         # steps
block((S, 0.75, -10.2), (10, 0.3, 1.2), (200, 200, 200), "Concrete")
for px in (-4.5, -1.5, 1.5, 4.5):
    vcyl(S + px, 0.9, -9.4, 8.6, 0.8, (245, 245, 240), "SmoothPlastic")                                    # columns
block((S, 9.9, -9.4), (12, 1.0, 1.4), (245, 245, 240), "SmoothPlastic")
block((S, 4.0, -9.88), (4.0, 6.4, 0.2), (40, 80, 160), "SmoothPlastic")                                   # doors
block((S, 4.0, -9.74), (0.12, 6.4, 0.1), (230, 200, 60), "Metal")
sign((S, 12.2, -9.65), (10, 2.0, 0.3), "SCHOOL", (255, 255, 255), (40, 80, 160), yaw=180)
for wx in (-13, -8.5, 8.5, 13):
    for wy in (4.2, 9.6):
        block((S + wx, wy, -9.92), (3.0, 2.6, 0.14), WHITE_, "SmoothPlastic")
        block((S + wx, wy, -9.82), (2.4, 2.0, 0.08), (160, 210, 240), "Glass")
vcyl(S + 20, 0, -6, 16, 0.3, (210, 210, 215), "Metal")                                                        # flagpole
block((S + 21.4, 14.6, -6), (2.6, 1.6, 0.06), (220, 40, 50), "Fabric")
block((S - 1, 0.05, -1.0), (40, 0.06, 6), (215, 205, 185), "Concrete")
bx, bz = S - 22, -3.0                                                                                         # school bus
block((bx, 2.4, bz), (4.0, 3.6, 12), (250, 200, 30), "SmoothPlastic")
block((bx, 4.4, bz), (3.8, 0.4, 11.8), (250, 200, 30), "SmoothPlastic")
for wz in (-4.5, -2.2, 0.1, 2.4):
    block((bx + 2.04, 3.2, bz + wz), (0.08, 1.2, 1.8), (40, 50, 60), "Glass")
block((bx + 2.04, 1.8, bz), (0.06, 0.3, 11.6), (30, 30, 30), "SmoothPlastic")
for wz in (-4, 4):
    part("Cylinder", (bx + 1.9, 0.9, bz + wz), (0.6, 1.8, 1.8), (30, 30, 30), "SmoothPlastic")
for x in (S - 30, S + 28):
    plain_tree(x, -14, 1.3)
for x in (S - 12, S + 12):
    bush(x, -8.2, 1.0)
tulips(S - 9, -7.6, 5, [(255, 220, 70), (255, 90, 120)])
tulips(S + 9, -7.6, 5, [(255, 220, 70), (255, 90, 120)])

TRIM, GLASS = (250, 250, 250), (160, 210, 240)


def nice_house(x, wall, roof, z=-13.0, w=16, d=14, h=10, shutter=None):
    """detailed suburban house, door faces +Z: smooth walls, white trim, framed windows with shutters + flower boxes"""
    shutter = shutter or tuple(int(c * 0.7) for c in roof)
    fz = z + d / 2
    block((x, 0.42, z), (w + 0.4, 0.7, d + 0.4), (200, 195, 190), "Concrete")                       # foundation (lifted off the grass)
    block((x, h / 2 + 0.38, z), (w, h - 0.62, d), wall, "SmoothPlastic")
    s = d / math.sqrt(2)
    block((x, h, z), (w - 0.2, s, s), wall, "SmoothPlastic", (45, 0, 0))                             # gable
    L = d / math.sqrt(2) + 1.2
    for side in (1, -1):
        block((x, h + d / 4 + 0.3, z + side * (d / 4 + 0.3)), (w + 1.4, 0.5, L), roof, "SmoothPlastic", (side * 45, 0, 0))
    block((x, h + 0.05, fz + 0.9), (w + 1.4, 0.35, 0.35), TRIM, "SmoothPlastic")                     # gutter / fascia
    for cx_ in (-w / 2 + 0.2, w / 2 - 0.2):                                                            # corner boards
        block((x + cx_, h / 2 + 0.4, fz + 0.12), (0.45, h - 0.8, 0.2), TRIM, "SmoothPlastic")
    block((x + w * 0.3, h + 3.6, z - 1.5), (1.8, 4.0, 1.8), (170, 80, 70), "Brick")                   # chimney
    block((x + w * 0.3, h + 5.7, z - 1.5), (2.1, 0.35, 2.1), (90, 90, 95), "Concrete")
    # door with frame, knob, little roof and lamp
    block((x, 3.85, fz + 0.10), (3.8, 6.9, 0.12), TRIM, "SmoothPlastic")                 # frame   0.04-0.16
    block((x, 3.7, fz + 0.25), (3.0, 6.4, 0.12), (110, 70, 45), "SmoothPlastic")        # door    0.19-0.31
    for py in (2.2, 5.0):
        block((x, py, fz + 0.36), (2.2, 2.0, 0.04), (95, 60, 38), "SmoothPlastic")      # panels  0.34-0.38
    ball((x + 1.05, 3.6, fz + 0.45), 0.3, (230, 190, 60), "Metal")
    block((x, 7.6, fz + 0.9), (5.0, 0.3, 1.8), roof, "SmoothPlastic", (-12, 0, 0))
    block((x + 2.4, 5.6, fz + 0.3), (0.5, 0.7, 0.4), (255, 235, 180), "Neon")
    # windows: frame, glass, cross, shutters, flower box
    for wx in (-w * 0.3, w * 0.3):
        cxw, cy = x + wx, h * 0.55
        block((cxw, cy, fz + 0.10), (3.6, 3.2, 0.12), TRIM, "SmoothPlastic")              # 0.04-0.16
        block((cxw, cy, fz + 0.21), (3.0, 2.6, 0.06), GLASS, "Glass")                 # 0.18-0.24
        block((cxw, cy, fz + 0.29), (0.18, 2.6, 0.06), TRIM, "SmoothPlastic")         # 0.26-0.32
        block((cxw, cy + 0.0, fz + 0.36), (3.0, 0.18, 0.06), TRIM, "SmoothPlastic")   # 0.33-0.39
        for sx in (-2.35, 2.35):
            block((cxw + sx, cy, fz + 0.10), (0.9, 3.2, 0.12), shutter, "SmoothPlastic")
        block((cxw, cy - 1.9, fz + 0.45), (3.4, 0.6, 0.7), (130, 85, 55), "Wood")
        for i in range(5):
            ball((cxw - 1.3 + i * 0.65, cy - 1.45, fz + 0.45), 0.5, [(250, 90, 120), (255, 220, 80), (250, 250, 250)][i % 3])
    # mailbox by the fence
    block((x + 5.2, 1.0, 5.6), (0.25, 2.0, 0.25), (120, 80, 50), "Wood")
    block((x + 5.2, 2.2, 5.6), (0.8, 0.7, 1.2), wall, "SmoothPlastic")
    block((x + 5.65, 2.35, 5.5), (0.08, 0.5, 0.15), (220, 40, 40), "SmoothPlastic")

def flamingo(x, z, yaw=0):
    block((x, 1.0, z), (0.12, 2.0, 0.12), (40, 40, 45), "Metal")
    ball((x, 2.3, z), 1.0, (255, 110, 170))
    block((x + 0.35, 2.9, z), (0.18, 1.0, 0.18), (255, 110, 170), "SmoothPlastic", (0, yaw, -20))
    ball((x + 0.55, 3.45, z), 0.45, (255, 110, 170))
    block((x + 0.85, 3.35, z), (0.35, 0.12, 0.12), (40, 40, 45), "SmoothPlastic")
def gnome(x, z):
    block((x, 0.4, z), (0.7, 0.8, 0.6), (60, 120, 220), "SmoothPlastic")
    ball((x, 1.05, z), 0.55, (240, 200, 170))
    block((x, 1.05, z + 0.25), (0.5, 0.35, 0.15), (250, 250, 250), "SmoothPlastic")
    part("Cylinder", (x, 1.55, z), (0.9, 0.55, 0.55), (220, 40, 40), "SmoothPlastic", (0, 0, 90))

def fence(x, z, w):
    for i in range(int(w // 2) + 1):
        block((x - w / 2 + i * 2, 0.9, z), (0.3, 1.8, 0.3), (250, 250, 250), "Wood")
    block((x, 1.4, z), (w, 0.25, 0.2), (250, 250, 250), "Wood")


# ================================================================== the street (little lies)
HOUSES = [(-150, (130, 190, 240), (40, 80, 150)), (-124, (250, 210, 120), (190, 80, 50)), (-98, (170, 220, 160), (60, 110, 70)),
          (-72, (240, 170, 190), (170, 60, 100)), (-46, (230, 230, 225), (60, 70, 90))]
block((-98, 0.04, 1.6), (130, 0.06, 4.0), (215, 205, 185), "Concrete")                                   # sidewalk
block((-98, 0.05, 9.0), (130, 0.08, 10.0), (70, 70, 75), "Asphalt")                                       # road
for k in range(16):
    block((-160 + k * 8, 0.11, 9.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
for hx, wall, roof in HOUSES:
    nice_house(hx, wall, roof)
    fence(hx, 4.2, 14)
    block((hx, 0.04, -2.0), (2.6, 0.06, 7.0), (215, 205, 185), "Concrete")
    for side in (-1, 1):
        for k in range(4):
            bush(hx + side * 11.5, -10 + k * 2.6, 0.9)
        for k in range(4):
            ball((hx + side * (5.6 + k * 0.6), 0.35, -5.3 + (k % 2) * 0.4), 0.55, [(255, 90, 90), (255, 220, 70), (250, 250, 250), (140, 120, 255)][k])
    plain_tree(hx + 9.6, -7.0, 0.85)
    gnome(hx + 8.0, 2.0)
for lx in (-111, -85, -33):
    lamp(lx, -1.8, 8)

# ================================================================== sky: birds + plane, and space
def bird(x, y, z, d=1):
    ball((x, y, z), 1.6, (250, 250, 250))
    ball((x + 0.95 * d, y + 0.6, z), 1.0, (250, 250, 250))
    block((x + 1.6 * d, y + 0.55, z), (0.6, 0.22, 0.22), (250, 170, 40), "SmoothPlastic")
    ball((x + 1.2 * d, y + 0.8, z + 0.42), 0.18, (20, 20, 25))
    for s in (-1, 1):
        block((x, y + 0.45, z + s * 1.4), (1.1, 0.12, 2.0), (225, 225, 235), "SmoothPlastic", (s * 22, 0, 0))
def birds():
    for (dx, dy, dz, d) in [(-5, 0, -3, 1), (-3.5, 3, -5, 1), (4, -1.5, -3, -1), (5.5, 2, -6, -1), (-5.5, -3, 0.5, 1), (4.5, 3.5, 1.5, -1), (0, 6, -6, 1), (-2, -5, -4, 1)]:
        bird(SCHOOL + dx, 95 + dy, -2 + dz, d)
group_parts("birds", birds)
def plane():
    x, y, z = SCHOOL, 160, -14
    block((x, y, z), (22, 3.0, 3.0), (245, 245, 250), "SmoothPlastic")
    ball((x - 11, y, z), 3.0, (245, 245, 250))
    block((x + 2, y, z), (5, 0.4, 22), (230, 230, 240), "SmoothPlastic")                                    # wings
    block((x + 10, y + 2.2, z), (3, 4, 0.4), (220, 40, 50), "SmoothPlastic")                                # tail
    block((x + 10.5, y + 0.6, z), (2.2, 0.3, 7), (230, 230, 240), "SmoothPlastic")
    for k in range(7):
        block((x - 7 + k * 2.4, y + 0.5, z + 1.52), (1.0, 0.8, 0.06), (60, 110, 170), "Glass")
    block((x, y - 0.5, z + 1.53), (20, 0.3, 0.06), (220, 40, 50), "SmoothPlastic")
group_parts("plane", plane)
SPY = 700.0
block((SCHOOL, SPY, -60), (600, 600, 2), (8, 8, 24), "SmoothPlastic")                                    # space backdrop
block((SCHOOL, SPY - 60, -20), (600, 2, 120), (8, 8, 24), "SmoothPlastic")
rng = random.Random(7)
for k in range(160):
    ball((SCHOOL + rng.uniform(-90, 90), SPY + rng.uniform(-70, 90), -58.5), rng.uniform(0.25, 0.7), (255, 255, 235), "Neon")
ball((SCHOOL - 18, SPY - 44, -30), 46, (50, 110, 220), "SmoothPlastic")                                   # Earth
for (dx, dy, s) in [(-6, 10, 14), (4, 16, 10), (-14, -2, 9), (8, 4, 8)]:
    ball((SCHOOL - 18 + dx, SPY - 44 + dy, -8.5), s, (70, 170, 80), "SmoothPlastic")
ball((SCHOOL + 22, SPY + 24, -45), 12, (220, 220, 210), "SmoothPlastic")                                   # moon
for (dx, dy) in [(-2, 2), (3, -1), (0, -3)]:
    ball((SCHOOL + 22 + dx, SPY + 24 + dy, -39.6), 2.2, (190, 190, 180), "SmoothPlastic")
ball((SCHOOL + 30, SPY - 12, -40), 9, (230, 150, 80), "SmoothPlastic")                                    # mars

# money rain when Max says "billionaire" (falls past the class)
def cash_rain():
    r = random.Random(11)
    for k in range(26):
        block((SCHOOL + r.uniform(-7, 7), 14 + r.uniform(0, 5), r.uniform(-4, 2.5)), (0.9, 0.06, 0.45), (100, 190, 90), "SmoothPlastic",
              (r.uniform(-40, 40), r.uniform(0, 180), r.uniform(-40, 40)))
group_parts("cash_rain", cash_rain)
# UFO with a waving alien next to Max in space
def ufo():
    ux, uy, uz = SCHOOL + 6.2, SPY + 1.5, -10.0
    part("Cylinder", (ux, uy, uz), (0.8, 7.5, 7.5), (190, 195, 210), "Metal", (0, 0, 90))
    part("Cylinder", (ux, uy - 0.5, uz), (0.4, 4.6, 4.6), (120, 125, 140), "Metal", (0, 0, 90))
    for k in range(8):
        a = 2 * math.pi * k / 8
        ball((ux + 3.4 * math.cos(a), uy - 0.1, uz + 3.4 * math.sin(a)), 0.45, (120, 255, 140) if k % 2 else (255, 230, 90), "Neon")
    ball((ux, uy + 1.0, uz), 1.6, (110, 220, 90))                                           # alien head
    for s in (-1, 1):
        ball((ux + s * 0.38, uy + 1.15, uz + 0.65), 0.55, (20, 20, 25))                    # big eyes
        block((ux + s * 0.4, uy + 2.0, uz), (0.12, 0.9, 0.12), (110, 220, 90), "SmoothPlastic", (0, 0, s * 20))
        ball((ux + s * 0.55, uy + 2.5, uz), 0.3, (110, 220, 90))
    ball((ux, uy + 1.0, uz), 3.6, (170, 220, 255), "Glass")                                # glass dome
group_parts("ufo", ufo)
# splash when Max lands in the pond
def splash():
    for k in range(20):
        a = 2 * math.pi * k / 20
        ball((1.0 + 2.6 * math.cos(a), 0.6 + (k % 3) * 0.7, -8.0 + 1.6 * math.sin(a)), 0.7 + (k % 2) * 0.3,
             (200, 230, 255) if k % 2 else (250, 250, 255), "SmoothPlastic")
    for k in range(10):
        ball((1.0 + random.uniform(-1.4, 1.4), 3.0 + k * 0.7, -8.0 + random.uniform(-1, 1)), 0.6, (180, 220, 255))
group_parts("splash", splash)

# ================================================================== town around
for x in range(-100, 381, 26):
    house(x, 60, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=180)
for x in range(-110, 391, 30):
    plain_tree(x, -50, random.uniform(1.3, 1.8))
tree_ring(80, 360, 420)
sky_clouds(40)
import json as _j
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
T_BIRDS, T_PLANES, T_SPLASH, T_BILL, T_AND, T_ALL, T_ONLY = _W[59][1], _W[62][1], _W[99][1], _W[51][1], _W[52][1], _W[65][1], _W[70][1]
smooth("cash_rain", [(0, HIDE), (T_BILL - 0.001, HIDE), (T_BILL, (0, 0, 0)), (T_AND, (0, -13.5, 0)), (T_AND + 0.001, HIDE)])
track("ufo", [(0, None), (T_ALL, (0, 0, 0)), (T_ONLY, None)])
track("birds", [(0, None), (T_BIRDS - 0.3, (0, 0, 0)), (T_PLANES + 0.2, None)])
smooth("plane", [(0, HIDE), (T_PLANES - 0.4, HIDE), (T_PLANES - 0.399, (30, 0, 0)), (T_ALL, (-30, 0, 0)), (T_ALL + 0.001, HIDE)])
smooth("splash", [(0, HIDE), (T_SPLASH - 0.001, HIDE), (T_SPLASH, (0, -0.6, 0)), (T_SPLASH + 0.35, (0, 0.6, 0)), (T_SPLASH + 0.9, (0, 0.2, 0)), (T_SPLASH + 0.901, HIDE)])
smooth("pond_flock", [(0, (0, 0, 0)), (T_SPLASH, (0, 0, 0)), (T_SPLASH + 0.3, (0, 2.6, 0)), (T_SPLASH + 0.7, (0, 0, 0)), (T_SPLASH + 0.9, (0, 0.6, 0)), (T_SPLASH + 1.1, (0, 0, 0))])
save(__file__)
