"""Builds the treehouse town as Roblox-style primitive parts.

Writes studio/src/shared/MapData.json and preview/map.json:
  {"parts": [...], "groups": {...}}
Each part: {"s": Block|Cylinder|Ball, "p": [x,y,z], "z": [sx,sy,sz], "r": [rx,ry,rz] deg (CFrame.Angles order),
            "c": [r,g,b], "m": material, "t": transparency, "txt": sign text on the Front (-Z) face,
            "light": PointLight, "g": group id, "gr": group role}
Roblox Cylinder parts run along their X axis (size.X = length), as in Studio.

Groups animate at runtime:
  type "tree": trunk stretches to height H, everything else ("top") is in local units
               relative to the trunk top and is scaled by k.  "final" parts appear once fully grown.
  type "move": parts are offset by a keyframed vector (plus optional jitter).
"""
import json, os, math, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from world import *
import story_cams
CAM_SPOTS = story_cams.spots()

ROOT = os.path.dirname(os.path.abspath(__file__))
random.seed(11)
P = []
GROUPS = {}


def part(s, p, z, c, m="SmoothPlastic", r=(0, 0, 0), **kw):
    d = {"s": s, "p": [round(v, 3) for v in p], "z": [round(v, 3) for v in z], "c": [int(v) for v in c], "m": m}
    if any(abs(v) > 1e-6 for v in r):
        d["r"] = [round(v, 3) for v in r]
    for k, v in kw.items():
        if v is not None:
            d[k] = v
    P.append(d)
    return d


def block(p, z, c, m="SmoothPlastic", r=(0, 0, 0), **kw):
    return part("Block", p, z, c, m, r, **kw)


def vcyl(x, y0, zc, h, d, c, m="SmoothPlastic", **kw):
    return part("Cylinder", (x, y0 + h / 2, zc), (h, d, d), c, m, (0, 0, 90), **kw)


def ball(p, d, c, m="SmoothPlastic", **kw):
    return part("Ball", p, (d, d, d), c, m, **kw)


GRASS = (98, 165, 72)
WOOD = (124, 84, 50)
BARK = (105, 70, 42)
PLANK = (170, 120, 75)
WHITE = (245, 245, 245)
LEAF = [(76, 155, 70), (90, 170, 72), (62, 140, 78), (110, 175, 65)]
WALLS = [(245, 215, 160), (200, 225, 240), (250, 200, 190), (215, 235, 195), (240, 240, 235), (235, 200, 150)]
ROOFS = [(185, 60, 50), (70, 95, 150), (90, 130, 70), (200, 120, 40), (120, 70, 140)]


