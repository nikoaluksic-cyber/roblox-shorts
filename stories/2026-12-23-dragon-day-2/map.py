import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2323)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_HOOK = 1.25
WHITE, BLACK = (250, 250, 250), (20, 20, 25)
POPG, POPB, POPW = (110, 210, 90), (240, 230, 150), (80, 170, 220)
REDD, REDB, REDW = (210, 50, 40), (250, 170, 60), (150, 30, 30)


def dragon_parts(s, body, belly, wing, fire=False, flat=False):
    """a blocky dragon, local +Z is the front, feet at y 0"""
    p = [("Block", (0, 0.9, 0), (1.2, 1.0, 1.6), body), ("Block", (0, 0.85, 0.35), (0.9, 0.8, 0.9), belly),
         ("Block", (0, 1.75, 0.75), (1.0, 0.9, 0.9), body), ("Block", (0, 1.55, 1.35), (0.7, 0.5, 0.5), body),
         ("Block", (0, 1.4, 1.62), (0.6, 0.12, 0.08), BLACK),
         ("Block", (0, 1.0, -1.0), (0.5, 0.45, 0.8), body), ("Block", (0, 0.8, -1.6), (0.3, 0.3, 0.6), body),
         ("Block", (0, 0.95, -1.95), (0.5, 0.12, 0.35), belly)]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.27, 1.95, 1.2), (0.28, 0.32, 0.1), WHITE), ("Ball", (sx * 0.27, 1.93, 1.26), (0.14, 0.18, 0.06), BLACK),
              ("Block", (sx * 0.3, 2.35, 0.55), (0.14, 0.4, 0.14), belly, "SmoothPlastic", (-25, 0, 0)),
              ("Block", (sx * 0.38, 0.3, 0.45), (0.32, 0.6, 0.36), body), ("Block", (sx * 0.38, 0.3, -0.45), (0.32, 0.6, 0.36), body),
              ("Block", (sx * 1.0, 1.55, -0.1), (1.1, 0.1, 0.9), wing, "SmoothPlastic", (0, 0, sx * 25))]
    if fire:
        p += [("Ball", (0, 1.5, 2.2), (0.7, 0.7, 0.9), (255, 160, 40), "Neon"), ("Ball", (0, 1.5, 2.9), (0.55, 0.55, 0.7), (255, 220, 80), "Neon")]
    out = []
    for q in p:
        pos, size = list(v * s for v in q[1]), list(v * s for v in q[2])
        if flat:
            pos[1] *= 0.25
            size[1] *= 0.3
            size[0] *= 1.25
        out.append((q[0], tuple(pos), tuple(size), q[3], q[4] if len(q) > 4 else "SmoothPlastic", q[5] if len(q) > 5 else (0, 0, 0)))
    return out


def popd(gid, x, y, z, yaw, s=0.55, keys=None, t0=None, t1=None, **kw):
    group_parts(gid, lambda: place(dragon_parts(s, POPG, POPB, POPW, **kw), x, y, z, yaw))
    if keys is not None:
        smooth(gid, keys)
    else:
        shown(gid, t0, t1)


def egg_parts(d, c, spots):
    p = [("Ball", (0, d * 0.62, 0), (d, d * 1.25, d), c)]
    for k, (a, h) in enumerate(((0.3, 0.45), (2.2, 0.7), (4.0, 0.35), (5.3, 0.85))):
        p.append(("Ball", (math.cos(a) * d * 0.45, d * h * 1.25, math.sin(a) * d * 0.45), (d * 0.22,) * 3, spots))
    return [(q[0], q[1], q[2], q[3], "SmoothPlastic", (0, 0, 0)) for q in p]


