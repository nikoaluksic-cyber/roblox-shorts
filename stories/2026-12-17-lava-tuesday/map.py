import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1718)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_NOON, T_LAVA, T_DROPPED, T_PHONE, T_DOWN, T_SIZZLE, T_THE2, T_UP, T_HOUSES, T_ROOFS, T_ITS, T_TOWER = w(6), w(11), w(39), w(41), w(46), w(47), w(48), w(52), w(54), w(57), w(58), w(64)
T_VALVE, T_SPLASH, T_WATER, T_AND2, T_ROCK, T_PIP2, T_ANDKAI, T_HIS = w(81), w(82), w(83), w(85), w(91), w(94), w(100), w(102)
TX, TZ = TOWER
LAVA = (255, 110, 25)

# ================================================================== ground + street
block((0, -0.5, 0), (420, 1, 420), GRASS, "Grass")
road(-120, 0, 120, 0, w=12)
sidewalk(-120, -8.5, 120, -8.5, w=5)
sidewalk(-120, 8.5, 120, 8.5, w=5)
for i in range(30):
    x, z = random.uniform(-110, 110), random.uniform(13, 80)
    block((x, 0.02 + (i % 5) * 0.004, z), (random.uniform(5, 12), 0.04, random.uniform(5, 12)), random.choice([(92, 158, 68), (104, 172, 78)]), "Grass", (0, random.uniform(0, 90), 0))
COLS = [((250, 220, 170), (190, 70, 55)), ((200, 225, 245), (70, 95, 150)), ((250, 205, 195), (120, 70, 140)), ((215, 235, 195), (200, 120, 40))]
for hx, (wall, roof) in zip(HOUSES_X, COLS):
    nice_house(hx, wall, roof, z=-18.0)
    yard(hx, mailbox=(hx != -16.0))
    block((hx, 0.16, -10.6), (3.2, 0.12, 3.6), (205, 200, 195), "Concrete")
for hx in (-56.0, 44.0):
    nice_house(hx, (240, 240, 235), (90, 130, 70), z=-18.0)
    yard(hx)
# grandma's giant mailbox (she lives on top of it)
mx, mz = MAILBOX
block((mx, 1.5, mz), (0.6, 3.0, 0.6), (60, 60, 65), "Metal")
block((mx, 3.1, mz), (2.6, 0.6, 2.2), (70, 100, 190), "Metal")
block((mx, 3.1, mz + 1.13), (2.0, 0.4, 0.06), (250, 250, 250))
block((mx + 1.45, 3.6, mz), (0.1, 1.0, 0.25), (220, 40, 45))
sign((mx, 3.1, mz + 1.17), (1.8, 0.36, 0.04), "GRANDMA", (40, 60, 140), (250, 250, 250), yaw=180)
# south side: park, bench, clock, rule sign, trees
bx, bz = BENCH
block((bx, 1.3, bz), (4.6, 0.3, 1.5), (170, 110, 60))
block((bx, 2.2, bz + 0.75), (4.6, 1.4, 0.25), (170, 110, 60))
for lx in (-1.9, 1.9):
    block((bx + lx, 0.6, bz), (0.3, 1.2, 1.3), (60, 60, 65), "Metal")
cx, cz = CLOCK
vcyl(cx, 0.2, cz + 0.5, 8.0, 0.4, (45, 45, 50), "Metal")
block((cx, 8.6, cz + 0.2), (6.4, 3.6, 0.5), (30, 30, 35))
sign((cx, 9.6, cz - 0.08), (5.6, 1.0, 0.04), "TUESDAY", (255, 220, 60), (30, 30, 35), yaw=0)
group_parts("clk1", lambda: sign((cx, 8.2, cz - 0.1), (5.6, 1.6, 0.04), "11:59", (255, 60, 50), (30, 30, 35), yaw=0))
shown("clk1", 0, T_NOON)
group_parts("clk2", lambda: sign((cx, 8.2, cz - 0.12), (5.6, 1.6, 0.04), "12:00", (255, 60, 50), (30, 30, 35), yaw=0))
shown("clk2", T_NOON)
rx, rz = RULE
vcyl(rx - 3.3, 0.2, rz + 0.3, 7.6, 0.3, (110, 80, 50))
vcyl(rx + 3.3, 0.2, rz + 0.3, 7.6, 0.3, (110, 80, 50))
block((rx, 5.6, rz), (6.0, 4.2, 0.3), (250, 245, 230))
block((rx, 7.5, rz - 0.17), (6.0, 0.3, 0.04), (220, 50, 40))
sign((rx, 6.7, rz - 0.2), (5.6, 0.9, 0.04), "TUESDAY RULE:", (220, 50, 40), (250, 245, 230), yaw=0)
sign((rx, 5.6, rz - 0.2), (5.6, 0.9, 0.04), "DON'T TOUCH", (30, 30, 30), (250, 245, 230), yaw=0)
sign((rx, 4.5, rz - 0.2), (5.6, 0.9, 0.04), "THE LAVA!", (30, 30, 30), (250, 245, 230), yaw=0)
for x in (-60, -42, -24, 40, 58, 76):
    plain_tree(x, 22 + (int(x) % 5), 1.2)
