import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=314)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
D = round(_j.load(open(os.path.join(HERE, "words.json")))["duration"] + 0.6, 2)
HIDE = [0, -400, 0]
BOLT_SIGN = 1
BENCHES = ((-3.4, -12.0), (3.4, -12.0), (-3.4, -7.0), (3.4, -7.0))


def track(gid, keys, **extra):
    tr, last = [], None
    for t, off in keys:
        o = HIDE if off is None else list(off)
        if last is not None and tr:
            tr.append([round(t - 0.001, 3), last])
        tr.append([round(t, 3), o])
        last = o
    tr.append([99, last])
    GROUPS[gid] = dict({"type": "move", "track": tr}, **extra)


def smooth(gid, keys, **extra):
    GROUPS[gid] = dict({"type": "move", "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys] + [[99, HIDE if keys[-1][1] is None else list(keys[-1][1])]]}, **extra)


ground(patches=0)
for i in range(110):
    gx, gz = random.uniform(-160, 360), random.uniform(-160, 160)
    if not (-130 < gx < 130 and -40 < gz < 40):
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)), random.choice([(92, 158, 68), (104, 172, 78)]),
              "Grass", (0, random.uniform(0, 90), 0))
TRIM, GLASS = (250, 250, 250), (160, 210, 240)


def bench(x, z, c=(150, 95, 55)):
    block((x, 1.4, z), (5.0, 0.25, 1.6), c, "Wood")
    block((x, 2.5, z + 0.75), (5.0, 1.4, 0.22), c, "Wood")
    for sx in (-2.1, 2.1):
        block((x + sx, 0.65, z - 0.4), (0.3, 1.3, 0.3), (60, 60, 65), "Metal")
        block((x + sx, 1.2, z + 0.65), (0.3, 2.4, 0.3), (60, 60, 65), "Metal")


def nice_house(x, wall, roof, z=-14.0, w=16, d=14, h=10):
    shutter = tuple(int(c * 0.7) for c in roof)
    fz = z + d / 2
    block((x, 0.42, z), (w + 0.4, 0.7, d + 0.4), (200, 195, 190), "Concrete")
    block((x, h / 2 + 0.38, z), (w, h - 0.62, d), wall, "SmoothPlastic")
    s_ = d / math.sqrt(2)
    block((x, h, z), (w - 0.2, s_, s_), wall, "SmoothPlastic", (45, 0, 0))
    L = d / math.sqrt(2) + 1.2
    for side in (1, -1):
        block((x, h + d / 4 + 0.3, z + side * (d / 4 + 0.3)), (w + 1.4, 0.5, L), roof, "SmoothPlastic", (side * 45, 0, 0))
    block((x, h + 0.05, fz + 0.9), (w + 1.4, 0.35, 0.35), TRIM, "SmoothPlastic")
    block((x + w * 0.3, h + 3.6, z - 1.5), (1.8, 4.0, 1.8), (170, 80, 70), "Brick")
    block((x, 3.85, fz + 0.10), (3.8, 6.9, 0.12), TRIM, "SmoothPlastic")
    block((x, 3.7, fz + 0.25), (3.0, 6.4, 0.12), (110, 70, 45), "SmoothPlastic")
    for py in (2.2, 5.0):
        block((x, py, fz + 0.36), (2.2, 2.0, 0.04), (95, 60, 38), "SmoothPlastic")
    ball((x + 1.05, 3.6, fz + 0.45), 0.3, (230, 190, 60), "Metal")
    block((x, 7.6, fz + 0.9), (5.0, 0.3, 1.8), roof, "SmoothPlastic", (-12, 0, 0))
    for wx in (-w * 0.3, w * 0.3):
        cxw, cy = x + wx, h * 0.55
        block((cxw, cy, fz + 0.10), (3.6, 3.2, 0.12), TRIM, "SmoothPlastic")
        block((cxw, cy, fz + 0.21), (3.0, 2.6, 0.06), GLASS, "Glass")
        block((cxw, cy, fz + 0.29), (0.18, 2.6, 0.06), TRIM, "SmoothPlastic")
        block((cxw, cy, fz + 0.36), (3.0, 0.18, 0.06), TRIM, "SmoothPlastic")
        for sx in (-2.35, 2.35):
            block((cxw + sx, cy, fz + 0.10), (0.9, 3.2, 0.12), shutter, "SmoothPlastic")
        block((cxw, cy - 1.9, fz + 0.45), (3.4, 0.6, 0.7), (130, 85, 55), "Wood")
        for i in range(5):
            ball((cxw - 1.3 + i * 0.65, cy - 1.45, fz + 0.45), 0.5, [(250, 90, 120), (255, 220, 80), (250, 250, 250)][i % 3])


