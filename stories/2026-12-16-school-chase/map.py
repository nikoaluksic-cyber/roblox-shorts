import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1717)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_MARCUS, T_COUGH, T_DING, T_THE1, T_SO = w(13), w(16), w(18), w(20), w(26)
T_SAID, T_AND, T_WENT = w(32), w(37), w(38)
T_STOOD, T_STOMP, T_IT, T_IT2, T_THEN2, T_SPLASH, T_THE5 = w(46), w(48), w(50), w(54), w(61), w(68), w(69)
T_JADEN3, T_THE6, T_SO3, T_HE, T_AND4, T_THE7, T_PLUS, T_BUT, T_AND5 = w(74), w(76), w(83), w(91), w(94), w(99), w(106), w(110), w(115)
T_SIT = 21.6
T_HOME = T_THE7 + 1.55

BRICK, CREAM, DARK = (190, 80, 60), (238, 235, 225), (30, 30, 32)
CX_, CZ_ = CLASS
MRX, MRZ = MROOM
MHX, MHZ = MHOUSE
JRX, JRZ = JROOM
WX, WZ = WP
HX, HZ = HWY
BX, BZ = BEACH
SAX, SAZ = SCHOOL_HOME
SBX, SBZ = MHX, MHZ + 4.0


# ================================================================== the walking school
def school_body(bx, bz, s):
    """s=+1 faces +Z, s=-1 faces -Z; feet centre at (bx, 0, bz)"""
    fz, sy, L = bz + s * 6.0, (180 if s > 0 else 0), LEGH
    block((bx, L + 6.0, bz), (20, 12, 12), BRICK, "Brick")
    block((bx, L + 12.4, bz), (21, 0.8, 13), CREAM)
    block((bx, L + 0.4, bz), (20.6, 0.8, 12.6), (200, 195, 185))
    block((bx, L + 14.4, bz), (3.4, 3.2, 3.4), CREAM)
    block((bx, L + 16.3, bz), (4.2, 0.6, 4.2), (60, 90, 160))
    ball((bx, L + 14.2, bz + s * 1.75), 1.2, (230, 190, 60), "Metal")
    vcyl(bx + 8.5, L + 12.8, bz - s * 4.0, 4.0, 0.2, (210, 210, 210), "Metal")
    block((bx + 9.4, L + 16.2, bz - s * 4.0), (1.6, 1.0, 0.08), (220, 40, 40))
    sign((bx, L + 10.5, fz + s * 0.06), (8.0, 1.5, 0.1), "SCHOOL", (255, 255, 255), (40, 90, 170), yaw=sy)
    for ex in (-4.6, 4.6):                               # eyes = the two upper windows
        block((bx + ex, L + 7.4, fz + s * 0.05), (3.6, 2.8, 0.1), (255, 255, 255))
        block((bx + ex, L + 7.1, fz + s * 0.12), (1.3, 1.3, 0.06), (20, 20, 25))
    for wx in (-8.0, -5.2, 5.2, 8.0):
        block((bx + wx, L + 3.4, fz + s * 0.05), (2.2, 2.4, 0.1), (250, 250, 250))
        block((bx + wx, L + 3.4, fz + s * 0.12), (1.8, 2.0, 0.06), GLASS, "Glass")
    block((bx, L + 2.3, fz + s * 0.05), (4.4, 4.6, 0.1), (250, 250, 250))       # the door
    block((bx, L + 2.2, fz + s * 0.12), (3.8, 4.3, 0.06), (90, 55, 35))
    block((bx, L + 2.2, fz + s * 0.17), (0.1, 4.3, 0.04), (60, 35, 20))
    for sx_ in (-1, 1):
        for wz in (-3.0, 3.0):
            block((bx + sx_ * 10.05, L + 5.5, bz + wz), (0.1, 2.4, 2.2), GLASS, "Glass")


