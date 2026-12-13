import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=53)
CAMS = cam_spots(HERE)
ground(keep_r=10)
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


# ------------------------------------------------------------------ pink street (every house pink)
for hx in (-52, -26, ROSA, 52):
    house(hx, HZ, 16, 14, 10, PINK if hx % 4 else PINK2, ROOF)
    bush(hx - 6, -4.5, 0.8)
    bush(hx + 6, -4.5, 0.8)
# Leo's house: three versions swapped by visibility
group_parts("leo_pink", house, LEO, HZ, 16, 14, 10, PINK, ROOF)
group_parts("leo_blue", house, LEO, HZ, 16, 14, 10, BLUE, BLUE_ROOF)
def half():
    house(LEO, HZ, 16, 14, 10, BLUE, BLUE_ROOF)
    block((LEO - 4.0, 3.2, -5.88), (8.0, 6.4, 0.12), PINK, "WoodPlanks")          # left half already repainted
    block((LEO + 4.0, 1.6, -5.88), (8.0, 3.2, 0.12), PINK, "WoodPlanks")          # right side: lower half done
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

for hx in (-52, -26, LEO, ROSA, 52):
    fence(hx, 7.0, 14)
for x in range(-190, 151, 24):
    house(x, 44, random.uniform(15, 18), 14, random.uniform(9, 12), random.choice([PINK, PINK2]), ROOF, yaw=180)
for x in (-90, -130, 66, 100, 120):
    plain_tree(x, -8, random.uniform(1.0, 1.3))
for x in range(-190, 151, 30):
    plain_tree(x, -34, random.uniform(1.3, 1.8))
tree_ring(70, 300, 360)
sky_clouds(40)
save(__file__)
