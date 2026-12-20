import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2020)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_SWAP, T_AND, T_BUT2, T_AND3, T_SWAP2, T_LOSTM = w(12), w(43), w(164), w(170), w(159), w(174)
WHITE, BLACK = (250, 250, 250), (20, 20, 25)
GOLD, GOLD2 = (240, 195, 50), (215, 165, 30)
ORANGE = (240, 135, 35)


def norm(p, s=1.0):
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


def tiger_parts(paper=False):
    """a sitting tiger, local +Z is its front"""
    p = [("Block", (0, 1.5, 0), (1.9, 1.7, 3.2), ORANGE), ("Block", (0, 2.75, 1.85), (1.7, 1.5, 1.4), ORANGE),
         ("Block", (0, 2.35, 2.62), (0.95, 0.6, 0.3), WHITE), ("Block", (0, 2.62, 2.8), (0.32, 0.2, 0.08), (240, 140, 160)),
         ("Block", (0, 1.4, 1.62), (1.3, 1.1, 0.06), WHITE)]
    for sx in (-1, 1):
        p += [("Block", (sx * 0.58, 3.6, 1.75), (0.42, 0.42, 0.25), ORANGE), ("Block", (sx * 0.58, 3.6, 1.89), (0.22, 0.22, 0.05), BLACK),
              ("Ball", (sx * 0.42, 3.0, 2.56), (0.36, 0.36, 0.1), (250, 215, 60)), ("Ball", (sx * 0.42, 3.0, 2.62), (0.16, 0.24, 0.06), BLACK),
              ("Block", (sx * 0.62, 0.55, 1.15), (0.55, 1.1, 0.55), ORANGE), ("Block", (sx * 0.62, 0.1, 1.3), (0.6, 0.2, 0.75), WHITE),
              ("Block", (sx * 0.66, 0.6, -1.0), (0.6, 1.0, 1.0), ORANGE)]
        for z in (-1.0, 0.0, 1.0):
            p.append(("Block", (sx * 0.97, 1.6, z), (0.04, 1.3, 0.24), BLACK))
    for z in (-0.9, 0.1):
        p.append(("Block", (0, 2.37, z), (1.2, 0.04, 0.24), BLACK))
    p += [("Block", (0, 3.52, 1.85), (0.2, 0.04, 1.0), BLACK), ("Block", (0, 2.1, -2.35), (0.28, 0.28, 1.8), ORANGE, "SmoothPlastic", (-35, 0, 0)),
          ("Block", (0, 2.65, -3.05), (0.3, 0.3, 0.4), BLACK, "SmoothPlastic", (-35, 0, 0))]
    return norm(p)


def rock_paw():
    """raised front paw holding up a sheet of PAPER (local frame as tiger_parts)"""
    return norm([("Block", (0.75, 2.1, 2.1), (0.5, 1.3, 0.5), ORANGE, "SmoothPlastic", (-40, 0, 0)),
                 ("Block", (0.75, 2.9, 2.75), (1.3, 1.5, 0.06), WHITE, "SmoothPlastic", (-10, 0, 0))])


def money_bag(x, y, z, s=1.0):
    ball((x, y + 0.7 * s, z), 1.4 * s, (200, 170, 110))
    block((x, y + 1.45 * s, z), (0.5 * s, 0.35 * s, 0.5 * s), (170, 140, 90))
    sign((x, y + 0.75 * s, z + 0.7 * s), (0.8 * s, 0.6 * s, 0.05), "$", (40, 130, 60), (200, 170, 110), yaw=180)


# ================================================================== the street (origin)
ground()
road(-80, 13, 80, 13, w=12)
sidewalk(-80, 4.5, 80, 4.5, w=5)
nice_house(TYH_X, (130, 170, 220), (70, 80, 110), w=13, h=9)
yard(TYH_X)
nice_house(MID_X, (250, 225, 140), (170, 90, 60))
yard(MID_X, mailbox=False)
# the gold mansion
GX = GOLD_X
block((GX, 0.42, -18), (30.4, 0.7, 18.4), (220, 215, 200), "Concrete")
block((GX, 8.3, -18), (30, 15.4, 18), (250, 235, 180))
block((GX, 16.2, -18), (31, 0.6, 19), GOLD)
for cx in (-11, -5.5, 5.5, 11):
    vcyl(GX + cx, 0.8, -8.4, 14.6, 1.3, (250, 250, 245))
