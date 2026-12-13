"""Map toolkit: Roblox-style primitive parts for building a story's world.

Usage in stories/<id>/map.py:
    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'lib'))
    from kit import *
    reset(seed=3)
    ground(); ...build...; save(__file__)

Part format (map.json): {"s": Block|Cylinder|Ball, "p": [x,y,z], "z": [sx,sy,sz], "r": [rx,ry,rz] deg,
  "c": [r,g,b], "m": Roblox material, "t": transparency, "txt": {"text","color"} sign on the Front (-Z) face,
  "light": {"color","range","brightness"}, "cloud": True, "g": group id, "gr": group role}
Roblox Cylinder parts run along X (size.X = length): use vcyl() for upright cylinders.
Groups (animated at runtime by the engine):
  {"type": "tree", "base": [x,0,z], "H0", "d0", "track": [[t, H, k], ...]}  trunk part gr="trunk", parts gr="top" in
      local units relative to the trunk top (scaled by k), parts gr="final" appear when fully grown.
  {"type": "move", "track": [[t, [dx,dy,dz]], ...], "jitter": [t0, t1, amp]?, "wobble": amp?}  parts gr="move".
  {"type": "scale", "base": [x,y,z], "track": [[t, k], ...]}  every part scales about base by k (houses that grow).
Build a group by passing g="<id>", gr="<role>" to part()/block()/..., then set GROUPS["<id>"] = {...}.
"""
import json, os, math, random
from geom import *

P = []
GROUPS = {}


def reset(seed=1):
    P.clear()
    GROUPS.clear()
    random.seed(seed)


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


def group_parts(gid, fn, *a, **kw):
    """Run a builder (e.g. house, treehouse) and tag every part it adds with group gid (role "move" unless given)."""
    n0 = len(P)
    role = kw.pop("gr", "move")
    fn(*a, **kw)
    for p in P[n0:]:
        p["g"], p["gr"] = gid, role
    return P[n0:]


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
    """a full, rounded Roblox-style tree: flared trunk, two forked branches, a canopy of 8 overlapping leaf balls in
    three shades (darker underneath, lighter on top).  Uses its own RNG (seeded by position) so adding detail here
    never shifts the global random layout of a map."""
    rng = random.Random(round(x * 7.31 + z * 3.17, 2))
    g = rng.choice(LEAF)
    dark, light = tuple(int(v * 0.78) for v in g), tuple(min(255, int(v * 1.14)) for v in g)
    vcyl(x, 0, z, 6 * s, 1.2 * s, BARK, "Wood")
    vcyl(x, 0, z, 0.8 * s, 1.7 * s, BARK, "Wood")                                           # root flare
    for sx, rz in ((1, -32), (-1, 30)):                                                     # forked branches
        part("Cylinder", (x + sx * 0.9 * s, 6.1 * s, z), (2.6 * s, 0.6 * s, 0.6 * s), BARK, "Wood", (0, 0, 90 + rz))
    ball((x, 7.5 * s, z), 6.5 * s, g, "Grass")
    ball((x + 1.8 * s, 6.4 * s, z + 0.8 * s), 4.5 * s, dark, "Grass")
    ball((x - 1.6 * s, 6.8 * s, z - 0.9 * s), 4.6 * s, dark, "Grass")
    for i in range(5):                                                                     # lumpy outline + light top
        a = 2 * math.pi * i / 5 + rng.uniform(-0.3, 0.3)
        r = rng.uniform(1.9, 2.5) * s
        ball((x + math.cos(a) * r, rng.uniform(7.6, 8.8) * s, z + math.sin(a) * r), rng.uniform(3.2, 4.0) * s,
             light if i % 2 == 0 else g, "Grass")
    ball((x + 0.3 * s, 9.6 * s, z - 0.2 * s), 3.6 * s, light, "Grass")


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




# ------------------------------------------------------------------ common set pieces
def ground(color=GRASS, patches=140, keep_r=26):
    block((0, -0.5, 0), (900, 1, 900), color, "Grass")
    for i in range(patches):
        x, z = random.uniform(-200, 200), random.uniform(-200, 200)
        if math.hypot(x, z) > keep_r:
            block((x, 0.02, z), (random.uniform(6, 16), 0.06, random.uniform(6, 16)), random.choice([(92, 158, 68), (104, 172, 78)]),
                  "Grass", (0, random.uniform(0, 90), 0))


