import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2718)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
HIDE = [0, -400, 0]
T_STEP, T_TELE, T_ONE, T_YOU, T_TWO, T_MALL = 1.26, w(11), w(12), w(15), w(21), w(23)
T_JUMP, T_LAND, T_ZAP1, T_DESERT, T_ZAP2, T_WHALE, T_WHALE_W, T_ZAP3, T_CAGE = w(40), w(43), w(47), w(48), w(53), w(54), w(58), w(59), w(60)
T_HUNGRY, T_NEEDED, T_FOUND, T_RIGHT, T_STOMPED, T_ZAP4, T_HOME, T_AND = w(64), w(68), w(76), w(79), w(85), w(88), w(89), w(92)
T_JAYZAP = 5.12
T_STOMPHIT = T_STOMPED + 0.42


def smooth(gid, keys, **extra):
    GROUPS[gid] = dict({"type": "move", "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys] + [[99, HIDE if keys[-1][1] is None else list(keys[-1][1])]]}, **extra)


def shown(gid, t0, t1=None, **extra):
    k = [(0, None), (t0 - 0.001, None), (t0, (0, 0, 0))]
    if t1 is not None:
        k += [(t1 - 0.001, (0, 0, 0)), (t1, None)]
    smooth(gid, k, **extra)


def hidden_at(gid, t1, **extra):
    smooth(gid, [(0, (0, 0, 0)), (t1 - 0.001, (0, 0, 0)), (t1, None)], **extra)


TRIM, GLASS = (250, 250, 250), (160, 210, 240)
CRACK, GLOW = (45, 42, 48), (90, 230, 255)


def crack_path(pts, wdt, y, glow=True, core=0.32):
    """zigzag crack through pts [(x,z),...]: dark gap + a thin glowing core"""
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, z1 - z0)
        yaw = math.degrees(math.atan2(x1 - x0, z1 - z0))
        block(((x0 + x1) / 2, y, (z0 + z1) / 2), (wdt, 0.02, L + wdt * 0.6), CRACK, "SmoothPlastic", (0, yaw, 0))
        if glow:
            block(((x0 + x1) / 2, y + 0.012, (z0 + z1) / 2), (wdt * core, 0.02, L + wdt * 0.2), GLOW, "Neon", (0, yaw, 0))


def zig(x0, z0, x1, z1, n, amp):
    out = [(x0, z0)]
    for i in range(1, n):
        u = i / n
        dx, dz = x1 - x0, z1 - z0
        L = math.hypot(dx, dz)
        px, pz = -dz / L, dx / L
        a = amp * (1 if i % 2 else -1) * random.uniform(0.6, 1.0)
        out.append((x0 + dx * u + px * a, z0 + dz * u + pz * a))
    out.append((x1, z1))
    return out


def bench(x, z, c=(150, 95, 55), yaw=0):
    parts = [("Block", (0, 1.4, 0), (5.0, 0.25, 1.6), c, "Wood", (0, 0, 0)), ("Block", (0, 2.5, 0.75), (5.0, 1.4, 0.22), c, "Wood", (0, 0, 0))]
    for sx in (-2.1, 2.1):
        parts += [("Block", (sx, 0.65, -0.4), (0.3, 1.3, 0.3), (60, 60, 65), "Metal", (0, 0, 0)), ("Block", (sx, 1.2, 0.65), (0.3, 2.4, 0.3), (60, 60, 65), "Metal", (0, 0, 0))]
    place(parts, x, 0, z, yaw)


def nice_house(x, wall, roof, z=-16.0, w=16, d=14, h=10):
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
    block((x + 2.6, 5.8, fz + 0.2), (0.5, 0.8, 0.3), (40, 40, 45), "Metal")
    ball((x + 2.6, 5.6, fz + 0.5), 0.45, (255, 230, 170), "Neon")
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


def clouds_at(X, n=10):
    for i in range(n):
        cloud(X + random.uniform(-160, 160), random.uniform(70, 110), random.uniform(-200, -60) if i % 3 else random.uniform(60, 200), random.uniform(0.9, 1.5))


# ================================================================== grounds (each place has its own slab; no overlaps)
block((TOWN, -0.5, 0), (600, 1, 600), (96, 165, 72), "Grass")
block((PARK, -0.5, 0), (600, 1, 600), (104, 175, 78), "Grass")
block((MALL, -0.5, 0), (600, 1, 600), (96, 165, 72), "Grass")
block((DESERT, -0.5, 0), (600, 1, 600), (236, 204, 140), "Ground")
block((OCEAN, -0.5, 0), (600, 1, 600), (40, 120, 200), "SmoothPlastic")
block((ZOO, -0.5, 0), (600, 1, 600), (120, 160, 80), "Grass")
for X in (TOWN, PARK, MALL, DESERT, OCEAN, ZOO):
    clouds_at(X)

# ================================================================== TOWN
block((-20, 0.035, 0), (260, 0.07, 7.0), (215, 205, 185), "Concrete")                                 # sidewalk z -3.5..3.5 (top 0.07)
for k in range(66):
    block((-148 + k * 4.0, 0.071, 0), (0.12, 0.01, 7.0), (190, 180, 160), "SmoothPlastic")           # slab joints
block((-20, 0.045, 9.0), (260, 0.09, 11.0), (70, 70, 75), "Asphalt")                                   # road z 3.5..14.5 (top 0.09)
for k in range(30):
    if abs(-145 + k * 8.6 - BIG[0]) > 4:
        block((-145 + k * 8.6, 0.10, 9.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((-20, 0.04, 17.0), (260, 0.08, 5.0), (215, 205, 185), "Concrete")                               # far sidewalk (top 0.08)
HOUSES = [(-120, (240, 190, 200), (150, 60, 90)), (-96, (130, 190, 240), (40, 80, 150)), (-72, (250, 210, 120), (190, 80, 50)),
          (-48, (170, 220, 160), (60, 110, 70)), (-24, (220, 200, 240), (110, 80, 160)), (0, (255, 235, 170), (200, 70, 60)),
          (24, (180, 220, 230), (50, 110, 140)), (48, (245, 200, 160), (160, 90, 60)), (72, (200, 230, 190), (80, 130, 80))]
for hx, wall, roof in HOUSES:
    nice_house(hx, wall, roof)
    block((hx, 0.03, -6.2), (2.6, 0.05, 5.4), (215, 205, 185), "Concrete")
    for side in (-1, 1):
        for k in range(3):
            bush(hx + side * 10.5, -12 + k * 2.8, 0.9)
    flowers(hx - 5.5, -6.0, 5)
    block((hx + 6.5, 1.6, -5.7), (0.25, 3.2, 0.25), (60, 60, 65), "Metal")                          # mailbox
    block((hx + 6.5, 3.4, -5.7), (0.9, 0.8, 1.4), (60, 90, 170), "Metal")
for hx in (-120, -72, -24, 24, 72):
    nice_house(hx, random.choice([(250, 220, 200), (200, 220, 250), (230, 240, 200)]), random.choice([(120, 60, 50), (60, 70, 120)]), z=34.0)
for lx in (-130, -84, -36, 12, 36, 84):
    lamp(lx, 19.2, 8)
plain_tree(-60.0, -8.5, 0.8); plain_tree(12.0, -8.5, 0.8); plain_tree(36.0, -8.5, 0.8); plain_tree(-108.0, -8.5, 0.8)

# little cracks everywhere on the sidewalk (people avoid them)
random.seed(77)
for cx in (-132, -118, -112, -104, -98, -92, -86, -66, -52, -30, -16, 8, 20, 30, 42, 52, 78, 90):
    if abs(cx - HOOK[0]) < 4 or abs(cx - TWO[0]) < 4:
        continue
    crack_path(zig(cx, -1.4 + random.uniform(-0.3, 0.3), cx + random.uniform(-1.2, 1.2), 1.4, 3, 0.4), 0.22, SW + 0.012, core=0.3)
# Zoe's crack (hook) and Jay's two cracks
crack_path(zig(HOOK[0] + 0.2, -2.4, HOOK[0] - 0.3, 2.4, 4, 0.35), 0.26, SW + 0.012)
for dx in (-0.42, 0.42):
    crack_path(zig(TWO[0] + dx, -2.2, TWO[0] + dx * 1.15, 2.2, 3, 0.12), 0.2, SW + 0.012)
# the rule sign
sign((RULE[0], 5.2, RULE[1]), (7.6, 2.4, 0.25), "NEVER STEP ON A CRACK!", (255, 255, 255), (210, 50, 50), yaw=180)
for px in (RULE[0] - 3.2, RULE[0] + 3.2):
    block((px, 2.6, RULE[1] - 0.3), (0.25, 5.2, 0.25), (90, 90, 95), "Metal")
crack_path(zig(RULE[0] - 0.6, -1.6, RULE[0] + 0.5, 1.8, 4, 0.4), 0.28, SW + 0.012)

# THE BIGGEST CRACK: across the road and both sidewalks, wide and glowing
BIGPTS = list(BIGPTS_W)
for (x0, z0), (x1, z1) in zip(BIGPTS, BIGPTS[1:]):
    L = math.hypot(x1 - x0, z1 - z0)
    yaw = math.degrees(math.atan2(x1 - x0, z1 - z0))
    mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
    y = 0.112
    block((mx, y, mz), (1.9, 0.02, L + 1.0), CRACK, "SmoothPlastic", (0, yaw, 0))
    block((mx, y + 0.012, mz), (0.75, 0.02, L + 0.5), GLOW, "Neon", (0, yaw, 0))
    for side in (-1, 1):                                                                                 # broken chunks along the edges
        block((mx + side * 1.25 * math.cos(math.radians(yaw)), y + 0.03, mz - side * 1.25 * math.sin(math.radians(yaw))),
              (0.6, 0.16, L * 0.5), (120, 120, 125), "Concrete", (0, yaw + side * 8, 0))
for cxz in ((BIG[0] - 3.2, 4.4), (BIG[0] + 3.4, 4.6), (BIG[0] - 3.4, 13.8), (BIG[0] + 3.6, 13.4)):
    part("Cylinder", (cxz[0], 0.85, cxz[1]), (1.5, 0.12, 0.12), (250, 120, 30), "SmoothPlastic", (0, 0, 90))  # cone base
    block((cxz[0], 0.17, cxz[1]), (1.3, 0.12, 1.3), (250, 120, 30), "SmoothPlastic")
    for k in range(4):
        block((cxz[0], 0.4 + k * 0.4, cxz[1]), (0.9 - k * 0.18, 0.4, 0.9 - k * 0.18), (250, 120, 30) if k != 1 else (250, 250, 250), "SmoothPlastic")
sign((BIG[0] + 6.5, 3.4, 2.4), (5.2, 1.6, 0.2), "DANGER: BIG CRACK", (30, 30, 30), (250, 210, 40), yaw=200)
block((BIG[0] + 6.5, 1.3, 2.25), (0.22, 2.6, 0.22), (90, 90, 95), "Metal")
GROUPS_STATIC = []
# the big crack glows brighter when Nate lands, then blasts at the zap
group_parts("bigglow", lambda: [block((mx2, 0.16, mz2), (1.0, 0.04, L2 + 0.4), (170, 250, 255), "Neon", (0, yw2, 0)) for (mx2, mz2, L2, yw2) in
                               [(((a[0] + b[0]) / 2), ((a[1] + b[1]) / 2), math.hypot(b[0] - a[0], b[1] - a[1]), math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))) for a, b in zip(BIGPTS, BIGPTS[1:])]])
shown("bigglow", T_LAND, T_ZAP1 + 0.4)

# ================================================================== PARK
block((PARK, 0.03, 4.0), (90, 0.05, 5.0), (215, 205, 185), "Concrete")                                # path (top 0.055)
block((PARK, 0.03, -2.5), (4.0, 0.04, 8.0), (215, 205, 185), "Concrete")
block((PARK + 16, 0.05, -14.0), (22, 0.08, 12), (60, 140, 210), "SmoothPlastic")                     # pond
block((PARK + 16, 0.03, -14.0), (23.6, 0.05, 13.6), (150, 140, 120), "Cobblestone")
for dx, dz in ((10, -12), (19, -16), (22, -11)):
    place([("Block", (0, 0.5, 0), (0.9, 0.7, 1.2), (250, 250, 250), "SmoothPlastic", (0, 0, 0)), ("Block", (0, 1.05, -0.55), (0.5, 0.6, 0.5), (250, 250, 250), "SmoothPlastic", (0, 0, 0)),
           ("Block", (0, 1.0, -0.95), (0.3, 0.18, 0.35), (250, 170, 40), "SmoothPlastic", (0, 0, 0))], PARK + dx, 0.06, dz, random.uniform(0, 360))
bench(PARK - 9, -6.0)
bench(PARK + 9, 9.5, yaw=180)
# playground slide
SX = PARK - 18
block((SX, 3.5, -16), (4, 0.4, 4), (240, 80, 70), "SmoothPlastic")
for ox in (-1.8, 1.8):
    for oz in (-1.8, 1.8):
        block((SX + ox, 1.75, -16 + oz), (0.3, 3.5, 0.3), (250, 210, 60), "Metal")
block((SX, 1.9, -11.3), (2.2, 0.25, 7.0), (60, 150, 230), "SmoothPlastic", (-30, 0, 0))
for k in range(6):
    block((SX, 0.55 + k * 0.6, -18.6), (2.0, 0.18, 0.5), (250, 210, 60), "Metal")
for x, z, s in ((PARK - 30, -10, 1.1), (PARK - 26, -24, 1.0), (PARK + 32, -6, 1.1), (PARK + 4, -28, 1.2), (PARK + 30, -28, 1.0), (PARK - 8, -22, 0.9)):
    plain_tree(x, z, s)
for x, z in ((PARK - 4, -9), (PARK + 4, -9), (PARK - 14, -4), (PARK + 26, -3)):
    flowers(x, z, 6)
for k in (-36, -18, 18, 36):
    lamp(PARK + k, 7.4, 8)

# ================================================================== MALL
block((MALL, 0.04, -4), (90, 0.08, 40), (210, 210, 215), "Marble")                                    # plaza (top 0.08)
block((MALL, 11, -36), (80, 22, 16), (235, 230, 220), "SmoothPlastic")                                 # building
block((MALL, 22.4, -36), (82, 0.8, 17), (200, 60, 70), "SmoothPlastic")
sign((MALL, 17.0, -27.85), (24, 5.0, 0.3), "TOWN MALL", (255, 255, 255), (200, 60, 70), yaw=180)
block((MALL, 6.0, -27.95), (18, 12, 0.12), (40, 50, 60), "Metal")                                     # entrance frame
block((MALL, 6.0, -27.82), (17, 11, 0.12), (150, 205, 240), "Glass")
for dx in (-4.25, 0, 4.25):
    block((MALL + dx, 6.0, -27.72), (0.3, 11, 0.1), (40, 50, 60), "Metal")
for i, (txt, col) in enumerate((("SHOES", (60, 120, 220)), ("TOYS", (240, 150, 40)), ("PIZZA", (220, 60, 60)), ("GAMES", (130, 70, 200)))):
    sx = MALL - 33 + i * 22 + (12 if i >= 2 else 0)
    block((sx, 5.0, -27.95), (10, 8.4, 0.12), (40, 50, 60), "Metal")
    block((sx, 5.0, -27.82), (9.4, 7.8, 0.12), (175, 215, 240), "Glass")
    sign((sx, 10.6, -27.8), (9, 2.0, 0.2), txt, (255, 255, 255), col, yaw=180)
# fountain
vcyl(MALL + 14, 0.08, -10, 1.4, 9, (200, 200, 205), "Marble")
vcyl(MALL + 14, 1.48, -10, 0.06, 8, (80, 170, 230), "SmoothPlastic")
vcyl(MALL + 14, 0.08, -10, 4.0, 1.2, (200, 200, 205), "Marble")
ball((MALL + 14, 4.4, -10), 1.6, (140, 210, 250), "Glass")
for x in (MALL - 22, MALL - 8, MALL + 26):
    block((x, 0.9, -16), (4, 1.6, 4), (160, 120, 90), "Wood")
    plain_tree(x, -16, 0.6)

# ================================================================== DESERT
for x, z, sx, sy, sz in ((DESERT - 40, -60, 90, 22, 50), (DESERT + 50, -80, 120, 30, 60), (DESERT - 10, -110, 140, 40, 60), (DESERT + 70, 10, 50, 14, 70),
                         (DESERT - 70, 20, 60, 16, 60), (DESERT + 10, 90, 120, 26, 50)):
    part("Ball", (x, 0, z), (sx, sy, sz), (240, 210, 150), "Ground")


def cactus(x, z, s=1.0):
    g = (70, 150, 70)
    block((x, 3 * s, z), (1.2 * s, 6 * s, 1.2 * s), g)
    block((x - 1.2 * s, 3.2 * s, z), (1.4 * s, 0.9 * s, 0.9 * s), g)
    block((x - 1.6 * s, 4.4 * s, z), (0.9 * s, 2.4 * s, 0.9 * s), g)
    block((x + 1.1 * s, 2.4 * s, z), (1.2 * s, 0.9 * s, 0.9 * s), g)
    block((x + 1.4 * s, 3.4 * s, z), (0.9 * s, 2.0 * s, 0.9 * s), g)
    ball((x, 6.1 * s, z), 0.6 * s, (250, 120, 160))


for x, z, s in ((DESERT - 9, -10, 1.0), (DESERT + 8, -16, 1.2), (DESERT - 22, -26, 1.3), (DESERT + 20, -32, 1.0), (DESERT + 13, 2, 0.8), (DESERT - 14, 8, 0.7)):
    cactus(x, z, s)
for x, z in ((DESERT - 5, -4), (DESERT + 6, -6), (DESERT + 3, 6)):
    block((x, 0.4, z), (1.6, 0.9, 1.3), (170, 140, 110), "Slate", (0, random.uniform(0, 90), 0))
place([("Block", (0, 0.45, 0), (1.0, 0.8, 1.1), (245, 240, 225), "SmoothPlastic", (0, 0, 0)), ("Block", (0, 0.25, -0.6), (0.7, 0.4, 0.4), (245, 240, 225), "SmoothPlastic", (0, 0, 0)),
       ("Block", (-0.25, 0.55, -0.56), (0.25, 0.25, 0.05), (40, 30, 30), "SmoothPlastic", (0, 0, 0)), ("Block", (0.25, 0.55, -0.56), (0.25, 0.25, 0.05), (40, 30, 30), "SmoothPlastic", (0, 0, 0))],
      DESERT + 4.5, 0, -1.5, 200)                                                                          # cow skull
ball((DESERT - 60, 70, -200), 30, (255, 235, 120), "Neon")                                                # hot sun
random.seed(5)
for i in range(16):                                                                                        # dry cracked ground around Nate
    a = random.uniform(0, 2 * math.pi)
    r0 = random.uniform(1.2, 4)
    crack_path(zig(DESERT + math.cos(a) * r0, math.sin(a) * r0, DESERT + math.cos(a) * (r0 + 3), math.sin(a) * (r0 + 3), 3, 0.3), 0.16, 0.012 + i * 0.0004, glow=(i % 4 == 0))

# ================================================================== OCEAN + WHALE (head at +X)
WB = (80, 110, 150)
WL = (200, 215, 225)
whale = [("Block", (0, 1.2, 0), (15, 5.4, 6.4), WB, "SmoothPlastic", (0, 0, 0)),
         ("Block", (9.2, 1.0, 0), (4.0, 4.6, 5.8), WB, "SmoothPlastic", (0, 0, 0)),
         ("Block", (9.6, -0.2, 0), (3.4, 1.4, 5.86), WL, "SmoothPlastic", (0, 0, 0)),
         ("Block", (-9.5, 1.4, 0), (5.0, 2.6, 3.0), WB, "SmoothPlastic", (0, 0, 0)),
         ("Block", (-12.6, 2.9, 0), (2.2, 0.5, 8.0), WB, "SmoothPlastic", (0, 0, 25)),
         ("Block", (4.0, 0.2, 3.8), (3.0, 0.4, 1.8), WB, "SmoothPlastic", (0, 20, -15)),
         ("Block", (4.0, 0.2, -3.8), (3.0, 0.4, 1.8), WB, "SmoothPlastic", (0, -20, -15)),
         ("Block", (5.0, 3.92, 0), (0.8, 0.06, 0.5), (30, 40, 60), "SmoothPlastic", (0, 0, 0))]
whale += [("Ball", (11.0, 1.0, 0), (2.6, 4.4, 5.6), WB, "SmoothPlastic", (0, 0, 0)),               # rounded nose
          ("Block", (-1.0, 0.25, 0), (19.0, 0.5, 6.46), WL, "SmoothPlastic", (0, 0, 0))]                  # pale belly band at the waterline
for sz_ in (1, -1):
    whale += [("Ball", (9.0, 2.0, sz_ * 2.92), (1.4, 1.4, 0.14), (250, 250, 250), "SmoothPlastic", (0, 0, 0)),
              ("Ball", (9.15, 1.95, sz_ * 2.99), (0.75, 0.75, 0.1), (20, 20, 25), "SmoothPlastic", (0, 0, 0)),
              ("Ball", (9.3, 2.15, sz_ * 3.04), (0.24, 0.24, 0.05), (250, 250, 250), "SmoothPlastic", (0, 0, 0)),
              ("Block", (9.2, 0.75, sz_ * 2.95), (2.4, 0.2, 0.06), (30, 40, 60), "SmoothPlastic", (0, 0, 0)),
              ("Block", (10.6, 0.95, sz_ * 2.95), (0.9, 0.2, 0.06), (30, 40, 60), "SmoothPlastic", (0, 0, 25)),
              ("Ball", (10.2, 1.25, sz_ * 2.93), (0.7, 0.45, 0.06), (240, 150, 170), "SmoothPlastic", (0, 0, 0))]
    for k in range(3):
        whale.append(("Block", (-4.0 + k * 4.0, 2.2, sz_ * 3.23), (0.5, 0.5, 0.06), (100, 135, 175), "SmoothPlastic", (0, 0, 45)))
place(whale, OCEAN, 0, 0, 0)
random.seed(9)
for i in range(26):                                                                                        # foam around the whale + waves
    a = random.uniform(0, 2 * math.pi)
    block((OCEAN + math.cos(a) * random.uniform(8, 13), 0.03 + i * 0.0005, math.sin(a) * random.uniform(4, 6)), (random.uniform(1.0, 2.2), 0.04, 0.3),
          (235, 245, 250), "SmoothPlastic", (0, random.uniform(0, 180), 0))
for i in range(60):
    block((OCEAN + random.uniform(-120, 120), 0.02 + i * 0.0002, random.uniform(-160, 60)), (random.uniform(3, 7), 0.03, 0.4), (120, 180, 230), "SmoothPlastic")
group_parts("spout", lambda: [vcyl(OCEAN + 5.0, 3.9, 0, 6.5, 0.7, (200, 235, 255), "Glass")] +
            [ball((OCEAN + 5.0 + math.cos(a) * 1.6, 10.0 + 0.5 * math.sin(3 * a), math.sin(a) * 1.6), 1.1, (200, 235, 255), "Glass") for a in [k * 2 * math.pi / 8 for k in range(8)]] +
            [ball((OCEAN + 5.0 + math.cos(a) * 2.8, 8.8, math.sin(a) * 2.8), 0.6, (170, 220, 250), "Glass") for a in [k * 2 * math.pi / 8 + 0.4 for k in range(8)]])
GROUPS["spout"] = {"type": "scale", "base": [OCEAN + 5.0, 3.9, 0], "track": [[0, 0], [T_WHALE_W - 0.05, 0], [T_WHALE_W + 0.15, 1.0], [T_ZAP3 + 0.3, 1.05], [T_CAGE, 0]]}

# ================================================================== ZOO: lion cage
block((ZOO, CAGE_Y / 2, 0), (28, CAGE_Y, 22), (190, 185, 175), "Concrete")                             # floor (top 0.3)
block((ZOO, 7, -11.5), (30, 14, 1.4), (150, 120, 95), "Slate")                                         # rock back wall
for x, y, s in ((ZOO - 9, 2.0, 4), (ZOO + 10, 2.4, 5), (ZOO - 1, 1.6, 3)):
    part("Ball", (x, y, -9.5), (s * 1.6, s, s), (140, 115, 90), "Slate")
for k in range(19):                                                                                        # front bars
    vcyl(ZOO - 13.5 + k * 1.5, CAGE_Y, 11, 12, 0.28, (60, 60, 65), "Metal")
for k in range(15):
    vcyl(ZOO - 14, CAGE_Y, -10.5 + k * 1.5, 12, 0.28, (60, 60, 65), "Metal")
    vcyl(ZOO + 14, CAGE_Y, -10.5 + k * 1.5, 12, 0.28, (60, 60, 65), "Metal")
block((ZOO, 12.4, 11), (28.6, 0.4, 0.4), (60, 60, 65), "Metal")
block((ZOO - 14, 12.4, 0), (0.4, 0.4, 22.4), (60, 60, 65), "Metal")
block((ZOO + 14, 12.4, 0), (0.4, 0.4, 22.4), (60, 60, 65), "Metal")
sign((ZOO, 9.6, 11.3), (5, 1.6, 0.2), "LION", (255, 255, 255), (150, 90, 40), yaw=180)
for i, (x, z) in enumerate(((ZOO - 8, -6), (ZOO + 2, 6), (ZOO + 9, 5), (ZOO - 10, 5))):
    block((x, CAGE_Y + 0.02 + i * 0.004, z), (random.uniform(3, 5), 0.04, random.uniform(2, 4)), (225, 195, 100), "Fabric", (0, random.uniform(0, 90), 0))
part("Cylinder", (ZOO - 9, CAGE_Y + 0.7, -3), (5, 1.4, 1.4), (120, 80, 50), "Wood", (0, 30, 90))         # log
place([("Block", (0, 0.25, 0), (2.2, 0.35, 0.4), (245, 240, 230), "SmoothPlastic", (0, 0, 0))] +
      [("Ball", (sx, 0.3, sz), (0.6, 0.6, 0.6), (245, 240, 230), "SmoothPlastic", (0, 0, 0)) for sx in (-1.2, 1.2) for sz in (-0.25, 0.25)], ZOO + 9, CAGE_Y, 7, 30)  # bone
vcyl(ZOO - 11, CAGE_Y, 8, 0.8, 2.4, (150, 150, 160), "Metal")                                          # water bowl
vcyl(ZOO - 11, CAGE_Y + 0.8, 8, 0.04, 2.0, (80, 170, 230), "SmoothPlastic")
for x in (ZOO - 24, ZOO + 24):
    plain_tree(x, 4, 1.1)
block((ZOO, 0.03, 20), (60, 0.05, 8), (215, 205, 185), "Concrete")                                    # visitor path


def lion_parts(tongue=False):
    T, M, L = (225, 170, 90), (165, 90, 40), (245, 215, 165)
    p = [("Block", (0, 2.6, 0), (2.4, 2.0, 4.6), T), ("Block", (0, 3.9, -2.7), (1.8, 1.7, 1.5), T),
         ("Block", (0, 3.9, -2.15), (2.9, 2.9, 1.0), M), ("Block", (0, 3.55, -3.65), (1.0, 0.75, 0.6), L),
         ("Block", (0, 3.85, -3.98), (0.45, 0.3, 0.2), (80, 45, 35)), ("Block", (0, 3.28, -3.96), (0.7, 0.1, 0.05), (80, 45, 35)),
         ("Ball", (-0.75, 4.85, -2.6), (0.6, 0.6, 0.4), T), ("Ball", (0.75, 4.85, -2.6), (0.6, 0.6, 0.4), T),
         ("Block", (0, 3.0, 3.1), (0.28, 0.28, 2.2), T), ("Ball", (0, 3.0, 4.3), (0.8, 0.8, 0.8), M)]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.45, 4.25, -3.47), (0.3, 0.34, 0.1), (25, 20, 20)), ("Ball", (sx * 0.4, 4.32, -3.53), (0.1, 0.1, 0.04), (250, 250, 250)),
              ("Block", (sx * 0.45, 4.6, -3.47), (0.4, 0.09, 0.06), (90, 50, 30)),
              ("Ball", (sx * 1.35, 3.2, -2.2), (0.9, 0.9, 0.9), M), ("Ball", (sx * 1.2, 4.9, -2.2), (0.9, 0.9, 0.9), M)]
        for lz in (-1.6, 1.6):
            p += [("Block", (sx * 0.75, 0.85, lz), (0.8, 1.7, 0.8), T), ("Block", (sx * 0.75, 0.12, lz - 0.12), (0.9, 0.24, 1.0), L)]
    out = []
    for q in p:
        s, pos, size, c = q
        rz = 0
        if s == "Block" and abs(pos[1] - 4.6) < 0.01:
            rz = 15 if pos[0] < 0 else -15                                                                 # hungry brows
        out.append((s, tuple(v * LS for v in pos), tuple(v * LS for v in size), c, "SmoothPlastic", (0, 0, rz)))
    return out


