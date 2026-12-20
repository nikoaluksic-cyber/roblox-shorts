import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2012)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_INSIDE, T_UNTIL, T_MY, T_GMA, T_AND, T_BLINKS, T_ME, T_ZAP, T_I, T_NAH, T_SO, T_RUBBED, T_STATIC, T_ZAP2, T_ONE, T_IFLEW, T_HUGE, T_THEN, T_FROM = \
    w(12), w(14), w(18), w(37), w(53), w(74), w(75), w(93), w(94), w(125), w(142), w(152), w(161), w(162), w(163), w(165), w(169), w(171), w(178)
WHITE, BLACK = (250, 250, 250), (20, 20, 25)
X0, Y0, Z0 = PW


def phone_prop(x, y, z, s=1.0, screen=(25, 30, 45), yaw=0):
    """an upright phone facing +Z"""
    block((x, y + 1.1 * s, z), (1.2 * s, 2.2 * s, 0.14 * s), BLACK)
    block((x, y + 1.12 * s, z + 0.075 * s), (1.04 * s, 1.9 * s, 0.02 * s), screen, "Neon" if screen != (25, 30, 45) else "SmoothPlastic")


# ================================================================== the mall (origin)
block((0, 0.05, 0), (64, 0.1, 44), (235, 232, 225), "Marble")
for k in range(-7, 8):
    block((k * 4.0, 0.105 + 0.001 * (k + 8), 0), (0.08, 0.01, 44), (205, 200, 195))
block((-26.6, 8, -16.2), (11.2, 16, 0.4), (245, 240, 230))        # back wall (store fronts), gap for the pet store
block((12.6, 8, -16.2), (39.2, 16, 0.4), (245, 240, 230))
block((PET_X, 12.3, -16.2), (14.4, 7.4, 0.4), (245, 240, 230))
block((-32.2, 8, 0), (0.4, 16, 44), (240, 235, 225))
block((32.2, 8, 0), (0.4, 16, 44), (240, 235, 225))
block((0, 16.1, 0), (64.8, 0.3, 44.8), (250, 250, 250))
for k in range(-2, 3):
    block((k * 12.0, 15.9, 0), (6, 0.1, 30), (180, 220, 255), "Neon")   # skylights
# store fronts on the back wall (signs at y 10)
for sx, name, col in ((0.0, "SHOES", (60, 120, 220)), (24.0, "FOOD COURT", (230, 120, 40)), (-26.0, "TOYS", (220, 60, 140))):
    block((sx, 4.0, -15.9), (8.0, 7.6, 0.1), (200, 225, 240), "Glass")
    sign((sx, 10.2, -15.85), (8.4, 1.8, 0.2), name, WHITE, col, yaw=180)
# bench + planters in the middle
def bench(x, z):
    block((x, 1.3, z), (5.0, 0.3, 1.6), (150, 100, 60), "Wood")
    for lx in (-2.1, 2.1):
        block((x + lx, 0.65, z), (0.3, 1.2, 1.4), (60, 60, 65), "Metal")
bench(6.0, 10.0)
for px, pz in ((-6.0, 12.0), (16.0, 12.0)):
    vcyl(px, 0.1, pz, 1.4, 3.0, (200, 195, 190), "Concrete")
    ball((px, 2.6, pz), 2.8, (70, 150, 70))

# ---- pet store (x -20..-8, z -16..-27, opening faces +Z)
PX = PET_X
block((PX, 8, -27.2), (14.4, 16, 0.4), (210, 235, 210))
block((PX - 7.2, 8, -21.6), (0.4, 16, 11.2), (210, 235, 210))
block((PX + 7.2, 8, -21.6), (0.4, 16, 11.2), (210, 235, 210))
sign((PX, 10.2, -15.85), (9.0, 1.8, 0.2), "PET STORE", WHITE, (60, 160, 90), yaw=180)
block((PX, 0.06, -21.6), (14, 0.1, 11), (190, 225, 190), "SmoothPlastic")
# counter at the back, cat on it
block((PX - 0.5, COUNTER_TOP / 2, -24.2), (6.0, COUNTER_TOP, 1.8), (90, 140, 200))
block((PX - 0.5, COUNTER_TOP + 0.05, -24.2), (6.2, 0.1, 2.0), (240, 240, 240))
for k in range(3):
    block((PX - 4.8, 3.2 + k * 2.2, -26.6), (2.0, 0.15, 0.9), (150, 100, 60), "Wood")
