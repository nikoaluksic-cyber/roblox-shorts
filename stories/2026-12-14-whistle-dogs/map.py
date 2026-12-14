import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=214)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
HIDE = [0, -400, 0]
D = round(_j.load(open(os.path.join(HERE, "words.json")))["duration"] + 0.6, 2)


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


DOGC = [((230, 180, 90), (200, 140, 60)), ((140, 90, 50), (100, 60, 35)), ((45, 40, 40), (25, 22, 22)), ((240, 238, 230), (210, 205, 195)),
        ((150, 150, 155), (110, 110, 115)), ((230, 140, 60), (250, 240, 230)), ((200, 160, 120), (120, 80, 50))]


def dog(x, y, z, s=1.0, ci=0, yaw=0.0, tongue=True, collar=(220, 50, 50)):
    """blocky dog, local front = -Z (yaw like characters: 0 faces -Z, 180 faces +Z)"""
    c, c2 = DOGC[ci % len(DOGC)]
    parts = [("Block", (0, 1.3 * s, 0.1 * s), (1.2 * s, 1.0 * s, 2.2 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 2.1 * s, -1.25 * s), (1.0 * s, 1.0 * s, 1.0 * s), c, "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.88 * s, -1.95 * s), (0.62 * s, 0.5 * s, 0.5 * s), c2, "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0, 2.05 * s, -2.22 * s), (0.28 * s, 0.24 * s, 0.2 * s), (25, 25, 28), "SmoothPlastic", (0, 0, 0)),
             ("Block", (-0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, 12)),
             ("Block", (0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), c2, "SmoothPlastic", (0, 0, -12)),
             ("Ball", (-0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Ball", (0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22), "SmoothPlastic", (0, 0, 0)),
             ("Block", (0, 1.95 * s, 1.35 * s), (0.22 * s, 0.9 * s, 0.22 * s), c, "SmoothPlastic", (-35, 0, 0)),
             ("Block", (0, 1.72 * s, -0.86 * s), (1.04 * s, 0.22 * s, 0.24 * s), collar, "SmoothPlastic", (0, 0, 0))]
    if tongue:
        parts.append(("Block", (0, 1.58 * s, -2.05 * s), (0.26 * s, 0.06 * s, 0.34 * s), (240, 110, 130), "SmoothPlastic", (25, 0, 0)))
    for lx in (-0.38, 0.38):
        for lz in (-0.7, 0.85):
            parts.append(("Block", (lx * s, 0.42 * s, lz * s), (0.34 * s, 0.84 * s, 0.34 * s), c, "SmoothPlastic", (0, 0, 0)))
    place(parts, x, y, z, yaw)


ground(patches=0)
for i in range(110):
    gx, gz = random.uniform(-140, 340), random.uniform(-160, 160)
    if not (-55 < gx < 55 and -50 < gz < 70) and not (120 < gx < 290 and -30 < gz < 30):
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)), random.choice([(92, 158, 68), (104, 172, 78)]),
              "Grass", (0, random.uniform(0, 90), 0))

# ================================================================== stadium
block((0, 0.04, 12.0), (80, 0.06, 92), (190, 90, 70), "Concrete")                                 # running track (top 0.07)
block((0, 0.1, 11.0), (64, 0.08, 76), (80, 160, 70), "Grass")                                      # field (top 0.14)
for k in range(9):
    block((0, 0.155, -20 + k * 8), (60, 0.02, 0.3), (250, 250, 250), "SmoothPlastic")              # yard lines
for k in range(4):
    block((-28 + k * 0.01, 0.155 + 0.001 * k, 11.0), (0.3, 0.02, 72) if False else (0.3, 0.02, 0.3), (250, 250, 250), "SmoothPlastic") if False else None