def tongue_parts():
    return [("Block", (0, 3.22 * LS, -4.05 * LS), (0.42 * LS, 0.09 * LS, 0.5 * LS), (240, 110, 130), "SmoothPlastic", (25, 0, 0)),
            ("Ball", (0.25 * LS, 3.05 * LS, -4.0 * LS), (0.14 * LS, 0.3 * LS, 0.14 * LS), (200, 230, 250), "Glass", (0, 0, 0))]


group_parts("lion", lambda: place(lion_parts(), LION[0], CAGE_Y, LION[1], 90))
hidden_at("lion", T_ZAP4 + 0.12)
group_parts("lion_tongue", lambda: place(tongue_parts(), LION[0], CAGE_Y, LION[1], 90))
GROUPS["lion_tongue"] = {"type": "move", "track": [[0, HIDE], [T_HUNGRY - 0.001, HIDE], [T_HUNGRY, [0, 0, 0]], [w(68) - 0.001, [0, 0, 0]], [w(68), HIDE], [99, HIDE]],
                         "jitter": [T_HUNGRY, w(68), 0.05]}
group_parts("lion2", lambda: place(lion_parts(), LION_HOME[0], SW, LION_HOME[1], 180))
shown("lion2", T_ZAP4 + 0.12)
group_parts("lion2_tongue", lambda: place(tongue_parts(), LION_HOME[0], SW, LION_HOME[1], 180))
GROUPS["lion2_tongue"] = {"type": "move", "track": [[0, HIDE], [T_AND + 0.25, HIDE], [T_AND + 0.251, [0, 0, 0]], [99, [0, 0, 0]]], "jitter": [T_AND + 0.25, 40, 0.05]}