# ------------------------------------------------------------------ treehouse builder (local coords)
def treehouse_parts(H, d, house_w, house_h, wall, roof, ladder_side=None, leaves=True, porch_r=None):
    """Returns (trunk_parts, top_parts, ladder_parts).  top parts are relative to (0, H, 0)."""
    trunk = [("Cylinder", (0, H / 2, 0), (H, d, d), BARK, "Wood", (0, 0, 90))]
    # roots
    for a in range(0, 360, 72):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        trunk.append(("Block", (ca * d * 0.5, d * 0.25, sa * d * 0.5), (d * 0.45, d * 0.6, d * 0.9), BARK, "Wood", (0, -a, 25)))
    top = []
    pr = porch_r or (d / 2 + house_w * 0.5 + 2.2)
    top.append(("Cylinder", (0, 0, 0), (0.7, pr * 2, pr * 2), PLANK, "WoodPlanks", (0, 0, 90)))
    # support beams under the platform
    for a in (45, 135, 225, 315):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        top.append(("Block", (ca * pr * 0.45, -1.6, sa * pr * 0.45), (0.5, 3.6, 0.5), WOOD, "Wood", (sa * 35, 0, -ca * 35)))
    # railing posts + rail ring
    n = max(8, int(pr * 2.2))
    for i in range(n):
        a = 2 * math.pi * i / n
        if ladder_side is not None and abs(math.atan2(math.sin(a - ladder_side), math.cos(a - ladder_side))) < 0.35:
            continue
        top.append(("Block", (math.cos(a) * (pr - 0.3), 1.0, math.sin(a) * (pr - 0.3)), (0.3, 2.0, 0.3), WOOD, "Wood", (0, 0, 0)))
    seg = 16
    for i in range(seg):
        a0 = 2 * math.pi * i / seg
        a1 = 2 * math.pi * (i + 1) / seg
        am = (a0 + a1) / 2
        if ladder_side is not None and abs(math.atan2(math.sin(am - ladder_side), math.cos(am - ladder_side))) < 0.35:
            continue
        L = 2 * (pr - 0.3) * math.sin(math.pi / seg) + 0.2
        top.append(("Block", (math.cos(am) * (pr - 0.3), 2.0, math.sin(am) * (pr - 0.3)), (0.25, 0.25, L), WOOD, "Wood",
                    (0, -math.degrees(am), 0)))
    # house
    w, hh = house_w, house_h
    y0 = 0.35
    top.append(("Block", (0, y0 + hh / 2, 0), (w, hh, w), wall, "WoodPlanks", (0, 0, 0)))
    s = w / math.sqrt(2)
    top.append(("Block", (0, y0 + hh, 0), (w - 0.1, s, s), wall, "WoodPlanks", (45, 0, 0)))
    L = w / math.sqrt(2) + 0.9
    for side in (1, -1):
        top.append(("Block", (0, y0 + hh + w / 4 + 0.25, side * (w / 4 + 0.25)), (w + 1.0, 0.45, L), roof, "SmoothPlastic", (side * 45, 0, 0)))
    # door on +Z face, windows on +Z and +-X faces
    fz = w / 2 + 0.05
    top.append(("Block", (0, y0 + hh * 0.36, fz), (w * 0.28, hh * 0.72, 0.15), (95, 60, 35), "Wood", (0, 0, 0)))
    top.append(("Block", (w * 0.12, y0 + hh * 0.36, fz + 0.1), (0.15, 0.15, 0.1), (230, 190, 60), "Metal", (0, 0, 0)))
    for wx in (-w * 0.32,):
        top.append(("Block", (wx, y0 + hh * 0.6, fz), (w * 0.22, w * 0.22, 0.12), WHITE, "SmoothPlastic", (0, 0, 0)))
        top.append(("Block", (wx, y0 + hh * 0.6, fz + 0.05), (w * 0.17, w * 0.17, 0.1), (255, 225, 140), "Neon", (0, 0, 0)))
    for sx in (-1, 1):
        top.append(("Block", (sx * (w / 2 + 0.05), y0 + hh * 0.6, 0), (0.12, w * 0.25, w * 0.25), WHITE, "SmoothPlastic", (0, 0, 0)))
        top.append(("Block", (sx * (w / 2 + 0.1), y0 + hh * 0.6, 0), (0.1, w * 0.19, w * 0.19), (150, 200, 235), "Glass", (0, 0, 0)))
    # leaves around the top
    if leaves:
        for i in range(5):
            a = math.pi + math.pi * (i + 0.5) / 5
            r = pr * 0.85
            dd = w * random.uniform(0.9, 1.3)
            top.append(("Ball", (math.cos(a) * r, -0.8 + random.uniform(-0.6, 1.4), math.sin(a) * r * 0.9 - 0.6 * w * (1 if math.sin(a) < 0 else 0)),
                        (dd, dd, dd), random.choice(LEAF), "Grass", (0, 0, 0)))
        dd = w * 1.6
        top.append(("Ball", (0, y0 + hh + w * 0.55 + dd * 0.15, -w * 0.45), (dd, dd, dd), random.choice(LEAF), "Grass", (0, 0, 0)))
    ladder = []
    if ladder_side is not None:
        ca, sa = math.cos(ladder_side), math.sin(ladder_side)
        rr = d / 2 + 0.35
        tang = (-sa, ca)
        for sgn in (-1, 1):
            ladder.append(("Block", (ca * rr + tang[0] * 0.75 * sgn, H / 2, sa * rr + tang[1] * 0.75 * sgn), (0.25, H + 2.0, 0.25),
                           WOOD, "Wood", (0, -math.degrees(ladder_side), 0)))
        y = 1.0
        while y < H + 1.5:
            ladder.append(("Block", (ca * rr, y, sa * rr), (0.2, 0.2, 1.7), PLANK, "Wood", (0, -math.degrees(ladder_side), 0)))
            y += 1.25
    return trunk, top, ladder


