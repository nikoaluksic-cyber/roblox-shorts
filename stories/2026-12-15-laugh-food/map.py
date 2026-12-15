import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2215)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_POOF1, T_NOW, T_SHE, T_SO = w(19), w(26), w(30), w(35)
T_TOLD, T_POOF2, T_FOUR, T_ROLL, T_IVY3 = w(60), w(62), w(87), w(90), w(94)
T_WHY, T_CROSS, T_SIL, T_POOF3, T_PICKLE, T_SHES = w(106), w(110), w(113), w(114), w(129), w(130)

KX, KZ = KIT
BX, BZ = BINGO
HX, HZ = HALL
TAN, BUN_C, SAUS = (225, 170, 90), (215, 160, 85), (200, 85, 60)


# ================================================================== little helpers for food with faces (faces look +Z)
def face(x, y, z, s=1.0, mouth=True):
    for sx in (-1, 1):
        ball((x + sx * 0.36 * s, y, z), 0.56 * s, (255, 255, 255))
        ball((x + sx * 0.36 * s, y - 0.02 * s, z + 0.22 * s), 0.27 * s, BLACK)
    if mouth:
        block((x, y - 0.55 * s, z + 0.02), (0.55 * s, 0.13 * s, 0.12), BLACK)


def specs(x, y, z, s=1.0):     # glasses frame drawn around the eyes (never over them)
    block((x, y + 0.36 * s, z + 0.3 * s), (1.6 * s, 0.1 * s, 0.08), BLACK)
    for sx in (-1, 1):
        block((x + sx * 0.78 * s, y + 0.08 * s, z + 0.3 * s), (0.1 * s, 0.6 * s, 0.08), BLACK)
    block((x, y + 0.15 * s, z + 0.3 * s), (0.18 * s, 0.08 * s, 0.08), BLACK)


def tile_floor(cx, cz, nx, nz, sz, c1, c2, y=0.0):
    block((cx, y - 0.5, cz), (nx * sz + 1, 1.0, nz * sz + 1), tuple(int(v * 0.8) for v in c1), "SmoothPlastic")
    for i in range(nx):
        for k in range(nz):
            if (i + k) % 2 == 0:
                block((cx + (i - (nx - 1) / 2) * sz, y + 0.025, cz + (k - (nz - 1) / 2) * sz), (sz, 0.05, sz), c1)
            else:
                block((cx + (i - (nx - 1) / 2) * sz, y + 0.025, cz + (k - (nz - 1) / 2) * sz), (sz, 0.05, sz), c2)


def window(x, y, z, wd, h, yaw):     # a framed window on a wall facing (-sin yaw, -cos yaw)
    ry = math.radians(yaw)
    fx, fz = -math.sin(ry), -math.cos(ry)
    block((x + fx * 0.05, y, z + fz * 0.05), (wd + 0.6, h + 0.6, 0.1) if abs(fz) > 0.5 else (0.1, h + 0.6, wd + 0.6), TRIM)
    block((x + fx * 0.14, y, z + fz * 0.14), (wd, h, 0.06) if abs(fz) > 0.5 else (0.06, h, wd), GLASS, "Glass")
    block((x + fx * 0.2, y, z + fz * 0.2), (0.15, h, 0.06) if abs(fz) > 0.5 else (0.06, h, 0.15), TRIM)


# ================================================================== food people
def pancake(x, y, z):
    vcyl(x, y, z, 0.16, 5.4, (250, 250, 250))                        # plate
    for k in range(3):
        vcyl(x, y + 0.16 + k * 0.95, z, 0.95, 4.4 - k * 0.1, TAN if k % 2 == 0 else (215, 158, 80))
    vcyl(x, y + 3.01, z, 0.12, 3.9, (125, 60, 20))                   # syrup
    for dx in (-1.5, 1.6):
        block((x + dx, y + 2.75, z + math.sqrt(max(0.1, 4.84 - dx * dx)) - 0.1), (0.3, 0.5, 0.15), (125, 60, 20))
    block((x + 0.2, y + 3.35, z), (1.2, 0.5, 1.2), (250, 225, 110))   # butter
    face(x, y + 1.75, z + 2.2, 0.9)
    specs(x, y + 1.75, z + 2.2, 0.9)
    block((x, y + 1.33, z + 2.27), (1.1, 0.24, 0.16), (70, 45, 30))  # dad's mustache (between eyes and mouth)