# the crack under the lion's (left front) paw, running to where Nate stomps
PAW = (LION[0] - 1.6 * LS, LION[1] + 0.75 * LS)
crack_path(zig(PAW[0] + 1.4, PAW[1] - 0.7, STOMP[0] - 0.4, STOMP[1] + 0.3, 6, 0.35), 0.34, CAGE_Y + 0.012)
group_parts("pawglow", lambda: crack_path(zig(PAW[0] + 1.4, PAW[1] - 0.7, STOMP[0] - 0.4, STOMP[1] + 0.3, 6, 0.0), 0.5, CAGE_Y + 0.04, core=0.6))
shown("pawglow", T_FOUND, T_ZAP4 + 0.3)


# ================================================================== zap flashes
def zap_fx(gid, x, y, z, t, size=1.0, dur=0.4):
    def b():
        vcyl(x, y, z, 14 * size, 2.6 * size, (150, 240, 255), "Neon")
        vcyl(x, y, z, 15 * size, 1.0 * size, (255, 255, 255), "Neon")
        for k in range(10):
            a = k * 2 * math.pi / 10
            block((x + math.cos(a) * 2.2 * size, y + 1 + (k % 4) * 1.6 * size, z + math.sin(a) * 2.2 * size), (0.35 * size, 0.35 * size, 0.35 * size), (120, 230, 255), "Neon", (45, 45, 0))
        vcyl(x, y + 0.01, z, 0.05, 5.0 * size, (150, 240, 255), "Neon")
    group_parts(gid, b)
    GROUPS[gid] = {"type": "scale", "base": [x, y, z], "track": [[0, 0], [t - 0.001, 0], [t, 0.3], [t + 0.07, 1.15], [t + dur * 0.6, 0.9], [t + dur, 0]]}