block((GX, 15.6, -8.4), (26, 1.0, 1.4), (250, 250, 245))
block((GX, 5.0, -8.95), (5.0, 8.4, 0.12), GOLD2)
block((GX, 5.0, -8.82), (4.2, 7.8, 0.12), GOLD, "Metal")
for wx in (-8.3, 8.3):
    for wy in (5.0, 11.5):
        block((GX + wx, wy, -8.95), (3.6, 3.6, 0.12), GOLD2)
        block((GX + wx, wy, -8.84), (3.0, 3.0, 0.06), (190, 220, 245), "Glass")
sign((GX, 18.4, -9.2), (16, 3.0, 0.3), "GOLDBAG", (120, 80, 10), GOLD, yaw=180)
sign((GX + 8.0, 2.6, -1.4), (6.0, 1.4, 0.2), "NEVER LOST", (120, 80, 10), (255, 245, 200), yaw=180)
block((GX + 8.0, 0.9, -1.6), (0.25, 1.75, 0.25), (120, 80, 10), "Metal")
for k in range(4):
    money_bag(GX - 12.0 + k * 1.7, 0.8, -6.4 + (k % 2) * 0.6)
for fx in range(-14, 15, 2):
    if abs(fx) > 3:
        vcyl(GX + fx, 0.1, -3.2, 3.2, 0.3, GOLD, "Metal")
block((GX - 8.5, 3.0, -3.2), (11.0, 0.3, 0.3), GOLD, "Metal")
block((GX + 8.5, 3.0, -3.2), (11.0, 0.3, 0.3), GOLD, "Metal")
for x in (-55, 55):
    plain_tree(x, -20)
# the mailman's dropped letters (body-slam shot, in front of the yellow house)
MAIL = (MID_X + 4.0, 0.1, 1.5)
for k in range(6):
    block((MAIL[0] - 1.8 + k * 0.8, 0.14 + 0.005 * k, MAIL[2] + 1.4 + (k % 3) * 0.5), (0.7, 0.04, 0.5), (250, 250, 240), "SmoothPlastic", (0, k * 25, 0))
block((MAIL[0] + 2.4, 0.5, MAIL[2] + 0.2), (1.2, 0.9, 0.6), (90, 60, 40))
# Ty's tiger at home (from "But the tiger followed me home"), and its paper paw (mom just lost)
TIG_H = (TYH_X + 5.6, 0.1, -1.0)
group_parts("tiger_home", lambda: place(tiger_parts(), TIG_H[0], TIG_H[1], TIG_H[2], -55))
shown("tiger_home", T_BUT2, 99)
group_parts("tiger_paper", lambda: place(rock_paw(), TIG_H[0], TIG_H[1], TIG_H[2], -55))
group_parts("tiger_apron", lambda: place(norm([("Block", (0, 1.45, 1.7), (1.5, 1.7, 0.08), (120, 200, 220)), ("Block", (0, 2.32, 1.72), (1.7, 0.18, 0.08), (120, 200, 220))]),
                                         TIG_H[0], TIG_H[1], TIG_H[2], -55))
shown("tiger_apron", T_LOSTM, 99)
shown("tiger_paper", T_AND3, 99)
for gid, x in (("hook_poof_a", MID_X - 2.6), ("hook_poof_b", MID_X + 2.6)):
    poof(gid, x, 0.4, 1.0, T_SWAP - 0.05, size=0.8, dur=0.5)
poof("mom_poof", TYH_X + 0.6, 0.4, -0.6, T_LOSTM - 0.05, size=0.8, dur=0.5)

# ================================================================== nursery (NURSERY): the baby runs dad's job
NX, NY, NZ = NURSERY
block((NX, 0.05, NZ), (30, 0.1, 24), (200, 170, 130), "Wood")
block((NX, 7, NZ - 8.2), (30, 14, 0.4), (190, 225, 245))
block((NX - 12.2, 7, NZ), (0.4, 14, 24), (190, 225, 245))
block((NX + 12.2, 7, NZ), (0.4, 14, 24), (190, 225, 245))
for k in range(8):
    ball((NX - 10 + k * 2.9, 10.5 + (k % 2) * 1.2, NZ - 7.95), 1.0, [(250, 250, 250), (255, 230, 120)][k % 2], "Neon")
# crib (dad stands in it): rails around (NX - 4, NZ - 3)
CRIB = (NX - 4.0, NZ - 3.0)
block((CRIB[0], 1.0, CRIB[1]), (5.6, 0.4, 4.4), (250, 250, 250))
block((CRIB[0], 1.3, CRIB[1]), (5.2, 0.3, 4.0), (170, 210, 250))
for sx in (-1, 1):
    block((CRIB[0] + sx * 2.8, 1.9, CRIB[1]), (0.2, 3.8, 4.6), (250, 250, 250))