block((PX + 5.0, 2.6, -26.2), (2.4, 1.8, 1.4), (150, 200, 240), "Glass")       # fish tank
block((PX + 5.0, 1.6, -26.2), (2.5, 0.25, 1.5), (40, 40, 45))
for k in range(3):
    ball((PX + 4.4 + 0.5 * k, 2.6 + 0.3 * math.sin(k), -26.1), 0.35, (255, 150, 40), "Neon")
CAT = (PX + 2.0, COUNTER_TOP + 0.1, -24.2)
def cat():
    x, y, z = CAT
    FUR = (250, 250, 250)
    for dx, dy, dz, d in ((0, 0.75, 0, 1.6), (-0.5, 0.7, 0, 1.4), (0.45, 0.7, 0.1, 1.3), (0, 1.05, 0.2, 1.2)):
        ball((x + dx, y + dy, z + dz), d, FUR)
    ball((x + 0.9, y + 1.5, z + 0.3), 1.1, FUR)
    for ex in (-0.25, 0.25):
        block((x + 0.9 + ex, y + 2.05, z + 0.3), (0.3, 0.4, 0.2), FUR, "SmoothPlastic", (0, 0, -ex * 60))
        block((x + 0.9 + ex, y + 2.0, z + 0.4), (0.15, 0.22, 0.05), (250, 170, 190))
        ball((x + 0.9 + ex * 0.9, y + 1.6, z + 0.8), 0.22, (90, 170, 90))
        ball((x + 0.9 + ex * 0.9, y + 1.6, z + 0.88), 0.1, BLACK)
    ball((x + 0.9, y + 1.38, z + 0.84), 0.14, (250, 150, 170))
    seg((x - 0.8, y + 0.8, z), (x - 1.4, y + 1.9, z - 0.1), 0.3, FUR)
group_parts("cat", cat)
GROUPS["cat"] = {"type": "scale", "base": [CAT[0], CAT[1], CAT[2]], "track": [[0, 1], [T_STATIC - 0.05, 1], [T_STATIC + 0.15, 1.45], [T_HUGE + 0.6, 1.45], [T_HUGE + 0.9, 1.2], [99, 1.2]]}
def sparks():
    rnd = random.Random(4)
    for k in range(14):
        a = k * 2 * math.pi / 14
        block((CAT[0] + 1.9 * math.cos(a), CAT[1] + 1.2 + 1.3 * math.sin(a), CAT[2] + 0.6), (0.5, 0.12, 0.12), (255, 240, 80), "Neon", (0, 0, math.degrees(a)))
pop("sparks", sparks, (CAT[0], CAT[1] + 1.2, CAT[2] + 0.6), T_STATIC + 0.1, T_ONE + 0.2)
poof("out_poof", PX + 3.6, 1.2, -20.4, T_IFLEW - 0.05, size=0.9, dur=0.45)

# ---- lost and found desk (x 12, back wall)
LX = LF_X
block((LX, 1.4, -14.2), (7.0, 2.8, 1.8), (120, 110, 100), "Wood")
block((LX, 2.85, -14.2), (7.2, 0.1, 2.0), (90, 80, 70), "Wood")
sign((LX, 10.2, -15.85), (9.6, 1.8, 0.2), "LOST & FOUND", WHITE, (120, 100, 80), yaw=180)
block((LX - 2.2, 4.5, -15.9), (2.0, 3.0, 0.1), (240, 220, 160))
block((LX + 2.4, 4.0, -15.9), (2.6, 2.2, 0.1), (230, 200, 200))
# cardboard box + the old flip phone in it
block((LX, 3.5, -14.2), (2.6, 1.2, 1.6), (190, 150, 100))
for k, (dx, c) in enumerate(((-0.8, (230, 60, 60)), (0.9, (60, 120, 220)))):
    block((LX + dx, 4.2, -14.4), (0.5, 0.5, 0.5), c)