for x in (-30, -14, 22, 48):
    bush(x, 14.5, 0.9)
for x in (-46, -26, 34, 54):
    lamp(x, -11.6, 8)
block((28.0, 1.35, -7.0), (1.6, 2.7, 1.6), (60, 130, 80))
block((28.0, 2.75, -7.0), (1.8, 0.1, 1.8), (40, 100, 60))
for x in (-80, -30, 20, 70):
    cloud(x, 72 + (x % 6), -140, 1.1)
for k in range(10):
    plain_tree(-70 + k * 16, -40 - (k % 3) * 4, 1.3)

# ================================================================== the water tower
for lx in (-4.2, 4.2):
    for lz in (-4.2, 4.2):
        vcyl(TX + lx, 0.0, TZ + lz, 20.2, 0.8, (150, 155, 165), "Metal")
for y in (7.0, 14.0):
    for a, b in (((-4.2, -4.2), (4.2, -4.2)), ((4.2, -4.2), (4.2, 4.2)), ((4.2, 4.2), (-4.2, 4.2)), ((-4.2, 4.2), (-4.2, -4.2))):
        seg((TX + a[0], y, TZ + a[1]), (TX + b[0], y, TZ + b[1]), 0.35, (150, 155, 165), "Metal")
vcyl(TX, 20.0, TZ, 7.0, 2 * TANK_R, (200, 205, 215), "Metal")
vcyl(TX, 26.9, TZ, 0.5, 2 * TANK_R + 0.4, (170, 175, 185), "Metal")
vcyl(TX, 20.0, TZ, 0.4, 2 * TANK_R + 0.3, (170, 175, 185), "Metal")
sign((TX, 23.5, TZ + TANK_R + 0.05), (7.0, 2.4, 0.1), "LAVAVILLE", (40, 80, 160), (200, 205, 215), yaw=180)
for k in range(12):
    block((TX - 4.2 - 0.5, 1.0 + k * 1.6, TZ + 4.2), (0.15, 0.15, 1.4), (90, 90, 95), "Metal")
VX, VZ = TX + 5.0, TZ + 2.4                      # the valve on the roof
vcyl(VX, ROOF_Y - 0.3, VZ, 1.3, 0.6, (90, 90, 95), "Metal")
part("Cylinder", (VX, ROOF_Y + 1.15, VZ), (0.25, 1.9, 1.9), (220, 40, 45), "SmoothPlastic", (0, 0, 90))
for a in (0, 60, 120):
    block((VX, ROOF_Y + 1.15, VZ), (1.8, 0.18, 0.18), (220, 40, 45), "SmoothPlastic", (0, a, 0))
sign((VX + 1.0, ROOF_Y + 0.55, VZ + 0.9), (1.4, 0.6, 0.06), "VALVE", (255, 255, 255), (220, 40, 45), yaw=200)

# ================================================================== lava, steam, water, rock
def lava_parts():
    block((0, 0.28, 0), (300, 0.34, 300), LAVA, "Neon")
    rr = random.Random(9)
    for k in range(70):
        x, z = rr.uniform(-70, 70), rr.uniform(-40, 40)
        block((x, 0.47 + (k % 4) * 0.005, z), (rr.uniform(2, 6), 0.06, rr.uniform(2, 6)), rr.choice([(255, 170, 40), (220, 60, 20), (255, 200, 80)]), "Neon", (0, rr.uniform(0, 90), 0))
group_parts("lava", lava_parts)
LV = [(0, None), (T_LAVA - 0.001, None), (T_LAVA, (0, 0, 0)), (T_THE2, (0, 0, 0)), (T_UP, (0, 3.0, 0)), (T_HOUSES + 0.3, (0, 6.5, 0)), (T_ROOFS + 0.35, (0, 13.6, 0)),
      (T_TOWER + 0.5, (0, 17.0, 0)), (T_WATER, (0, 17.0, 0)), (T_AND2, (0, 0.0, 0)), (T_ROCK - 0.001, (0, 0.0, 0)), (T_ROCK, None)]
