import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1970)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_BEAMS, T_MY, T_GONE, T_ME, T_LAST, T_RAN, T_GRAB, T_OPENED, T_FLOAT, T_STRAIGHT, T_MOON, T_ROLLED, T_NOBODY, T_IT, T_THE, T_SPLASH, T_THEN, T_MID, T_AND, T_OUT = \
    w(12), w(16), w(26), w(54), w(57), w(75), w(78), w(83), w(88), w(97), w(100), w(116), w(119), w(146), w(151), w(157), w(168), w(174), w(176), w(181)
WHITE, BLACK = (250, 250, 250), (20, 20, 25)
BEAM = (255, 250, 190)
BROWN, DARKB, TAN = (190, 125, 60), (110, 70, 35), (235, 200, 150)


def norm(p, s=1.0):
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)) for q in p]


def dog_parts():
    """Biscuit, local +Z is the front"""
    p = [("Block", (0, 0.95, 0), (0.9, 0.8, 1.6), BROWN), ("Block", (0, 1.55, 0.95), (0.85, 0.8, 0.8), BROWN),
         ("Block", (0, 1.35, 1.45), (0.5, 0.38, 0.4), TAN), ("Ball", (0, 1.5, 1.66), (0.2, 0.18, 0.12), BLACK),
         ("Block", (0, 1.15, 0.75), (0.92, 0.16, 0.22), (220, 40, 50)), ("Block", (0, 1.4, -0.95), (0.16, 0.16, 0.7), BROWN, "SmoothPlastic", (-40, 0, 0))]
    for sx in (-1, 1):
        p += [("Block", (sx * 0.47, 1.6, 0.85), (0.14, 0.65, 0.4), DARKB), ("Ball", (sx * 0.2, 1.72, 1.36), (0.17, 0.17, 0.06), BLACK),
              ("Block", (sx * 0.28, 0.3, 0.55), (0.24, 0.6, 0.24), BROWN), ("Block", (sx * 0.28, 0.3, -0.55), (0.24, 0.6, 0.24), BROWN)]
    return norm(p)


def beam(gid, x, z, y0, t0, t1, d=4.0, h=160):
    group_parts(gid, lambda: [vcyl(x, y0, z, h, d, BEAM, "Neon", t=0.62), vcyl(x, y0, z, 0.12, d + 1.6, BEAM, "Neon", t=0.35)])
    shown(gid, t0, t1)


# ================================================================== the yard at night (origin)
ground()
road(-80, 15, 80, 15, w=12)
sidewalk(-80, 7.0, 80, 7.0, w=4)
nice_house(0.0, (200, 170, 220), (90, 70, 120))
yard(0.0)
nice_house(-36.0, (180, 210, 170), (80, 110, 80))
nice_house(36.0, (240, 210, 170), (150, 90, 60))
for x, z in ((14.0, -3.0), (-30.0, -2.0), (30.0, 2.0)):
    plain_tree(x, z)
lamp(22.0, 9.5)
# trash cans
for k, dx in enumerate((0.0, 1.9)):
    vcyl(CANS[0] + dx, 0.0, CANS[1], 2.6, 1.6, (70, 120, 80) if k == 0 else (60, 90, 150), "Metal")
    vcyl(CANS[0] + dx, 2.6, CANS[1], 0.2, 1.8, (50, 50, 55), "Metal")
group_parts("trashbag", lambda: [ball((CANS[0] - 1.6, 0.6, CANS[1] + 1.2), 1.3, (30, 30, 35)), block((CANS[0] - 1.6, 1.3, CANS[1] + 1.2), (0.3, 0.3, 0.3), (30, 30, 35))])
shown("trashbag", T_GONE, 99)
# porch clock above the door: 9:01 for dad, 12:00 at the end
group_parts("clk901", lambda: sign((-4.6, 8.8, -8.6), (2.6, 1.1, 0.2), "9:01", (240, 60, 60), BLACK, yaw=180))
shown("clk901", 0, T_LAST)
group_parts("clk915", lambda: sign((-4.6, 8.8, -8.6), (2.6, 1.1, 0.2), "9:15", (240, 60, 60), BLACK, yaw=180))
shown("clk915", T_LAST, T_SPLASH)
group_parts("clk1159", lambda: sign((-4.6, 8.8, -8.6), (2.6, 1.1, 0.2), "11:59", (240, 60, 60), BLACK, yaw=180))
shown("clk1159", T_SPLASH, T_MID)
group_parts("clk12", lambda: sign((-4.6, 8.8, -8.6), (2.6, 1.1, 0.2), "12:00", (240, 60, 60), BLACK, yaw=180))
shown("clk12", T_MID, 99)
# above-ground pool
PX, PZ = POOL
block((PX, 1.1, PZ), (11.0, 2.2, 0.5), (120, 190, 235))
block((PX, 1.1, PZ - 7.25), (11.0, 2.2, 0.5), (120, 190, 235))
block((PX - 5.25, 1.1, PZ - 3.62), (0.5, 2.2, 7.0), (120, 190, 235))
block((PX + 5.25, 1.1, PZ - 3.62), (0.5, 2.2, 7.0), (120, 190, 235))
for (x, z, sx, sz) in ((PX, PZ, 11.4, 0.8), (PX, PZ - 7.25, 11.4, 0.8), (PX - 5.25, PZ - 3.62, 0.8, 7.6), (PX + 5.25, PZ - 3.62, 0.8, 7.6)):
    block((x, 2.3, z), (sx, 0.2, sz), (250, 250, 250))