def place(parts, bx, by, bz, yaw=0.0, **kw):
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for (s, p, z, c, m, r) in parts:
        x = bx + p[0] * cy + p[2] * sy
        zz = bz - p[0] * sy + p[2] * cy
        rr = yaw_then(yaw, r) if yaw else r
        part(s, (x, by + p[1], zz), z, c, m, rr, **kw)


def treehouse(x, z, H, d=None, w=None, yaw=None, ladder=None, wall=None, roof=None):
    d = d or random.uniform(2.6, 3.4)
    w = w or random.uniform(6.5, 8.5)
    yaw = random.uniform(0, 360) if yaw is None else yaw
    wall = wall or random.choice(WALLS)
    roof = roof or random.choice(ROOFS)
    trunk, top, lad = treehouse_parts(H, d, w, w * 0.8, wall, roof, ladder_side=ladder)
    place(trunk, x, 0, z, yaw)
    place(top, x, H, z, yaw)
    place(lad, x, 0, z, yaw)


def plain_tree(x, z, s=1.0):
    vcyl(x, 0, z, 6 * s, 1.2 * s, BARK, "Wood")
    g = random.choice(LEAF)
    ball((x, 7.5 * s, z), 6.5 * s, g, "Grass")
    ball((x + 1.8 * s, 6.4 * s, z + 0.8 * s), 4.5 * s, g, "Grass")
    ball((x - 1.6 * s, 6.8 * s, z - 0.9 * s), 4.6 * s, g, "Grass")


def bush(x, z, s=1.0):
    ball((x, 0.9 * s, z), 2.4 * s, (70, 140, 60), "Grass")
    ball((x + 1.0 * s, 0.8 * s, z + 0.4), 1.9 * s, (85, 155, 65), "Grass")


def flowers(x, z, n=6):
    for i in range(n):
        ball((x + random.uniform(-2, 2), 0.35, z + random.uniform(-2, 2)), 0.55,
             random.choice([(255, 90, 90), (255, 220, 70), (250, 140, 220), (255, 255, 255), (140, 120, 255)]))


def cloud(x, y, z, s=1.0):
    for i in range(7):
        d = random.uniform(9, 16) * s
        ball((x + random.uniform(-12, 12) * s, y + random.uniform(-2, 3) * s, z + random.uniform(-6, 6) * s), d, (250, 250, 255), "SmoothPlastic", cloud=True)


# ------------------------------------------------------------------ ground, paths, plaza
block((0, -0.5, 0), (900, 1, 900), GRASS, "Grass")
for i in range(140):  # grass tufts / variation patches
    x, z = random.uniform(-200, 200), random.uniform(-200, 200)
    if math.hypot(x, z) > 26:
        block((x, 0.02, z), (random.uniform(6, 16), 0.06, random.uniform(6, 16)), random.choice([(92, 158, 68), (104, 172, 78)]),
              "Grass", (0, random.uniform(0, 90), 0))
# plaza
part("Cylinder", (0, 0.1, 0), (0.2, 44, 44), (205, 200, 190), "Cobblestone", (0, 0, 90))
part("Cylinder", (0, 0.13, 0), (0.2, 30, 30), (185, 180, 170), "Cobblestone", (0, 0, 90))
# dirt paths out of the plaza
for ang, length in ((0, 120), (90, 120), (180, 80), (270, 120), (45, 90), (225, 90)):
    a = math.radians(ang)
    cx, cz = math.cos(a) * (22 + length / 2), math.sin(a) * (22 + length / 2)
    block((cx, 0.06, cz), (5, 0.1, length), (190, 160, 115), "Ground", (0, -ang + 90, 0))
# fountain-ish well behind the soapbox, lamp posts
for a in range(0, 360, 60):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    x, z = ca * 19, sa * 19
    vcyl(x, 0.2, z, 9, 0.4, (45, 45, 50), "Metal")
    block((x, 9.6, z), (1.0, 1.2, 1.0), (255, 235, 190), "Neon", light={"color": [255, 210, 150], "range": 18, "brightness": 1})