FP = (LX + 0.1, 4.1, -13.4)
block((FP[0], FP[1] + 0.35, FP[2] - 0.1), (0.8, 0.7, 0.18), (110, 110, 120), "Metal", (-15, 0, 0))
block((FP[0], FP[1] + 1.1, FP[2] - 0.25), (0.8, 0.9, 0.12), (110, 110, 120), "Metal", (10, 0, 0))
block((FP[0], FP[1] + 1.12, FP[2] - 0.17), (0.62, 0.66, 0.03), (20, 30, 20), "SmoothPlastic", (10, 0, 0))
vcyl(FP[0] + 0.3, FP[1] + 1.5, FP[2] - 0.28, 0.6, 0.1, (60, 60, 65))
group_parts("flip_on", lambda: block((FP[0], FP[1] + 1.12, FP[2] - 0.15), (0.62, 0.66, 0.03), (90, 255, 110), "Neon", (10, 0, 0)))
BL = [(0, None)]
for a, b in ((T_AND + 0.6, T_AND + 1.0), (T_AND + 1.8, T_AND + 2.2), (T_AND + 3.0, T_AND + 3.3), (T_BLINKS - 0.05, T_BLINKS + 0.35)):
    BL += [(a - 0.001, None), (a, (0, 0, 0)), (b, (0, 0, 0)), (b + 0.001, None)]
smooth("flip_on", BL)

# ---- the hook: a guy's phone drops to the floor when he gets sucked in
HOOK = (-2.0, 0.1, 3.0)
group_parts("hook_phone", lambda: [block((HOOK[0] + 0.2, 0.18, HOOK[2] + 0.9), (0.6, 0.08, 1.1), BLACK),
                                   block((HOOK[0] + 0.2, 0.23, HOOK[2] + 0.9), (0.5, 0.02, 0.95), (200, 30, 30), "Neon"),
                                   seg((HOOK[0] + 0.2, 0.15, HOOK[2] + 1.45), (HOOK[0] + 1.6, 0.15, HOOK[2] + 2.4), 0.08, WHITE)])
shown("hook_phone", T_INSIDE, T_MY)
poof("hook_poof", HOOK[0], 0.4, HOOK[2], T_INSIDE - 0.05, size=0.9, dur=0.45)
poof("leo_poof", 4.0, 0.4, 4.0, T_ZAP - 0.05, size=0.8, dur=0.45)
group_parts("leo_floor_phone", lambda: [block((4.2, 0.18, 4.9), (0.6, 0.08, 1.1), BLACK), block((4.2, 0.23, 4.9), (0.5, 0.02, 0.95), (25, 30, 45))])
shown("leo_floor_phone", T_ZAP, T_I + 0.6)

# ================================================================== inside the phone: the app city (PW)
block((X0, 0.05, Z0 - 10), (90, 0.1, 80), (25, 30, 60))
for k in range(-11, 12):
    block((X0 + k * 4.0, 0.105, Z0 - 10), (0.08, 0.01, 80), (60, 120, 255), "Neon")
    block((X0, 0.106, Z0 - 10 + k * 3.6), (90, 0.01, 0.08), (60, 120, 255), "Neon")
APPS = [((-14, -14), (60, 200, 90), "CHAT"), ((0, -18), (230, 60, 90), "MUSIC"), ((14, -14), (60, 140, 240), "MAIL"),
        ((-22, -30), (250, 190, 40), "MAPS"), ((-6, -34), (150, 80, 220), "GAMES"), ((10, -32), (120, 120, 130), "CAMERA"), ((24, -28), (240, 120, 40), "SHOP")]