def brows(bx, bz, s, mood):
    fz = bz + s * 6.0
    for ex in (-4.6, 4.6):
        sg = 1 if ex > 0 else -1
        if mood == "angry":
            block((bx + ex, LEGH + 9.25, fz + s * 0.18), (3.9, 0.7, 0.1), DARK, "SmoothPlastic", (0, 0, 20 * sg))
        else:
            block((bx + ex, LEGH + 9.6, fz + s * 0.18), (3.4, 0.6, 0.1), DARK, "SmoothPlastic", (0, 0, -14 * sg))
            ball((bx + ex * 1.55, LEGH + 5.9, fz + s * 0.2), 1.3, (250, 150, 170))     # rosy cheeks


def leg(bx, bz, s, x):
    block((bx + x, LEGH / 2 + 0.5, bz), (3.0, LEGH - 1.0, 3.0), (120, 120, 130), "Concrete")
    block((bx + x, 0.5, bz + s * 0.8), (3.8, 1.0, 5.0), (60, 60, 70))


def school_shades(bx, bz):
    fz = bz + 6.0
    for ex in (-4.6, 4.6):
        block((bx + ex, LEGH + 7.4, fz + 0.3), (4.4, 3.2, 0.2), (20, 20, 25))
    block((bx, LEGH + 8.4, fz + 0.3), (14.0, 0.5, 0.2), (20, 20, 25))


def pos_at(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, pa), (b, pb) in zip(keys, keys[1:]):
        if t <= b:
            u = (t - a) / max(1e-6, b - a)
            return tuple(pa[i] + (pb[i] - pa[i]) * u for i in range(3))
    return keys[-1][1]


def win(keys, wins):
    out = [] if wins[0][0] <= 0 else [(0, None)]
    for a, b in wins:
        if a > 0:
            out.append((a - 0.001, None))
        out.append((a, pos_at(keys, a)))
        out += [(t, o) for t, o in keys if a < t < (b if b is not None else 1e9)]
        if b is not None:
            out += [(b, pos_at(keys, b)), (b + 0.001, None)]
    return out


def stand(x, z):
    return (x - SAX, 0.0, z - SAZ)


def sit(x, y, z):
    return (x - SAX, y - LEGH, z - SAZ)


# the giant slide (top at the tower, z WZ-45, y 16; bottom z WZ-8, y 1)
SL_Z0, SL_Y0, SL_Z1, SL_Y1 = WZ - 45.0, 16.0, WZ - 8.0, 1.0
SL_A = math.degrees(math.atan2(SL_Y0 - SL_Y1, SL_Z1 - SL_Z0))
ys = lambda z: SL_Y0 + (z - SL_Z0) * (SL_Y1 - SL_Y0) / (SL_Z1 - SL_Z0)

SK = [(0, stand(SAX, -14.0)), (T_MARCUS, stand(SAX, -6.0)), (T_SO, stand(SAX, -6.0)), (T_SO + 0.001, sit(SAX, 0, SAZ)),
      (T_STOOD, sit(SAX, 0, SAZ)), (T_STOOD + 0.45, stand(SAX, SAZ)), (T_STOMP, stand(SAX, SAZ)), (T_IT, stand(SAX, 2.0)),
      (T_IT + 0.001, stand(HX, -20.0)), (T_IT2, stand(HX, 14.0)), (T_IT2 + 0.001, stand(HX, 27.5)), (T_THEN2, stand(HX, 27.5)),
      (T_THEN2 + 0.001, sit(WX, ys(WZ - 39.0) - 0.4, WZ - 39.0)), (T_THEN2 + 0.35, sit(WX, ys(WZ - 39.0) - 0.4, WZ - 39.0)),
      (T_SPLASH - 0.2, sit(WX, ys(WZ - 15.0) - 0.4, WZ - 15.0)), (T_SPLASH, sit(WX, -4.0, WZ + 5.0)), (T_JADEN3, sit(WX, -4.0, WZ + 5.0)),
      (T_JADEN3 + 0.001, stand(PX, -34.0)), (T_THE6, stand(PX, -26.0)), (T_SO3, stand(PX, 12.0)), (T_SO3 + 0.5, stand(PX, 16.0)),
      (T_SIT, stand(PX, 16.0)), (T_SIT + 0.6, sit(PX, 0, 16.0)), (T_THE7, sit(PX, 0, 16.0)),
      (T_THE7 + 0.001, stand(SAX, -38.0)), (T_HOME, stand(SAX, SAZ)), (T_AND5, stand(SAX, SAZ)), (T_AND5 + 0.001, stand(BX, BZ - 16.0))]
