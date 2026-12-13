import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from world import *

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=47)
CAMS = cam_spots(HERE)
ground(keep_r=10)
road(-120, 16, 200, 16, w=12)
sidewalk(-120, 8.5, 200, 8.5, w=4)
block((40, 0.08, -2), (320, 0.12, 18), (215, 210, 200), "Concrete")          # paved plaza in front of the shops


def toggle(gid, t0, t1, step, phase):
    """a move-group track that blinks (shown/hidden every `step` s) between t0 and t1; hidden otherwise"""
    H, S_ = [0, -400, 0], [0, 0, 0]
    tr, t, on = [[0, H]], t0, phase
    while t < t1:
        tr += [[round(t, 3), S_ if on else H], [round(t + step - 0.002, 3), S_ if on else H]]
        t += step
        on = not on
    tr += [[round(t, 3), H], [99, H]]
    GROUPS[gid] = {"type": "move", "track": tr}


def appear(gid, t0, t1=99):
    GROUPS[gid] = {"type": "move", "track": [[0, [0, -400, 0]], [t0 - 0.001, [0, -400, 0]], [t0, [0, 0, 0]],
                                             [t1, [0, 0, 0]], [t1 + 0.001, [0, -400, 0]], [99, [0, -400, 0]]]}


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


def no_gary(gid, x, y, z, t0):
    group_parts(gid, sign, (x, y, z), (3.6, 1.6, 0.2), "NO GARY", (255, 255, 255), (210, 30, 40), yaw=180)
    appear(gid, t0)

T_BANNED = 15.03

# ------------------------------------------------------------------ pizza shop + walk-up counter
shop(PIZZA, 22, 12, (240, 225, 200), (200, 50, 40), "PIZZA", (255, 255, 255), (200, 50, 40), awning=(200, 50, 40))
cx = (COUNTER_X0 + COUNTER_X1) / 2
block((cx, 1.6, COUNTER_Z), (COUNTER_X1 - COUNTER_X0, 3.2, 1.5), (200, 50, 40), "SmoothPlastic")          # counter
block((cx, 3.3, COUNTER_Z), (COUNTER_X1 - COUNTER_X0 + 0.4, 0.2, 1.9), (245, 240, 230), "Marble")
block((cx - 1.6, 3.9, COUNTER_Z - 0.2), (1.2, 1.0, 0.9), (60, 60, 65), "Metal")                           # register
block((cx - 1.6, 4.3, COUNTER_Z + 0.15), (0.9, 0.5, 0.1), (120, 220, 120), "Neon")
for i in range(3):                                                                                      # pizza boxes
    block((cx + 1.2, 3.5 + i * 0.25, COUNTER_Z), (1.4, 0.22, 1.4), (240, 225, 200), "SmoothPlastic")
sign((PIZZA, 9.0, -10.7), (9.0, 1.6, 0.25), "PAY WITH JOKES ONLY", (40, 40, 50), (255, 230, 90), yaw=180)
no_gary("ng_pizza", PIZZA + 3.4, 6.4, -10.75, T_BANNED)
for fx in (-9.5, 9.5):
    vcyl(PIZZA + fx, 0, -9.5, 1.2, 1.6, (150, 100, 60), "Wood")
    bush(PIZZA + fx, -9.5, 0.7)
# neighbours (also banned)
shop(PIZZA - 20, 14, 10, (170, 200, 230), (60, 90, 150), "TOYS", (255, 255, 255), (60, 90, 150))
shop(PIZZA + 20, 14, 10, (230, 190, 210), (150, 70, 110), "SHOES", (255, 255, 255), (150, 70, 110))
no_gary("ng_toys", PIZZA - 20, 6.6, -10.75, T_BANNED)
no_gary("ng_shoes", PIZZA + 20, 6.6, -10.75, T_BANNED)
# chalkboard for the punchline
def board():
    sign((PIZZA + 7.0, 2.2, -2.2), (2.6, 1.8, 0.25), "GARY'S FALLS: 365", (250, 250, 250), (40, 60, 50), yaw=180)
    block((PIZZA + 7.0, 0.65, -2.35), (0.2, 1.3, 0.2), (120, 80, 50), "Wood")
group_parts("board", board)
appear("board", 27.3)

# ------------------------------------------------------------------ police car (lights blink while the sirens go off)
px, pz = PIZZA + 12.0, 5.0
block((px, 1.6, pz), (8.0, 1.8, 3.6), (250, 250, 250), "SmoothPlastic")
block((px - 0.3, 3.0, pz), (4.4, 1.3, 3.4), (30, 30, 40), "SmoothPlastic")
block((px - 0.3, 3.0, pz + 1.72), (4.0, 1.0, 0.06), (150, 200, 235), "Glass")
block((px, 1.6, pz + 1.82), (7.0, 0.5, 0.05), (30, 40, 120), "SmoothPlastic")
for wx in (-2.6, 2.6):
    part("Cylinder", (px + wx, 0.9, pz + 1.7), (0.6, 1.8, 1.8), (30, 30, 30), "SmoothPlastic", (0, 90, 0))
block((px - 0.3, 3.75, pz), (2.4, 0.2, 0.8), (40, 40, 45), "Metal")
block((px - 0.9, 3.95, pz), (1.1, 0.35, 0.7), (110, 30, 30), "SmoothPlastic")
block((px + 0.3, 3.95, pz), (1.1, 0.35, 0.7), (30, 40, 110), "SmoothPlastic")
group_parts("lightR", block, (px - 0.9, 3.97, pz), (1.15, 0.4, 0.75), (255, 40, 40), "Neon")
group_parts("lightB", block, (px + 0.3, 3.97, pz), (1.15, 0.4, 0.75), (60, 110, 255), "Neon")
toggle("lightR", 14.0, 15.1, 0.15, True)
toggle("lightB", 14.0, 15.1, 0.15, False)