# stage
block((0, STAGE_Y / 2, -34.0), (32, STAGE_Y, 12), (60, 60, 75), "SmoothPlastic")
block((0, STAGE_Y + 0.03, -34.0), (31.6, 0.06, 11.6), (150, 100, 60), "WoodPlanks")               # stage floor (top 2.06)
block((0, STAGE_Y - 0.25, STAGE_FRONT + 0.05), (32.2, 0.5, 0.12), (230, 190, 60), "Metal")        # gold trim
block((0, 9.0, -40.5), (34, 14, 1.0), (40, 40, 70), "SmoothPlastic")                              # backdrop
sign((0, 13.4, -39.85), (20, 3.0, 0.3), "SCHOOL CONCERT", (255, 255, 255), (220, 60, 90), yaw=180)
for k in range(12):                                                                                 # star lights on the backdrop
    ball((-15 + k * 2.7, 10.6 + (k % 2) * 0.6, -39.9), 0.6, [(255, 230, 90), (120, 220, 255), (255, 140, 200)][k % 3], "Neon")
for sx in (-1, 1):
    block((sx * 17.5, 10.0, -34.0), (1.0, 16, 1.0), (50, 50, 55), "Metal")                         # truss posts
block((0, 18.0, -34.0), (36, 1.0, 1.0), (50, 50, 55), "Metal")
for k in range(7):
    block((-12 + k * 4, 17.2, -34.0), (0.8, 0.9, 0.8), (40, 40, 45), "Metal")
    ball((-12 + k * 4, 16.6, -33.7), 0.6, [(255, 240, 200), (255, 120, 150), (140, 200, 255)][k % 3], "Neon")
SPK = []
for sx in (-1, 1):                                                                                  # speaker stacks
    x = sx * 12.5
    block((x, STAGE_Y + 4.5, -33.5), (5.0, 9.0, 3.0), (30, 30, 34), "SmoothPlastic")
    for (cy, d) in ((STAGE_Y + 2.0, 3.4), (STAGE_Y + 5.6, 2.4), (STAGE_Y + 8.0, 1.2)):
        part("Cylinder", (x, cy, -31.98), (0.08, d, d), (80, 80, 88), "SmoothPlastic", (0, 90, 0))
        part("Cylinder", (x, cy, -31.9), (0.08, d * 0.35, d * 0.35), (20, 20, 22), "SmoothPlastic", (0, 90, 0))
    SPK.append((x, STAGE_Y + 3.5, -31.8))
# microphone stand (the mic itself is a group: Tyler grabs it)
part("Cylinder", (-1.2, STAGE_Y + 0.12, -29.4), (0.12, 1.4, 1.4), (40, 40, 45), "Metal", (0, 0, 90))
vcyl(-1.2, STAGE_Y + 0.15, -29.4, 3.05, 0.14, (40, 40, 45), "Metal")
def mic():
    block((-1.2, STAGE_Y + 3.4, -29.4), (0.24, 0.65, 0.24), (30, 30, 35), "SmoothPlastic")
    ball((-1.2, STAGE_Y + 3.85, -29.4), 0.48, (170, 170, 180), "Metal")
group_parts("mic", mic)
# rule sign on an easel
block((8.6, STAGE_Y + 1.4, -29.6), (0.2, 2.8, 0.2), (130, 90, 50), "Wood", (10, 0, 0))
block((10.6, STAGE_Y + 1.4, -29.6), (0.2, 2.8, 0.2), (130, 90, 50), "Wood", (10, 0, 0))
sign((9.6, STAGE_Y + 3.6, -29.15), (5.0, 2.6, 0.2), "NO WHISTLING INTO THE MIC!", (220, 40, 40), (255, 255, 240), yaw=180)
for k in range(10):                                                                                 # footlights
    block((-13.5 + k * 3, STAGE_Y + 0.25, STAGE_FRONT + 0.6), (0.8, 0.4, 0.5), (255, 230, 150), "Neon")
# bleachers
for sx in (-1, 1):
    for r in range(6):
        block((sx * (38.8 + r * 1.6), (r + 1) * 0.5, 11.0), (1.6, (r + 1) * 1.0, 70), (190, 190, 195), "Concrete")
        block((sx * (38.8 + r * 1.6), (r + 1) * 1.0 + 0.15, 11.0), (1.2, 0.3, 69), (220, 60, 90) if r % 2 == 0 else (60, 120, 220), "SmoothPlastic")
    block((sx * 48.6, 4.5, 11.0), (1.0, 9.0, 70), (190, 190, 195), "Concrete")