# soapbox (crate) + speech crowd crate for the squirrels
block((0, 0.75, 0), (3, 1.5, 3), (165, 115, 65), "WoodPlanks")
block((0, 1.2, -1.52), (2.2, 0.5, 0.06), (230, 210, 170), "SmoothPlastic", txt={"text": "TRUTH", "color": [120, 60, 30], "font": "FredokaOne"})
block((-4.6, 0.6, 4.6), (2.0, 1.2, 1.2), (165, 115, 65), "WoodPlanks")
# benches
for bx, bz, yaw in ((-12, 9, 30), (12, 9, -30), (-12, -9, 150)):
    block((bx, 1.3, bz), (5, 0.3, 1.4), (140, 90, 50), "Wood", (0, yaw, 0))

# ------------------------------------------------------------------ school (behind the crowd, faces -Z)
SX, SZ = 0, SCHOOL_FRONT_Z + 8
block((SX, 7, SZ), (30, 14, 16), (200, 80, 60), "Brick")
block((SX, 14.6, SZ), (32, 1.2, 18), (230, 225, 215), "Concrete")
block((SX, 17.5, SZ), (8, 5, 8), (200, 80, 60), "Brick")
part("Cylinder", (SX, 18.2, SZ - 4.05), (0.2, 3.2, 3.2), WHITE, "SmoothPlastic", (0, 90, 0))
block((SX, 11.5, SCHOOL_FRONT_Z - 0.1), (12, 2.2, 0.3), (250, 245, 230), "SmoothPlastic",
      txt={"text": "SCHOOL", "color": [60, 60, 70], "font": "FredokaOne"})
block((SX, 3.5, SCHOOL_FRONT_Z - 0.05), (5, 7, 0.3), (60, 90, 160), "SmoothPlastic")
for wx in (-10, -5.5, 5.5, 10):
    block((wx, 7, SCHOOL_FRONT_Z - 0.05), (3, 3.4, 0.3), WHITE)
    block((wx, 7, SCHOOL_FRONT_Z - 0.15), (2.5, 2.9, 0.2), (150, 200, 235), "Glass")
vcyl(SX + 12, 0, SCHOOL_FRONT_Z - 3, 16, 0.3, (200, 200, 205), "Metal")
block((SX + 13.6, 14.8, SCHOOL_FRONT_Z - 3), (3, 2, 0.1), (60, 90, 200), "Fabric")
bush(-9, SCHOOL_FRONT_Z - 1.5)
bush(9, SCHOOL_FRONT_Z - 1.5)

# ------------------------------------------------------------------ picnic table, cookies, goldfish bowl
px, pz = PICNIC
block((px, 2.6, pz), (6, 0.35, 3.2), (150, 95, 55), "WoodPlanks")
for sx in (-2.5, 2.5):
    block((px + sx, 1.25, pz), (0.4, 2.5, 2.6), (120, 75, 45), "Wood")
for sz in (-2.4, 2.4):
    block((px, 1.3, pz + sz), (6, 0.3, 1.0), (150, 95, 55), "WoodPlanks")
part("Cylinder", (px - 1.2, 2.82, pz + 0.3), (0.1, 1.6, 1.6), WHITE, "SmoothPlastic", (0, 0, 90))        # empty plate
for cx, cz in ((-0.5, 0.2), (-0.3, -0.2)):  # crumbs
    block((px - 1.2 + cx, 2.88, pz + 0.3 + cz), (0.12, 0.06, 0.12), (190, 140, 80))
block((px - 2.4, 3.2, pz - 0.6), (0.9, 1.2, 0.9), (230, 230, 240), "Glass", t=0.3)                          # cookie jar
block((px - 2.4, 3.85, pz - 0.6), (1.0, 0.15, 1.0), (200, 60, 60))
ball((px + 1.4, 3.55, pz + 0.1), 1.8, (200, 230, 255), "Glass", t=0.75)                                      # goldfish bowl
part("Cylinder", (px + 1.4, 3.25, pz + 0.1), (1.1, 1.55, 1.55), (120, 180, 255), "Glass", (0, 0, 90), t=0.65)
block((px + 1.4, 3.4, pz + 0.12), (0.7, 0.45, 0.28), (255, 120, 0), "Neon", g="fish", gr="move")
block((px + 1.85, 3.4, pz + 0.12), (0.3, 0.42, 0.08), (255, 90, 0), "Neon", (0, 0, 45), g="fish", gr="move")
ball((px + 1.2, 3.48, pz - 0.03), 0.12, (20, 20, 20), g="fish", gr="move")
GROUPS["fish"] = {"type": "move", "track": [[0, [0, 0, 0]]], "wobble": 0.05}