for (ax, az), col, name in APPS:
    x, z = X0 + ax, Z0 + az
    block((x, 5.2, z), (9.0, 10.0, 9.0), col)
    block((x, 5.2, z), (9.6, 9.4, 8.4), col)
    block((x, 5.2, z), (8.4, 9.4, 9.6), col)
    sign((x, 11.6, z + 4.85), (7.0, 1.6, 0.2), name, WHITE, tuple(int(c * 0.7) for c in col), yaw=180)
    # a white glyph on each icon
    block((x, 5.6, z + 4.83), (4.0, 3.0, 0.06), WHITE)
    block((x, 5.6, z + 4.88), (2.6, 1.8, 0.04), col)
group_parts("bat0", lambda: sign((X0, 24, Z0 - 44), (16, 6, 0.4), "0%", WHITE, (200, 30, 30), yaw=180))
shown("bat0", 0, T_ONE)
group_parts("bat1", lambda: sign((X0, 24, Z0 - 44), (16, 6, 0.4), "1%", WHITE, (40, 170, 70), yaw=180))
shown("bat1", T_ONE, 99)
block((X0, 24, Z0 - 44.4), (17, 7, 0.3), (230, 230, 235))
# the "glass": the inside of the screen, behind Leo (where he yells out)
block((X0 + 8, 6, Z0 + 14), (30, 12, 0.2), (170, 210, 255), "Glass")

# ================================================================== dad's group chat (CHAT)
CX, CY, CZ = CHAT
block((CX, 0.05, CZ - 6), (60, 0.1, 40), (235, 240, 250))
BUB = [(-6, 4, -6, "lol", (60, 140, 240)), (5, 7, -9, "where r u", (200, 200, 205)), (-9, 9, -12, "DAD??", (60, 140, 240)), (8, 3, -4, "dinner!", (200, 200, 205)),
       (0, 12, -14, "ok", (60, 140, 240)), (-12, 5, -3, "day 7", (200, 200, 205))]
for bx, by, bz, txt, col in BUB:
    sign((CX + bx, by, CZ + bz), (max(3.4, 0.9 * len(txt) + 1.6), 1.8, 0.6), txt, WHITE if col[2] > 220 and col[0] < 100 else (30, 30, 35), col, yaw=180)
block((CX, 1.2, CZ), (6.0, 2.2, 3.6), (60, 200, 90))        # the big bubble dad stands on
block((CX - 2.4, 0.4, CZ + 1.6), (0.9, 0.8, 0.9), (60, 200, 90), "SmoothPlastic", (0, 45, 0))

# ================================================================== grandma's candy level (CANDY)
GX, GY, GZ = CANDY
block((GX, 0.05, GZ - 6), (60, 0.1, 40), (120, 70, 160))
CC = [(240, 60, 70), (250, 200, 40), (60, 170, 240), (90, 200, 80), (230, 120, 220), (250, 140, 40)]
rnd = random.Random(9)
for ix in range(-6, 7):
    for iz in range(-6, 2):
        if abs(ix) <= 1 and -1 <= iz <= 1:
            continue
        ball((GX + ix * 2.2, 0.9, GZ + iz * 2.2), 1.8, rnd.choice(CC))
block((GX, 0.3, GZ), (6.4, 0.5, 6.4), (250, 230, 250))
sign((GX, 10, GZ - 14), (14, 3.4, 0.4), "LEVEL 4000", WHITE, (200, 60, 160), yaw=180)

# ================================================================== the last text, close-up (SCR)
SX, SY, SZ = SCR
block((SX, 6, SZ), (7.0, 12.4, 0.5), BLACK)
block((SX, 6, SZ + 0.27), (6.4, 11.6, 0.04), (245, 245, 250))
sign((SX, 11.2, SZ + 0.32), (6.4, 1.0, 0.04), "Messages", (30, 30, 35), (230, 230, 235), yaw=180)
group_parts("msg", lambda: [sign((SX - 0.6, 7.6, SZ + 0.33), (4.6, 0.7, 0.04), "Mr. Dial-Up", (120, 120, 130), (245, 245, 250), yaw=180),
                            sign((SX - 0.4, 6.3, SZ + 0.34), (5.2, 1.8, 0.05), "See you at 0%", (20, 20, 25), (215, 215, 220), yaw=180)])
shown("msg", T_FROM - 0.1, 99)
save(__file__)