for (lx, lz) in ((-46, -30), (46, -30), (-46, 54), (46, 54)):                                      # light towers
    vcyl(lx, 0, lz, 26, 0.9, (150, 150, 155), "Metal")
    block((lx, 27.0, lz), (6, 3.5, 1.0), (60, 60, 65), "Metal")
    for k in range(3):
        block((lx - 2 + k * 2, 27.0, lz + (0.55 if lz < 0 else -0.55)), (1.5, 2.6, 0.1), (255, 250, 220), "Neon")
# gate + fence at the south end
for sx in (-1, 1):
    block((sx * 6.5, 5.0, GATE_Z), (2.2, 10, 2.2), (170, 80, 60), "Brick")
    ball((sx * 6.5, 10.6, GATE_Z), 1.6, (230, 190, 60), "Metal")
    for k in range(14):
        x = sx * (9 + k * 2.0)
        block((x, 1.6, GATE_Z), (0.2, 3.2, 0.2), (150, 150, 155), "Metal")
    block((sx * 22.0, 3.0, GATE_Z), (27, 0.2, 0.2), (150, 150, 155), "Metal")
    block((sx * 22.0, 1.6, GATE_Z), (27, 0.2, 0.2), (150, 150, 155), "Metal")
block((0, 9.6, GATE_Z), (15.4, 1.6, 1.2), (170, 80, 60), "Brick")
sign((0, 9.6, GATE_Z + 0.75), (10, 1.3, 0.2), "STADIUM", (255, 255, 255), (40, 70, 150), yaw=180)
sign((0, 9.6, GATE_Z - 0.75), (10, 1.3, 0.2), "GO TIGERS!", (255, 255, 255), (220, 120, 30), yaw=0)
block((0, 0.06, GATE_Z + 14), (14, 0.08, 26), (200, 195, 185), "Concrete")                        # path to the gate (outside)
for x in range(-70, 71, 28):
    plain_tree(x, GATE_Z + 34, 1.4)
for x in range(-60, 61, 30):
    plain_tree(x, -60, 1.6)

# ---- sound rings from the speakers (scale groups), and from the stadium over the town
def ring(cx, cy, cz, r, n, sz, col, vertical=True):
    for k in range(n):
        a = 2 * math.pi * k / n
        if vertical:
            block((cx + r * math.cos(a), cy + r * math.sin(a), cz), (sz, sz, sz * 0.4), col, "Neon", (0, 0, math.degrees(a)))
        else:
            block((cx + r * math.cos(a), cy, cz + r * math.sin(a)), (sz, sz * 0.4, sz), col, "Neon", (0, -math.degrees(a), 0))
RING_T = w(49)       # whistled
for i, (x, y, z) in enumerate(SPK):
    for j in range(3):
        gid = f"ring{i}{j}"
        group_parts(gid, ring, x, y, z + 0.3, 1.5, 18, 0.35, (120, 220, 255))
        t0 = RING_T + 0.12 + j * 0.3
        GROUPS[gid] = {"type": "scale", "base": [x, y, z + 0.3], "track": [[0, 0], [t0 - 0.001, 0], [t0, 1.0], [t0 + 0.9, 6.0], [t0 + 0.901, 0], [99, 0]]}
for j in range(0):                                                                                  # (no mic rings: they covered his face)
    gid = f"micring{j}"
    group_parts(gid, ring, -1.2, STAGE_Y + 3.85, -29.0, 0.8, 14, 0.22, (255, 240, 120))
    t0 = RING_T + j * 0.18
    GROUPS[gid] = {"type": "scale", "base": [-1.2, STAGE_Y + 3.85, -29.0], "track": [[0, 0], [t0 - 0.001, 0], [t0, 1.0], [t0 + 0.5, 3.4], [t0 + 0.501, 0], [99, 0]]}

# ================================================================== the street (examples + the chase)
S = STREET
TRIM, GLASS = (250, 250, 250), (160, 210, 240)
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
HOUSES = [(S - 78, (130, 190, 240), (40, 80, 150)), (S - 52, (250, 210, 120), (190, 80, 50)), (S - 26, (170, 220, 160), (60, 110, 70)),
          (S, (240, 170, 190), (170, 60, 100)), (S + 26, (230, 230, 225), (60, 70, 90)), (S + 52, (250, 200, 160), (150, 70, 60)),
          (S + 78, (200, 190, 240), (90, 70, 150))]