def crack_lines(x, y, z, d, t0):
    def b():
        for k in range(6):
            a = (k - 2.5) * 0.24
            block((x + a * d, y + d * 0.65 + (0.12 if k % 2 else -0.12) * d, z + d * 0.5), (0.3 * d, 0.06 * d, 0.05), BLACK, "SmoothPlastic", (0, 0, 35 if k % 2 else -35))
    group_parts("cracks", b)
    shown("cracks", t0)


T_DRAGON, T_AND, T_PART, T_BRODY, T_MY, T_ANDB, T_ME, T_TINY, T_SNEEZE, T_I, T_THEN, T_THATS, T_SUNSETW, T_TRY1, T_OVER, T_SHE, T_ME2, T_TRY2, T_CAGE, T_POPW, T_BACK2, T_ME3 = \
    w(8), w(13), w(18), w(20), w(24), w(26), w(32), w(33), w(35), w(37), w(41), w(47), w(54), w(59), w(64), w(65), w(74), w(75), w(82), w(83), w(85), w(87)
T_TRY3, T_KABOOM, T_SUNSET, T_GRAB, T_POPG, T_GOT, T_FIZZ, T_GLOW, T_EXH, T_BUT, T_RED, T_EVERY, T_PARTE = \
    w(88), w(96), w(99), w(101), w(102), w(103), w(121), w(130), w(134), w(137), w(142), w(144), w(150)
FIZG, FIZB, FIZW = (240, 120, 150), (250, 220, 180), (250, 180, 210)
BUBC = (190, 225, 255)


def fizz_parts(s=0.5):
    return dragon_parts(s, FIZG, FIZB, FIZW)


def bubble_ball(x, y, z, d):
    part("Ball", (x, y, z), (d, d, d), BUBC, "Glass", t=0.55)


# ================================================================== the water tower + town at night, red moon (TOWER)
ground(color=(70, 120, 70))
road(-80, 22, 80, 22, w=12)
for hx in (-40.0, -20.0, 22.0, 42.0):
    nice_house(hx, random.choice([(200, 170, 220), (180, 210, 170), (240, 210, 170), (170, 200, 230)]), (90, 70, 110), z=-30.0)
for x, z in ((-14.0, 8.0), (16.0, 10.0), (-26.0, -6.0), (28.0, -4.0)):
    plain_tree(x, z)
for sx in (-1, 1):
    for sz in (-1, 1):
        vcyl(sx * 3.8, 0.0, sz * 3.8, TANK_Y0, 0.8, (150, 155, 165), "Metal")
block((0, TANK_Y0 - 0.2, 0), (9.0, 0.4, 9.0), (130, 135, 145), "Metal")
vcyl(0, TANK_Y0, 0, TANK_Y1 - TANK_Y0, TANK_D, (120, 190, 230), "Metal")
vcyl(0, TANK_Y1, 0, ROOF_Y - TANK_Y1, TANK_D + 0.6, (90, 150, 200), "Metal")
sign((0, 23.0, TANK_D / 2 + 0.25), (8.0, 2.4, 0.2), "BRICKVILLE", WHITE, (60, 110, 170), yaw=180)
MX, MY, MZ = MOON
group_parts("moon_w", lambda: [ball(MOON, 46.0, (245, 242, 215), "Neon")] + [ball((MX + dx, MY + dy, MZ + 20.5), d, (220, 216, 190), "Neon") for dx, dy, d in ((-10, 8, 8), (9, -9, 10), (14, 11, 6))])
smooth("moon_w", [(0, None), (T_HOOK - 0.001, None), (T_HOOK, (0, 0, 0)), (T_RED - 0.001, (0, 0, 0)), (T_RED, None)])
group_parts("moon_r", lambda: [ball(MOON, 46.6, (240, 50, 40), "Neon")] + [ball((MX + dx, MY + dy, MZ + 20.8), d, (190, 30, 30), "Neon") for dx, dy, d in ((-10, 8, 8), (9, -9, 10), (14, 11, 6))])
smooth("moon_r", [(0, (0, 0, 0)), (T_HOOK - 0.001, (0, 0, 0)), (T_HOOK, None), (T_RED - 0.001, None), (T_RED, (0, 0, 0))])
for x, y, z, s in ((-30, 46, -60, 1.0), (24, 52, -80, 1.2), (-60, 40, -30, 0.9)):
    cloud(x, y, z, s)