block((PX, 1.0, PZ - 3.62), (10.0, 1.9, 6.75), (70, 160, 235), "Glass")
block((PX, 0.06, PZ - 3.62), (10.0, 0.1, 6.75), (120, 200, 245))
block((PX + 6.4, 0.9, PZ - 1.0), (1.2, 1.8, 0.3), (200, 200, 205), "Metal")
# Biscuit runs out of the door across the yard
DOG0 = (2.0, 0.05, -6.0)
group_parts("dog_yard", lambda: place(dog_parts(), DOG0[0], DOG0[1], DOG0[2], 60))
smooth("dog_yard", [(0, None), (T_LAST - 0.001, None), (T_LAST, (0, 0, 0)), (T_LAST + 1.4, (6.0, 0, 3.4)), (T_LAST + 1.401, None)])
group_parts("dog_wait", lambda: place(dog_parts(), ZOE_UP[0] + 1.6, 0.05, ZOE_UP[1] - 0.4, -120))
shown("dog_wait", T_RAN, T_GRAB)
# the moon in the sky: an eyelid line until it OPENS ITS EYE
MX, MY, MZ = MOONSKY
ball((MX, MY, MZ), MOON_D, (240, 238, 215), "Neon")
for dx, dy, d in ((-14, 10, 9), (12, -12, 12), (18, 14, 7), (-10, -18, 8)):
    ball((MX + dx, MY + dy, MZ + 26 - 0.02 * d), d, (215, 212, 190), "Neon")
group_parts("lid", lambda: block((MX, MY, MZ + 29.6), (26.0, 1.6, 1.0), (90, 85, 80)))
shown("lid", 0, T_OPENED)
group_parts("eye_open", lambda: [part("Ball", (MX, MY, MZ + 29.4), (28.0, 17.0, 2.0), WHITE, "Neon"),
                                  part("Ball", (MX, MY, MZ + 30.3), (11.0, 11.0, 1.2), (220, 60, 60), "Neon"),
                                  part("Ball", (MX, MY, MZ + 30.9), (5.0, 5.0, 0.8), BLACK)])
GROUPS["eye_open"] = {"type": "scale", "base": [MX, MY, MZ + 29.4], "track": [[0, 0], [T_OPENED - 0.001, 0], [T_OPENED, 0.2], [T_OPENED + 0.2, 1.08], [T_OPENED + 0.35, 1.0], [99, 1.0]]}
# beams
beam("beam_max", -4.0, 6.0, 0.05, T_BEAMS - 0.08, T_MY, d=3.4)
beam("beam_dad", CANS[0] - 2.8, CANS[1] + 2.4, 0.05, T_GONE - 0.12, T_GONE + 0.3)
poof("dad_poof", CANS[0] - 2.8, 0.4, CANS[1] + 2.4, T_GONE - 0.02, size=0.9, dur=0.45)
beam("beam_zoe", ZOE_UP[0], ZOE_UP[1], 0.05, T_OPENED + 0.35, T_STRAIGHT, d=3.4)
beam("beam_end", PX, PZ - 3.6, 2.0, T_OUT - 0.1, 99, d=9.0)
for x, y, z, s in ((-8, 52, 2, 1.0), (16, 50, -6, 1.1), (2, 62, -14, 1.2), (20, 66, 10, 0.9), (-14, 64, 12, 0.9)):
    cloud(ZOE_UP[0] + x, y, ZOE_UP[1] + z, s)