def taco(x, y, z):
    shell = (240, 195, 80)
    for sx in (-1, 1):
        block((x + sx * 1.05, y + 2.0, z), (0.35, 3.9, 3.2), shell, "SmoothPlastic", (0, 0, -sx * 24))
    ball((x, y + 0.35, z), 1.3, shell)
    block((x, y + 2.3, z), (1.5, 2.6, 3.0), (130, 75, 40))           # meat
    for k in range(6):
        ball((x - 1.2 + k * 0.48, y + 3.7, z + 1.1 - (k % 2) * 0.6), 0.7, (90, 180, 60))
    for k in range(3):
        ball((x - 0.7 + k * 0.7, y + 3.85, z + 0.2), 0.5, (220, 50, 40))
    for k in range(5):                                               # grandma's grey curls
        ball((x - 0.9 + k * 0.45, y + 4.25, z - 0.6 + (k % 2) * 0.3), 0.8, (205, 205, 210))
    face(x, y + 2.55, z + 1.5, 0.75)
    specs(x, y + 2.55, z + 1.5, 0.75)


def hotdog(x, y, z):
    for sx in (-1, 1):
        block((x + sx * 1.0, y + 3.1, z), (1.0, 6.0, 2.0), BUN_C)
        ball((x + sx * 1.0, y + 6.1, z), (1.0 * 1.0), BUN_C)
    vcyl(x, y + 0.2, z + 0.3, 7.0, 1.7, SAUS)
    ball((x, y + 7.2, z + 0.3), 1.7, SAUS)
    for k in range(5):                                               # mustard zigzag
        block((x + (-0.25 if k % 2 else 0.25), y + 1.0 + k * 0.45, z + 1.12), (0.7, 0.18, 0.1), (250, 215, 40), "SmoothPlastic", (0, 0, 35 if k % 2 else -35))
    face(x, y + 5.6, z + 1.15, 0.8)
    specs(x, y + 5.6, z + 1.15, 0.8)
    block((x, y + 4.35, z + 1.18), (0.4, 0.3, 0.1), (200, 30, 40))   # principal's tie
    block((x, y + 3.6, z + 1.18), (0.5, 1.2, 0.1), (200, 30, 40))


def spaghetti(x, y, z):
    ball((x, y + 1.6, z), 3.4, (240, 215, 130))
    rr = random.Random(7)
    for k in range(16):
        a, b = rr.uniform(0, 180), rr.uniform(-60, 60)
        part("Cylinder", (x + rr.uniform(-0.8, 0.8), y + 1.6 + rr.uniform(-0.7, 0.9), z + rr.uniform(-0.8, 0.6)), (3.8, 0.18, 0.18), (245, 222, 140),
             "SmoothPlastic", (0, a, b))
    part("Ball", (x, y + 3.05, z), (2.6, 1.0, 2.6), (200, 40, 30))
    ball((x + 0.2, y + 3.55, z - 0.1), 1.0, (110, 60, 35))
    part("Ball", (x, y + 3.4, z - 0.2), (3.2, 1.5, 3.0), (250, 250, 250), t=0.55)     # the lunch lady's hairnet
    face(x, y + 1.9, z + 1.66, 0.85)


def nugget(x, y, z, helmet):
    block((x, y + 0.7, z), (1.8, 1.4, 1.2), (205, 140, 50))
    for dx, dy in ((-0.6, 1.1), (0.5, 0.3), (0.7, 1.15)):
        ball((x + dx, y + dy, z - 0.05), 0.6, (190, 125, 40))
    part("Ball", (x, y + 1.55, z), (1.3, 1.0, 1.3), helmet)
    block((x, y + 1.25, z + 0.62), (1.2, 0.12, 0.12), (200, 200, 205))
    face(x, y + 0.75, z + 0.62, 0.6)