# dragons of the town fly up to the red moon (also the cold open)
FLYERS = [((-20.0, 11.0, -22.0), POPG, POPB, POPW, 0.8), ((22.0, 11.0, -22.0), FIZG, FIZB, FIZW, 0.8), ((-40.0, 11.0, -22.0), REDD, REDB, REDW, 1.6),
          ((42.0, 11.0, -22.0), (240, 200, 60), (250, 240, 180), (200, 150, 40), 1.4), ((6.0, 0.1, 12.0), (120, 120, 220), (210, 210, 250), (90, 90, 180), 1.2)]
HOOKP = [(14.0, 18.0, 12.0), (10.0, 21.0, 5.0), (17.0, 23.0, 6.0), (8.0, 16.5, 10.0), (13.0, 25.0, 1.0)]
for k, (p, c1, c2, c3, s) in enumerate(FLYERS):
    gid = f"flyer{k}"
    group_parts(gid, lambda p=p, c1=c1, c2=c2, c3=c3, s=s: place(dragon_parts(s, c1, c2, c3), p[0], p[1], p[2], 180))
    h = tuple(HOOKP[k][i] - p[i] for i in range(3))
    end = (8.0 + (k - 2) * 5.0 - p[0], 24.0 + k * 2.5 - p[1], -4.0 + k * 1.5 - p[2])
    smooth(gid, [(0, h), (T_HOOK, (h[0] - 1.5, h[1] + 2.5, h[2] - 3.0)), (T_HOOK + 0.001, None), (T_EVERY - 0.001, None), (T_EVERY, (0, 0, 0)),
                 (T_EVERY + 0.4, (0, 3.0, 0)), (T_PARTE + 1.2, end)])

# ================================================================== Finn's bedroom (ROOM) + door on the right wall
RX, RY, RZ = ROOM
block((RX, 0.05, RZ), (30, 0.1, 24), (120, 150, 200), "SmoothPlastic")
block((RX, 7, RZ - 8.2), (30, 14, 0.4), (230, 240, 225))
block((RX - 12.2, 7, RZ), (0.4, 14, 24), (230, 240, 225))
block((RX + 12.2, 7, RZ - 6.5), (0.4, 14, 11.0), (230, 240, 225))
block((RX + 12.2, 7, RZ + 8.5), (0.4, 14, 7.0), (230, 240, 225))
block((RX + 12.2, 10.0, RZ + 3.0), (0.4, 8.0, 4.0), (230, 240, 225))
block((RX + 12.0, 3.0, RZ + 1.0), (0.3, 6.2, 0.3), WHITE)
block((RX + 12.0, 3.0, RZ + 5.0), (0.3, 6.2, 0.3), WHITE)
group_parts("door_shut", lambda: [block((RX + 12.2, 3.0, RZ + 3.0), (0.25, 6.0, 3.8), (150, 100, 60)), ball((RX + 11.95, 3.0, RZ + 1.6), 0.35, (230, 200, 80), "Metal")])
shown("door_shut", 0, T_THEN + 0.25)
group_parts("door_open", lambda: block((RX + 10.3, 3.0, RZ + 1.1), (3.8, 6.0, 0.25), (150, 100, 60)))
shown("door_open", T_THEN + 0.25)
poof("door_poof", RX + 11.0, 1.0, RZ + 3.0, T_THEN + 0.25, size=0.7, dur=0.45)
block((RX, 0.4, RZ - 7.85), (30, 0.8, 0.25), WHITE)
block((RX - 6.0, 7.0, RZ - 7.95), (6.0, 5.0, 0.12), WHITE)
block((RX - 6.0, 7.0, RZ - 7.85), (5.2, 4.2, 0.06), (150, 210, 250), "Neon")
block((RX - 6.0, 7.0, RZ - 7.77), (0.2, 4.2, 0.04), WHITE)
BX, BZ = RX + 4.0, RZ - 5.2
for sx in (-1, 1):
    for sz in (-1, 1):
        block((BX + sx * 3.1, 4.0, BZ + sz * 2.1), (0.4, 8.0, 0.4), (150, 100, 60))
