import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=21)
CAMS = cam_spots(HERE)
ground(keep_r=40)

STONE = (205, 200, 190)
BRICK = (175, 85, 70)
GOLD_ = (240, 190, 40)

# ------------------------------------------------------------------ plaza
part("Cylinder", (0, 0.08, 0), (0.16, PLAZA_R * 2, PLAZA_R * 2), (215, 210, 200), "Concrete", (0, 0, 90))
part("Cylinder", (0, 0.1, 0), (0.16, PLAZA_R * 1.2, PLAZA_R * 1.2), (190, 185, 175), "Concrete", (0, 0, 90))
road(-200, 34, 200, 34, w=12)                     # street along the south of the plaza
road(-200, -42, 200, -42, w=12)
for a in range(0, 360, 45):                       # lamps around the plaza edge (not on the camera side)
    if 20 < a < 160:          # none on the camera (south) side
        continue
    lx, lz = (PLAZA_R - 1.5) * math.cos(math.radians(a)), (PLAZA_R - 1.5) * math.sin(math.radians(a))
    if abs(lx) < 6 and lz > 0:
        continue
    lamp(lx, lz)
for bx in (-9, 9):                                # benches facing the tower
    block((bx, 0.9, -1.0), (5, 0.3, 1.4), (150, 100, 60), "Wood")
    block((bx, 1.6, -1.6), (5, 1.2, 0.25), (150, 100, 60), "Wood")
    for dx in (-2, 2):
        block((bx + dx, 0.45, -1.0), (0.3, 0.9, 1.2), (60, 60, 65), "Metal")
for fx, fz in ((-16, -6), (16, -6), (-19, 2), (19, 2)):
    bush(fx, fz, 1.1)
    flowers(fx, fz + 2.5, 5)

# ------------------------------------------------------------------ clock tower
tx, tz = TOWER
hw = TOWER_W / 2
block((tx, TOWER_H / 2, tz), (TOWER_W, TOWER_H, TOWER_W), BRICK, "Brick")
for y in (8, 16, 24):                                              # white bands
    block((tx, y, tz), (TOWER_W + 0.3, 0.6, TOWER_W + 0.3), (240, 235, 225), "SmoothPlastic")
block((tx, 3.4, tz + hw + 0.05), (3.4, 6.8, 0.2), (95, 60, 35), "Wood")                   # door
block((tx, 7.1, tz + hw + 0.05), (4.0, 0.6, 0.3), (240, 235, 225), "SmoothPlastic")
# clock face on the south side
part("Cylinder", (tx, 20.0, tz + hw + 0.1), (0.3, 6.2, 6.2), (250, 248, 240), "SmoothPlastic", (0, 90, 0))
part("Cylinder", (tx, 20.0, tz + hw + 0.2), (0.12, 6.6, 6.6), GOLD_, "Metal", (0, 90, 0))
part("Cylinder", (tx, 20.0, tz + hw + 0.25), (0.1, 5.8, 5.8), (250, 248, 240), "SmoothPlastic", (0, 90, 0))
block((tx, 21.2, tz + hw + 0.35), (0.3, 2.4, 0.1), (20, 20, 25), "SmoothPlastic")          # hands at 12:00 (noon)
block((tx, 21.7, tz + hw + 0.38), (0.22, 3.4, 0.1), (20, 20, 25), "SmoothPlastic")
for i in range(12):
    a = math.radians(i * 30)
    block((tx + 2.5 * math.sin(a), 20.0 + 2.5 * math.cos(a), tz + hw + 0.33), (0.25, 0.5, 0.1), (20, 20, 25), "SmoothPlastic", (0, 0, -i * 30))
# belfry: floor, four corner pillars, roof
block((tx, TOWER_H + 0.25, tz), (TOWER_W + 0.6, 0.5, TOWER_W + 0.6), (240, 235, 225), "SmoothPlastic")
for sx in (-1, 1):
    for sz in (-1, 1):
        block((tx + sx * (hw - 0.6), TOWER_H + 4.0, tz + sz * (hw - 0.6)), (1.2, 7.5, 1.2), BRICK, "Brick")