def bean(x, y, z, k):
    part("Ball", (x, y, z), (0.48, 0.32, 0.34), [(150, 60, 40), (120, 50, 32), (170, 80, 50)][k % 3], "SmoothPlastic", (0, (k * 37) % 180, 0))


def kev_cap(x, y, z):
    part("Ball", (x, y, z), (1.2, 0.7, 1.2), (240, 120, 30))
    block((x, y - 0.22, z - 0.75), (0.9, 0.08, 0.6), (240, 120, 30))


def pickle(x, y, z, s=1.0):
    g = (95, 150, 50)
    vcyl(x, y, z, 3.0 * s, 1.3 * s, g)
    ball((x, y + 3.0 * s, z), 1.3 * s, g)
    ball((x, y, z), 1.3 * s, g)
    for k in range(7):
        a = k * 0.9
        ball((x + math.cos(a) * 0.62 * s, y + 0.5 * s + k * 0.33 * s, z + math.sin(a) * 0.62 * s), 0.25 * s, (125, 180, 70))
    for sx in (-1, 1):                                              # Ivy's red pigtail ties
        ball((x + sx * 0.7 * s, y + 3.2 * s, z), 0.45 * s, (230, 50, 60))
    face(x, y + 2.2 * s, z + 0.62 * s, 0.55 * s)


# ================================================================== KITCHEN (dad)
tile_floor(KX, KZ, 8, 6, 3.0, (240, 240, 235), (60, 60, 70))
block((KX, 7.0, -8.25), (26, 14, 0.5), (245, 230, 200))
for sx in (-1, 1):
    block((KX + sx * 12.25, 7.0, -1.5), (0.5, 14, 13.5), (245, 230, 200))
window(KX + 1.0, 6.0, -8.0, 5.0, 3.6, 180)
block((KX - 7.5, 1.3, -6.6), (8.0, 2.6, 2.6), (90, 130, 170))            # counter
block((KX - 7.5, 2.7, -6.6), (8.4, 0.2, 3.0), (235, 235, 238), "Marble")
block((KX - 8.5, 2.85, -6.6), (2.6, 0.1, 2.0), (40, 40, 45))
for dx in (-0.6, 0.6):
    vcyl(KX - 8.5 + dx, 2.9, -6.6, 0.06, 0.8, (200, 60, 40), "Neon")
vcyl(KX - 6.0, 2.8, -6.6, 1.0, 1.4, (60, 60, 65), "Metal")               # frying pan
block((KX - 6.0, 3.45, -5.7), (0.25, 0.15, 1.2), (40, 40, 45))
block((KX + 9.0, 3.6, -6.4), (3.2, 7.2, 2.8), (250, 250, 252))            # fridge
block((KX + 7.85, 3.9, -4.95), (0.2, 2.2, 0.15), (180, 180, 185), "Metal")
sign((KX + 9.0, 5.2, -4.98), (1.6, 1.0, 0.06), "OJ!", (240, 120, 30), (250, 245, 150), yaw=180)
ball((KX + 6.0, 10.0, -7.95), 1.8, (250, 250, 250))                      # wall clock
block((KX + 6.0, 10.2, -7.0 + -0.9), (0.12, 0.8, 0.06), BLACK)
block((KX + 3.8, 2.5, 1.8), (4.4, 0.2, 3.4), (170, 115, 70))            # breakfast table
for dx in (-1.9, 1.9):
    for dz in (-1.4, 1.4):
        block((KX + 3.8 + dx, 1.2, 1.8 + dz), (0.3, 2.4, 0.3), (140, 90, 55))
vcyl(KX + 3.8, 2.6, 1.8, 0.08, 2.4, (250, 250, 250))                     # the plate: two pancakes left
for k in range(2):
    vcyl(KX + 3.8, 2.68 + k * 0.3, 1.8, 0.3, 1.8, TAN)