WALK = [(0, T_MARCUS), (T_STOMP, T_IT2), (T_JADEN3 + 0.001, T_SO3 + 0.5), (T_THE7 + 0.001, T_HOME)]
STILL = [(T_MARCUS + 0.001, T_SO), (T_STOOD, T_STOMP - 0.001), (T_IT2 + 0.001, T_THEN2), (T_SO3 + 0.501, T_SIT + 0.6), (T_HOME + 0.001, None)]

group_parts("sa_body", school_body, SAX, SAZ, 1)
smooth("sa_body", SK)
group_parts("sa_angry", brows, SAX, SAZ, 1, "angry")
smooth("sa_angry", win(SK, [(0, T_THE7)]))
group_parts("sa_happy", brows, SAX, SAZ, 1, "happy")
smooth("sa_happy", win(SK, [(T_THE7, None)]))
group_parts("sa_shades", school_shades, SAX, SAZ)
smooth("sa_shades", win(SK, [(T_AND5 + 0.001, None)]))
for nm, x, amp in (("sa_lw", -5.0, 26), ("sa_rw", 5.0, -26)):
    wag(nm, lambda x=x: leg(SAX, SAZ, 1, x), (SAX + x, LEGH, SAZ), 0, amp=amp, freq=1.7, axis="x", keys=win(SK, WALK))
group_parts("sa_legs", lambda: [leg(SAX, SAZ, 1, x) for x in (-5.0, 5.0)])
smooth("sa_legs", win(SK, STILL))

# school B: at Marcus's door, facing the house (-Z)
BK = [(0, (0.0, 0.0, 0.0))]
for nm, fn in (("sb_body", lambda: school_body(SBX, SBZ, -1)), ("sb_angry", lambda: brows(SBX, SBZ, -1, "angry")),
               ("sb_legs", lambda: [leg(SBX, SBZ, -1, x) for x in (-5.0, 5.0)])):
    group_parts(nm, fn)
    shown(nm, T_THE1, T_SO)

# ================================================================== world ground
block((450, -0.5, 0), (2400, 1, 700), (98, 165, 72), "Grass")


def palm(x, z, h=10.0):
    for k in range(5):
        block((x + k * 0.12, 0.9 + k * (h / 5), z), (0.9, h / 5 + 0.1, 0.9), (150, 110, 70), "Wood", (0, 0, -3 * k))
    for k in range(6):
        a = k * 60
        place([("Block", (0, 0, 2.2), (1.0, 0.2, 4.6), (70, 170, 70), "SmoothPlastic", (22, 0, 0))], x + 0.6, h + 1.0, z, a)
    ball((x + 0.6, h + 0.8, z), 1.0, (120, 80, 40))


# ================================================================== the school lot
block((0, 0.03, -6), (64, 0.06, 40), (85, 85, 92), "Asphalt")
for k in range(7):
    block((-24 + k * 3.2 if k < 3 else 15 + (k - 3) * 3.2, 0.07, -18), (0.3, 0.02, 5), (245, 245, 245))
road(-140, 22, 140, 22, 14)
sidewalk(-140, 13, 140, 13, 4)
for fx in range(-30, 31, 3):
    block((fx, 1.6, -48), (0.3, 3.2, 0.3), (250, 250, 250))
block((0, 2.6, -48), (60, 0.3, 0.2), (250, 250, 250))
block((0, 1.2, -48), (60, 0.3, 0.2), (250, 250, 250))
vcyl(18, 0.1, 4, 16, 0.35, (210, 210, 215), "Metal")
block((19.5, 15.0, 4), (3.0, 2.0, 0.1), (60, 90, 200))
sign((-18, 3.2, 9.8), (8.0, 2.2, 0.2), "TOWN SCHOOL", (255, 255, 255), (40, 90, 170), yaw=180)
for sx_ in (-1, 1):
    block((-18 + sx_ * 3.0, 1.1, 9.35), (0.5, 2.2, 0.5), (90, 90, 95))