ZAPS = [("z_hook", HOOK[0], SW, HOOK[1], T_TELE, 0.8), ("z_park", PARK, 0.06, 0, T_YOU, 0.8), ("z_jay", TWO[0], SW, TWO[1], T_JAYZAP, 0.8),
        ("z_mall", MALL, 0.08, 0, T_MALL, 0.8), ("z_big", LAND[0], 0.12, LAND[1], T_ZAP1, 1.3), ("z_desert", DESERT, 0.01, 0, T_DESERT, 0.9),
        ("z_desert2", DESERT, 0.01, 0, T_ZAP2, 0.9), ("z_whale", OCEAN, WHALE_TOP, 0, T_WHALE, 0.9), ("z_whale2", OCEAN, WHALE_TOP, 0, T_ZAP3, 0.9),
        ("z_cage", NATE_CAGE[0], CAGE_Y, NATE_CAGE[1], T_CAGE, 0.9), ("z_cage2", ZOO + 0.5, CAGE_Y, -0.5, T_ZAP4, 2.2),
        ("z_home", HOME[0], SW, HOME[1], T_HOME, 0.9)]
for gid, x, y, z, t, s in ZAPS:
    zap_fx(gid, x, y, z, t, s, dur=0.28 if gid == "z_home" else 0.4)
save(__file__)
