import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=114)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
HIDE = [0, -400, 0]
WHITE_ = (250, 250, 250)


def track(gid, keys):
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
    GROUPS[gid] = {"type": "move", "track": [[round(t, 3), HIDE if o is None else list(o)] for t, o in keys] + [[99, HIDE if keys[-1][1] is None else list(keys[-1][1])]]}


ground(patches=0)
for i in range(90):                                    # grass patches, each at its own height
    gx, gz = random.uniform(-120, 320), random.uniform(-160, 160)
    if abs(gz) > 40:
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)), random.choice([(92, 158, 68), (104, 172, 78)]),
              "Grass", (0, random.uniform(0, 90), 0))

# ================================================================== barbershop interior (x -14..14, z -10..6)
X0, X1, ZB, ZF = -14.0, 14.0, -10.0, 14.0
block((0, 0.1, 2.0), (28.4, 0.2, 24.4), (235, 235, 230), "SmoothPlastic")                       # floor slab  top 0.2
for ix in range(14):                                                                              # checker tiles (top 0.24)
    for iz in range(12):
        if (ix + iz) % 2 == 0:
            block((X0 + 1 + ix * 2, 0.22, ZB + 1 + iz * 2), (1.98, 0.04, 1.98), (40, 40, 48), "SmoothPlastic")
WALL, WALL2 = (120, 190, 200), (250, 245, 235)
CEILC = (235, 238, 245)
block((0, 6.2, ZB - 0.5), (29, 12.4, 1.0), WALL, "SmoothPlastic")                                # back wall (front face z -10)
for sx in (-1, 1):
    block((sx * 14.5, 6.2, 2.0), (1.0, 12.4, 25), WALL, "SmoothPlastic")                        # side walls
    block((sx * 13.94, 1.2, 2.0), (0.1, 2.0, 24.0), WALL2, "SmoothPlastic")                       # wainscot
    block((sx * 13.9, 2.26, 2.0), (0.14, 0.12, 24.0), (60, 60, 70), "SmoothPlastic")
block((0, 1.2, ZB + 0.06), (27.8, 2.0, 0.1), WALL2, "SmoothPlastic")
block((0, 2.26, ZB + 0.1), (27.8, 0.12, 0.14), (60, 60, 70), "SmoothPlastic")
# ceiling with a hole above Owen's chair (covered by a patch until his hair blasts through)
HX, HZ, HW = 0.0, -4.4, 4.0
CT = CEIL + 0.3
for (cx, cz, sx, sz) in [(-(14.5 + HW / 2) / 2 - HW / 4 + 0.0, -2.0, 14.5 - HW / 2 + 0.5, 17.0)]:
    pass
block(((-14.5 - HW / 2) / 2, CT, 2.0), (14.5 - HW / 2, 0.6, 25.0), WALL2, "SmoothPlastic")      # left of hole
block(((14.5 + HW / 2) / 2, CT, 2.0), (14.5 - HW / 2, 0.6, 25.0), WALL2, "SmoothPlastic")       # right of hole
block((0, CT, (-10.5 + HZ - HW / 2) / 2), (HW, 0.6, (HZ - HW / 2) + 10.5), WALL2, "SmoothPlastic")  # behind hole
block((0, CT, (HZ + HW / 2 + 14.5) / 2), (HW, 0.6, 14.5 - (HZ + HW / 2)), WALL2, "SmoothPlastic")      # in front of hole
def patch():
    block((HX, CT, HZ), (HW, 0.6, HW), WALL2, "SmoothPlastic")
group_parts("patch", patch)
def hole_edge():                                                                                   # broken jagged edge + debris
    r = random.Random(4)
    for k in range(10):
        a = 2 * math.pi * k / 10
        block((HX + 2.3 * math.cos(a), CT - 0.1, HZ + 2.3 * math.sin(a)), (1.0, 0.7, 0.8), (225, 215, 200), "SmoothPlastic", (r.uniform(-25, 25), r.uniform(0, 90), r.uniform(-25, 25)))
