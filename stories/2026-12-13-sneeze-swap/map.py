import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=33)
CAMS = cam_spots(HERE)
ground(keep_r=10)
road(-120, 16, 320, 16, w=12)                        # one long street in front of (south of) every scene
sidewalk(-120, 8.5, 320, 8.5, w=4)
BRICK, STONE, CREAM = (175, 85, 70), (205, 200, 190), (245, 238, 220)


def backdrop(x, w, h, wall, roof, z=-16, label=None, lc=(60, 60, 70), lbg=(250, 245, 230)):
    """a shop/building front facing +Z behind a scene, with windows and an awning"""
    block((x, h / 2, z), (w, h, 10), wall, "Brick")
    block((x, h + 0.4, z), (w + 0.8, 0.8, 10.8), roof, "SmoothPlastic")
    for wx in (-w * 0.32, w * 0.32):
        block((wx + x, h * 0.5, z + 5.05), (3.6, 3.2, 0.15), WHITE, "SmoothPlastic")
        block((wx + x, h * 0.5, z + 5.12), (3.0, 2.6, 0.12), (150, 200, 235), "Glass")
    block((x, 3.2, z + 5.05), (3.2, 6.4, 0.2), (95, 60, 35), "Wood")
    if label:
        sign((x, h - 1.6, z + 5.2), (min(w - 2, 12), 2.0, 0.3), label, lc, lbg, yaw=180)


# ------------------------------------------------------------------ A: bus stop
backdrop(BUS, 22, 11, (150, 160, 175), (70, 70, 80), label="DINER", lc=(200, 50, 50))
block((BUS + 4.0, 3.6, -3.6), (8.0, 0.3, 3.2), (60, 110, 170), "Metal")                       # shelter roof
for dx in (0.2, 7.8):
    block((BUS + dx, 1.8, -4.9), (0.25, 3.6, 0.25), (70, 70, 75), "Metal")
block((BUS + 4.0, 1.9, -5.0), (7.4, 3.0, 0.1), (180, 210, 230), "Glass")                     # back glass
block((BUS + 4.0, 0.9, -4.3), (5.0, 0.25, 1.0), (150, 100, 60), "Wood")                     # bench
vcyl(BUS - 6.0, 0, -3.0, 7.0, 0.3, (70, 70, 75), "Metal")                                     # bus sign pole
sign((BUS - 6.0, 7.4, -2.68), (2.4, 1.6, 0.2), "BUS", (255, 255, 255), (40, 110, 200), yaw=180)
for fx in (BUS - 11, BUS + 12):
    bush(fx, -4, 1.0)

# ------------------------------------------------------------------ B: town hall stage + podium
block((STAGE, 9, -18), (30, 18, 10), CREAM, "SmoothPlastic")                                   # town hall
for cx in range(-12, 13, 6):
    vcyl(STAGE + cx, 0, -12.5, 14, 1.4, WHITE, "SmoothPlastic")
block((STAGE, 14.6, -12.4), (30, 1.2, 2.0), CREAM, "SmoothPlastic")
sign((STAGE, 16.6, -12.9), (12, 2.0, 0.3), "TOWN HALL", (40, 40, 60), (250, 245, 230), yaw=180)
block((STAGE, STAGE_Y / 2, -3.5), (16, STAGE_Y, 7), (150, 40, 50), "SmoothPlastic")             # stage
block((STAGE, STAGE_Y - 0.05, -0.05), (16, 0.12, 0.2), (240, 200, 70), "Metal")
block((STAGE, STAGE_Y + 1.6, -2.4), (1.8, 3.2, 1.2), (110, 70, 40), "Wood")                     # podium
block((STAGE, STAGE_Y + 3.25, -2.3), (2.2, 0.2, 1.5), (90, 55, 30), "Wood", (-12, 0, 0))
part("Cylinder", (STAGE, STAGE_Y + 2.1, -1.78), (0.1, 1.0, 1.0), (240, 200, 70), "Metal", (0, 90, 0))   # town seal
block((STAGE + 0.3, STAGE_Y + 3.7, -2.0), (0.12, 0.9, 0.12), (40, 40, 45), "Metal", (20, 0, 0))     # microphone
ball((STAGE + 0.3, STAGE_Y + 4.2, -1.85), 0.3, (40, 40, 45), "Metal")
for fx in (-7.2, 7.2):                                                                           # flags
    vcyl(STAGE + fx, STAGE_Y, -6.2, 8, 0.2, (200, 200, 205), "Metal")
    block((STAGE + fx + 1.2, STAGE_Y + 7.0, -6.2), (2.2, 1.4, 0.1), (60, 90, 170), "Fabric")

# ------------------------------------------------------------------ C: wedding arch + fire truck
for dx in (-3.6, 3.6):
    block((WEDDING + dx, 3.5, -2.5), (0.5, 7, 0.5), WHITE, "Wood")
