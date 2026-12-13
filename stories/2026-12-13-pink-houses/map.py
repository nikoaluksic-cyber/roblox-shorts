import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=53)
CAMS = cam_spots(HERE)
ground(patches=0)
for i in range(120):                                       # grass patches, each at its own height so none ever flicker
    gx, gz = random.uniform(-220, 180), random.uniform(-120, 120)
    if abs(gz) > 9 or abs(gx) > 200:
        block((gx, 0.01 + i * 0.0009, gz), (random.uniform(6, 14), 0.02, random.uniform(6, 14)),
              random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
road(-200, 16, 160, 16, w=12)
sidewalk(-200, 8.5, 160, 8.5, w=4)

T_BLUE, T_PAINT2, T_DONE = 9.55, 20.45, 22.0          # house turns blue / half repainted / pink again
T_MIX = 19.8                                            # red + white buckets become one pink bucket


def appear(gid, t0, t1=99):
    GROUPS[gid] = {"type": "move", "track": [[0, [0, -400, 0]], [t0 - 0.001, [0, -400, 0]], [t0, [0, 0, 0]],
                                             [t1, [0, 0, 0]], [t1 + 0.001, [0, -400, 0]], [99, [0, -400, 0]]]}


def visible(gid, spans):
    H, S_ = [0, -400, 0], [0, 0, 0]
    tr = [[0, H]]
    for a, b in spans:
        tr += [[a - 0.001, H] if a > 0 else [0, S_], [a, S_], [b, S_], [b + 0.001, H]]
    tr = [tr[0]] + [p for p in tr[1:] if p[0] > 0] + [[99, H]]
    if spans[0][0] == 0:
        tr[0] = [0, S_]
    GROUPS[gid] = {"type": "move", "track": tr}


def shop(x, w, h, wall, roof, label, lc, lbg, z=-16, awning=None):
    block((x, h / 2, z), (w, h, 10), wall, "Brick")
    block((x, h + 0.4, z), (w + 0.8, 0.8, 10.8), roof, "SmoothPlastic")
    for wx in (-w * 0.3, w * 0.3):
        block((x + wx, 4.2, z + 5.05), (3.6, 3.4, 0.15), WHITE, "SmoothPlastic")
        block((x + wx, 4.2, z + 5.12), (3.0, 2.8, 0.12), (150, 200, 235), "Glass")
    block((x, 3.2, z + 5.05), (3.0, 6.4, 0.2), (95, 60, 35), "Wood")
    sign((x, h - 1.7, z + 5.25), (min(w - 2, 12), 2.2, 0.3), label, lc, lbg, yaw=180)
    if awning:
        for i in range(int(w // 1.5)):
            block((x - w / 2 + 0.75 + i * 1.5, 7.6, z + 6.0), (1.5, 0.3, 2.4), awning if i % 2 == 0 else WHITE, "SmoothPlastic", (14, 0, 0))


def fence(x, z, w):
    for i in range(int(w // 2) + 1):
        block((x - w / 2 + i * 2, 0.9, z), (0.3, 1.8, 0.3), WHITE, "Wood")
    block((x, 1.4, z), (w, 0.25, 0.2), WHITE, "Wood")


TRIM, GLASS = (250, 250, 250), (160, 210, 240)


def nice_house(x, wall, roof, z=HZ, w=16, d=14, h=10, shutter=None):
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

# ------------------------------------------------------------------ pink street (every house pink)
for hx in (-52, -26, ROSA, 52):
    nice_house(hx, PINK if hx % 4 else PINK2, ROOF2)
    bush(hx - 6, -4.5, 0.8)
    bush(hx + 6, -4.5, 0.8)
# Leo's house: three versions swapped by visibility
group_parts("leo_pink", nice_house, LEO, PINK, ROOF2)
group_parts("leo_blue", nice_house, LEO, BLUE, BLUE_ROOF)
def half():
    nice_house(LEO, BLUE, BLUE_ROOF)
    block((LEO - 6.0, 4.6, -5.985), (3.6, 7.8, 0.02), PINK, "SmoothPlastic")          # left side already repainted
    block((LEO + 5.5, 1.9, -5.985), (4.4, 2.4, 0.02), PINK, "SmoothPlastic")          # right side: lower part done
    vcyl(LEO + 7.4, 0, -4.4, 1.1, 1.0, PINK, "SmoothPlastic")                          # paint bucket on the grass          # right side: lower half done
group_parts("leo_half", half)
visible("leo_pink", [(0, T_BLUE), (T_DONE, 98)])
visible("leo_blue", [(T_BLUE, T_PAINT2)])
visible("leo_half", [(T_PAINT2, T_DONE)])
for hx in (ROSA,):
    bush(hx - 6, -4.5, 0.8)
    bush(hx + 6, -4.5, 0.8)
sign((-52, 1.4, 6.2), (3.4, 1.3, 0.2), "PINK ONLY", (255, 255, 255), (230, 90, 150), yaw=180)
block((-52, 0.4, 6.35), (0.2, 0.8, 0.2), (120, 80, 50), "Wood")

# ------------------------------------------------------------------ the pink bakery / school / police station
shop(BAKERY, 24, 12, PINK, ROOF, "BAKERY", (255, 255, 255), ROOF, awning=ROOF)
shop(SCHOOL, 28, 14, PINK2, ROOF, "SCHOOL", (255, 255, 255), ROOF)
vcyl(SCHOOL + 11, 0, -8, 11, 0.25, (200, 200, 205), "Metal")
block((SCHOOL + 12.0, 10.0, -8), (2.0, 1.2, 0.05), PINK, "Fabric")                  # pink flag
shop(POLICE, 24, 12, PINK, ROOF, "POLICE", (255, 255, 255), (40, 60, 140))
px, pz = POLICE + 8.0, -3.0                                                          # pink police car
block((px, 1.6, pz), (8.0, 1.8, 3.6), PINK, "SmoothPlastic")
block((px - 0.3, 3.0, pz), (4.4, 1.3, 3.4), (30, 30, 40), "SmoothPlastic")
block((px - 0.3, 3.0, pz + 1.72), (4.0, 1.0, 0.06), (150, 200, 235), "Glass")
for wx in (-2.6, 2.6):
    part("Cylinder", (px + wx, 0.9, pz + 1.7), (0.6, 1.8, 1.8), (30, 30, 30), "SmoothPlastic", (0, 90, 0))
block((px - 0.6, 3.85, pz), (1.1, 0.4, 0.7), (255, 40, 40), "Neon")
block((px + 0.5, 3.85, pz), (1.1, 0.4, 0.7), (60, 110, 255), "Neon")

# ------------------------------------------------------------------ paint store: pink is sold out
shop(STORE, 24, 12, (240, 240, 235), (60, 60, 70), "PAINT", (255, 255, 255), (60, 60, 70), awning=(60, 60, 70))
tx, tz = STORE, -7.5
block((tx, 1.3, tz), (7.0, 0.25, 2.2), (150, 100, 60), "Wood")
for dx in (-3.2, 3.2):
    block((tx + dx, 0.6, tz), (0.25, 1.2, 2.0), (150, 100, 60), "Wood")
for i, c in enumerate([(220, 40, 40), (250, 250, 250), (60, 120, 235), (60, 180, 80), (250, 210, 50)]):
    vcyl(tx - 2.6 + i * 1.3, 1.42, tz, 1.0, 0.9, c, "SmoothPlastic")
sign((tx, 3.2, -8.9), (4.6, 1.4, 0.2), "PINK: SOLD OUT", (255, 255, 255), (220, 40, 60), yaw=180)
block((tx, 1.25, -9.25), (0.2, 2.5, 0.2), (120, 80, 50), "Wood")

# ------------------------------------------------------------------ Rosa mixes red + white into pink
rx, rz = ROSA - 4.6, -1.0
def two():
    vcyl(rx, 0, rz, 1.1, 1.0, (220, 40, 40), "SmoothPlastic")
    vcyl(rx + 1.4, 0, rz, 1.1, 1.0, (250, 250, 250), "SmoothPlastic")
group_parts("two_buckets", two)
appear("two_buckets", 18.0, T_MIX)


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
for hx in (-52, -26, LEO, ROSA, 52):
    flamingo(hx - 8.6, 2.2)
    flamingo(hx - 7.4, 3.6, 30)
    gnome(hx + 8.2, 2.8)
    plain_tree(hx + 9.6, -6.0 if hx != LEO else -7.5, 0.85)
    block((hx, 0.04, 0.6), (2.6, 0.06, 9.0), (215, 210, 200), "Concrete")                       # front path to the door
for hx in (-52, -26, LEO, ROSA, 52):
    fence(hx, 7.0, 14)
for x in range(-190, 151, 24):
    house(x, 44, random.uniform(15, 18), 14, random.uniform(9, 12), random.choice([PINK, PINK2]), ROOF, yaw=180)
for x in (-90, -130, 66, 100, 120):
    plain_tree(x, -8, random.uniform(1.0, 1.3))
for hx in (-52, -26, LEO, ROSA, 52):
    for side in (-1, 1):
        for k in range(4):
            bush(hx + side * 11.5, -10 + k * 2.6, 0.9)                             # hedges between the yards
        for k in range(4):
            ball((hx + side * (5.6 + k * 0.6), 0.35, -5.3 + (k % 2) * 0.4), 0.55, [(255, 90, 90), (255, 220, 70), (250, 250, 250), (140, 120, 255)][k])   # flower bed along the wall
for lx in (-39, -13, 13, 39):
    lamp(lx, -2.5, 8)
for x in range(-190, 151, 30):
    plain_tree(x, -34, random.uniform(1.3, 1.8))
tree_ring(70, 300, 360)
sky_clouds(40)
save(__file__)