def road(x0, z0, x1, z1, w=14, color=(70, 70, 75), lines=True):
    L = math.hypot(x1 - x0, z1 - z0)
    yaw = math.degrees(math.atan2(x1 - x0, z1 - z0))
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    block((cx, 0.05, cz), (w, 0.1, L), color, "Asphalt", (0, yaw, 0))
    if lines:
        n = int(L // 8)
        for i in range(n):
            u = (i + 0.5) / n
            block((x0 + (x1 - x0) * u, 0.11, z0 + (z1 - z0) * u), (0.4, 0.02, 3.5), (245, 220, 80), "SmoothPlastic", (0, yaw, 0))


def sidewalk(x0, z0, x1, z1, w=5):
    L = math.hypot(x1 - x0, z1 - z0)
    yaw = math.degrees(math.atan2(x1 - x0, z1 - z0))
    block(((x0 + x1) / 2, 0.15, (z0 + z1) / 2), (w, 0.3, L), (200, 200, 205), "Concrete", (0, yaw, 0))


def lamp(x, z, h=9):
    vcyl(x, 0.2, z, h, 0.4, (45, 45, 50), "Metal")
    block((x, h + 0.6, z), (1.0, 1.2, 1.0), (255, 235, 190), "Neon", light={"color": [255, 210, 150], "range": 18, "brightness": 1})


def sign(p, size, text, color=(60, 60, 70), bg=(250, 245, 230), yaw=0):
    """A sign board; text is drawn on its Front (-Z) face. yaw=180 makes the text face +Z."""
    return block(p, size, bg, "SmoothPlastic", (0, yaw, 0), txt={"text": text, "color": list(color), "font": "FredokaOne"})


def house(x, z, w=16, d=14, h=10, wall=None, roof=None, yaw=0, door_side=1):
    """Simple suburban house; door faces +Z (rotate with yaw). Returns nothing."""
    wall = wall or random.choice(WALLS)
    roof = roof or random.choice(ROOFS)
    parts = []
    parts.append(("Block", (0, h / 2, 0), (w, h, d), wall, "WoodPlanks", (0, 0, 0)))
    s = d / math.sqrt(2)
    parts.append(("Block", (0, h, 0), (w - 0.2, s, s), wall, "WoodPlanks", (45, 0, 0)))
    L = d / math.sqrt(2) + 1.2
    for side in (1, -1):
        parts.append(("Block", (0, h + d / 4 + 0.3, side * (d / 4 + 0.3)), (w + 1.4, 0.5, L), roof, "SmoothPlastic", (side * 45, 0, 0)))
    fz = d / 2 + 0.05
    parts.append(("Block", (0, 3.4, fz), (3.2, 6.8, 0.2), (95, 60, 35), "Wood", (0, 0, 0)))
    parts.append(("Block", (1.0, 3.4, fz + 0.12), (0.25, 0.25, 0.1), (230, 190, 60), "Metal", (0, 0, 0)))
    for wx in (-w * 0.3, w * 0.3):
        parts.append(("Block", (wx, h * 0.55, fz), (3.4, 3.0, 0.15), WHITE, "SmoothPlastic", (0, 0, 0)))
        parts.append(("Block", (wx, h * 0.55, fz + 0.05), (2.8, 2.4, 0.12), (150, 200, 235), "Glass", (0, 0, 0)))
    parts.append(("Block", (0, 0.2, fz + 2.5), (4, 0.4, 5), (190, 190, 190), "Concrete", (0, 0, 0)))
    place(parts, x, 0, z, yaw)


def scatter(n, rmin, rmax, r, builder, keep=(), cams=(), tries=4000, center=(0, 0)):
    """Place n objects of radius r around center, avoiding keep=[(x,z,r)] and camera spots. builder(x, z) builds one."""
    spots = []
    placed = 0
    for _ in range(tries):
        if placed >= n:
            break
        a = random.uniform(0, 2 * math.pi)
        rr = random.uniform(rmin, rmax)
        x, z = center[0] + math.cos(a) * rr, center[1] + math.sin(a) * rr
        ok = all(math.hypot(x - kx, z - kz) >= r + kr for (kx, kz, kr) in list(keep) + spots)
        ok = ok and all(math.hypot(x - c[0], z - c[2]) >= r + 5 for c in cams)
        if ok:
            spots.append((x, z, r))
            builder(x, z)
            placed += 1
    return spots


def tree_ring(n=60, rmin=270, rmax=330):
    for i in range(n):
        a = 2 * math.pi * i / n + random.uniform(-0.03, 0.03)
        r = random.uniform(rmin, rmax)
        plain_tree(math.cos(a) * r, math.sin(a) * r, random.uniform(2.0, 3.0))


def sky_clouds(n=40, y=(120, 145), spread=260):
    for i in range(n):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(20, spread)
        cloud(math.cos(a) * r, random.uniform(*y), math.sin(a) * r, random.uniform(0.9, 1.6))


def cam_spots(story_dir):
    """Camera positions of the story's shots (below 60 studs), so scatter() can keep them clear."""
    p = os.path.join(story_dir, "story.json")
    if not os.path.exists(p):
        return []
    d = json.load(open(p))
    out = []
    for s in d["shots"]:
        if "keys" in s:
            out += [k["pos"] for k in s["keys"] if k["pos"][1] < 40]
        else:
            out += [s["from"]["pos"], s["to"]["pos"]]
    return [o for o in out if o[1] < 60]


def save(story_file):
    d = os.path.dirname(os.path.abspath(story_file))
    with open(os.path.join(d, "map.json"), "w") as f:
        json.dump({"parts": P, "groups": GROUPS}, f, separators=(",", ":"))
    print("map parts:", len(P), "groups:", list(GROUPS))