for k in range(9):
    plain_tree(-60 + k * 15 + random.uniform(-3, 3), random.uniform(-70, -55), random.uniform(1.1, 1.5))
for x in (-32, 30, 40, -42):
    plain_tree(x, random.uniform(-20, 0), 1.2)
for i in range(16):
    cloud(random.uniform(-150, 1400), random.uniform(60, 90), random.uniform(-200, -80), random.uniform(1.0, 1.6))

# ================================================================== Marcus's living room
block((MRX, -0.4, MRZ), (24, 1, 18), (180, 140, 100), "WoodPlanks")
block((MRX, 0.11, MRZ + 1), (10, 0.02, 7), (120, 60, 70))
block((MRX, 7, MRZ - 8.25), (24, 14, 0.5), (230, 210, 170))
for sx_ in (-1, 1):
    block((MRX + sx_ * 11.75, 7, MRZ - 1), (0.5, 14, 14), (230, 210, 170))
block((MRX, 1.0, MRZ - 4.4), (8.0, 1.2, 3.0), (70, 110, 170))          # couch seat, top 1.6
block((MRX, 2.4, MRZ - 6.2), (8.0, 2.8, 0.8), (60, 95, 150))
for sx_ in (-1, 1):
    block((MRX + sx_ * 4.4, 1.5, MRZ - 4.6), (0.8, 2.2, 3.4), (60, 95, 150))
block((MRX, 7.0, MRZ - 7.95), (5.0, 3.4, 0.1), (130, 90, 50))
block((MRX, 7.0, MRZ - 7.88), (4.4, 2.8, 0.06), (120, 190, 230))
block((MRX + 7.0, 1.2, MRZ - 5.0), (2.2, 2.4, 2.2), (150, 100, 60))     # side table + tissues
block((MRX + 7.0, 2.8, MRZ - 5.0), (1.4, 0.8, 0.9), (120, 180, 230))
block((MRX + 7.0, 3.35, MRZ - 5.0), (0.5, 0.3, 0.3), (255, 255, 255))
vcyl(MRX - 7.5, 0.1, MRZ - 5.5, 5.5, 0.25, (60, 60, 65), "Metal")
block((MRX - 7.5, 6.0, MRZ - 5.5), (1.8, 1.4, 1.8), (250, 230, 170), "Neon")
bubble("b_cough", MRX + 2.6, 5.4, MRZ - 4.2, "COUGH COUGH...", T_COUGH, T_DING, wd=5.2, tail=-1)

# ================================================================== Marcus's house
nice_house(MHX, (170, 210, 240), (70, 80, 110), z=-20.0)
yard(MHX)
block((MHX, 0.08, -9), (3, 0.06, 6), (200, 200, 205), "Concrete")
road(MHX - 80, 22, MHX + 80, 22, 14)
for x in (MHX - 26, MHX + 26):
    nice_house(x, (240, 220, 180) if x < MHX else (220, 200, 230), (150, 80, 60), z=-20.0)
bubble("b_ding", MHX - 3.4, 9.2, -12.3, "DING DONG!", T_DING, T_THE1 + 0.25, wd=4.6, tail=1)

# ================================================================== classroom
block((CX_, -0.4, CZ_ + 1.5), (32, 1, 26), (200, 180, 140), "WoodPlanks")
block((CX_, 7, CZ_ - 10.25), (32, 14, 0.5), (240, 230, 200))
block((CX_, 7, CZ_ + 13.25), (32, 14, 0.5), (200, 225, 240))
for sx_ in (-1, 1):
    block((CX_ + sx_ * 16.25, 7, CZ_ + 1.5), (0.5, 14, 26), (200, 225, 240))