block((tx, TOWER_H + 8.0, tz), (TOWER_W + 1.0, 0.8, TOWER_W + 1.0), (240, 235, 225), "SmoothPlastic")
for i in range(5):                                                   # stepped pyramid roof
    s = TOWER_W + 0.6 - i * 1.7
    block((tx, TOWER_H + 8.8 + i * 1.0, tz), (s, 1.0, s), (60, 90, 150), "SmoothPlastic")
block((tx, TOWER_H + 14.6, tz), (0.3, 2.4, 0.3), GOLD_, "Metal")
# the bell (a group, so it can ring and then vanish when Ava takes it)
def bell_parts():
    bx, by, bz = BELL
    block((bx, by + 2.6, bz), (0.5, 1.6, 0.5), (60, 60, 65), "Metal")
    ball((bx, by + 1.0, bz), 2.6, GOLD_, "Metal")
    part("Cylinder", (bx, by, bz), (1.8, 3.4, 3.4), GOLD_, "Metal", (0, 0, 90))
    part("Cylinder", (bx, by - 0.95, bz), (0.3, 3.8, 3.8), (225, 170, 30), "Metal", (0, 0, 90))
    ball((bx, by - 1.3, bz), 0.6, (120, 90, 30), "Metal")
group_parts("bell", bell_parts)
GROUPS["bell"] = {"type": "move", "track": [[0, [0, 0, 0]], [17.5, [0, 0, 0]], [17.52, [0, -400, 0]], [99, [0, -400, 0]]],
                  "jitter": [0.75, 2.6, 0.35]}
block((tx, BELL[1] + 3.6, tz), (TOWER_W - 1.2, 0.5, 0.6), (120, 80, 50), "Wood")              # beam
# ladder up the east face (rails stand 0.25 off the wall)
for dz in (-1.85, 1.85):      # wide enough for a climber's arms (R6 arms reach 2 studs x scale)
    block((LADDER_X + 0.3, TOWER_H / 2 + 0.3, tz + dz), (0.25, TOWER_H + 0.6, 0.25), (120, 80, 50), "Wood")
for i in range(int(TOWER_H / 1.1)):
    block((LADDER_X + 0.3, 0.8 + i * 1.1, tz), (0.18, 0.18, 3.7), (150, 105, 65), "Wood")
# DAY 21 chalk board leaning on the tower (shown at the end)
group_parts("day21", sign, (tx - 2.9, 3.2, tz + hw + 0.14), (2.2, 1.7, 0.25), "DAY 21", (245, 245, 245), (40, 60, 50), yaw=180)
GROUPS["day21"] = {"type": "move", "track": [[0, [0, -400, 0]], [27.19, [0, -400, 0]], [27.2, [0, 0, 0]], [99, [0, 0, 0]]]}  # appears at "It has been"

# ------------------------------------------------------------------ the puddle the kid jumps over
part("Cylinder", (PUDDLE[0], 0.17, PUDDLE[1]), (0.04, 3.2, 2.4), (90, 150, 220), "Glass", (0, 0, 90))

# ------------------------------------------------------------------ Mr. Tom's bike, tipping over (leans 35 degrees)
bx, bz = BIKE
def bike_parts():
    out = []
    for wx in (-1.6, 1.6):
        out.append(("Cylinder", (wx, 1.1, 0), (0.3, 2.2, 2.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)))
        out.append(("Cylinder", (wx, 1.1, 0), (0.34, 0.7, 0.7), (200, 200, 205), "Metal", (0, 90, 0)))
    out.append(("Block", (0, 1.7, 0), (3.0, 0.25, 0.25), (40, 120, 220), "Metal", (0, 0, -12)))
    out.append(("Block", (-0.6, 2.0, 0), (0.25, 1.6, 0.25), (40, 120, 220), "Metal", (0, 0, 15)))
    out.append(("Block", (1.3, 2.1, 0), (0.25, 1.9, 0.25), (40, 120, 220), "Metal", (0, 0, -15)))
    out.append(("Block", (-0.8, 2.85, 0), (1.0, 0.25, 0.6), (30, 30, 30), "SmoothPlastic", (0, 0, 0)))
    out.append(("Block", (1.55, 3.05, 0), (0.2, 0.2, 1.6), (180, 180, 185), "Metal", (0, 0, 0)))
    return out