block((BX, 1.0, BZ), (6.0, 1.0, 4.0), (150, 100, 60))
block((BX, 1.7, BZ), (5.8, 0.4, 3.8), (240, 240, 245))
block((BX, 1.95, BZ + 0.3), (5.6, 0.1, 3.0), (90, 170, 90))
block((BX, 5.2, BZ), (6.0, 0.8, 4.0), (150, 100, 60))
block((BX, 5.8, BZ), (5.8, 0.4, 3.8), (240, 240, 245))
block((BX, 6.05, BZ + 0.3), (5.6, 0.1, 3.0), (220, 120, 60))
block((BX, 7.0, BZ + 2.1), (6.0, 0.25, 0.25), (150, 100, 60))
PIL = (BX - 1.6, 2.15, BZ - 0.9)
block(PIL, (2.2, 0.5, 1.6), WHITE)
block((BX - 1.6, 6.25, BZ - 0.9), (2.2, 0.5, 1.6), WHITE)
sign((RX + 0.9, 9.6, RZ - 7.95), (4.4, 1.0, 0.1), "DECEMBER", WHITE, (200, 60, 60), yaw=180)
sign((RX + 9.5, 9.0, RZ - 7.95), (3.6, 2.4, 0.1), "DRAGONS", (250, 200, 60), (60, 40, 90), yaw=180)
block((RX - 2.0, 0.12, RZ + 1.0), (8.0, 0.06, 6.0), (240, 200, 90))
EGG = (PIL[0], PIL[1] + 0.25, PIL[2])
group_parts("red_egg", lambda: place(egg_parts(1.25, (240, 110, 80), (250, 200, 60)), EGG[0], EGG[1], EGG[2], 0))
GROUPS["red_egg"] = {"type": "move", "track": [[0, HIDE], [T_BRODY - 0.001, HIDE], [T_BRODY, [0, 0, 0]], [T_MY + 0.1, [0, 0, 0]], [T_MY + 0.101, HIDE], [99, HIDE]], "jitter": [T_BRODY, T_MY + 0.1, 0.08]}
crack_lines(EGG[0], EGG[1], EGG[2], 1.25, T_BRODY)
GROUPS["cracks"] = {"type": "move", "track": [[0, HIDE], [T_BRODY - 0.001, HIDE], [T_BRODY, [0, 0, 0]], [T_MY + 0.1, [0, 0, 0]], [T_MY + 0.101, HIDE], [99, HIDE]], "jitter": [T_BRODY, T_MY + 0.1, 0.08]}
poof("hatch_poof", EGG[0], EGG[1] - 0.4, EGG[2], T_MY + 0.1, size=0.5, dur=0.5)
for k, (dx, dz, a) in enumerate(((-0.9, 0.5, 40), (0.8, 0.6, -30), (0.2, -0.7, 70))):
    group_parts(f"shell{k}", lambda dx=dx, dz=dz, a=a: part("Ball", (EGG[0] + dx, EGG[1] + 0.2, EGG[2] + dz), (0.7, 0.3, 0.6), (240, 110, 80), r=(a, 0, 20)))
    shown(f"shell{k}", T_MY + 0.1, T_THEN)