block((CX_, 5.4, CZ_ - 9.95), (14, 5, 0.1), (60, 50, 40))
block((CX_, 5.4, CZ_ - 9.88), (13, 4.2, 0.06), (40, 80, 60))
sign((CX_, 5.6, CZ_ - 9.83), (10, 1.6, 0.04), "NO SKIPPING!", (250, 250, 250), (40, 80, 60), yaw=180)
for k, (txt, c) in enumerate((("ABC", (240, 90, 90)), ("2+2=4", (90, 160, 240)), ("READ!", (250, 200, 60)))):
    sign((CX_ - 9 + k * 9, 8.6, CZ_ + 12.95), (5.0, 2.6, 0.1), txt, (255, 255, 255), c, yaw=0)
for k in range(3):
    block((CX_ - 9 + k * 9, 4.4, CZ_ + 12.95), (5.0, 3.6, 0.1), (250, 250, 250))
    block((CX_ - 9 + k * 9, 4.4, CZ_ + 12.88), (4.4, 3.0, 0.06), GLASS, "Glass")
sign((CX_ + 12, 11.0, CZ_ + 12.95), (5.0, 1.4, 0.1), "CLASS 4B", (255, 255, 255), (120, 70, 200), yaw=0)
for k in range(5):
    block((CX_ - 15.6 + 0.2, 2.0, CZ_ - 6 + k * 3.2), (0.6, 4.0, 2.8), [(240, 90, 90), (90, 160, 240), (250, 200, 60), (90, 200, 120), (200, 120, 230)][k])
block((CX_ + 9.5, 1.4, CZ_ - 6.5), (5.0, 2.8, 2.6), (150, 100, 60))     # teacher's desk
block((CX_ + 9.5, 2.95, CZ_ - 6.5), (5.4, 0.2, 3.0), (130, 85, 50))
ball((CX_ + 8.5, 3.45, CZ_ - 6.5), 0.8, (220, 40, 40))                    # an apple
for nm, (dx, dz) in DESKS.items():
    x, z = CX_ + dx, CZ_ + dz
    block((x, 1.5, z + 0.2), (1.8, 0.2, 1.8), (90, 140, 200))             # chair seat (top 1.6)
    block((x, 2.5, z + 1.05), (1.8, 1.8, 0.2), (90, 140, 200))
    for lx in (-0.75, 0.75):
        for lz in (-0.55, 0.95):
            block((x + lx, 0.7, z + lz), (0.15, 1.4, 0.15), (80, 80, 85), "Metal")
    block((x, 2.55, z - 1.75), (2.8, 0.2, 1.7), (220, 190, 140))           # desk top (2.65)
    block((x, 1.3, z - 2.5), (2.8, 2.3, 0.15), (200, 170, 120))
    for lx in (-1.3, 1.3):
        block((x + lx, 1.25, z - 1.2), (0.15, 2.4, 0.15), (80, 80, 85), "Metal")
JDX, JDZ = CX_ + DESKS["jaden"][0], CZ_ + DESKS["jaden"][1]
group_parts("aura", lambda: sign((JDX, 6.0, JDZ - 0.6), (5.4, 1.6, 0.2), "+1000 AURA", (40, 30, 10), (250, 210, 60), yaw=0))
shown("aura", T_PLUS + 0.1, T_BUT)
poof("p_aura", JDX, 4.2, JDZ - 0.8, T_PLUS + 0.1, 0.8, 0.5)

# ================================================================== Jaden's bedroom
block((JRX, -0.4, JRZ), (24, 1, 18), (160, 120, 90), "WoodPlanks")
block((JRX, 0.11, JRZ + 1), (9, 0.02, 7), (90, 200, 190))
block((JRX, 7, JRZ - 8.25), (24, 14, 0.5), (250, 200, 120))
for sx_ in (-1, 1):
    block((JRX + sx_ * 11.75, 7, JRZ - 1), (0.5, 14, 14), (250, 200, 120))