# lean: rotate about the X axis (the bike runs along X) and lift so the low wheel edge stays on the ground
for (s, p, z, c, m, r) in bike_parts():
    a = math.radians(-35)
    y, zz = p[1] * math.cos(a) - p[2] * math.sin(a), p[1] * math.sin(a) + p[2] * math.cos(a)
    part(s, (bx + p[0], y + 0.15, bz + zz), z, c, m, (r[0] - 35, r[1], r[2]))

# ------------------------------------------------------------------ ice cream stand (counter faces +Z, people stand south of it)
sx, sz = STAND
block((sx, 1.8, sz - 1.0), (7, 3.6, 2.4), (250, 250, 250), "SmoothPlastic")
block((sx, 3.7, sz - 0.2), (7.4, 0.25, 3.6), (250, 150, 190), "SmoothPlastic")
for dx in (-3.3, 3.3):
    block((sx + dx, 5.4, sz - 1.8), (0.3, 3.4, 0.3), (250, 250, 250), "SmoothPlastic")
for i in range(6):                                                   # striped awning
    block((sx - 3.125 + i * 1.25, 7.2, sz - 0.6), (1.25, 0.3, 3.6), (250, 120, 170) if i % 2 == 0 else (255, 255, 255),
          "SmoothPlastic", (12, 0, 0))
sign((sx, 8.6, sz - 1.6), (6.0, 1.4, 0.25), "ICE CREAM", (230, 70, 130), (255, 250, 240), yaw=180)
for i, c in enumerate([(255, 200, 220), (250, 240, 200), (140, 90, 60), (170, 230, 190)]):    # tubs on the counter
    part("Cylinder", (sx - 2.4 + i * 1.6, 3.95, sz - 0.6), (0.5, 1.0, 1.0), c, "SmoothPlastic", (0, 0, 90))

# ------------------------------------------------------------------ race track east of the plaza
block(((FINISH_X + 10) / 2 + 5, 0.07, TRACK_Z), (FINISH_X + 10, 0.12, 14), (190, 80, 60), "SmoothPlastic")
for lz in (-4.5, -1.5, 1.5, 4.5):
    block(((FINISH_X + 10) / 2 + 5, 0.14, TRACK_Z + lz), (FINISH_X + 10, 0.03, 0.2), (250, 250, 250), "SmoothPlastic")
block((FINISH_X, 0.15, TRACK_Z), (1.0, 0.04, 14), (250, 250, 250), "SmoothPlastic")
for dz in (-7.6, 7.6):
    block((FINISH_X, 3.5, TRACK_Z + dz), (0.4, 7, 0.4), (250, 250, 250), "Metal")
block((FINISH_X, 7.2, TRACK_Z), (0.4, 1.6, 15.6), (220, 40, 50), "SmoothPlastic")
for dx in range(18, int(FINISH_X) - 4, 8):                             # little stands for the crowd
    block((dx, 0.6, TRACK_Z - 9.5), (6, 1.2, 2.5), (90, 120, 170), "SmoothPlastic")

# ------------------------------------------------------------------ houses around the square
keep = [(0, 0, PLAZA_R + 6), (FINISH_X / 2 + 10, TRACK_Z, 42), (tx, tz, 12)]
for x in range(-120, 121, 24):
    if abs(x) > 30:
        house(x, -60, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=0)
    if x < 20 or x > 100:
        house(x, 62, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=180)
for x, z, yaw in ((-42, -18, 90), (-42, 8, 90), (42, -18, -90), (44, 14, -90)):
    house(x, z, 16, 14, 11, yaw=yaw)
scatter(50, 70, 200, 4, lambda x, z: plain_tree(x, z, random.uniform(0.9, 1.5)),
        keep=keep + [(x, -60, 12) for x in range(-130, 131, 12)] + [(x, 62, 12) for x in range(-130, 131, 12)], cams=CAMS)
for x, z in ((-30, -30), (30, -30), (-32, 26), (-60, 26), (90, 26)):
    plain_tree(x, z, 1.0)
tree_ring()
sky_clouds(40)
save(__file__)