# ------------------------------------------------------------------ Max's tiny tree (animated group "maxTree")
mx, mz = MAX_TREE
GROUPS["maxTree"] = {"type": "tree", "base": [mx, 0, mz], "H0": MAX_H0, "d0": MAX_TRUNK_D0, "track": max_tree_track()}
part("Cylinder", (mx, MAX_H0 / 2, mz), (MAX_H0, MAX_TRUNK_D0, MAX_TRUNK_D0), BARK, "Wood", (0, 0, 90), g="maxTree", gr="trunk")
pr, pt = TINY["platform_r"], TINY["platform_t"]
hw, hh, _ = TINY["house"]
tiny = [
    ("Cylinder", (0, pt / 2, 0), (pt, pr * 2, pr * 2), PLANK, "WoodPlanks", (0, 0, 90)),
    ("Block", (0, pt + hh / 2, 0), (hw, hh, hw), (120, 180, 235), "WoodPlanks", (0, 0, 0)),
    ("Block", (0, pt + hh, 0), (hw - 0.02, hw / math.sqrt(2), hw / math.sqrt(2)), (120, 180, 235), "WoodPlanks", (45, 0, 0)),
    ("Block", (0, pt + hh + hw / 4 + 0.05, hw / 4 + 0.05), (hw + 0.25, 0.12, hw / math.sqrt(2) + 0.25), (220, 70, 60), "SmoothPlastic", (45, 0, 0)),
    ("Block", (0, pt + hh + hw / 4 + 0.05, -(hw / 4 + 0.05)), (hw + 0.25, 0.12, hw / math.sqrt(2) + 0.25), (220, 70, 60), "SmoothPlastic", (-45, 0, 0)),
    ("Block", (0, pt + hh * 0.36, hw / 2 + 0.02), (hw * 0.3, hh * 0.6, 0.05), (95, 60, 35), "Wood", (0, 0, 0)),
    ("Block", (-hw * 0.3, pt + hh * 0.62, hw / 2 + 0.02), (0.36, 0.36, 0.05), (255, 225, 140), "Neon", (0, 0, 0)),
    ("Block", (hw * 0.3, pt + hh * 0.62, hw / 2 + 0.02), (0.36, 0.36, 0.05), (255, 225, 140), "Neon", (0, 0, 0)),
    ("Block", (0.6, pt + hh + 0.7, -0.2), (0.3, 0.8, 0.3), (150, 80, 60), "Brick", (0, 0, 0)),   # chimney
    ("Ball", (-1.1, -0.2, -0.5), (1.3, 1.3, 1.3), LEAF[0], "Grass", (0, 0, 0)),
    ("Ball", (1.0, -0.1, -0.7), (1.1, 1.1, 1.1), LEAF[1], "Grass", (0, 0, 0)),
    ("Ball", (0.2, -0.3, -1.1), (1.2, 1.2, 1.2), LEAF[2], "Grass", (0, 0, 0)),
]
for i in range(10):  # railing posts
    a = 2 * math.pi * i / 10
    if abs(math.sin(a) - 1) < 0.2:
        continue
    tiny.append(("Block", (math.cos(a) * (pr - 0.08), pt + 0.25, math.sin(a) * (pr - 0.08)), (0.08, 0.5, 0.08), WOOD, "Wood", (0, 0, 0)))
# porch furniture that matters later: a crate with the alarm clock sits on the porch (local units)
tiny.append(("Block", (0.55, pt + 0.12, 1.15), (0.25, 0.25, 0.25), (165, 115, 65), "WoodPlanks", (0, 0, 0)))
for (s, p, z, c, m, r) in tiny:
    part(s, p, z, c, m, r, g="maxTree", gr="top")