block((JRX - 6.5, 1.0, JRZ - 4.8), (5.6, 1.6, 6.0), (60, 120, 220))     # bed
block((JRX - 6.5, 2.0, JRZ - 7.6), (5.6, 3.0, 0.5), (120, 80, 50))
block((JRX - 7.6, 2.0, JRZ - 6.6), (2.2, 0.5, 1.6), (250, 250, 250))
sign((JRX + 1.0, 7.4, JRZ - 7.95), (6.0, 3.2, 0.1), "WATERPARK!!", (255, 255, 255), (40, 150, 230), yaw=180)
block((JRX + 7.0, 6.6, JRZ - 7.95), (4.4, 3.6, 0.1), (250, 250, 250))
block((JRX + 7.0, 6.6, JRZ - 7.88), (3.8, 3.0, 0.06), GLASS, "Glass")
block((JRX + 7.5, 1.6, JRZ - 6.0), (3.2, 3.2, 2.0), (230, 230, 235))   # dresser
bubble("b_flu", JRX - 2.4, 5.6, JRZ - 3.4, "I HAVE THE FLU...", T_SAID, T_AND, wd=5.8, tail=-1)

# ================================================================== waterpark
block((WX, 0.0, WZ + 2), (70, 0.2, 76), (225, 225, 215), "Concrete")      # deck, top 0.1
block((WX, 0.12, WZ + 6), (34, 0.2, 26), (70, 170, 230))                  # pool water, top 0.22
for (px_, pz_, sx_, sz_) in ((WX, WZ - 7.6, 36, 1.2), (WX, WZ + 19.6, 36, 1.2), (WX - 17.6, WZ + 6, 1.2, 28.4), (WX + 17.6, WZ + 6, 1.2, 28.4)):
    block((px_, 0.25, pz_), (sx_, 0.3, sz_), (250, 250, 250))
block((WX, 8.0, WZ - 50.5), (28, 16, 10), (250, 200, 60))                 # slide tower
block((WX, 16.3, WZ - 50.5), (28.4, 0.6, 10.4), (230, 90, 60))
for k in range(8):
    block((WX + 15.5, 1.0 + k * 2.0, WZ - 55 + k * 1.2), (3, 0.5, 1.2), (240, 240, 240))
block((WX, 20.0, WZ - 46.0), (16, 4.0, 0.4), (40, 150, 230))
sign((WX, 20.0, WZ - 45.75), (14, 3.0, 0.1), "MEGA SLIDE", (255, 255, 255), (40, 150, 230), yaw=180)
for sx_ in (-1, 1):
    vcyl(WX + sx_ * 7.5, 16.6, WZ - 46.0, 1.5, 0.4, (200, 200, 200), "Metal")
SL_L = math.hypot(SL_Z1 - SL_Z0, SL_Y0 - SL_Y1)
SL_C = ((SL_Z0 + SL_Z1) / 2, (SL_Y0 + SL_Y1) / 2)
block((WX, SL_C[1] - 0.3, SL_C[0]), (24, 0.6, SL_L), (250, 120, 60), "SmoothPlastic", (SL_A, 0, 0))
block((WX, SL_C[1] + 0.03, SL_C[0]), (23, 0.05, SL_L), (130, 210, 250), "SmoothPlastic", (SL_A, 0, 0))
for sx_ in (-1, 1):
    block((WX + sx_ * 12.3, SL_C[1] + 1.2, SL_C[0]), (0.6, 3.0, SL_L), (250, 220, 60), "SmoothPlastic", (SL_A, 0, 0))
for zz in (WZ - 34.0, WZ - 22.0):
    for sx_ in (-1, 1):
        vcyl(WX + sx_ * 10.5, 0.1, zz, ys(zz) - 1.0, 0.8, (230, 230, 230), "Metal")
for x, z in ((WX - 26, WZ - 10), (WX + 26, WZ - 12), (WX - 28, WZ + 22), (WX + 30, WZ + 30), (WX - 30, WZ + 36), (PX - 16, -20), (PX + 16, -6), (PX - 16, 14), (PX + 18, 46), (PX - 16, 44)):
    palm(x, z)