vcyl(KX + 3.8, 3.28, 1.8, 0.05, 1.5, (125, 60, 20))
block((KX + 3.9, 3.42, 1.8), (0.5, 0.2, 0.5), (250, 225, 110))
block((KX + 2.3, 2.66, 2.4), (0.15, 0.06, 1.4), (190, 190, 195), "Metal")  # fork
vcyl(KX + 5.2, 2.6, 0.9, 1.1, 0.8, (60, 120, 200))                      # mug
group_parts("pancake", pancake, KX + DAD[0], FLOOR, KZ + DAD[1])
shown("pancake", T_POOF1)
poof("p_dad", KX + DAD[0], FLOOR, KZ + DAD[1], T_POOF1, 1.1)

# ================================================================== BINGO HALL (grandma)
tile_floor(BX, BZ, 8, 5, 3.4, (185, 135, 85), (165, 118, 72))
block((BX, 7.0, -7.25), (28, 14, 0.5), (150, 50, 60))
sign((BX, 10.5, -6.95), (14, 2.6, 0.1), "B  I  N  G  O", (255, 255, 255), (220, 170, 40), yaw=180)
for i in range(10):
    for k in range(3):
        col = (255, 240, 120) if (i * 3 + k) % 4 == 0 else (250, 250, 250)
        block((BX - 6.3 + i * 1.4, 7.6 - k * 1.2, -6.95), (1.1, 0.9, 0.08), col, "Neon" if col[2] == 120 else "SmoothPlastic")
for sx in (-1, 1):
    block((BX + sx * 13.75, 7.0, -1.0), (0.5, 14, 13.0), (150, 50, 60))
block((BX, 2.2, BZ + 0.5), (13.0, 0.2, 2.6), (250, 250, 250))           # bingo table (white cloth)
block((BX, 1.5, BZ + 1.75), (13.0, 1.2, 0.1), (250, 250, 250))
for dx in (-6.0, 6.0):
    block((BX + dx, 1.05, BZ + 0.5), (0.3, 2.1, 2.2), (120, 80, 50))
for who, (dx, dz) in BINGO_SEATS.items():
    block((BX + dx, CHAIR_TOP - 0.1, BZ + dz), (1.6, 0.2, 1.6), (90, 50, 40))
    block((BX + dx, CHAIR_TOP + 1.2, BZ + dz - 0.95), (1.6, 2.6, 0.2), (90, 50, 40))
    for ex in (-0.65, 0.65):
        block((BX + dx + ex, (CHAIR_TOP - 0.2) / 2, BZ + dz), (0.2, CHAIR_TOP - 0.2, 1.4), (70, 40, 30))
    sign((BX + dx + 1.1, BTABLE_TOP + 0.4, BZ + 1.2), (1.4, 0.7, 0.08), "BINGO", (40, 40, 40), (250, 250, 230), yaw=180)
    vcyl(BX + dx - 1.2, BTABLE_TOP + 0.01, BZ + 1.0, 0.9, 0.4, (240, 60, 140))   # dabber