block((WEDDING, 7.1, -2.5), (8.0, 0.5, 0.8), WHITE, "Wood")
for i in range(16):
    a = math.pi * i / 15
    ball((WEDDING - 3.8 * math.cos(a), 6.2 + 1.6 * math.sin(a), -2.5), 0.8,
         [(255, 255, 255), (255, 180, 200), (255, 120, 150)][i % 3])
for i in range(5):
    block((WEDDING, 0.12, 1.5 + i * 2.0), (2.4, 0.05, 2.0), (230, 50, 70) if i % 2 == 0 else (215, 45, 65), "Fabric")   # red carpet
for dx in (-6, 6):
    for dz in (0, 3):
        block((WEDDING + dx, 0.8, dz), (2.6, 0.25, 1.0), WHITE, "SmoothPlastic")                # guest chairs
        block((WEDDING + dx, 1.5, dz + 0.45), (2.6, 1.2, 0.15), WHITE, "SmoothPlastic")
tx = WEDDING + 2.0                                                                               # fire truck behind the arch
block((tx, 3.0, -13), (18, 4.4, 5.2), (210, 30, 35), "SmoothPlastic")
block((tx + 7.2, 4.6, -13), (3.8, 2.8, 5.4), (210, 30, 35), "SmoothPlastic")
block((tx + 7.2, 4.9, -10.25), (3.2, 1.6, 0.1), (150, 200, 235), "Glass")
block((tx - 1.0, 5.5, -13), (14, 0.5, 1.6), (200, 200, 205), "Metal")                           # ladder on top
for i in range(8):
    block((tx - 7.5 + i * 1.9, 5.8, -13), (0.2, 0.2, 1.6), (200, 200, 205), "Metal")
block((tx, 2.3, -10.38), (17, 0.3, 0.1), (250, 220, 60), "Neon")                                  # stripe
for wx in (-5.5, 5.5):
    part("Cylinder", (tx + wx, 1.1, -10.3), (0.8, 2.2, 2.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0))
block((tx + 7.2, 6.3, -13), (1.8, 0.4, 1.0), (60, 120, 255), "Neon")
backdrop(WEDDING - 4, 26, 12, (225, 220, 235), (150, 110, 170), z=-26, label="CHAPEL", lc=(150, 90, 160))

# ------------------------------------------------------------------ D: skate park
for i in range(6):                                                                               # quarter-pipe (stepped curve)
    a = math.radians(i * 15)
    block((SKATE + 1.0, 0.4 + i * 0.75, -6.0 - i * 0.55), (16, 0.6, 1.4), (170, 175, 185), "Concrete", (-i * 15, 0, 0))
block((SKATE + 1.0, 2.2, -9.4), (16, 4.4, 1.0), (150, 155, 165), "Concrete")
block((SKATE + 1.0, 4.5, -9.4), (16.2, 0.25, 0.3), (230, 230, 235), "Metal")
block((SKATE - 9.5, 0.6, -2), (5, 1.2, 3), (150, 155, 165), "Concrete")
backdrop(SKATE, 24, 10, (90, 90, 100), (230, 70, 60), z=-20, label="SKATE PARK", lc=(255, 255, 255), lbg=(230, 70, 60))
for gx in (-8, -3, 3, 8):                                                                        # graffiti blocks on the wall
    block((SKATE + gx, 3.0, -14.9), (3.2, 1.6, 0.1), random.choice([(250, 120, 40), (90, 200, 240), (240, 90, 200), (250, 220, 60)]), "SmoothPlastic")
# the skateboard lies on the ground next to the skater
block((SKATE + 4.8, 0.45, 0.6), (3.2, 0.15, 1.0), (240, 90, 40), "Wood")
for wx in (-1.0, 1.0):
    for wz in (-0.35, 0.35):
        part("Cylinder", (SKATE + 4.8 + wx, 0.22, 0.6 + wz), (0.25, 0.4, 0.4), (250, 250, 250), "SmoothPlastic", (0, 0, 0))

# ------------------------------------------------------------------ E: space museum rocket
backdrop(SPACE, 28, 13, (60, 70, 110), (30, 35, 60), z=-22, label="SPACE MUSEUM", lc=(255, 255, 255), lbg=(30, 40, 90))
rx, rz = SPACE + 8.0, -9.0
vcyl(rx, 0, rz, 18, 3.6, (245, 245, 250), "SmoothPlastic")
for i in range(4):
    vcyl(rx, 18 + i * 1.2, rz, 1.2, 3.2 - i * 0.8, (220, 50, 50), "SmoothPlastic")
vcyl(rx, 10, rz, 1.0, 3.7, (220, 50, 50), "SmoothPlastic")
part("Cylinder", (rx, 13.5, rz + 1.6), (0.3, 1.4, 1.4), (150, 200, 235), "Glass", (0, 90, 0))
for a in (0, 120, 240):
    block((rx + 2.2 * math.sin(math.radians(a)), 2.0, rz + 2.2 * math.cos(math.radians(a))), (0.4, 4, 2.2), (220, 50, 50),
          "SmoothPlastic", (0, a, 0))