# ------------------------------------------------------------------ car lot
shop(CARS, 24, 11, (235, 235, 240), (40, 120, 200), "CAR LOT", (255, 255, 255), (40, 120, 200))
cx, cz = CARS + 1.0, -4.2
block((cx, 1.5, cz), (9.5, 1.6, 4.0), (220, 30, 40), "SmoothPlastic")
block((cx - 0.5, 2.9, cz), (5.0, 1.4, 3.6), (220, 30, 40), "SmoothPlastic")
block((cx - 0.5, 2.9, cz + 1.82), (4.4, 1.0, 0.06), (150, 200, 235), "Glass")
for wx in (-3.0, 3.0):
    part("Cylinder", (cx + wx, 0.9, cz + 1.9), (0.6, 1.8, 1.8), (30, 30, 30), "SmoothPlastic", (0, 90, 0))
    part("Cylinder", (cx + wx, 0.9, cz + 2.0), (0.62, 0.9, 0.9), (210, 210, 215), "Metal", (0, 90, 0))
part("Cylinder", (cx, 3.75, cz), (0.1, 4.0, 4.0), (250, 200, 60), "Fabric", (0, 0, 90))                    # bow on top
ball((cx, 4.1, cz), 1.0, (250, 200, 60))
sign((cx + 4.8, 3.6, cz + 2.05), (1.8, 0.9, 0.15), "SOLD", (255, 255, 255), (40, 150, 70), yaw=180)
for fx in (-11, -6, 8, 12):                                                                              # flag poles
    vcyl(CARS + fx, 0, -8, 7, 0.2, (200, 200, 205), "Metal")
    block((CARS + fx + 0.7, 6.4, -8), (1.2, 0.9, 0.05), random.choice([(240, 70, 60), (60, 140, 240), (250, 210, 60)]), "Fabric")

# ------------------------------------------------------------------ bakery + giant cake
shop(BAKERY, 24, 12, (250, 225, 235), (230, 120, 160), "BAKERY", (255, 255, 255), (230, 120, 160), awning=(230, 120, 160))
tx, tz = TABLE
block((tx, 1.2, tz), (3.4, 0.2, 2.4), WHITE, "SmoothPlastic")
block((tx, 1.25, tz), (3.6, 0.12, 2.6), (255, 170, 190), "Fabric")
for dx in (-1.4, 1.4):
    for dz in (-0.9, 0.9):
        block((tx + dx, 0.55, tz + dz), (0.2, 1.1, 0.2), (150, 100, 60), "Wood")
def cake():
    vcyl(tx, 1.3, tz, 1.0, 2.4, (255, 245, 235), "SmoothPlastic")
    vcyl(tx, 2.3, tz, 0.9, 1.8, (255, 190, 210), "SmoothPlastic")
    vcyl(tx, 3.2, tz, 0.8, 1.2, (255, 245, 235), "SmoothPlastic")
    ball((tx, 4.15, tz), 0.4, (220, 30, 50))
    for i in range(8):
        a = 2 * math.pi * i / 8
        ball((tx + 1.15 * math.cos(a), 2.3, tz + 1.15 * math.sin(a)), 0.32, (255, 120, 160))
group_parts("cake", cake)
GROUPS["cake"] = {"type": "move", "track": [[0, [0, 0, 0]], [22.05, [0, 0, 0]], [22.051, [0, -400, 0]], [99, [0, -400, 0]]]}
def smashed():
    block((tx, 1.45, tz), (2.8, 0.3, 2.0), (255, 245, 235), "SmoothPlastic")
    for i in range(10):
        ball((tx + random.uniform(-1.6, 1.6), 1.45, tz + random.uniform(-1.1, 1.1)), random.uniform(0.3, 0.6),
             random.choice([(255, 190, 210), (255, 245, 235)]))
    ball((tx + 0.6, 1.6, tz + 0.4), 0.4, (220, 30, 50))
group_parts("smash", smashed)
appear("smash", 22.052)
no_gary("ng_bakery", BAKERY + 3.4, 6.4, -10.75, T_BANNED)
# banana peels (on the ground at the bakery, later at the pizza counter)
def peel(x, z):
    block((x, 0.25, z), (0.5, 0.2, 0.5), (240, 210, 50), "SmoothPlastic")
    for a in (0, 120, 240):
        block((x + 0.45 * math.sin(math.radians(a)), 0.2, z + 0.45 * math.cos(math.radians(a))), (0.3, 0.12, 0.8), (250, 220, 60),
              "SmoothPlastic", (0, a, 0))
group_parts("peel1", peel, BAKERY - 3.0, -1.0)
appear("peel1", 20.0, 22.05)
group_parts("peel2", peel, PIZZA + 3.6, -0.6)
appear("peel2", 25.7)

# ------------------------------------------------------------------ town around
for x in range(-100, 181, 22):
    house(x, 44, random.uniform(15, 18), 14, random.uniform(9, 12), yaw=180)
for x in (-55, -40, 35, 90, 150, 170):
    plain_tree(x, -8, random.uniform(1.0, 1.3))
for x in range(-110, 191, 30):
    plain_tree(x, -34, random.uniform(1.3, 1.8))
tree_ring(70, 300, 360)
sky_clouds(40)
save(__file__)