part("Ball", (BX + 5.6, BTABLE_TOP + 1.2, BZ + 0.3), (2.0, 2.0, 2.0), (230, 230, 240), "Glass", t=0.4)  # ball cage
for k in range(5):
    ball((BX + 5.2 + (k % 3) * 0.35, BTABLE_TOP + 0.7 + (k // 3) * 0.4, BZ + 0.3), 0.4, [(240, 60, 60), (60, 140, 240), (250, 200, 40)][k % 3])
group_parts("taco", taco, BX + BINGO_SEATS["grandma"][0], CHAIR_TOP + 0.9, BZ + BINGO_SEATS["grandma"][1])
shown("taco", T_NOW)
poof("p_gma", BX + BINGO_SEATS["grandma"][0], CHAIR_TOP, BZ + BINGO_SEATS["grandma"][1], T_NOW, 1.0)
bubble("b_bingo", BX - 2.0, 6.9, BZ - 1.2, "BINGO!", T_SHE, END, wd=3.4, tail=1)

# ================================================================== CAFETERIA
CX, CZ = CAF
tile_floor(CX, CZ - 4, 10, 9, 4.0, (235, 235, 225), (120, 190, 170))
block((CX, 7.0, -20.25), (34, 14, 0.5), (175, 220, 195))
for sx in (-1, 1):
    block((CX + sx * 16.75, 7.0, -4.0), (0.5, 14, 33.0), (175, 220, 195))
    for wz in (-12.0, -3.0, 6.0):
        window(CX + sx * 16.5, 7.5, wz, 5.0, 4.0, 90 if sx > 0 else -90)
block((CX, 0.5, -20.0), (34, 1.0, 0.3), (90, 140, 120))                 # baseboard
sign((CX, 12.2, -19.95), (12.0, 2.0, 0.1), "CAFETERIA", (255, 255, 255), (40, 110, 200), yaw=180)
sign((CX, 9.1, -19.95), (9.0, 2.4, 0.1), "NO JOKES!", (255, 255, 255), (210, 35, 40), yaw=180)
for sx in (-1, 1):
    block((CX + sx * 4.75, 9.1, -19.97), (0.5, 2.8, 0.06), (250, 220, 60))
ball((CX + 10.0, 10.8, -19.95), 2.0, (250, 250, 250))
block((CX + 10.0, 11.1, -18.9), (0.15, 0.8, 0.06), BLACK)
sign((CX - 10.5, 9.0, -19.95), (5.0, 3.0, 0.08), "EAT YOUR VEGGIES", (40, 120, 40), (240, 250, 220), yaw=180)
# serving counter
block((CX, 1.3, COUNTER_Z), (14.0, 2.6, 2.0), (170, 175, 185), "Metal")
block((CX, 2.65, COUNTER_Z), (14.4, 0.1, 2.3), (215, 218, 225), "Metal")
block((CX, 3.9, COUNTER_Z + 0.4), (13.0, 0.08, 1.4), (200, 230, 240), "Glass", (20, 0, 0))
for dx in (-6.0, 6.0):
    block((CX + dx, 3.4, COUNTER_Z + 0.2), (0.15, 1.5, 0.15), (200, 200, 205), "Metal")
for k, c in enumerate([(240, 200, 60), (90, 170, 60), (220, 80, 50), (250, 240, 210), (160, 90, 50)]):
    block((CX - 5.2 + k * 2.6, 2.78, COUNTER_Z - 0.2), (2.2, 0.16, 1.4), (190, 190, 195), "Metal")
    block((CX - 5.2 + k * 2.6, 2.9, COUNTER_Z - 0.2), (1.9, 0.1, 1.2), c)
block((CX, 6.0, -19.6), (14.0, 0.3, 1.0), (200, 200, 205), "Metal")    # shelf behind
for k in range(6):
    vcyl(CX - 5.5 + k * 2.2, 6.15, -19.6, 1.2, 0.8, [(240, 60, 60), (250, 200, 60), (90, 170, 60)][k % 3])


def lunch_table(cx, cz, bz):
    block((cx, TABLE_TOP - 0.1, cz), (12.0, 0.2, 3.0), (250, 250, 250))
    block((cx, TABLE_TOP - 0.28, cz), (12.2, 0.16, 3.2), (60, 120, 200))
    for dx in (-5.4, 5.4):
        block((cx + dx, (TABLE_TOP - 0.36) / 2, cz), (0.3, TABLE_TOP - 0.36, 2.4), (150, 150, 160), "Metal")
    block((cx, BENCH_TOP - 0.12, bz), (12.0, 0.24, 1.2), (60, 120, 200))
    for dx in (-5.0, 5.0):
        block((cx + dx, (BENCH_TOP - 0.24) / 2, bz), (0.3, BENCH_TOP - 0.24, 0.8), (150, 150, 160), "Metal")


lunch_table(CX + IVY_T[0], CZ + IVY_T[1], CZ + BENCH_Z)
lunch_table(CX + TEAM_T[0], CZ + TEAM_T[1], CZ + TEAM_BZ)
# trays (in front of each kid, near the bench edge)
for dx, food in ((KIDS_X["kevin"], (150, 60, 40)), (KIDS_X["ivy"], (95, 150, 50)), (4.0, (240, 190, 70))):
    block((CX + dx, TABLE_TOP + 0.04, CZ + IVY_T[1] - 0.85), (2.2, 0.08, 1.2), (230, 120, 60))
    vcyl(CX + dx, TABLE_TOP + 0.08, CZ + IVY_T[1] - 0.85, 0.2, 0.9, food)
for i, dx in enumerate(TEAM_X):
    block((CX + dx, TABLE_TOP + 0.04, CZ + TEAM_T[1] - 0.85), (2.2, 0.08, 1.2), (230, 120, 60))
    block((CX + dx - 0.4, TABLE_TOP + 0.15, CZ + TEAM_T[1] - 0.85), (0.8, 0.14, 0.6), (210, 150, 60))
sign((CX - 16.4, 3.0, -3.0), (6.0, 2.4, 0.1), "GO TIGERS!", (250, 140, 30), (40, 40, 60), yaw=-90)

# the food people (POOF at the joke, back at the bad joke)
group_parts("hotdog", hotdog, CX + PRINCIPAL[0], FLOOR, CZ + PRINCIPAL[1])
shown("hotdog", T_POOF2, T_POOF3)
group_parts("spag", spaghetti, CX + LADY[0], 1.4, CZ + LADY[1])
shown("spag", T_POOF2, T_POOF3)
for i, dx in enumerate(TEAM_X):
    group_parts("nug%d" % i, nugget, CX + dx, TABLE_TOP + 0.08, CZ + TEAM_T[1] - 0.85, (200, 40, 45))
    shown("nug%d" % i, T_POOF2, T_POOF3)


def bean_pile():
    rr = random.Random(11)
    x0, z0 = CX + KIDS_X["kevin"], CZ + BENCH_Z
    n = 0
    for layer, (r, h) in enumerate(((1.6, 0.0), (1.2, 0.3), (0.8, 0.6), (0.4, 0.9))):
        for k in range(int(30 * r)):
            a = rr.uniform(0, 2 * math.pi)
            d = r * math.sqrt(rr.random())
            bean(x0 + math.cos(a) * d, BENCH_TOP + 0.15 + h, z0 + math.sin(a) * d * 0.45, n)
            n += 1
    kev_cap(x0, BENCH_TOP + 1.5, z0)


def bean_spill():
    rr = random.Random(12)
    x0 = CX + KIDS_X["kevin"]
    for n in range(70):                  # on the table
        bean(x0 + rr.uniform(-2.5, 2.5), TABLE_TOP + 0.17, CZ + IVY_T[1] + rr.uniform(-1.3, 1.3), n)
    for n in range(110):                 # on the floor, spreading toward the camera
        bean(x0 + rr.uniform(-4.5, 4.5), FLOOR + 0.17, CZ + rr.uniform(-7.6, 1.0) if rr.random() < 0.3 else CZ + rr.uniform(-4.4, -0.2), n)


group_parts("beans_pile", bean_pile)
shown("beans_pile", T_POOF2, T_POOF3)
group_parts("beans_spill", bean_spill)
shown("beans_spill", T_FOUR, T_POOF3)
for k, (x, y, z, s) in enumerate([(PRINCIPAL[0], FLOOR, PRINCIPAL[1], 1.5), (LADY[0], 1.6, LADY[1], 1.2), (KIDS_X["kevin"], BENCH_TOP, BENCH_Z, 0.9)]
                                 + [(dx, BENCH_TOP, TEAM_BZ, 0.8) for dx in TEAM_X]):
    poof("p_a%d" % k, CX + x, y, CZ + z, T_POOF2 + 0.03 * k, s)
    poof("p_b%d" % k, CX + x, y, CZ + z, T_POOF3 + 0.03 * k, s)
group_parts("pickle_t", pickle, CX + IVY_T[0], TABLE_TOP + 0.65, CZ + IVY_T[1] + 0.4, 1.15)
shown("pickle_t", T_PICKLE, T_SHES)
poof("p_ivy", CX + IVY_T[0], TABLE_TOP, CZ + IVY_T[1] + 0.4, T_PICKLE, 0.7, 0.4)


def jar():
    x, z = CX + JAR[0], CZ + JAR[1]
    y0 = 2.7
    pickle(x, y0 + 0.75, z, 0.75)
    part("Cylinder", (x, y0 + 1.9, z), (3.8, 2.6, 2.6), (190, 235, 210), "Glass", (0, 0, 90), t=0.55)
    vcyl(x, y0 + 3.8, z, 0.45, 2.75, (200, 60, 50), "Metal")
    sign((x, y0 + 1.0, z + 1.33), (1.5, 0.8, 0.06), "IVY", (40, 40, 40), (250, 245, 220), yaw=180)


group_parts("jar", jar)
shown("jar", T_SHES)
# Ivy's two-part bubbles
bubble("b_joke", CX + IVY_T[0] + 3.2, 8.3, CZ + IVY_T[1] + 0.2, "...AN IMPASTA!", T_TOLD + 0.1, T_POOF2, wd=6.6, h=2.1, tail=-1)
bubble("b_why1", CX + IVY_T[0] + 1.8, 7.9, CZ + IVY_T[1] + 0.2, "WHY DID THE CHICKEN", T_WHY, T_CROSS, wd=5.4, h=1.5, tail=-1)
bubble("b_why2", CX + IVY_T[0] + 1.8, 7.9, CZ + IVY_T[1] + 0.2, "CROSS THE ROAD?", T_CROSS, T_SIL + 0.3, wd=4.8, h=1.5, tail=-1)

# ================================================================== HALLWAY (beans rolling toward the camera)
tile_floor(HX, HZ - 30, 3, 20, 4.0, (225, 225, 215), (205, 205, 195))
for sx in (-1, 1):
    block((HX + sx * 6.25, 6.0, HZ - 30), (0.5, 12, 80), (230, 225, 200))
    for k in range(26):
        z = HZ + 6 - k * 2.2
        c = (40, 90, 190) if k % 2 else (50, 100, 200)
        block((HX + sx * 5.6, 3.4, z), (0.8, 6.2, 2.1), c, "Metal")
        for v in range(3):
            block((HX + sx * 5.18, 5.6 - v * 0.3, z), (0.06, 0.1, 1.2), (30, 60, 130))
        block((HX + sx * 5.18, 3.6, z - 0.7), (0.06, 0.5, 0.15), (200, 200, 205), "Metal")
    sign((HX + sx * 5.9, 9.5, HZ - 20), (7.0, 1.8, 0.1), "GO TIGERS!" if sx < 0 else "SCHOOL SPIRIT!", (255, 255, 255), (230, 110, 30), yaw=-90 if sx < 0 else 90)
block((HX, 12.2, HZ - 30), (13, 0.4, 80), (240, 240, 235))
for k in range(8):
    block((HX, 11.95, HZ + 4 - k * 9), (2.0, 0.1, 5.0), (255, 255, 240), "Neon")
block((HX, 6.0, HZ - 66), (13, 12, 0.5), (230, 225, 200))


def bean_cluster(seed):
    rr = random.Random(seed)
    for n in range(46):
        bean(HX + rr.uniform(-4.4, 4.4), FLOOR + 0.17 + (0.3 if rr.random() < 0.25 else 0.0), HZ + rr.uniform(-2.2, 2.2), n + seed)


for c in range(7):
    gid = "hb%d" % c
    group_parts(gid, bean_cluster, 30 + c)
    z0 = -46.0 + c * 4.6
    smooth(gid, [(0, None), (T_ROLL - 0.25, None), (T_ROLL - 0.249, (0, 0, z0)), (T_IVY3 + 0.1, (0, 0, z0 + 16.0)), (T_IVY3 + 0.101, None)],
           jitter=[T_ROLL - 0.25, T_IVY3 + 0.1, 0.12])
group_parts("hcap", kev_cap, HX + 0.8, FLOOR + 0.85, HZ)
smooth("hcap", [(0, None), (T_ROLL - 0.25, None), (T_ROLL - 0.249, (0, 0, -21.0)), (T_IVY3 + 0.1, (0, 0, -5.0)), (T_IVY3 + 0.101, None)],
       jitter=[T_ROLL - 0.25, T_IVY3 + 0.1, 0.25])

save(__file__)