sign((WX - 22, 5.0, WZ + 38.0), (10, 2.4, 0.2), "SPLASH PARK", (255, 255, 255), (230, 70, 120), yaw=180)
for sx_ in (-1, 1):
    vcyl(WX - 22 + sx_ * 5.5, 0.1, WZ + 38.0, 6.0, 0.5, (250, 250, 250))
# lounge chairs (Jaden's at LOUNGE)
for k, lx in enumerate((WX + 16.0, WX + 20.0, WX + 24.0)):
    block((lx, 1.05, WZ + 26.0), (2.2, 0.3, 5.0), [(250, 250, 250), (240, 120, 160), (250, 250, 250)][k])
    block((lx, 2.0, WZ + 23.2), (2.2, 2.4, 0.3), [(250, 250, 250), (240, 120, 160), (250, 250, 250)][k], "SmoothPlastic", (-25, 0, 0))
    for lz in (WZ + 24.0, WZ + 28.0):
        block((lx, 0.5, lz), (2.0, 0.8, 0.2), (200, 200, 205), "Metal")
vcyl(WX + 27.5, 0.1, WZ + 24.0, 8.0, 0.3, (240, 240, 240))
for k in range(8):
    place([("Block", (0, 0, 2.4), (2.2, 0.3, 4.8), (240, 90, 90) if k % 2 == 0 else (250, 250, 250), "SmoothPlastic", (-18, 0, 0))], WX + 27.5, 8.0, WZ + 24.0, k * 45)


def splashes():
    rr = random.Random(5)
    for k in range(30):
        a = rr.uniform(0, 2 * math.pi)
        r = rr.uniform(9, 15)
        ball((WX + math.cos(a) * r, 1.0 + rr.uniform(0, 6), WZ + 5 + math.sin(a) * r * 0.8), rr.uniform(1.6, 3.2), (220, 240, 255))


group_parts("splash", splashes)
GROUPS["splash"] = {"type": "scale", "base": [WX, 0.2, WZ + 5], "track": [[0, 0], [T_SPLASH - 0.05, 0], [T_SPLASH + 0.1, 0.8], [T_SPLASH + 0.45, 1.15], [T_THE5, 1.2], [T_THE5 + 0.01, 0]]}
# beach ball at recess
group_parts("bball", lambda: ball((WX - 8.5, 1.4, WZ + 24.0), 1.6, (250, 70, 70)))
bk = [(0, None), (T_THE5 - 0.001, None)]
t, k = T_THE5, 0
while t < T_JADEN3:
    bk.append((t, (k % 2 * 5.0, 1.0, 0)))
    bk.append((t + 0.3, (2.5, 4.0, 0)))
    t += 0.6
    k += 1
bk.append((T_JADEN3, None))
smooth("bball", bk)
# chase path
block((PX, 0.08, 0), (14, 0.16, 110), (215, 200, 170), "Concrete")

# ================================================================== highway + red light
road(HX - 160, 0, HX + 160, 0, 28)
for z in (-7.0, 7.0):
    for k in range(40):
        block((HX - 156 + k * 8, 0.11, z), (3.5, 0.02, 0.4), (250, 250, 250))
road(HX - 160, 44, HX + 160, 44, 14)
sidewalk(HX - 160, 35, HX + 160, 35, 4)
sidewalk(HX - 160, 53, HX + 160, 53, 4)
for k in range(8):
    block((HX - 7.7 + k * 2.2, 0.13, 44), (1.2, 0.02, 12), (250, 250, 250))


def car(x, z, c, yaw=0):
    place([("Block", (0, 1.3, 0), (6.6, 1.6, 3.4), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.6, 1.4, 3.0), c, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.3, 2.8, 0), (3.2, 1.1, 3.06), (150, 200, 230), "Glass", (0, 0, 0)),
           ("Block", (3.32, 1.4, 1.0), (0.05, 0.5, 0.7), (255, 250, 200), "Neon", (0, 0, 0)),
           ("Block", (3.32, 1.4, -1.0), (0.05, 0.5, 0.7), (255, 250, 200), "Neon", (0, 0, 0))]
          + [("Cylinder", (wx, 0.6, wz), (0.6, 1.2, 1.2), (30, 30, 30), "SmoothPlastic", (0, 90, 0)) for wx in (-2.2, 2.2) for wz in (-1.75, 1.75)], x, 0, z, yaw)