block((CRIB[0], 3.6, CRIB[1] - 2.2), (5.8, 0.25, 0.2), (250, 250, 250))
block((CRIB[0], 3.6, CRIB[1] + 2.2), (5.8, 0.25, 0.2), (250, 250, 250))
for k in range(11):
    vcyl(CRIB[0] - 2.5 + k * 0.5, 1.2, CRIB[1] + 2.2, 2.4, 0.12, (250, 250, 250))
    vcyl(CRIB[0] - 2.5 + k * 0.5, 1.2, CRIB[1] - 2.2, 2.4, 0.12, (250, 250, 250))
ball((CRIB[0] + 1.6, 1.9, CRIB[1] - 1.2), 1.0, (240, 190, 120))     # teddy
ball((CRIB[0] + 1.6, 2.55, CRIB[1] - 1.2), 0.75, (240, 190, 120))
# dad's office desk, the baby at it
DESK = (NX + 5.0, NZ - 3.0)
block((DESK[0], 2.3, DESK[1]), (5.0, 0.25, 2.4), (110, 75, 50), "Wood")
for sx in (-2.2, 2.2):
    block((DESK[0] + sx, 1.15, DESK[1]), (0.3, 2.2, 2.0), (90, 60, 40), "Wood")
block((DESK[0] - 1.6, 2.48, DESK[1] + 0.2), (1.6, 0.1, 1.1), (60, 60, 65))
block((DESK[0] - 1.6, 3.2, DESK[1] + 0.75), (1.6, 1.3, 0.1), (60, 60, 65), "SmoothPlastic", (10, 0, 0))
block((DESK[0] - 1.6, 3.2, DESK[1] + 0.69), (1.4, 1.1, 0.03), (120, 200, 250), "Neon", (10, 0, 0))
block((DESK[0] + 1.2, 2.47, DESK[1] + 0.3), (1.0, 0.05, 0.7), (250, 250, 250))
CHAIR = (DESK[0], NZ - 5.2)
block((CHAIR[0], 1.55, CHAIR[1]), (1.8, 0.3, 1.8), (40, 40, 45))
block((CHAIR[0], 3.0, CHAIR[1] - 0.95), (1.8, 2.6, 0.3), (40, 40, 45))
vcyl(CHAIR[0], 0.1, CHAIR[1], 1.4, 0.3, (80, 80, 85), "Metal")
sign((NX + 5.0, 9.0, NZ - 7.9), (7.4, 1.4, 0.2), "BOSS BABY", WHITE, (60, 120, 200), yaw=180)

# ================================================================== wrestling ring (RING)
RX, RY, RZ = RING
block((RX, 0.05, RZ), (80, 0.1, 80), (50, 50, 60))
block((RX, 0.9, RZ - 4), (18, 1.6, 18), (40, 40, 45))
block((RX, 1.75, RZ - 4), (17, 0.1, 17), (235, 235, 240))
for sx in (-1, 1):
    for sz in (-1, 1):
        vcyl(RX + sx * 8.2, 1.7, RZ - 4 + sz * 8.2, 4.2, 0.5, (200, 40, 40), "Metal")
for h in (2.8, 3.8, 4.8):
    for sz in (-1, 1):
        block((RX, h, RZ - 4 + sz * 8.2), (16.4, 0.14, 0.14), (230, 230, 235), "Neon" if h == 3.8 else "SmoothPlastic")
    block((RX - 8.2, h, RZ - 4), (0.14, 0.14, 16.4), (230, 230, 235))
    block((RX + 8.2, h, RZ - 4), (0.14, 0.14, 16.4), (230, 230, 235))