group_parts("hole_edge", hole_edge)
def debris():
    r = random.Random(9)
    for k in range(14):
        block((HX + r.uniform(-3, 3), CT + r.uniform(0.5, 4.0), HZ + r.uniform(-3, 3)), (r.uniform(0.4, 1.0), 0.3, r.uniform(0.4, 1.0)), (235, 228, 215), "SmoothPlastic",
              (r.uniform(0, 90), r.uniform(0, 90), r.uniform(0, 90)))
group_parts("debris", debris)
CG = (190, 190, 200)                                                                                  # drop-ceiling grid (skips the hole)
for gz in range(-8, 15, 4):
    for (xa, xb) in (((-14.0, -2.2), (2.2, 14.0)) if -6.6 < gz < -2.2 else ((-14.0, 14.0),)):
        block(((xa + xb) / 2, CT - 0.34, gz), (xb - xa, 0.08, 0.16), CG, "SmoothPlastic")
for gx in range(-12, 13, 4):
    for (za, zb) in (((-10.0, -6.6), (-2.2, 14.5)) if -2.2 < gx < 2.2 else ((-10.0, 14.5),)):
        block((gx, CT - 0.36, (za + zb) / 2), (0.16, 0.08, zb - za), CG, "SmoothPlastic")
for lx in (-8.0, 8.0):                                                                            # ceiling lights
    for lz in (-6.0, 1.5, 9.0):
        block((lx, CT - 0.46, lz), (3.6, 0.16, 1.2), (255, 248, 225), "Neon", light={"color": [255, 240, 210], "range": 22, "brightness": 1.2})
# mirrors, counter and stations behind each chair
for cx in CHAIRS:
    block((cx, 6.2, ZB + 0.1), (5.0, 5.4, 0.12), (40, 40, 48), "SmoothPlastic")                   # frame  0.04-0.16
    block((cx, 6.2, ZB + 0.21), (4.4, 4.8, 0.06), (200, 225, 240), "Metal")                      # mirror 0.18-0.24
    for s in (-1, 1):
        block((cx + s * 2.6, 6.2, ZB + 0.3), (0.2, 5.4, 0.12), (230, 190, 60), "Metal")          # brass trim
    block((cx, 3.0, ZB + 1.0), (6.2, 0.3, 2.0), (250, 250, 250), "Marble")                       # counter top 3.15
    block((cx, 1.55, ZB + 1.0), (5.8, 2.7, 1.8), (60, 50, 50), "Wood")                           # cabinet
    for k, col in enumerate([(70, 160, 230), (240, 90, 90), (90, 200, 120), (250, 200, 60)]):
        vcyl(cx - 2.2 + k * 0.6, 3.15, ZB + 1.3, 0.9 + (k % 2) * 0.3, 0.38, col, "SmoothPlastic")   # bottles
    block((cx + 1.6, 3.3, ZB + 1.2), (1.2, 0.3, 0.5), (220, 60, 60), "SmoothPlastic")             # comb jar / clippers
    block((cx + 2.3, 3.5, ZB + 1.2), (0.3, 0.6, 0.3), (40, 40, 45), "SmoothPlastic")
sign((-1.6, 10.3, ZB + 0.2), (10.4, 2.4, 0.3), "NO BIG THOUGHTS!", (255, 255, 255), (220, 50, 50), yaw=180)
# barber chairs (a static group so QA does not count people sitting in them)
def chair(cx):
    z = CHAIR_Z
    vcyl(cx, 0.24, z, 0.5, 2.6, (200, 200, 205), "Metal")                                        # base
    vcyl(cx, 0.74, z, 0.6, 0.6, (200, 200, 205), "Metal")                                        # stem
    block((cx, 1.6, z), (3.0, 0.8, 2.6), (170, 30, 40), "SmoothPlastic")                          # seat (top 2.0)
    block((cx, 3.8, z - 1.65), (3.0, 4.4, 0.7), (170, 30, 40), "SmoothPlastic", (-6, 0, 0))        # back
    block((cx, 6.3, z - 1.9), (1.6, 0.9, 0.6), (150, 25, 35), "SmoothPlastic", (-6, 0, 0))         # headrest
    for s in (-1, 1):
        block((cx + s * 1.75, 2.45, z), (0.5, 0.35, 2.4), (40, 40, 45), "SmoothPlastic")           # arm rests
        block((cx + s * 1.75, 2.1, z + 0.6), (0.25, 0.8, 0.25), (200, 200, 205), "Metal")
    block((cx, 1.0, z + 2.6), (2.4, 0.25, 1.0), (200, 200, 205), "Metal")                         # foot rest
    block((cx, 1.3, z + 1.55), (0.3, 0.3, 1.4), (200, 200, 205), "Metal")