for (x, z, c) in ((HX - 16, -10.5, (230, 60, 50)), (HX + 18, -3.5, (60, 120, 220)), (HX - 22, 3.5, (250, 200, 60)), (HX, 10.5, (90, 200, 120)),
                  (HX + 30, 10.5, (240, 240, 240)), (HX - 36, -3.5, (150, 80, 200)), (HX + 40, -10.5, (40, 40, 45))):
    car(x, z, c)
group_parts("car1", car, HX - 70, 47.5, (220, 60, 160))
smooth("car1", [(0, None), (T_IT2 - 0.001, None), (T_IT2, (0, 0, 0)), (T_THEN2, (140, 0, 0)), (T_THEN2 + 0.001, None)])
group_parts("car2", car, HX + 70, 40.5, (60, 160, 230), 180)
smooth("car2", [(0, None), (T_IT2 - 0.001, None), (T_IT2 + 0.5, (0, 0, 0)), (T_THEN2, (-100, 0, 0)), (T_THEN2 + 0.001, None)])
TLX, TLZ = HX + 13.0, 34.0
vcyl(TLX, 0.3, TLZ, 13.0, 0.5, (60, 60, 65), "Metal")
block((TLX, 11.3, TLZ), (1.8, 5.0, 1.8), (40, 40, 40))
for sz_ in (-1, 1):
    ball((TLX, 12.9, TLZ + sz_ * 0.9), 1.2, (255, 40, 40), "Neon")
    ball((TLX, 11.3, TLZ + sz_ * 0.9), 1.2, (90, 80, 25))
    ball((TLX, 9.7, TLZ + sz_ * 0.9), 1.2, (25, 70, 35))
for k in range(6):
    plain_tree(HX - 70 + k * 28, random.uniform(-40, -26), random.uniform(1.1, 1.4))
for k, x in enumerate((HX - 40, HX - 20, HX + 34)):
    nice_house(x, [(240, 220, 180), (200, 230, 200), (220, 200, 240)][k], (120, 70, 60), z=72.0)

# ================================================================== beach
block((BX, 0.02, BZ), (160, 0.2, 130), (240, 220, 160))                   # sand top 0.12
block((BX, 0.06, BZ - 75), (320, 0.3, 80), (60, 140, 220))                # ocean top 0.21
for k in range(9):
    block((BX - 60 + k * 15, 0.23, BZ - 36.5 - (k % 3) * 1.2), (9, 0.04, 1.0), (240, 250, 255))
block((BX, 0.15, BZ + 0.6), (2.6, 0.06, 4.6), (240, 80, 120))            # towel top 0.18
for k in range(3):
    block((BX, 0.19, BZ - 1.0 + k * 1.6), (2.6, 0.02, 0.4), (255, 255, 255))
vcyl(BX + 7.0, 0.1, BZ + 2.0, 7.0, 0.25, (240, 240, 240))
for k in range(8):
    place([("Block", (0, 0, 2.0), (1.8, 0.25, 4.0), (60, 150, 230) if k % 2 == 0 else (250, 250, 250), "SmoothPlastic", (-18, 0, 0))], BX + 7.0, 7.0, BZ + 2.0, k * 45)
vcyl(BX - 3.6, 0.1, BZ + 1.4, 1.0, 1.0, (250, 90, 60))                    # bucket
block((BX - 2.4, 0.4, BZ + 2.4), (0.2, 0.8, 0.2), (60, 130, 230))
for x, z in ((BX - 22, BZ - 12), (BX + 20, BZ - 8), (BX - 30, BZ + 10), (BX + 28, BZ + 14)):
    palm(x, z, 11)

save(__file__)