sign((RX, 13, RZ - 22), (20, 3.4, 0.4), "SMACKDOWN", WHITE, (200, 40, 40), yaw=180)
rnd = random.Random(5)
for k in range(30):
    x, z = RX - 24 + (k % 10) * 5.3, RZ - 18 - (k // 10) * 3.0
    block((x, 1.2 + (k // 10) * 1.4, z), (2.0, 2.4, 1.0), rnd.choice([(200, 60, 60), (60, 90, 200), (230, 200, 60), (90, 170, 90), (220, 120, 200)]))
    ball((x, 3.0 + (k // 10) * 1.4, z), 1.3, rnd.choice([(255, 220, 180), (200, 150, 110), (140, 95, 60)]))
for k in range(4):
    block((RX - 18 + k * 12, 20, RZ - 6), (1.2, 1.2, 1.2), (255, 250, 220), "Neon")

# ================================================================== mansion inside (MANSION)
MX, MY, MZ = MANSION
block((MX, 0.05, MZ), (50, 0.1, 34), (250, 245, 235), "Marble")
for k in range(-6, 7):
    block((MX + k * 4.0, 0.106, MZ), (0.1, 0.01, 34), GOLD2)
block((MX, 9, MZ - 14.2), (50, 18, 0.4), (250, 248, 240))
block((MX - 25.2, 9, MZ), (0.4, 18, 34), (250, 248, 240))
block((MX + 25.2, 9, MZ), (0.4, 18, 34), (250, 248, 240))
block((MX, 3.0, MZ - 13.95), (50, 0.4, 0.1), GOLD)
block((MX, 12.0, MZ - 13.95), (50, 0.4, 0.1), GOLD)
for px in (-14, 14):
    block((MX + px, 7.0, MZ - 13.9), (5.0, 6.0, 0.1), GOLD)
    block((MX + px, 7.0, MZ - 13.82), (4.4, 5.4, 0.06), (120, 170, 220))
    ball((MX + px, 6.5, MZ - 13.75), 2.0, (240, 200, 60), "Neon")
# chandelier
ball((MX, 14.5, MZ - 4), 2.4, GOLD, "Metal")
for k in range(8):
    a = k * math.pi / 4
    ball((MX + 2.2 * math.cos(a), 13.6, MZ - 4 + 2.2 * math.sin(a)), 0.6, (255, 250, 210), "Neon")
seg((MX, 14.5, MZ - 4), (MX, 18, MZ - 4), 0.2, GOLD)
# gold bed (Ty wakes up), front edge at z MZ-3
BED = (MX - 2.0, MZ - 7.0)
block((BED[0], 1.0, BED[1]), (7.0, 2.0, 8.0), GOLD, "Metal")
block((BED[0], 2.2, BED[1]), (6.6, 0.4, 7.6), (250, 250, 250))
block((BED[0], 2.5, BED[1] - 1.0), (6.4, 0.25, 5.4), (200, 40, 60))
block((BED[0], 4.0, BED[1] - 4.1), (7.2, 6.0, 0.6), GOLD, "Metal")
for sx in (-1.6, 1.6):
    block((BED[0] + sx, 2.75, BED[1] - 3.1), (2.4, 0.6, 1.3), WHITE)
# gold toilet
TOI = (MX + 13.0, MZ - 9.0)
block((TOI[0], 0.3, TOI[1]), (2.6, 0.4, 3.0), GOLD2, "Metal")
vcyl(TOI[0], 0.5, TOI[1] + 0.4, 1.4, 1.4, GOLD, "Metal")
vcyl(TOI[0], 1.9, TOI[1] + 0.4, 0.4, 2.4, GOLD, "Metal")
vcyl(TOI[0], 2.0, TOI[1] + 0.4, 0.32, 1.7, (210, 230, 250), "Glass")
block((TOI[0], 3.0, TOI[1] - 1.1), (2.4, 2.4, 0.9), GOLD, "Metal")
block((TOI[0], 4.3, TOI[1] - 1.1), (2.6, 0.25, 1.1), GOLD2, "Metal")
for k in range(6):
    a = k * math.pi / 3
    block((TOI[0] + 2.2 * math.cos(a), 3.2 + 1.6 * math.sin(a), TOI[1] + 0.6), (0.35, 0.35, 0.35), (255, 250, 200), "Neon", (45, 45, 0))
sign((TOI[0], 10.0, MZ - 13.8), (4.6, 1.2, 0.1), "24K", (120, 80, 10), GOLD, yaw=180)
# the tiger (mansion), sits facing +Z right of the bed
TIG_M = (MX + 6.0, 0.1, MZ - 4.0)
place(tiger_parts(), TIG_M[0], TIG_M[1], TIG_M[2], -20)
block((TIG_M[0], 0.15, TIG_M[2]), (5.0, 0.1, 5.4), (180, 40, 60))
for k in range(5):
    money_bag(MX - 18 + k * 1.7, 0.1, MZ - 12.0 + (k % 2) * 0.8)

# ================================================================== classroom (CLASS)
CX, CY, CZ = CLASS
block((CX, 0.05, CZ), (40, 0.1, 32), (200, 200, 190))
for k in range(-9, 10):
    block((CX + k * 2.0, 0.106, CZ), (0.06, 0.01, 32), (170, 170, 165))
block((CX, 8, CZ - 12.2), (40, 16, 0.4), (240, 225, 190))
block((CX - 20.2, 8, CZ), (0.4, 16, 32), (240, 225, 190))
block((CX + 20.2, 8, CZ), (0.4, 16, 32), (240, 225, 190))
block((CX, 8, CZ + 16.2), (40, 16, 0.4), (240, 225, 190))
sign((CX - 3.0, 10.5, CZ - 11.9), (14, 2.2, 0.2), "MATH TEST TODAY", WHITE, (200, 60, 60), yaw=180)
sign((CX - 10.0, 5.6, CZ - 11.9), (6, 1.6, 0.2), "7 x 8 = ?", WHITE, (40, 70, 50), yaw=180)
for wx in (6.0, 13.0):
    block((CX + wx, 6.0, CZ - 11.9), (4.0, 4.0, 0.12), (150, 100, 60), "Wood")
    block((CX + wx, 6.0, CZ - 11.8), (3.4, 3.4, 0.06), (180, 220, 250), "Glass")
sign((CX + 13.0, 10.5, CZ - 11.9), (3.0, 1.4, 0.1), "8:15", (30, 30, 30), WHITE, yaw=180)
DESKS = []
for ix in (-6.0, 0.0, 6.0):
    for iz in (-4.0, 2.0):
        dx, dz = CX + ix, CZ + iz
        block((dx, 2.1, dz), (3.0, 0.2, 2.0), (200, 160, 110), "Wood")
        for sx in (-1.3, 1.3):
            block((dx + sx, 1.0, dz), (0.2, 2.0, 1.8), (90, 90, 95), "Metal")
        block((dx, 1.25, dz - 2.2), (2.0, 0.25, 1.6), (60, 110, 190))
        block((dx, 2.3, dz - 3.0), (2.0, 2.2, 0.2), (60, 110, 190))
        DESKS.append((dx, dz))
# test paper on Goldbag's desk (front middle), stays after he hides
block((CX, 2.23, CZ + 2.0), (1.4, 0.04, 1.0), WHITE)
block((CX + 0.2, 2.27, CZ + 2.2), (0.6, 0.02, 0.06), (220, 30, 30))
block((CX + 0.2, 2.27, CZ + 1.9), (0.6, 0.02, 0.06), (30, 30, 30))

# ================================================================== school bathroom (BATH)
BX, BY, BZ = BATH
block((BX, 0.05, BZ), (36, 0.1, 30), (235, 235, 240))
for ix in range(-9, 10):
    block((BX + ix * 2.0, 0.106, BZ), (0.06, 0.01, 30), (190, 200, 210))
for iz in range(-7, 8):
    block((BX, 0.107, BZ + iz * 2.0), (36, 0.01, 0.06), (190, 200, 210))
block((BX, 8, BZ - 10.2), (36, 16, 0.4), (170, 210, 220))
block((BX - 18.2, 8, BZ), (0.4, 16, 30), (170, 210, 220))
block((BX + 18.2, 8, BZ), (0.4, 16, 30), (170, 210, 220))
# three stalls on the back wall, the middle door open (Goldbag hides there)
for k, sx in enumerate((-6.0, 0.0, 6.0)):
    x = BX + sx
    for side in (-1, 1):
        block((x + side * 2.9, 3.6, BZ - 7.2), (0.2, 6.8, 5.6), (90, 140, 200))
    vcyl(x, 0.1, BZ - 9.0, 1.6, 1.4, WHITE)
    block((x, 2.6, BZ - 9.7), (1.6, 1.8, 0.6), WHITE)
    if k != 1:
        block((x, 3.6, BZ - 4.45), (5.6, 6.8, 0.2), (90, 140, 200))
        block((x + 2.2, 3.6, BZ - 4.3), (0.25, 0.25, 0.1), (200, 200, 200), "Metal")
    else:
        block((x - 2.7, 3.6, BZ - 2.0), (0.2, 6.8, 5.0), (90, 140, 200))      # open door swung out
# sinks + mirror on the left wall
for k in range(3):
    z = BZ - 1.0 + k * 4.0
    block((BX - 17.0, 2.6, z), (2.0, 0.6, 2.6), WHITE)
    block((BX - 17.95, 6.0, z), (0.1, 3.6, 2.8), (210, 230, 245), "Glass")
sign((BX + 12.0, 11.0, BZ - 9.95), (6.4, 2.6, 0.2), "11:59", (230, 30, 30), BLACK, yaw=180)
poof("bath_poof_a", BX - 2.6, 0.4, BZ + 1.0, T_SWAP2 - 0.05, size=0.8, dur=0.5)
poof("bath_poof_b", BX + 2.6, 0.4, BZ + 1.0, T_SWAP2 - 0.05, size=0.9, dur=0.5)
save(__file__)