# SPLASH
def splash():
    rnd = random.Random(7)
    for k in range(14):
        a = k * 2 * math.pi / 14
        r = rnd.uniform(2.0, 4.2)
        ball((PX + r * math.cos(a), 2.4 + rnd.uniform(0.3, 3.5), PZ - 3.6 + r * math.sin(a) * 0.6), rnd.uniform(1.0, 1.8), [(250, 250, 255), (150, 210, 250)][k % 2])
    ball((PX, 3.6, PZ - 3.6), 3.6, (220, 240, 255))
group_parts("splash", splash)
GROUPS["splash"] = {"type": "scale", "base": [PX, 2.0, PZ - 3.6], "track": [[0, 0], [T_SPLASH - 0.001, 0], [T_SPLASH, 0.4], [T_SPLASH + 0.12, 1.25], [T_SPLASH + 0.45, 1.0], [T_SPLASH + 0.8, 0]]}
group_parts("dog_pool", lambda: place(dog_parts(), PX - 2.6, 1.0, PZ - 5.6, 160))
shown("dog_pool", T_SPLASH, 99)

# ================================================================== the moon surface (MOON)
OX, OY, OZ = MOON
block((OX, 0.1, OZ - 10), (90, 0.2, 80), (175, 175, 180), "Concrete")
# the Earth (behind, high) — seen in the shots that look toward -Z
ball((OX + 26, 46, OZ - 160), 40, (50, 110, 220), "Neon")
for dx, dy in ((-6, 6), (8, -4), (2, 12), (-10, -8)):
    ball((OX + 26 + dx, 46 + dy, OZ - 140.5), 10, (70, 170, 80), "Neon")
# moon mail (dad)
MAILB = (OX - 26.0, OZ - 2.0)
block((MAILB[0], 1.8, MAILB[1]), (0.3, 3.2, 0.3), (60, 60, 65), "Metal")
block((MAILB[0], 3.7, MAILB[1]), (1.2, 1.0, 1.8), (200, 40, 50), "Metal")
sign((MAILB[0], 5.2, MAILB[1]), (3.4, 0.8, 0.12), "MOON MAIL", WHITE, (200, 40, 50), yaw=180)
for k in range(3):
    block((MAILB[0] + 1.6 + k * 0.9, 0.5 + 0.0, MAILB[1] - 0.4), (0.8, 0.6, 0.8), (200, 160, 110))
# grandma's 1970 flag and her moon shop ("running the whole place")
FLAG = (OX + 12.0, OZ - 8.0)
vcyl(FLAG[0], 0.2, FLAG[1], 7.0, 0.25, (200, 200, 205), "Metal")
sign((FLAG[0] + 1.9, 6.0, FLAG[1]), (3.6, 2.0, 0.1), "1970", (240, 60, 60), WHITE, yaw=180)
SHOP = (OX - 14.0, OZ - 18.0)
block((SHOP[0], 2.4, SHOP[1]), (12.0, 4.4, 3.0), (240, 240, 245))
block((SHOP[0], 4.75, SHOP[1] + 0.6), (12.8, 0.3, 4.4), (240, 120, 170))
sign((SHOP[0], 7.0, SHOP[1]), (11.0, 1.9, 0.3), "GRANDMA'S MOON", WHITE, (200, 70, 140), yaw=180)
for k in range(5):
    ball((SHOP[0] - 4.4 + k * 2.2, 5.3, SHOP[1] + 1.2), 0.9, (160, 160, 165), "Concrete")
rnd = random.Random(3)
for k in range(16):
    x, z, d = OX + rnd.uniform(-40, 40), OZ - 10 + rnd.uniform(-36, 30), rnd.uniform(3, 8)
    if (abs(x - OX) < 9 and -32 < z - OZ < 8) or (abs(x - SHOP[0]) < 10 and z - OZ < -8) or abs(x - MAILB[0]) < 5 or math.hypot(x - FLAG[0], z - FLAG[1]) < 6:
        continue
    vcyl(x, 0.2, z, 0.35, d, (155, 155, 160), "Concrete")
    vcyl(x, 0.2, z, 0.38, d * 0.7, (130, 130, 135), "Concrete")
for k in range(22):
    x, z = OX + rnd.uniform(-42, 42), OZ - 10 + rnd.uniform(-38, 30)
    if (abs(x - OX) < 10 and -32 < z - OZ < 9) or (abs(x - SHOP[0]) < 10 and z - OZ < -8) or abs(x - MAILB[0]) < 5 or math.hypot(x - FLAG[0], z - FLAG[1]) < 6:
        continue
    ball((x, 0.5, z), rnd.uniform(0.8, 2.0), (150, 150, 155), "Concrete")