# ================================================================== street
block((0, 0.04, 0.0), (260, 0.06, 4.0), (215, 205, 185), "Concrete")                                 # sidewalk (top 0.07)
block((0, 0.05, 6.0), (260, 0.08, 8.0), (70, 70, 75), "Asphalt")                                      # road (top 0.09)
for k in range(30):
    block((-124 + k * 8.6, 0.10, 6.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((0, 0.045, 12.0), (260, 0.07, 4.0), (215, 205, 185), "Concrete")
for hx, wall, roof in [(-100, (130, 190, 240), (40, 80, 150)), (-74, (250, 210, 120), (190, 80, 50)), (-48, (170, 220, 160), (60, 110, 70))]:
    nice_house(hx, wall, roof)
    block((hx, 0.03, -4.6), (2.6, 0.05, 5.0), (215, 205, 185), "Concrete")
    for side in (-1, 1):
        for k in range(3):
            bush(hx + side * 11.5, -11 + k * 2.8, 0.9)
    plain_tree(hx + 9.6, -8.0, 0.85)
for lx in (-108, -61, -22, 22, 100):
    lamp(lx, -1.4, 8)
# rule sign by the houses
sign((-49.2, 5.0, -2.85), (6.6, 2.2, 0.25), "ONLY GOOD JOKES!", (255, 255, 255), (60, 150, 80), yaw=180)
for px in (-52.0, -46.4):
    block((px, 2.4, -3.1), (0.25, 4.8, 0.25), (120, 80, 50), "Wood")
# ================================================================== park + talent show stage
block((0, 0.06, -14.0), (40, 0.04, 26.0), (110, 180, 80), "Grass")                                    # lawn (top 0.08)
block((0, STAGE_Y / 2, -25.0), (22, STAGE_Y, 10), (80, 60, 110), "SmoothPlastic")
block((0, STAGE_Y + 0.03, -25.0), (21.6, 0.06, 9.6), (160, 110, 70), "WoodPlanks")
block((0, STAGE_Y - 0.3, STAGE_FRONT + 0.05), (22.2, 0.5, 0.12), (230, 190, 60), "Metal")
block((0, 8.0, -30.4), (24, 12, 0.8), (200, 60, 80), "SmoothPlastic")                                # backdrop
block((0, 14.4, -30.0), (25, 1.2, 1.6), (250, 210, 70), "SmoothPlastic")
sign((0, 11.4, -29.9), (15, 2.8, 0.25), "TALENT SHOW", (255, 255, 255), (60, 40, 120), yaw=180)
for k in range(9):
    ball((-10 + k * 2.5, 9.4, -29.95), 0.55, [(255, 230, 90), (120, 220, 255), (255, 140, 200)][k % 3], "Neon")
for sx in (-1, 1):                                                                                    # curtains
    block((sx * 10.2, 7.5, -29.6), (2.6, 11, 0.5), (170, 30, 40), "Fabric")
part("Cylinder", (-1.2, STAGE_Y + 0.12, -21.2), (0.12, 1.4, 1.4), (40, 40, 45), "Metal", (0, 0, 90))  # mic stand
vcyl(-1.2, STAGE_Y + 0.15, -21.2, 2.45, 0.14, (40, 40, 45), "Metal")
block((-1.2, STAGE_Y + 2.78, -21.2), (0.24, 0.6, 0.24), (30, 30, 35), "SmoothPlastic")
ball((-1.2, STAGE_Y + 3.2, -21.2), 0.46, (170, 170, 180), "Metal")
group_parts("benches", lambda: [bench(bx, bz) for (bx, bz) in BENCHES])
GROUPS["benches"] = {"type": "move", "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]]}
for (tx, tz) in ((-17, -22), (17, -22), (-16, -6), (16, -6)):
    plain_tree(tx, tz, 1.1)
for k in range(8):
    ball((-14 + k * 4, 0.4, -2.2), 0.7, [(255, 90, 120), (255, 220, 70), (250, 250, 250), (140, 120, 255)][k % 4])
# ================================================================== town hall (balcony) and school
H = HALL
block((H, 0.4, -14.0), (22.4, 0.8, 16.4), (200, 195, 190), "Concrete")
block((H, 8.6, -14.0), (22, 16, 16), (235, 225, 205), "SmoothPlastic")
block((H, 16.9, -14.0), (23, 0.8, 17), (150, 150, 155), "SmoothPlastic")                              # roof slab (top 17.3)
block((H, 17.7, -6.2), (23, 0.8, 0.6), (150, 150, 155), "SmoothPlastic")                              # parapet
sign((H, 7.75, -5.85), (6.0, 1.4, 0.25), "TOWN HALL", (255, 255, 255), (60, 70, 110), yaw=180)
block((H, 9.0, -4.6), (10, 0.4, 3.2), (220, 215, 205), "Concrete")                                     # balcony floor (top 9.2)
for k in range(11):
    block((H - 4.8 + k * 0.96, 9.85, -3.15), (0.18, 1.3, 0.18), (250, 250, 250), "SmoothPlastic")
block((H, 10.55, -3.15), (10, 0.22, 0.3), (250, 250, 250), "SmoothPlastic")
for sx in (-1, 1):
    block((H + sx * 4.85, 9.85, -4.6), (0.3, 1.3, 3.0), (250, 250, 250), "SmoothPlastic")
block((H, 11.4, -5.92), (3.4, 4.0, 0.12), (110, 70, 45), "SmoothPlastic")                              # balcony door
block((H, 3.6, -5.82), (4.2, 6.2, 0.12), (250, 250, 250), "SmoothPlastic")
block((H, 3.5, -5.7), (3.4, 5.8, 0.12), (110, 70, 45), "SmoothPlastic")
for wx in (-7.5, 7.5):
    for wy in (4.0, 11.4):
        block((H + wx, wy, -5.9), (3.2, 3.4, 0.12), (250, 250, 250), "SmoothPlastic")
        block((H + wx, wy, -5.8), (2.6, 2.8, 0.08), GLASS, "Glass")
for sx in (-1, 1):
    vcyl(H + sx * 3.2, 0.8, -4.0, 8.0, 0.7, (250, 250, 250), "SmoothPlastic")                          # columns under the balcony
vcyl(H + 9.5, 17.3, -9.0, 6.0, 0.2, (200, 200, 205), "Metal")
block((H + 10.6, 22.4, -9.0), (2.2, 1.4, 0.06), (60, 110, 200), "Fabric")
S = SCHOOL
block((S, 7, -16), (30, 14, 12), (200, 80, 60), "Brick")
block((S, 14.4, -16), (31, 0.8, 12.8), (240, 235, 225), "SmoothPlastic")
sign((S, 12.1, -9.85), (10, 2.0, 0.25), "SCHOOL", (255, 255, 255), (40, 80, 160), yaw=180)
block((S, 3.6, -9.92), (4.0, 6.4, 0.12), (40, 80, 160), "SmoothPlastic")
for wx in (-10, -5.5, 5.5, 10):
    for wy in (4.2, 9.4):
        block((S + wx, wy, -9.92), (3.0, 2.6, 0.12), (250, 250, 250), "SmoothPlastic")
        block((S + wx, wy, -9.82), (2.4, 2.0, 0.08), GLASS, "Glass")
vcyl(S + 18, 0, -6, 16, 0.3, (210, 210, 215), "Metal")
block((S + 19.4, 14.6, -6), (2.6, 1.6, 0.06), (220, 40, 50), "Fabric")
for x in range(-110, 121, 24):                                                                       # houses across the road (south side, seen in wide shots)
    house(x, 34, 16, 12, random.uniform(9, 12), yaw=180)
for x in range(-120, 131, 30):
    plain_tree(x, -50, random.uniform(1.4, 1.9))
tree_ring(70, 380, 440)
sky_clouds(30)

# ================================================================== dinner room (x = DINNER)
X = DINNER
block((X, 0.1, -1.0), (22, 0.2, 16), (170, 120, 80), "WoodPlanks")                                  # floor top 0.2
block((X, 6.0, -9.5), (22, 12, 1.0), (240, 220, 170), "SmoothPlastic")
for sx in (-1, 1):
    block((X + sx * 11.5, 6.0, -1.0), (1.0, 12, 18), (240, 220, 170), "SmoothPlastic")
block((X, 12.4, -1.0), (24, 0.8, 18), (250, 245, 235), "SmoothPlastic")
block((X, 1.0, -8.94), (21, 1.6, 0.12), (190, 150, 100), "Wood")                                    # wainscot
block((X - 5.0, 6.8, -8.95), (5.0, 4.0, 0.12), (250, 250, 250), "SmoothPlastic")                     # window
block((X - 5.0, 6.8, -8.85), (4.2, 3.2, 0.08), (150, 200, 240), "Glass")
for sx in (-1, 1):
    block((X - 5.0 + sx * 3.0, 6.8, -8.8), (1.1, 4.6, 0.12), (200, 70, 80), "Fabric")
block((X + 5.0, 7.0, -8.95), (3.2, 2.4, 0.12), (120, 80, 40), "Wood")                                 # picture
block((X + 5.0, 7.0, -8.86), (2.6, 1.8, 0.06), (120, 190, 230), "SmoothPlastic")
ball((X + 4.6, 6.8, -8.8), 0.9, (90, 170, 80), "SmoothPlastic")
block((X, 11.6, -2.0), (0.15, 1.4, 0.15), (40, 40, 45), "Metal")
ball((X, 10.6, -2.0), 1.4, (255, 240, 200), "Neon", light={"color": [255, 230, 190], "range": 24, "brightness": 1.2})
block((X, 3.05, -2.0), (10.6, 0.3, 3.4), (130, 85, 55), "Wood")                                       # table (top 3.2)
block((X, 3.22, -2.0), (10.8, 0.04, 3.6), (250, 250, 250), "Fabric")
for (lx, lz) in ((-4.9, -0.6), (4.9, -0.6), (-2.2, -0.6), (2.2, -0.6)):
    block((X + lx, 1.5, lz), (0.3, 2.8, 0.3), (110, 70, 45), "Wood")
ball((X, 3.62, -2.0), 1.0, (200, 130, 60), "SmoothPlastic")                                           # roast chicken
for (px, pz) in ((0, -3.0), (-4.4, -3.0), (4.4, -3.0)):
    part("Cylinder", (X + px, 3.27, pz), (0.06, 1.2, 1.2), (250, 250, 250), "SmoothPlastic", (0, 0, 90))
    ball((X + px, 3.42, pz), 0.55, [(90, 170, 70), (240, 200, 80), (200, 90, 60)][int(px) % 3])
vcyl(X - 2.2, 3.24, -2.6, 1.0, 0.4, (200, 230, 250), "Glass")
vcyl(X + 2.2, 3.24, -2.6, 1.0, 0.4, (200, 230, 250), "Glass")
def chair(cx, cz, back_dir):
    block((cx, 1.85, cz), (2.4, 0.3, 2.4), (150, 100, 60), "Wood")                                    # seat top 2.0
    bx, bz = (cx - back_dir[0] * 1.15, cz - back_dir[1] * 1.15)
    block((bx, 3.6, bz), (2.4 if back_dir[0] == 0 else 0.3, 3.2, 0.3 if back_dir[0] == 0 else 2.4), (150, 100, 60), "Wood")
    for lx in (-1, 1):
        for lz in (-1, 1):
            block((cx + lx * 1.0, 0.95, cz + lz * 1.0), (0.25, 1.5, 0.25), (130, 85, 50), "Wood")
group_parts("chairs", lambda: (chair(X, -4.9, (0, 1)), chair(X - 4.4, -4.9, (0, 1)), chair(X + 4.4, -4.9, (0, 1))))
GROUPS["chairs"] = {"type": "move", "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]]}

# ================================================================== weather groups
def cloud_puff(x, y, z, s, col):
    for (dx, dy, dz, d) in ((0, 0, 0, 2.6), (1.4, -0.2, 0.2, 2.0), (-1.4, -0.1, 0.1, 2.1), (0.6, 0.8, -0.2, 1.9), (-0.7, 0.7, 0.3, 1.7)):
        ball((x + dx * s, y + dy * s, z + dz * s), d * s, col, "SmoothPlastic")
def drizzle(x, y, z, s, n, seed, lo=0.8, hi=1.9):
    r = random.Random(seed)
    for k in range(n):
        block((x + r.uniform(-1.6, 1.6) * s, y - r.uniform(lo, hi) * s, z + r.uniform(-0.8, 0.8) * s), (0.08, 0.6, 0.08), (150, 200, 255), "Neon")
GRAY = (95, 100, 115)
WALK0, WALK1 = (-96.0, 0.6), (-84.0, 0.6)                                                             # Walter's walk (hook)
group_parts("wcloud", lambda: (cloud_puff(WALK0[0], 8.6, WALK0[1], 0.9, GRAY), drizzle(WALK0[0], 8.0, WALK0[1], 0.9, 26, 1)))
group_parts("wdrops", lambda: drizzle(WALK0[0], 8.6, WALK0[1], 0.9, 22, 2))
group_parts("dcloud", lambda: (cloud_puff(X, 8.9, -4.9, 0.7, GRAY), drizzle(X, 8.4, -4.9, 0.7, 16, 3)))
group_parts("ddrops", lambda: drizzle(X, 8.9, -4.9, 0.7, 14, 4))
def storm():
    r = random.Random(6)
    for k in range(70):
        x, z = r.uniform(-130, 130), r.uniform(-70, 40)
        cloud_puff(x, r.uniform(34, 44), z, r.uniform(3.0, 5.0), r.choice([(70, 72, 85), (85, 88, 100), (60, 62, 74)]))
group_parts("storm", storm)
def gus_cloud():
    cloud_puff(-1.2, 12.8, -22.6, 1.5, (60, 62, 74))
    drizzle(-1.2, 12.0, -22.6, 1.5, 30, 11, 0.6, 1.6)
group_parts("guscloud", gus_cloud)
_SJ = _j.load(open(os.path.join(HERE, "story.json")))
CAMS = []
for _s in _SJ["shots"]:
    if _s.get("light") != "storm":
        continue
    for _c in ([(_s.get("from") or {}).get("pos"), (_s.get("to") or {}).get("pos")] + [k["pos"] for k in (_s.get("keys") or [])]):
        if _c:
            CAMS.append(_c)
def rain(seed):
    r = random.Random(seed)
    for k in range(1700):
        x, z = r.uniform(-110, 100), r.uniform(-36, 24)
        if any((x - c[0]) ** 2 + (z - c[2]) ** 2 < 4.5 ** 2 for c in CAMS):
            continue
        block((x, r.uniform(0, 30), z), (0.1, 1.7, 0.1), (170, 205, 250), "SmoothPlastic", t=0.2)
group_parts("rainA", rain, 1)
group_parts("rainB", rain, 2)
def bolt(x0, z0, seed):
    r = random.Random(seed)
    x, y = x0, 36.0
    while y > 2:
        nx, ny = x + r.uniform(-3, 3), y - r.uniform(4, 7)
        L = math.hypot(nx - x, ny - y)
        block(((x + nx) / 2, (y + ny) / 2, z0), (0.9, L + 0.6, 0.9), (255, 245, 140), "Neon", (0, 0, BOLT_SIGN * math.degrees(math.atan2(nx - x, y - ny))))
        x, y = nx, ny
group_parts("bolt1", bolt, 14.0, -36.0, 3)
group_parts("bolt2", bolt, -12.0, -40.0, 7)
def flood():
    block((0, 0.0, 0.0), (270, 0.3, 120), (70, 140, 200), "SmoothPlastic")
    r = random.Random(9)
    for k in range(60):                                                                              # ripples
        block((r.uniform(-120, 120), 0.18, r.uniform(-40, 30)), (r.uniform(1.5, 4), 0.02, 0.18), (170, 210, 245), "SmoothPlastic", (0, r.uniform(0, 180), 0))
group_parts("flood", flood)
def boat(x, z, col):
    block((x, 1.55, z), (7.6, 0.3, 2.8), col, "Wood")                                                 # floor (top 1.7)
    for sz in (-1, 1):
        block((x, 2.05, z + sz * 1.35), (7.6, 1.0, 0.3), col, "Wood")
    for sx in (-1, 1):
        block((x + sx * 3.7, 2.05, z), (0.3, 1.0, 2.7), col, "Wood")
    block((x, 2.6, z + 1.35), (7.8, 0.14, 0.36), (250, 250, 250), "SmoothPlastic")
    block((x, 2.6, z - 1.35), (7.8, 0.14, 0.36), (250, 250, 250), "SmoothPlastic")
    for sx in (-1.9, 1.7):
        block((x + sx, 1.85, z), (1.2, 0.3, 2.5), (200, 170, 120), "Wood")                             # seats (top 2.0)
    for sz in (-1, 1):                                                                                 # oars
        block((x + 0.2, 2.2, z + sz * 2.6), (0.18, 0.18, 3.0), (160, 120, 70), "Wood", (sz * 20, 0, 0))
        block((x + 0.2, 1.4, z + sz * 3.9), (0.6, 0.12, 1.0), (160, 120, 70), "Wood", (sz * 20, 0, 0))
BOAT_A0, BOAT_B0 = (60.0, 4.4), (47.0, 8.6)
group_parts("boatA", boat, BOAT_A0[0], BOAT_A0[1], (220, 70, 60))
group_parts("boatB", boat, BOAT_B0[0], BOAT_B0[1], (60, 140, 220))
def duck(x, y, z, d=1, body=(250, 250, 250)):
    block((x, y + 0.5, z), (1.4, 0.75, 0.95), body, "SmoothPlastic")
    block((x - 0.75 * d, y + 0.75, z), (0.35, 0.35, 0.6), body, "SmoothPlastic", (0, 0, -25 * d))
    block((x + 0.45 * d, y + 1.05, z), (0.18, 0.5, 0.3), body, "SmoothPlastic")
    ball((x + 0.55 * d, y + 1.4, z), 0.65, body, "SmoothPlastic")
    block((x + 0.98 * d, y + 1.34, z), (0.38, 0.14, 0.3), (250, 150, 30), "SmoothPlastic")
    for s in (-1, 1):
        ball((x + 0.75 * d, y + 1.52, z + s * 0.22), 0.13, (20, 20, 25), "SmoothPlastic")
        block((x, y + 0.06, z + s * 0.22), (0.35, 0.1, 0.22), (250, 150, 30), "SmoothPlastic")
DUCK0 = (H - 2.5, 18.1, -6.2)                                                                          # on the parapet
group_parts("duck", duck, DUCK0[0], DUCK0[1], DUCK0[2], 1)
def sun():
    ball((60, 70, -120), 24, (255, 230, 90), "Neon")
    for k in range(12):
        a = 2 * math.pi * k / 12
        block((60 + 19 * math.cos(a), 70 + 19 * math.sin(a), -121), (2.2, 8, 1), (255, 220, 80), "Neon", (0, 0, math.degrees(a) - 90))
    for i, col in enumerate([(240, 70, 70), (250, 160, 50), (250, 230, 70), (90, 200, 90), (80, 140, 240), (150, 90, 220)]):     # rainbow
        rr = 46 - i * 2.2
        for k in range(28):
            a = math.pi * k / 27
            block((44 + rr * math.cos(a), 16 + rr * math.sin(a), -100), (2.4, 2.4, 0.6), col, "Neon", (0, 0, math.degrees(a)))
group_parts("sun", sun)

# ------------------------------------------------------------------ timing
T_DAD, T_DRIZZLE, T_SO, T_EVERY = w(15), w(22), w(23), w(32)
T_BOOM, T_THUNDER, T_THE, T_STREETS, T_RIVERS, T_PEOPLE = w(55), w(56), w(57), w(62), w(66), w(67)
T_THEN, T_SLIP, T_AND, T_LANDED, T_HEAD, T_WHOLE, T_SUNW, T_SUN = w(87), w(90), w(91), w(92), w(97), w(98), w(104), w(105)
T_EVERYBODY = w(116)
smooth("wcloud", [(0, (0, 0, 0)), (T_DAD, (WALK1[0] - WALK0[0], 0, 0)), (T_DAD + 0.001, HIDE)])
smooth("wdrops", [(0, (0, 0, 0)), (T_DAD, (WALK1[0] - WALK0[0], -0.6, 0)), (T_DAD + 0.001, HIDE)], jitter=[0, T_DAD, 0.3])
track("dcloud", [(0, None), (T_DRIZZLE, (0, 0, 0)), (T_SO, None)])
smooth("ddrops", [(0, HIDE), (T_DRIZZLE - 0.001, HIDE), (T_DRIZZLE, (0, 0, 0)), (T_SO, (0, -0.6, 0)), (T_SO + 0.001, HIDE)], jitter=[T_DRIZZLE, T_SO, 0.3])
smooth("storm", [(0, HIDE), (T_BOOM - 0.001, HIDE), (T_BOOM, (0, 30, 0)), (T_BOOM + 0.35, (0, 0, 0)), (T_SUNW, (0, 0, 0)), (T_SUN + 0.6, (0, 90, 0)), (T_SUN + 0.601, HIDE)])
smooth("guscloud", [(0, HIDE), (w(54) + 0.25, HIDE), (w(54) + 0.251, (0, 4, 0)), (T_BOOM, (0, 0, 0)), (T_THE, (0, 0, 0)), (T_THE + 0.001, HIDE)])
def saw(gid, t0, t1, per, drop, ph):
    keys, t = [(0, HIDE), (t0 - 0.001, HIDE)], t0 - ph
    while t < t1:
        a, b = max(t, t0), min(t + per, t1)
        u0, u1 = (a - t) / per, (b - t) / per
        keys += [(a, (0, -drop * u0, 0)), (b - 0.001, (0, -drop * u1, 0))]
        t += per
    keys.append((t1, HIDE))
    smooth(gid, keys)
saw("rainA", T_BOOM + 0.3, T_SUN + 0.2, 0.32, 14.0, 0.0)
saw("rainB", T_BOOM + 0.3, T_SUN + 0.2, 0.32, 14.0, 0.16)
track("bolt1", [(0, None), (T_BOOM + 0.05, (0, 0, 0)), (T_BOOM + 0.3, None), (T_THUNDER, (0, 0, 0)), (T_THUNDER + 0.25, None)])
track("bolt2", [(0, None), (T_THUNDER + 0.15, (0, 0, 0)), (T_THUNDER + 0.45, None)])
smooth("flood", [(0, HIDE), (T_THE, HIDE), (T_THE + 0.001, (0, -0.4, 0)), (T_STREETS, (0, 0.2, 0)), (T_RIVERS + 0.3, (0, WATER_TOP - 0.15, 0)),
                 (T_SUN, (0, WATER_TOP - 0.15, 0)), (T_SUN + 0.8, (0, -0.4, 0)), (T_SUN + 0.801, HIDE)])
BOAT_DX = 13.0
for g in ("boatA", "boatB"):
    smooth(g, [(0, HIDE), (T_PEOPLE - 0.001, HIDE), (T_PEOPLE, (0, 0, 0)), (T_THEN, (BOAT_DX, 0, 0)), (T_SUNW, (BOAT_DX + 4, 0, 0)), (T_SUNW + 0.001, HIDE)])
smooth("duck", [(0, (0, 0, 0)), (T_SLIP - 0.05, (0, 0, 0)), (T_SLIP + 0.3, (1.2, 0.2, 0.3)), (T_AND, (2.5, -0.6, 1.6)), (T_LANDED + 0.35, (2.5, -3.7, 1.6)), (T_LANDED + 0.351, HIDE)])
track("sun", [(0, None), (T_SUNW, (0, 0, 0))])
save(__file__)