# Fizz on the pillow (shivering), then sneezing bubbles
group_parts("fizz_pil", lambda: place(fizz_parts(0.5), EGG[0] + 0.1, EGG[1], EGG[2] + 0.2, 10))
GROUPS["fizz_pil"] = {"type": "move", "track": [[0, HIDE], [T_MY + 0.099, HIDE], [T_MY + 0.1, [0, 0, 0]], [T_TRY1 - 0.001, [0, 0, 0]], [T_TRY1, HIDE], [99, HIDE]], "jitter": [T_TINY, T_SNEEZE, 0.05]}
def sneeze_bubbles():
    for k in range(7):
        bubble_ball(EGG[0] + 0.3 + (k % 3) * 0.7 - 0.6, EGG[1] + 1.6 + k * 0.45, EGG[2] + 1.0 + (k % 2) * 0.6, 0.5 + (k % 3) * 0.2)
group_parts("sneeze_b", sneeze_bubbles)
GROUPS["sneeze_b"] = {"type": "scale", "base": [EGG[0], EGG[1] + 1.0, EGG[2] + 0.8], "track": [[0, 0], [T_SNEEZE - 0.001, 0], [T_SNEEZE + 0.1, 0.4], [T_SNEEZE + 0.3, 1.1], [T_THEN - 0.2, 1.0], [T_THEN, 0]]}
popd("pop_bed", BX + 1.5, 2.0, BZ + 0.4, -15, t0=T_HOOK, t1=T_TRY1)
bubble("b_part", RX + 1.0, 6.6, RZ - 1.2, "PART 2!", T_PART, T_BRODY)
bubble("b_fizz", EGG[0] + 0.2, 4.2, EGG[2] + 1.2, "FIZZ!", T_I + 0.15, T_THEN, wd=3.0, h=1.2)
bubble("b_sun", RX + 7.6, 5.4, RZ + 3.6, "BY SUNSET!", T_SUNSETW, T_TRY1, tail=1)
# Try one: the bubble floats from Brody's hands back to Finn
HB, HF = (RX + 5.2, 2.5, RZ + 1.0), (RX + 2.8, 2.5, RZ + 1.0)
def fizz_bub(gid, at):
    group_parts(gid, lambda: [place(fizz_parts(0.35), at[0], at[1] - 0.45, at[2], 10), bubble_ball(at[0], at[1] + 0.1, at[2], 1.8)])
fizz_bub("bub1", HB)
smooth("bub1", [(0, None), (T_SHE + 0.2 - 0.001, None), (T_SHE + 0.2, (0, 0, 0)), (T_SHE + 0.5, (0, 1.6, 0)), (T_ME2 - 0.05, (HF[0] - HB[0], 0.3, 0)), (T_ME2, None)])

# ================================================================== the park (PARK): cage, backpack, sunset
KX, KY, KZ = PARK
block((KX, 0.04, KZ), (120, 0.08, 100), (100, 180, 80))
block((KX, 0.1, KZ - 2.0), (40, 0.04, 30), (230, 200, 140))
for x, z in ((KX - 30, KZ - 20), (KX + 28, KZ - 18), (KX - 22, KZ + 18), (KX + 30, KZ + 14)):
    plain_tree(x, z)
for k in range(9):
    block((KX - 20 + k * 5, 1.0, KZ - 26), (0.3, 2.0, 0.3), WHITE)
block((KX, 1.6, KZ - 26), (42, 0.25, 0.2), WHITE)
block((KX, 0.8, KZ - 26), (42, 0.25, 0.2), WHITE)
nice_house(KX - 30.0, (240, 210, 170), (150, 90, 60), z=-48.0)
nice_house(KX + 30.0, (170, 200, 230), (60, 80, 140), z=-48.0)
nice_house(KX, (240, 190, 200), (130, 70, 90), z=-44.0)
# swing set in the back
for sx in (-1, 1):
    seg((KX + 12 + sx * 4, 0.1, KZ - 14), (KX + 12 + sx * 4, 7.0, KZ - 12), 0.3, (60, 120, 200), "Metal")
    seg((KX + 12 + sx * 4, 0.1, KZ - 10), (KX + 12 + sx * 4, 7.0, KZ - 12), 0.3, (60, 120, 200), "Metal")