for i, cx in enumerate(CHAIRS):
    group_parts(f"chair{i}", chair, cx)
    GROUPS[f"chair{i}"] = {"type": "move", "track": [[0, [0, 0, 0]], [99, [0, 0, 0]]]}
# hair on the floor, barber pole, waiting chairs, plants, poster
r = random.Random(3)
for k in range(30):
    block((r.uniform(-12, 12), 0.25, r.uniform(-7.5, 0)), (r.uniform(0.3, 0.7), 0.02, 0.12), r.choice([(90, 60, 35), (30, 25, 25), (230, 190, 100)]),
          "SmoothPlastic", (0, r.uniform(0, 180), 0))
def pole(x, y0, z, h=4.0):
    vcyl(x, y0, z, h, 0.9, (250, 250, 250), "SmoothPlastic")
    for k in range(int(h / 0.8)):
        block((x, y0 + 0.4 + k * 0.8, z), (0.95, 0.22, 0.95), (220, 40, 50) if k % 2 == 0 else (40, 80, 200), "SmoothPlastic", (0, 45, 20))
    ball((x, y0 + h + 0.3, z), 1.1, (230, 190, 60), "Metal")
pole(-13.2, 0.2, -8.8, 5.0)
pole(13.2, 0.2, -8.8, 5.0)
for k, col in enumerate([(240, 200, 60), (90, 170, 230), (240, 120, 160)]):                     # poster: hairstyles
    block((-13.88, 7.0 + (k - 1) * 0.0, -5.0 + k * 2.2), (0.1, 1.8, 1.8), (250, 250, 250), "SmoothPlastic")
    ball((-13.8, 7.1, -5.0 + k * 2.2), 0.9, col, "SmoothPlastic")
for pz in (-8.0, 11.0):
    block((13.2, 0.9, pz), (1.4, 1.4, 1.4), (200, 120, 80), "SmoothPlastic")                      # plant pot
    ball((13.2, 2.6, pz), 2.4, (70, 150, 70), "Grass")
    ball((-13.2, 2.6, pz + 12 if pz < 0 else pz), 2.2, (80, 160, 70), "Grass") if False else None
block((-13.2, 0.9, 11.0), (1.4, 1.4, 1.4), (200, 120, 80), "SmoothPlastic")
ball((-13.2, 2.6, 11.0), 2.4, (70, 150, 70), "Grass")
block((0, 11.0, 14.8), (30.0, 3.4, 0.6), (40, 80, 160), "SmoothPlastic")                          # storefront header (bottom 9.3)
block((0, 9.4, 15.15), (30.0, 0.2, 0.2), (230, 190, 60), "Metal")
for sx in (-1, 1):
    block((sx * 14.6, 6.2, 14.8), (1.2, 12.4, 0.8), (40, 80, 160), "SmoothPlastic")                 # front pillars
for wz in (2.0, 5.5):
    for sx in (-1, 1):
        block((sx * 12.6, 1.4, wz), (2.0, 0.4, 2.4), (60, 60, 70), "SmoothPlastic")
        block((sx * 13.5, 2.6, wz), (0.4, 2.4, 2.4), (60, 60, 70), "SmoothPlastic")
        for lz in (-0.9, 0.9):
            block((sx * 12.6, 0.7, wz + lz), (1.6, 1.0, 0.2), (200, 200, 205), "Metal")