# ladder that exists once the tree is fully grown (final dimensions, world coords)
k1 = MAX_K1
rr = MAX_TRUNK_D0 * k1 / 2 + 0.35
for sgn in (-1, 1):
    block((mx + 0.75 * sgn, MAX_H1 / 2, mz + rr), (0.25, MAX_H1, 0.25), WOOD, "Wood", g="maxTree", gr="final")
y = 1.0
while y < MAX_H1:
    block((mx, y, mz + rr), (1.7, 0.2, 0.2), PLANK, "Wood", g="maxTree", gr="final")
    y += 1.25
# squirrel stump next to the tiny tree
vcyl(mx + 2.6, 0, mz + 0.6, 1.2, 2.0, BARK, "Wood")
part("Cylinder", (mx + 2.6, 1.21, mz + 0.6), (0.02, 1.7, 1.7), (200, 160, 110), "Wood", (0, 0, 90))
flowers(mx - 3, mz + 2, 5)

# ------------------------------------------------------------------ the alarm clock (group "clock") on Max's grown porch
# Max's porch at the end: top of trunk = MAX_H1, porch top = MAX_H1 + k1*pt; clock sits on the crate
cx0 = mx + 0.55 * k1
cy0 = MAX_H1 + k1 * (pt + 0.25) + 0.55
cz0 = mz + 1.15 * k1
part("Cylinder", (cx0, cy0, cz0), (0.5, 1.1, 1.1), (220, 40, 40), "SmoothPlastic", (0, 90, 0), g="clock", gr="move")
part("Cylinder", (cx0, cy0, cz0 + 0.26), (0.05, 0.9, 0.9), WHITE, "SmoothPlastic", (0, 90, 0), g="clock", gr="move")
block((cx0, cy0 + 0.15, cz0 + 0.3), (0.06, 0.32, 0.03), (20, 20, 20), g="clock", gr="move")
block((cx0 + 0.1, cy0, cz0 + 0.3), (0.24, 0.05, 0.03), (20, 20, 20), g="clock", gr="move")
for sx in (-0.32, 0.32):
    ball((cx0 + sx, cy0 + 0.55, cz0), 0.42, (240, 200, 60), "Metal", g="clock", gr="move")
for sx in (-0.3, 0.3):
    block((cx0 + sx, cy0 - 0.55, cz0), (0.08, 0.25, 0.08), (40, 40, 40), g="clock", gr="move")
GROUPS["clock"] = {"type": "move", "track": [[0, [0, 0, 0]]], "jitter": [40.23, 41.5, 0.07]}

# ------------------------------------------------------------------ the mayor's giant tree (past the clouds)
X, Z, H, D = MAYOR_TREE
trunk, top, lad = treehouse_parts(H, D, 20, 14, (250, 240, 220), (150, 30, 40), porch_r=19)
place(trunk, X, 0, Z, 20)
place(top, X, H, Z, 20)
# extra mansion bits on the mayor's platform: columns, gold dome, flag
for a in range(0, 360, 45):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    vcyl(X + ca * 12.5, H + 0.35, Z + sa * 12.5, 10, 1.0, WHITE, "Marble")
ball((X, H + 0.35 + 14 + 10, Z), 9, (230, 190, 60), "Metal")
vcyl(X, H + 28, Z, 8, 0.3, (60, 60, 60), "Metal")
block((X + 2, H + 34.5, Z), (4, 2.4, 0.1), (200, 40, 40), "Fabric")
# branch stubs up the giant trunk
for i in range(14):
    y = 30 + i * 10
    a = random.uniform(0, 360)
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    block((X + ca * (D / 2 + 3), y, Z + sa * (D / 2 + 3)), (8, 1.4, 1.4), BARK, "Wood", (0, -a, 12))
    ball((X + ca * (D / 2 + 7.5), y + 1.5, Z + sa * (D / 2 + 7.5)), 6, random.choice(LEAF), "Grass")
# mayor's welcome sign at the base
block((X, 4, Z + D / 2 + 3.5), (8, 2.6, 0.4), (250, 240, 220), "SmoothPlastic",
      txt={"text": "MAYOR", "color": [150, 30, 40], "font": "FredokaOne"}, r=(0, 180, 0))