block((KX + 12, 7.0, KZ - 12), (8.6, 0.3, 0.3), (60, 120, 200), "Metal")
CAGE = (KX - 4.5, KZ - 3.0)
def cage():
    block((CAGE[0], 0.15, CAGE[1]), (2.8, 0.2, 2.8), (60, 60, 65), "Metal")
    block((CAGE[0], 3.0, CAGE[1]), (2.8, 0.2, 2.8), (60, 60, 65), "Metal")
    for k in range(5):
        for zz in (-1.3, 1.3):
            block((CAGE[0] - 1.2 + k * 0.6, 1.6, CAGE[1] + zz), (0.1, 2.8, 0.1), (60, 60, 65), "Metal")
            block((CAGE[0] + zz, 1.6, CAGE[1] - 1.2 + k * 0.6), (0.1, 2.8, 0.1), (60, 60, 65), "Metal")
group_parts("cage", cage)
shown("cage", T_TRY2, T_TRY3)
group_parts("fizz_cage", lambda: place(fizz_parts(0.45), CAGE[0], 0.25, CAGE[1], 10))
shown("fizz_cage", T_CAGE - 0.4, T_POPW)
poof("cage_poof", CAGE[0], 2.6, CAGE[1], T_POPW, size=0.6, dur=0.45)
CB = (CAGE[0], 4.0, CAGE[1])
F_PARK = (KX - 9.0, 0.1, KZ + 1.0)
HFP = (F_PARK[0] + 0.0, 2.4, F_PARK[2] + 0.9)
fizz_bub("bub2", CB)
smooth("bub2", [(0, None), (T_POPW - 0.001, None), (T_POPW, (0, 0, 0)), (T_BACK2, (-2.0, 1.0, 2.0)), (T_ME3 + 0.2, (HFP[0] - CB[0] + 0.6, HFP[1] - CB[1] + 0.4, HFP[2] - CB[2] + 1.2)), (T_ME3 + 0.201, None)])
B_PARK = (KX + 0.5, 0.1, KZ + 0.5)
def kaboom():
    rnd = random.Random(9)
    for k in range(26):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0.8, 3.6)
        bubble_ball(B_PARK[0] + math.cos(a) * r, 0.6 + rnd.uniform(0, 5.5), B_PARK[2] + math.sin(a) * r * 0.8, rnd.uniform(0.7, 1.6))
group_parts("kaboom", kaboom)
GROUPS["kaboom"] = {"type": "scale", "base": [B_PARK[0], 2.5, B_PARK[2]], "track": [[0, 0], [T_KABOOM - 0.001, 0], [T_KABOOM, 0.3], [T_KABOOM + 0.15, 1.2], [T_SUNSET - 0.2, 1.0], [T_SUNSET, 0]]}
group_parts("fizz_kab", lambda: place(fizz_parts(0.45), B_PARK[0] - 2.4, 5.0, B_PARK[2] + 1.0, 10))
shown("fizz_kab", T_KABOOM + 0.05, T_SUNSET)
# Pop on the ground beside Finn in the park
POPP = (F_PARK[0] - 1.6, 0.1, F_PARK[2] + 1.6)
popd("pop_park", POPP[0], POPP[1], POPP[2], 20, keys=[(0, None), (T_TRY2 - 0.001, None), (T_TRY2, (0, 0, 0)), (T_POPG - 0.001, (0, 0, 0)), (T_POPG, None),
                                                    (T_FIZZ - 0.001, None), (T_FIZZ, (0, 0, 0))])
bubble("b_dark", B_PARK[0] + 0.4, 5.6, B_PARK[2] + 0.6, "THE DARK...", w(119), T_FIZZ, tail=1)
save(__file__)