for sx in (-6, -2):                                                                              # little planets on posts
    vcyl(SPACE + sx, 0, -6.5, 3.0, 0.25, (60, 60, 65), "Metal")
    ball((SPACE + sx, 3.8, -6.5), 1.8, (240, 170, 60) if sx < -4 else (90, 160, 240), "SmoothPlastic")

# ------------------------------------------------------------------ F: concert stage
block((CONCERT, 0.75, -5.0), (18, 1.5, 8), (40, 40, 50), "SmoothPlastic")
block((CONCERT, 7.0, -9.2), (18, 12, 0.5), (60, 30, 90), "Fabric")                              # back curtain
for i in range(9):
    ball((CONCERT - 8 + i * 2, 12.6, -8.6), 0.6, (255, 230, 120), "Neon")
for sx in (-8.5, 8.5):
    block((CONCERT + sx, 7.0, -5.0), (0.5, 12, 0.5), (90, 90, 95), "Metal")
    block((CONCERT + sx, 2.6, -2.2), (1.6, 2.2, 1.4), (25, 25, 30), "SmoothPlastic")               # speakers
    part("Cylinder", (CONCERT + sx, 2.6, -1.48), (0.1, 1.1, 1.1), (80, 80, 85), "Metal", (0, 90, 0))
block((CONCERT, 13.2, -5.0), (17.5, 0.5, 0.5), (90, 90, 95), "Metal")
for sx in (-5, 0, 5):
    block((CONCERT + sx, 12.6, -4.6), (0.9, 0.9, 1.2), [(255, 80, 160), (80, 200, 255), (255, 220, 80)][int(sx / 5) + 1], "Neon", (-30, 0, 0))
sign((CONCERT, 10.4, -8.85), (8, 1.8, 0.3), "LIVE TONIGHT", (255, 230, 120), (60, 30, 90), yaw=180)

# ------------------------------------------------------------------ G: school, flower beds and pollen
block((SCHOOL, 8, -20), (36, 16, 12), BRICK, "Brick")
block((SCHOOL, 16.4, -20), (37, 0.8, 12.8), (240, 235, 225), "SmoothPlastic")
for wx in (-13, -7, 7, 13):
    for wy in (4.5, 11):
        block((SCHOOL + wx, wy, -13.95), (3.6, 3.0, 0.15), WHITE, "SmoothPlastic")
        block((SCHOOL + wx, wy, -13.88), (3.0, 2.4, 0.12), (150, 200, 235), "Glass")
block((SCHOOL, 3.6, -13.9), (5, 7.2, 0.2), (60, 90, 150), "Wood")
sign((SCHOOL, 13.4, -13.7), (12, 2.4, 0.3), "SCHOOL", (255, 255, 255), (40, 90, 170), yaw=180)
vcyl(SCHOOL + 14, 0, -8, 14, 0.3, (200, 200, 205), "Metal")                                      # flag pole
block((SCHOOL + 15.3, 12.8, -8), (2.4, 1.6, 0.1), (60, 90, 170), "Fabric")
for bx in (-10, 10):                                                                              # flower beds either side of the path
    block((SCHOOL + bx, 0.3, -4.5), (12, 0.6, 4.4), (110, 75, 50), "Wood")
    block((SCHOOL + bx, 0.62, -4.5), (11.4, 0.1, 3.8), (90, 60, 40), "Grass")
    for i in range(18):
        fx, fz = SCHOOL + bx + random.uniform(-5.2, 5.2), -4.5 + random.uniform(-1.6, 1.6)
        vcyl(fx, 0.6, fz, 0.9, 0.15, (70, 150, 60), "Grass")
        ball((fx, 1.6, fz), 0.75, random.choice([(255, 220, 60), (255, 120, 160), (255, 255, 255), (250, 150, 40)]))
POLLEN = []
for i in range(90):                                                                               # pollen in the air
    px, py, pz = SCHOOL + random.uniform(-15, 15), random.uniform(1.5, 8.5), random.uniform(-7, 4)
    ball((px, py, pz), random.uniform(0.12, 0.28), (255, 230, 90), "Neon")
for fx in (SCHOOL - 18, SCHOOL + 18):
    bush(fx, -6, 1.2)

# ------------------------------------------------------------------ town around the row
keep = [(x, -8, 22) for x in (BUS, STAGE, WEDDING, SKATE, SPACE, CONCERT, SCHOOL)]
for x in range(-150, 351, 22):
    house(x, 44, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=180)
    if all(abs(x - k[0]) > 26 for k in keep):
        house(x, -24, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=0)
for x in range(-150, 351, 25):                                                                    # trees between the backdrops
    if all(abs(x - k[0]) > 18 for k in keep):
        plain_tree(x + random.uniform(-3, 3), -8 + random.uniform(-2, 2), random.uniform(1.0, 1.3))
for x in range(-140, 341, 50):
    plain_tree(x, -45, random.uniform(1.4, 1.9))
tree_ring(70, 330, 380)
sky_clouds(40)
save(__file__)