block((S, 0.04, 1.6), (220, 0.06, 4.0), (215, 205, 185), "Concrete")                               # sidewalk (top 0.07)
block((S, 0.05, 9.0), (220, 0.08, 10.0), (70, 70, 75), "Asphalt")                                   # road (top 0.09)
for k in range(26):
    block((S - 104 + k * 8.4, 0.10, 9.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((S, 0.045, 16.5), (220, 0.07, 4.0), (215, 205, 185), "Concrete")                              # far sidewalk
for hx, wall, roof in HOUSES:
    nice_house(hx, wall, roof)
    block((hx, 0.03, -3.2), (2.6, 0.05, 6.6), (215, 205, 185), "Concrete")                         # front path
    for side in (-1, 1):
        for k in range(3):
            bush(hx + side * 11.5, -11 + k * 2.8, 0.9)
        block((hx + side * 5.5, 0.2, -5.4), (3.6, 0.36, 1.2), (110, 75, 45), "Ground")              # flower bed
        for k in range(4):
            ball((hx + side * (4.2 + k * 0.85), 0.62, -5.4), 0.55, [(255, 90, 90), (255, 220, 70), (250, 250, 250), (140, 120, 255)][k])
    plain_tree(hx + 9.6, -8.0, 0.85)
    block((hx + 5.2, 1.0, -0.6), (0.25, 2.0, 0.25), (120, 80, 50), "Wood")                         # mailbox
    block((hx + 5.2, 2.2, -0.6), (0.8, 0.7, 1.2), wall, "SmoothPlastic")
for lx in (S - 65, S - 39, S + 13, S + 39, S + 65):
    lamp(lx, -0.6, 8)
for x in range(int(S - 100), int(S + 101), 25):                                                     # houses across the road (seen in aerials)
    house(x, 46, 16, 12, random.uniform(9, 12), yaw=180)
sign((S - 12.0, 4.6, 2.85), (6.4, 1.8, 0.25), "LEAVING TOWN", (255, 255, 255), (40, 130, 70), yaw=180)
block((S - 14.4, 1.9, 2.6), (0.25, 3.8, 0.25), (150, 150, 155), "Metal")
block((S - 9.6, 1.9, 2.6), (0.25, 3.8, 0.25), (150, 150, 155), "Metal")

# ---- dog groups
GIRL = (S + 48.0, 3.2)
GRAMPS = (S + 22.0, 3.6)
BEN = (S - 40.0, 3.4)
def hook_l():
    for (dx, dz, s, ci) in ((-3.4, 1.4, 0.8, 0), (-4.4, -0.6, 0.65, 2), (-2.6, 3.4, 0.55, 5)):
        dog(BEN[0] + dx, 0.09, BEN[1] + dz, s, ci, -90 + (dz * 8))
def hook_r():
    for (dx, dz, s, ci) in ((3.4, 1.2, 0.85, 1), (4.4, 3.2, 0.6, 3), (2.6, 3.6, 0.5, 6)):
        dog(BEN[0] + dx, 0.09, BEN[1] + dz, s, ci, 90 - (dz * 8))
group_parts("hook_l", hook_l)
group_parts("hook_r", hook_r)
group_parts("puppy", lambda: dog(GIRL[0] + 2.4, 0.09, GIRL[1] + 1.2, 0.5, 5, 110))
def pile():
    gx, gz = GRAMPS
    spots = [(2.6, -0.6, 0.8, 0, 110), (-2.7, -0.4, 0.75, 1, -110), (2.9, 1.8, 0.7, 2, 130), (-2.8, 2.0, 0.6, 3, -130),
             (1.3, 3.4, 0.55, 4, 170), (-1.4, 3.5, 0.6, 5, 190), (3.6, -2.4, 0.65, 6, 60), (-3.4, -2.6, 0.7, 0, -60), (0.0, -2.9, 0.75, 2, 0)]
    for (dx, dz, s, ci, yw) in spots:
        dog(gx + dx, 0.09, gz + dz, s, ci, yw)
    dog(gx, 3.82, gz + 0.1, 0.42, 3, 180)        # a little dog standing on his head
group_parts("pile", pile)
def street_run():                                                                                    # dogs running out along the road (aerial)
    r = random.Random(5)
    for k in range(26):
        dog(S - 60 + r.uniform(-30, 70), 0.09, r.uniform(5.5, 12.5), r.uniform(0.6, 1.0), k, 90)
    for hx, _, _ in HOUSES:
        dog(hx + r.uniform(-1, 1), 0.07, -1.0, r.uniform(0.6, 0.9), r.randrange(7), 180)
group_parts("street_run", street_run)
def chase():                                                                                         # the pack behind the mailman (he runs toward -X)
    r = random.Random(8)
    for k in range(30):
        dog(S + 3.2 + r.uniform(0, 15), 0.09, 9.0 + r.uniform(-3.4, 3.4) * min(1.0, 0.4 + k / 12), r.uniform(0.6, 1.05), k, 90)
group_parts("chase", chase)
for k in range(3):                                                                                   # town-wide rings over the street
    gid = f"townring{k}"
    group_parts(gid, ring, S - 40, 6.0, -40.0, 8.0, 60, 0.5, (120, 220, 255), False)
    t0 = w(52) + k * 0.35
    GROUPS[gid] = {"type": "scale", "base": [S - 40, 6.0, -40.0], "track": [[0, 0], [t0 - 0.001, 0], [t0, 1.0], [t0 + 1.4, 9.0], [t0 + 1.401, 0], [99, 0]]}

# ---- stadium dog groups
def big_dogs():
    for (dx, dz, ci) in ((-4.0, 0, 0), (0, -2.5, 2), (4.0, 0.5, 4), (-2.2, 4, 1), (2.4, 4.5, 3), (0.2, 7.5, 6)):
        dog(dx, 0.14, 44 + dz, 1.5, ci, 0)
group_parts("big", big_dogs)
def little_dogs():
    r = random.Random(3)
    for k in range(16):
        dog(r.uniform(-10, 6), 0.14, 30 + r.uniform(-3, 3), r.uniform(0.38, 0.5), k, -90)
group_parts("little", little_dogs)
FILL = 4
def fill(part_i):
    r = random.Random(20 + part_i)
    keep = [(x, z, 3.6) for (x, z) in AUD.values()] + [(0, 47, 4.0)]
    k = 0
    for gx in range(-29, 30, 4):
        for gz in range(-24, 47, 4):
            k += 1
            if k % FILL != part_i:
                continue
            x, z = gx + r.uniform(-1.2, 1.2), gz + r.uniform(-1.2, 1.2)
            if any(math.hypot(x - kx, z - kz) < kr for kx, kz, kr in keep) or (abs(x) < 3.5 and z > 38):
                continue
            dog(x, 0.14, z, r.uniform(0.55, 1.15), r.randrange(7), r.uniform(-60, 60) + (180 if r.random() < 0.3 else 0))
for i in range(FILL):
    group_parts(f"fill{i}", fill, i)
def returning():
    r = random.Random(12)
    for k in range(22):
        dog(r.uniform(-4.5, 4.5), 0.07, GATE_Z + 10 + r.uniform(0, 12), r.uniform(0.6, 1.2), k, 0)
group_parts("ret", returning)

def crowd():
    r = random.Random(31)
    shirts = [(220, 60, 60), (60, 120, 220), (250, 200, 60), (90, 190, 110), (240, 140, 200), (250, 250, 250), (150, 90, 200), (240, 130, 50)]
    skins = [(255, 204, 153), (234, 184, 146), (200, 150, 110), (160, 110, 80), (110, 75, 55)]
    for sx in (-1, 1):
        for rr in range(6):
            x = sx * (38.8 + rr * 1.6)
            y = (rr + 1) * 1.0 + 0.3
            for k in range(22):
                z = -20 + k * 3.0 + r.uniform(-0.4, 0.4)
                if r.random() < 0.18:
                    continue
                sc = r.uniform(0.85, 1.05)
                block((x, y + 0.75 * sc, z), (0.7 * sc, 1.5 * sc, 1.4 * sc), r.choice(shirts), "SmoothPlastic")
                block((x, y + 1.95 * sc, z), (0.95 * sc, 0.95 * sc, 0.95 * sc), r.choice(skins), "SmoothPlastic")
                hc = r.choice([(40, 30, 25), (120, 70, 35), (230, 200, 120), (20, 20, 22)])
                block((x + sx * 0.05, y + 2.48 * sc, z), (1.0 * sc, 0.22 * sc, 1.0 * sc), hc, "SmoothPlastic")
                if r.random() < 0.5:
                    block((x - sx * 0.1, y + 2.3 * sc, z + 0.75 * sc), (0.4 * sc, 1.3 * sc, 0.4 * sc), r.choice(shirts), "SmoothPlastic", (25, 0, 0))   # raised arm
group_parts("crowd", crowd)
tree_ring(70, 380, 440)
sky_clouds(36)

# ------------------------------------------------------------------ timing
T_TINY, T_PUPPY, T_GRANDPA, T_AND, T_TACK, T_SO = w(11), w(15), w(16), w(19), w(21), w(25)
T_BLAST, T_ACROSS, T_BIG, T_LITTLE, T_A, T_THEY, T_NOBODY = w(52), w(54), w(58), w(60), w(62), w(65), w(70)
T_THEN, T_EVERYDOG, T_AND2, T_EVERYBODY, T_WH2 = w(73), w(78), w(81), w(88), w(95)
smooth("hook_l", [(0, (-14, 0, 0)), (1.0, (-14, 0, 0)), (1.9, (0, 0, 0)), (T_TINY, (0, 0, 0)), (T_TINY + 0.001, HIDE)], jitter=[1.0, 1.9, 0.18], jphase=0.0)
smooth("hook_r", [(0, (14, 0, 0)), (1.1, (14, 0, 0)), (2.0, (0, 0, 0)), (T_TINY, (0, 0, 0)), (T_TINY + 0.001, HIDE)], jitter=[1.1, 2.0, 0.18], jphase=1.3)
smooth("puppy", [(0, HIDE), (T_TINY + 0.55, HIDE), (T_TINY + 0.551, (7, 0, 1.0)), (T_PUPPY, (0, 0, 0)), (T_GRANDPA, (0, 0, 0)), (T_GRANDPA + 0.001, HIDE)], jitter=[T_TINY + 0.55, T_PUPPY, 0.12])
smooth("pile", [(0, HIDE), (T_AND - 0.001, HIDE), (T_AND, (16, 0, 0)), (T_TACK + 0.1, (0, 0, 0)), (T_SO, (0, 0, 0)), (T_SO + 0.001, HIDE)], jitter=[T_AND, T_SO, 0.08])
smooth("street_run", [(0, HIDE), (T_ACROSS - 0.001, HIDE), (T_ACROSS, (0, 0, 0)), (T_BIG, (-22, 0, 0)), (T_BIG + 0.001, HIDE)], jitter=[T_ACROSS, T_BIG, 0.15])
smooth("big", [(0, HIDE), (T_BIG - 0.001, HIDE), (T_BIG, (0, 0, 8)), (T_LITTLE, (0, 0, -6)), (T_LITTLE + 0.001, HIDE)], jitter=[T_BIG, T_LITTLE, 0.22], jphase=0.7)
smooth("little", [(0, HIDE), (T_LITTLE - 0.001, HIDE), (T_LITTLE, (-8, 0, 0)), (T_A, (10, 0, 0)), (T_A + 0.001, HIDE)], jitter=[T_LITTLE, T_A, 0.12], jphase=2.1)
for i in range(FILL):
    track(f"fill{i}", [(0, None), (T_A, (0, 0, 0)), (T_AND2, None)], jitter=[T_A, T_EVERYDOG, 0.07], jphase=i * 1.37)
smooth("chase", [(0, HIDE), (T_AND2 - 0.001, HIDE), (T_AND2, (12, 0, 0)), (T_EVERYBODY, (-10, 0, 0)), (T_EVERYBODY + 0.001, HIDE)], jitter=[T_AND2, T_EVERYBODY, 0.18])
smooth("ret", [(0, HIDE), (T_WH2 + 0.3, HIDE), (T_WH2 + 0.301, (0, 0, 2)), (D, (0, 0, -8)), (D + 0.001, HIDE)], jitter=[T_WH2, D, 0.2], jphase=0.4)
track("mic", [(0, (0, 0, 0))])
track("crowd", [(0, (0, 0, 0))], jitter=[T_EVERYBODY, w(90), 0.14], jphase=0.9)
save(__file__)