vcyl(X - 3.5, 0, Z + D / 2 + 3.5, 3, 0.3, WOOD, "Wood")
vcyl(X + 3.5, 0, Z + D / 2 + 3.5, 3, 0.3, WOOD, "Wood")

# ------------------------------------------------------------------ the baker's tree + 3 mile slide
X, Z, H, D = BAKER_TREE
trunk, top, lad = treehouse_parts(H, D, 8, 6.5, (250, 230, 200), (230, 140, 170))
place(trunk, X, 0, Z, 90)
place(top, X, H, Z, 90)
block((X, H + 5.6, Z + 4.1), (5, 1.0, 0.2), (250, 245, 235), txt={"text": "BAKERY", "color": [190, 90, 130], "font": "FredokaOne"}, r=(0, 180, 0))
prev = slide_point(0)
for i in range(1, SLIDE_N + 1):
    cur = slide_point(i / SLIDE_N)
    dvec = [cur[j] - prev[j] for j in range(3)]
    L = math.sqrt(sum(c * c for c in dvec)) + 0.15
    mid = [(cur[j] + prev[j]) / 2 for j in range(3)]
    eul, right, up = look_euler(dvec)
    col = (240, 80, 70) if (i // 4) % 2 == 0 else (255, 200, 60)
    block((mid[0] - up[0] * 0.15, mid[1] - up[1] * 0.15, mid[2] - up[2] * 0.15), (3.2, 0.3, L), col, "SmoothPlastic", eul)
    for sgn in (-1, 1):
        o = [right[j] * 1.6 * sgn + up[j] * 0.45 for j in range(3)]
        block((mid[0] + o[0], mid[1] + o[1], mid[2] + o[2]), (0.3, 1.2, L), (240, 80, 70), "SmoothPlastic", eul)
    if i % 6 == 0 and cur[1] > 2.5:  # support poles
        vcyl(cur[0], 0, cur[2], cur[1] - 0.3, 0.5, (200, 200, 205), "Metal")
    prev = cur

# ------------------------------------------------------------------ the kids' racing tree + airplane
X, Z, H, D = KIDS_TREE
trunk, top, lad = treehouse_parts(H, D, 7, 5.5, (200, 230, 255), (60, 140, 220), ladder_side=math.pi / 2)
place(trunk, X, 0, Z, 0)
place(top, X, H, Z, 0)
place(lad, X, 0, Z, 0)
# airplane (group "plane"): built at x = -140 flying towards +X
PY, PZ, PX0 = 70.0, 36.0, -150.0
pl = [
    ("Block", (0, 0, 0), (16, 2.6, 2.6), (245, 245, 250)),
    ("Ball", (8.3, 0, 0), (2.6, 2.6, 2.6), (245, 245, 250)),
    ("Block", (1, -0.2, 0), (4, 0.4, 20), (230, 230, 240)),
    ("Block", (-7.2, 2.2, 0), (2.4, 3.2, 0.3), (220, 50, 50)),
    ("Block", (-7.2, 0.4, 0), (2.0, 0.3, 7), (230, 230, 240)),
    ("Block", (7.6, 0.6, 0), (1.2, 0.8, 2.4), (60, 90, 140)),
    ("Block", (0, 0.4, -1.31), (12, 0.5, 0.05), (60, 120, 220)),
    ("Block", (0, 0.4, 1.31), (12, 0.5, 0.05), (60, 120, 220)),
]
for (s, p, z, c) in pl:
    part(s, (PX0 + p[0], PY + p[1], PZ + p[2]), z, c, "SmoothPlastic", g="plane", gr="move")
for sx in (-6, 6):
    part("Cylinder", (PX0 + 1.5, PY - 1.0, PZ + sx), (2.4, 1.2, 1.2), (180, 180, 190), "Metal", g="plane", gr="move")
GROUPS["plane"] = {"type": "move", "track": [[0, [0, 0, 0]], [11.9, [0, 0, 0]], [14.4, [380, 6, 0]], [60, [380, 6, 0]]]}

# ------------------------------------------------------------------ T1 and T2 (named trees) + the rest of town
treehouse(T1[0], T1[1], T1[2], d=3.0, w=7.5, yaw=0, wall=(245, 215, 160), roof=(185, 60, 50))
# T2 grows a little: group "t2"
x2, z2, h2 = T2
GROUPS["t2"] = {"type": "tree", "base": [x2, 0, z2], "H0": h2, "d0": 3.0,
                "track": [[0, h2, 1], [T2_GROW[0], h2, 1], [T2_GROW[1], h2 + T2_GROW[2], 1]]}
trunk, top, lad = treehouse_parts(h2, 3.0, 7, 5.6, (215, 235, 195), (200, 120, 40), porch_r=6.5)
for (s, p, z, c, m, r) in trunk[:1]:
    part(s, (x2, p[1], z2), z, c, m, r, g="t2", gr="trunk")
for (s, p, z, c, m, r) in trunk[1:]:
    part(s, (x2 + p[0], p[1], z2 + p[2]), z, c, m, r)
for (s, p, z, c, m, r) in top:
    part(s, p, z, c, m, r, g="t2", gr="top")

spots = []
def free(x, z, r):
    keep = [(0, 0, 26), (MAX_TREE[0], MAX_TREE[1], 9), (T1[0], T1[1], 12), (T2[0], T2[1], 12), (MAYOR_TREE[0], MAYOR_TREE[1], 28),
            (BAKER_TREE[0], BAKER_TREE[1], 14), (KIDS_TREE[0], KIDS_TREE[1], 14), (0, SCHOOL_FRONT_Z + 8, 22), (PICNIC[0], PICNIC[1], 8)]
    keep += [(c[0], c[2], 5) for c in CAM_SPOTS]
    for (a, b, rr) in keep + spots:
        if math.hypot(x - a, z - b) < r + rr:
            return False
    # keep the slide corridor clear
    for i in range(0, 41):
        sx, sy, sz = slide_point(i / 40)
        if math.hypot(x - sx, z - sz) < r + 4:
            return False
    return True

n = 0
tries = 0
while n < 38 and tries < 4000:
    tries += 1
    a = random.uniform(0, 2 * math.pi)
    r = random.uniform(30, 150)
    x, z = math.cos(a) * r, math.sin(a) * r
    if free(x, z, 9):
        spots.append((x, z, 9))
        treehouse(x, z, random.choice([16, 20, 24, 28, 34]), yaw=math.degrees(math.atan2(x, z)) + 180)
        n += 1
for i in range(70):
    a = random.uniform(0, 2 * math.pi)
    r = random.uniform(32, 260)
    x, z = math.cos(a) * r, math.sin(a) * r
    if free(x, z, 4):
        spots.append((x, z, 4))
        plain_tree(x, z, random.uniform(0.8, 1.6))
for i in range(40):
    x, z = random.uniform(-120, 120), random.uniform(-120, 120)
    if free(x, z, 2):
        bush(x, z, random.uniform(0.8, 1.3))
        if random.random() < 0.5:
            flowers(x + 2, z + 2, 4)
# distant ring of big trees
for i in range(60):
    a = 2 * math.pi * i / 60 + random.uniform(-0.03, 0.03)
    r = random.uniform(270, 330)
    plain_tree(math.cos(a) * r, math.sin(a) * r, random.uniform(2.0, 3.0))

# ------------------------------------------------------------------ clouds (layer the mayor's tree pokes through)
for i in range(46):
    a = random.uniform(0, 2 * math.pi)
    r = random.uniform(20, 260)
    cloud(math.cos(a) * r - 30, random.uniform(*CLOUD_Y), math.sin(a) * r - 30, random.uniform(0.9, 1.6))
for (cx, cz) in ((-80, -45), (-60, -85), (-25, -70)):
    cloud(cx, 128, cz, 1.3)
for (cx, cz) in ((40, 0), (0, 30), (-10, -30)):   # under Max's porch at the end
    cloud(cx, 140, cz, 1.4)

for path in ("map.json",):
    with open(os.path.join(ROOT, path), "w") as f:
        json.dump({"parts": P, "groups": GROUPS}, f, separators=(",", ":"))
print("map parts:", len(P), "groups:", list(GROUPS))