smooth("lava", LV)
def rock_parts():
    block((0, 0.28, 0), (300, 0.34, 300), (110, 105, 105), "Slate")
    rr = random.Random(11)
    for k in range(60):
        x, z = rr.uniform(-70, 70), rr.uniform(-40, 40)
        block((x, 0.5 + (k % 4) * 0.01, z), (rr.uniform(1.5, 4), rr.uniform(0.2, 0.6), rr.uniform(1.5, 4)), rr.choice([(95, 90, 90), (130, 125, 120), (80, 78, 80)]), "Slate", (0, rr.uniform(0, 90), 0))
group_parts("rock", rock_parts)
shown("rock", T_ROCK)
for i, x in enumerate((-30, -10, 10, 30)):
    poof(f"pf_lava{i}", x, 0.2, -2 + (i % 2) * 6, T_LAVA + 0.04 * i, 1.0)
for i, x in enumerate((-36, -16, 4, 24, -6, 14)):
    poof(f"pf_rock{i}", x, 0.4, -1 + (i % 3) * 5, T_ROCK + 0.05 * i, 1.2)
for i, x in enumerate((-24, 0, 20)):
    poof(f"pf_steam{i}", x, 10.0, -4, T_WATER + 0.25 + 0.1 * i, 1.6, dur=0.7)
poof("pf_sizzle", BENCH[0] + 1.2, 0.2, BENCH[1] - 2.6, T_SIZZLE, 0.3)
# the water bursting out of the tank
def water_parts():
    for k in range(10):
        a = k * 2 * math.pi / 10
        x, z = TX + math.cos(a) * (TANK_R + 0.6), TZ + math.sin(a) * (TANK_R + 0.6)
        block((x, 18.5, z), (1.6, 6.0, 1.6), (90, 170, 235), "Glass")
        ball((x, 21.3, z), 2.4, (120, 190, 240), "Glass")
    ball((TX, 20.0, TZ), 15.0, (110, 185, 240), "Glass")
pop("water", water_parts, (TX, 20.0, TZ), T_SPLASH, T_AND2)
for k in range(6):
    a = k * 2 * math.pi / 6
    poof(f"pf_spl{k}", TX + math.cos(a) * 7, 19.0, TZ + math.sin(a) * 7, T_SPLASH + 0.03 * k, 1.1)
# the falling phone
PH0 = (BENCH[0] - 1.1, 3.9, BENCH[1] - 1.2)
group_parts("phone", lambda: (block(PH0, (0.6, 0.1, 1.0), (30, 30, 35)), block((PH0[0], PH0[1] + 0.06, PH0[2]), (0.5, 0.04, 0.85), (90, 170, 255), "Neon")))
smooth("phone", [(0, None), (T_DROPPED - 0.001, None), (T_DROPPED, (0, 0, 0)), (T_PHONE, (0.2, -3.4, -0.6)), (T_SIZZLE + 0.5, (0.2, -3.4, -0.6)), (T_SIZZLE + 0.501, None)])
# Kai's stuck sneaker: rock chunks around his feet
KAI_STUCK = (2.0, 2.0)
def chunks():
    rr = random.Random(3)
    for k in range(9):
        a = k * 2 * math.pi / 9
        block((KAI_STUCK[0] + math.cos(a) * 1.0, 0.55, KAI_STUCK[1] + math.sin(a) * 0.8), (0.8, 0.6, 0.8), rr.choice([(95, 90, 90), (120, 115, 112)]), "Slate", (0, k * 40, 0))
group_parts("chunks", chunks)
shown("chunks", T_ANDKAI)
# Pip's aura: gold cubes circling her
PIP_END = (KAI_STUCK[0] + 4.2, KAI_STUCK[1] + 1.2)
PIP_ROOF = (TX + 2.6, TZ + 4.2)
def aura():
    for k in range(10):
        a = k * 2 * math.pi / 10
        block((PIP_ROOF[0] + math.cos(a) * 1.7, ROOF_Y + 1.0 + (k % 3) * 0.8, PIP_ROOF[1] + math.sin(a) * 1.7), (0.3, 0.3, 0.3), (255, 220, 60), "Neon", (45, 45, 0))
wag("aura", aura, (PIP_ROOF[0], ROOF_Y, PIP_ROOF[1]), T_PIP2, T_ANDKAI, amp=180, freq=0.5, axis="y")

save(__file__)