block((12.6, 1.8, 8.6), (1.6, 1.4, 1.6), (150, 100, 60), "Wood")      # magazine table
for k, col in enumerate([(230, 80, 80), (80, 150, 230), (250, 210, 70)]):
    block((12.6 - 0.3 + k * 0.3, 2.56 + k * 0.05, 8.6), (1.0, 0.05, 1.3), col, "SmoothPlastic", (0, k * 20, 0))
# outside the open front: the street seen behind the camera is never in shot; a sidewalk strip
block((0, 0.06, 17.5), (60, 0.1, 5.0), (205, 200, 190), "Concrete")
block((0, 0.05, 26.0), (120, 0.1, 12.0), (70, 70, 75), "Asphalt")
for k in range(12):
    block((-55 + k * 10, 0.12, 26.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
for hx in (-40, -20, 0, 20, 40):
    house(hx, 44, 16, 12, 11, yaw=180)

# ================================================================== thought bubbles (move groups)
def bubble(x, y, z, content):
    for (dx, dy, d) in ((-1.4, -1.9, 0.45), (-0.8, -1.2, 0.7)):
        ball((x + dx, y + dy, z), d, (238, 240, 250), "Neon")
    for (dx, dy, d) in ((0, 0, 3.0), (1.3, 0.2, 2.4), (-1.2, 0.3, 2.3), (0.4, 1.0, 2.4), (-0.6, -0.6, 2.2), (1.0, -0.6, 2.0)):
        ball((x + dx + 0.6, y + dy + 0.6, z - 0.6), d, (238, 240, 250), "Neon")
    content(x + 0.6, y + 0.65, z + 1.15)
def c_pizza(x, y, z):
    part("Cylinder", (x, y, z), (0.25, 2.2, 2.2), (240, 190, 90), "SmoothPlastic", (0, 90, 0))
    part("Cylinder", (x, y, z + 0.1), (0.1, 1.9, 1.9), (250, 210, 80), "SmoothPlastic", (0, 90, 0))
    for (dx, dy) in ((-0.4, 0.3), (0.45, 0.2), (0.0, -0.45), (0.3, 0.6)):
        part("Cylinder", (x + dx, y + dy, z + 0.18), (0.06, 0.45, 0.45), (200, 50, 40), "SmoothPlastic", (0, 90, 0))
def c_cat(x, y, z):
    block((x, y - 0.2, z), (1.6, 0.9, 0.6), (240, 150, 50), "SmoothPlastic")
    block((x + 0.9, y + 0.35, z), (0.9, 0.8, 0.6), (240, 150, 50), "SmoothPlastic")
    for s in (-1, 1):
        block((x + 0.9 + s * 0.28, y + 0.85, z), (0.25, 0.35, 0.2), (240, 150, 50), "SmoothPlastic", (0, 0, s * -15))
    block((x - 1.0, y + 0.3, z), (0.2, 1.0, 0.2), (240, 150, 50), "SmoothPlastic", (0, 0, 20))
    for s in (-1, 1):
        ball((x + 0.9 + s * 0.2, y + 0.4, z + 0.32), 0.14, (20, 20, 25))
def c_rocket(x, y, z):
    block((x, y, z), (0.8, 1.8, 0.8), (250, 250, 250), "SmoothPlastic")
    block((x, y + 1.1, z), (0.56, 0.56, 0.56), (220, 40, 50), "SmoothPlastic", (0, 0, 45))
    for s in (-1, 1):
        block((x + s * 0.55, y - 0.7, z), (0.5, 0.6, 0.2), (220, 40, 50), "SmoothPlastic", (0, 0, s * -20))
    ball((x, y + 0.25, z + 0.42), 0.4, (120, 190, 240), "SmoothPlastic")
    ball((x, y - 1.2, z), 0.6, (255, 160, 40), "Neon")
def c_spider(x, y, z):
    ball((x, y, z), 1.2, (30, 30, 35), "SmoothPlastic")
    ball((x, y + 0.55, z + 0.1), 0.7, (30, 30, 35), "SmoothPlastic")
    for k in range(4):
        for s in (-1, 1):
            block((x + s * 0.9, y + 0.1 - k * 0.15, z + 0.1 - k * 0.1), (1.0, 0.12, 0.12), (30, 30, 35), "SmoothPlastic", (0, 0, s * (25 - k * 15)))
    for s in (-1, 1):
        ball((x + s * 0.18, y + 0.7, z + 0.45), 0.16, (240, 40, 40), "Neon")
def c_none(x, y, z):
    pass
OX, OY, OZ = CHAIRS[1], 7.0, CHAIR_Z       # above Owen's head (head ~ y 4.5)
GX, PX = CHAIRS[0], CHAIRS[2]
group_parts("b_pizza", bubble, PX - 2.4, 7.6, CHAIR_Z, c_pizza)
group_parts("b_cat", bubble, GX + 2.4, 8.0, CHAIR_Z, c_cat)
group_parts("b_rocket", bubble, OX + 2.4, OY + 0.4, OZ, c_rocket)
group_parts("b_spider", bubble, OX + 2.4, OY + 0.4, OZ, c_spider)
group_parts("b_none", bubble, OX + 2.4, OY + 0.4, OZ, c_none)

# ================================================================== the street outside (exterior of the shop)
S = STREET
block((S, 0.05, 6.0), (140, 0.1, 12.0), (70, 70, 75), "Asphalt")
for k in range(16):
    block((S - 64 + k * 8.5, 0.12, 6.0), (3.5, 0.02, 0.35), (245, 220, 80), "SmoothPlastic")
block((S, 0.08, -0.5), (140, 0.16, 3.0), (210, 205, 195), "Concrete")                            # sidewalk
block((S, 0.2, 1.05), (140, 0.4, 0.3), (180, 180, 180), "Concrete")                               # curb
def facade(x, w, h, wall, sign_text, sign_bg, awning, stripes=None):
    z = FRONT - 8.0
    block((x, 0.4, z), (w + 0.4, 0.8, 16.4), (180, 175, 170), "Concrete")
    block((x, h / 2 + 0.6, z), (w, h - 0.4, 16), wall, "SmoothPlastic")
    block((x, h + 0.6, FRONT - 0.1), (w + 0.6, 1.0, 0.5), (250, 250, 250), "SmoothPlastic")      # cornice
    block((x, h + 0.2, z), (w + 0.2, 0.4, 16.2), (90, 90, 95), "SmoothPlastic")                   # roof edge
    fz = FRONT
    block((x, 3.4, fz + 0.10), (3.6, 6.0, 0.12), (250, 250, 250), "SmoothPlastic")                # door frame
    block((x, 3.3, fz + 0.25), (2.8, 5.6, 0.12), (60, 120, 160), "SmoothPlastic")                 # door
    block((x, 3.8, fz + 0.36), (2.0, 3.0, 0.04), (170, 215, 240), "Glass")
    for s in (-1, 1):
        cx = x + s * (w / 4 + 1.0)
        block((cx, 3.6, fz + 0.10), (w / 2 - 4.0, 4.6, 0.12), (250, 250, 250), "SmoothPlastic")   # window frame
        block((cx, 3.6, fz + 0.21), (w / 2 - 4.6, 4.0, 0.06), (170, 215, 240), "Glass")
    sign((x, h - 2.2, fz + 0.45), (w * 0.5, 2.2, 0.3), sign_text, (255, 255, 255), sign_bg, yaw=180)
    n = int(w / 2)
    for k in range(n):                                                                             # striped awning
        block((x - w / 2 + 1 + k * 2, 7.2, fz + 1.3), (2.0, 0.25, 2.6), awning if k % 2 == 0 else (250, 250, 250), "SmoothPlastic", (-18, 0, 0))
facade(S, 22, 13, (240, 236, 225), "BARBER", (40, 80, 160), (220, 40, 50))
pole(S + 12.4, 0.2, FRONT + 0.8, 5.0)
facade(S - 26, 20, 11, (250, 215, 170), "BAKERY", (200, 110, 50), (240, 160, 60))
facade(S + 26, 20, 12, (200, 225, 245), "TOYS", (230, 70, 140), (90, 170, 230))
facade(S - 50, 22, 12, (215, 235, 200), "BOOKS", (60, 140, 80), (70, 150, 90))
facade(S + 50, 22, 11, (245, 200, 200), "PIZZA", (200, 50, 40), (60, 160, 70))
for lx in (S - 38, S + 38):
    lamp(lx, 0.5, 9)
for tx in (S - 14, S + 14.5):
    block((tx, 0.25, -0.2), (2.2, 0.2, 2.2), (120, 85, 55), "Wood")
    plain_tree(tx, -0.2, 0.75)
for (bx, bz) in ((S - 18.5, -0.6),):
    block((bx, 1.1, bz), (3.2, 0.25, 1.0), (150, 95, 55), "Wood")
for x in range(int(S - 70), int(S + 71), 22):                                                     # buildings across the road (behind camera; seen in up-shots)
    house(x, 42, 16, 12, random.uniform(10, 13), yaw=180)
# rocket hair sticking out of the shop roof (exterior shot)
HAIR = (150, 85, 40)
def roof_rocket():
    x, z = S, FRONT - 8.0
    y0 = 13.6
    block((x, y0 + 8.0, z), (4.6, 16.0, 4.6), HAIR, "SmoothPlastic")
    block((x, y0 + 17.0, z), (3.3, 3.3, 3.3), (220, 40, 50), "SmoothPlastic", (0, 45, 45))
    ball((x, y0 + 11.0, z + 2.35), 2.2, (140, 200, 240), "SmoothPlastic")
    for s in (-1, 1):
        block((x + s * 3.2, y0 + 2.8, z), (2.0, 4.6, 0.8), (220, 40, 50), "SmoothPlastic", (0, 0, s * -18))
    r = random.Random(2)
    for k in range(10):                                                                            # broken roof bits
        a = 2 * math.pi * k / 10
        block((x + 2.6 * math.cos(a), y0 + 0.2, z + 2.6 * math.sin(a)), (1.2, 0.6, 1.0), (120, 120, 125), "SmoothPlastic", (r.uniform(-30, 30), r.uniform(0, 90), r.uniform(-30, 30)))
group_parts("roof_rocket", roof_rocket)

for x in range(-120, 341, 30):
    plain_tree(x, -60, random.uniform(1.3, 1.8))
tree_ring(70, 360, 420)
sky_clouds(36)

# ------------------------------------------------------------------ timing
T_PIZZA, T_PH, T_GRAN, T_MEOW = w(13), w(16), w(18), w(23)
T_THOUGHT, T_ROCKET, T_HIS, T_BLAST = w(44), w(48), w(49), w(51)
T_SO, T_SPIDER, T_EIGHT, T_THEN = w(69), w(71), w(75), w(80)
T_THINK3, T_SNIP, T_SNIP2 = w(85), w(88), w(89)
track("b_pizza", [(0, None), (T_PIZZA, (0, 0, 0)), (T_PH, None)])
track("b_cat", [(0, None), (T_GRAN, (0, 0, 0)), (T_MEOW, None)])
track("b_rocket", [(0, None), (T_THOUGHT + 0.3, (0, 0, 0)), (T_HIS, None)])
track("b_spider", [(0, None), (T_SPIDER, (0, 0, 0)), (T_EIGHT, None)])
track("b_none", [(0, None), (T_THINK3, (0, 0, 0)), (T_SNIP, None)])
track("patch", [(0, (0, 0, 0)), (T_BLAST + 0.35, None)])
track("hole_edge", [(0, None), (T_BLAST + 0.35, (0, 0, 0))])
smooth("debris", [(0, HIDE), (T_BLAST + 0.349, HIDE), (T_BLAST + 0.35, (0, 0, 0)), (T_BLAST + 1.3, (0, 6, 0)), (T_BLAST + 1.301, HIDE)])
track("roof_rocket", [(0, None), (T_BLAST, (0, 0, 0)), (T_EIGHT, None)])
save(__file__)