# the moon's giant eye in the ground
EYE = (OX, 0.2, OZ - 26.0)
part("Ball", (EYE[0], EYE[1], EYE[2]), (18.0, 14.0, 14.0), WHITE)
for sx in (-1, 1):
    seg((EYE[0] + sx * 9.2, 0.4, EYE[2] + 1.0), (EYE[0] + sx * 3.0, 7.5, EYE[2] + 2.4), 0.6, (130, 130, 135))
def iris():
    part("Ball", (EYE[0], 4.2, EYE[2] + 6.4), (6.0, 6.0, 1.4), (220, 60, 60))
    part("Ball", (EYE[0], 4.2, EYE[2] + 6.95), (2.8, 2.8, 0.8), BLACK)
    part("Ball", (EYE[0] + 0.8, 5.0, EYE[2] + 7.25), (0.9, 0.9, 0.3), WHITE)
group_parts("iris", iris)
IR = [(0, (5.2, -0.6, -2.4)), (T_ROLLED - 0.05, (5.2, -0.6, -2.4)), (T_ROLLED + 0.5, (0, 0, 0)), (T_IT, (0, 0, 0))]
for k in range(8):
    IR.append((T_IT + 0.15 + k * 0.15, ((-2.8, 0.6, -0.6) if k % 2 == 0 else (2.8, 0.6, -0.6))))
IR.append((T_THE + 0.2, (0, 0, 0)))
smooth("iris", IR)
dust = lambda: [ball((OX - 2.0 + 1.6 * math.cos(a), 0.7, OZ - 2.0 + 1.6 * math.sin(a)), 1.4, (200, 200, 205)) for a in [k * 0.9 for k in range(7)]]
pop("land_dust", dust, (OX - 2.0, 0.4, OZ - 2.0), T_MOON, T_MOON + 0.5)
group_parts("dog_moon", lambda: place(dog_parts(), OX + 0.4, 0.2, OZ - 1.0, 210))
shown("dog_moon", T_MOON + 0.1, T_THE)

# ================================================================== Zoe's room / the house inside (ROOM)
RX, RY, RZ = ROOM
block((RX, 0.05, RZ), (30, 0.1, 24), (150, 120, 180), "SmoothPlastic")
block((RX, 7, RZ - 8.2), (30, 14, 0.4), (250, 225, 235))
block((RX - 12.2, 7, RZ), (0.4, 14, 24), (250, 225, 235))
block((RX + 12.2, 7, RZ), (0.4, 14, 24), (250, 225, 235))
# window with the moon outside
block((RX - 6.0, 6.5, RZ - 7.95), (6.0, 5.0, 0.12), WHITE)
block((RX - 6.0, 6.5, RZ - 7.85), (5.2, 4.2, 0.06), (25, 30, 70))
ball((RX - 4.8, 7.6, RZ - 7.8), 1.4, (240, 238, 215), "Neon")
block((RX - 6.0, 6.5, RZ - 7.78), (0.2, 4.2, 0.04), WHITE)
# bed
block((RX + 5.0, 1.0, RZ - 5.0), (5.0, 1.4, 6.0), (250, 250, 250))
block((RX + 5.0, 1.8, RZ - 4.6), (4.8, 0.3, 5.0), (240, 120, 170))
block((RX + 5.0, 3.0, RZ - 7.8), (5.4, 4.0, 0.4), (150, 100, 180))
block((RX + 5.0, 2.0, RZ - 7.2), (3.0, 0.5, 1.0), WHITE)
# poster + clock
sign((RX + 1.0, 9.6, RZ - 7.9), (6.4, 1.6, 0.2), "BEDTIME 9:00", WHITE, (60, 80, 160), yaw=180)
block((RX + 9.2, 5.6, RZ - 7.9), (3.2, 1.6, 0.3), (30, 30, 35))
sign((RX + 9.2, 5.6, RZ - 7.7), (2.8, 1.2, 0.1), "9:15", (60, 240, 120), (30, 30, 35), yaw=180)
# mom's kitchen corner (same room, the other side)
block((RX - 8.0, 1.5, RZ + 2.0), (4.0, 3.0, 6.0), (230, 230, 225))
block((RX - 8.0, 3.05, RZ + 2.0), (4.2, 0.1, 6.2), (90, 90, 95))
vcyl(RX - 8.0, 3.1, RZ + 0.5, 0.8, 1.0, (200, 60, 60), "Metal")
save(__file__)
