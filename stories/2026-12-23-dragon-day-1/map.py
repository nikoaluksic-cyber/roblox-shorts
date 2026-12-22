import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=2312)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]
T_HOOK = 1.25
T_DRAGON, T_AND, T_BUT, T_MOONW, T_EGG, T_FOREVER, T_MINE, T_HE, T_TRY1, T_SPLAT, T_TRY2, T_HE2, T_BRODY, T_THE, T_MASSIVE = \
    w(8), w(13), w(18), w(25), w(32), w(33), w(34), w(37), w(44), w(49), w(50), w(57), w(64), w(68), w(72)
T_TRY3, T_WHOOSH, T_STRAIGHT, T_POND, T_THU, T_THEN, T_POP, T_SO, T_STOOD, T_ANDF, T_FLEW, T_HIGHER, T_BUTB, T_ANDN, T_MY, T_ANDC, T_CRACK = \
    w(74), w(79), w(80), w(83), w(84), w(89), w(96), w(104), w(117), w(123), w(125), w(126), w(130), w(135), w(142), w(144), w(147)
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


# ================================================================== the water tower at night (TOWER)
ground(color=(70, 120, 70))
road(-80, 22, 80, 22, w=12)
for hx in (-40.0, -20.0, 22.0, 42.0):
    nice_house(hx, random.choice([(200, 170, 220), (180, 210, 170), (240, 210, 170), (170, 200, 230)]), (90, 70, 110), z=-30.0)
for x, z in ((-14.0, 8.0), (16.0, 10.0), (-26.0, -6.0), (28.0, -4.0)):
    plain_tree(x, z)
for sx in (-1, 1):
    for sz in (-1, 1):
        vcyl(sx * 3.8, 0.0, sz * 3.8, TANK_Y0, 0.8, (150, 155, 165), "Metal")
    seg((sx * 3.8, 2.0, -3.8), (sx * 3.8, 14.0, 3.8), 0.3, (150, 155, 165), "Metal")
seg((-3.8, 2.0, -3.8), (3.8, 14.0, -3.8), 0.3, (150, 155, 165), "Metal")
block((0, TANK_Y0 - 0.2, 0), (9.0, 0.4, 9.0), (130, 135, 145), "Metal")
vcyl(0, TANK_Y0, 0, TANK_Y1 - TANK_Y0, TANK_D, (120, 190, 230), "Metal")
vcyl(0, TANK_Y1, 0, ROOF_Y - TANK_Y1, TANK_D + 0.6, (90, 150, 200), "Metal")
vcyl(0, ROOF_Y, 0, 0.6, 2.2, (90, 150, 200), "Metal")
sign((0, 23.0, -TANK_D / 2 - 0.25), (8.0, 2.4, 0.2), "BRICKVILLE", WHITE, (60, 110, 170), yaw=0)
# ladder on the +Z face, ground to the roof
LZ = TANK_D / 2 + 0.55
for sx in (-1, 1):
    block((sx * 0.8, ROOF_Y / 2, LZ), (0.16, ROOF_Y, 0.16), (230, 230, 235), "Metal")
for k in range(int(ROOF_Y / 1.2)):
    block((0, 0.6 + k * 1.2, LZ), (1.6, 0.12, 0.12), (230, 230, 235), "Metal")
for k in range(4):
    block((0, 5 + k * 4.0, LZ - 0.3), (0.3, 0.3, 0.6), (150, 155, 165), "Metal")
# the full moon
MX, MY, MZ = MOON
ball(MOON, 46.0, (245, 242, 215), "Neon")
for dx, dy, d in ((-10, 8, 8), (9, -9, 10), (14, 11, 6)):
    ball((MX + dx, MY + dy, MZ + 20.5), d, (220, 216, 190), "Neon")
for x, y, z, s in ((-30, 46, -60, 1.0), (24, 52, -80, 1.2), (-60, 40, -30, 0.9)):
    cloud(x, y, z, s)
# Pop on the roof, then flying up past the moon (also the cold open)
TOPX, TOPZ = 1.6, 1.6
popd("pop_roof", TOPX, ROOF_Y, TOPZ, 20, t0=T_STOOD, t1=T_FLEW)
FLY = [(0, (-5.0, 5.0, -1.0)), (T_HOOK, (-7.0, 7.0, -3.0)), (T_HOOK + 0.001, None), (T_FLEW - 0.001, None), (T_FLEW, (0, 0, 0)),
       (T_HIGHER, (-3.0, 4.0, -7.0)), (T_BUTB, (-8.0, 10.0, -19.0)), (T_BUTB + 0.001, None)]
group_parts("pop_fly", lambda: place(dragon_parts(0.55, POPG, POPB, POPW), TOPX, ROOF_Y + 0.8, TOPZ, 200))
smooth("pop_fly", FLY)
for k in range(5):
    group_parts(f"spark{k}", lambda k=k: ball((TOPX - 1.0 - k * 1.5, ROOF_Y + 0.6 + k * 1.8, TOPZ - 2.0 - k * 3.4), 0.6, (255, 240, 140), "Neon"))
    shown(f"spark{k}", T_FLEW + 0.1, T_BUTB)
poof("fly_poof", TOPX, ROOF_Y, TOPZ, T_FLEW, size=0.6, dur=0.5)

# ================================================================== Finn's bedroom (ROOM)
RX, RY, RZ = ROOM
block((RX, 0.05, RZ), (30, 0.1, 24), (120, 150, 200), "SmoothPlastic")
block((RX, 7, RZ - 8.2), (30, 14, 0.4), (230, 240, 225))
block((RX - 12.2, 7, RZ), (0.4, 14, 24), (230, 240, 225))
block((RX + 12.2, 7, RZ), (0.4, 14, 24), (230, 240, 225))
block((RX, 0.4, RZ - 7.85), (30, 0.8, 0.25), WHITE)
# window: day sky / night sky with the moon
block((RX - 6.0, 7.0, RZ - 7.95), (6.0, 5.0, 0.12), WHITE)
group_parts("win_day", lambda: block((RX - 6.0, 7.0, RZ - 7.85), (5.2, 4.2, 0.06), (150, 210, 250), "Neon"))
group_parts("win_night", lambda: [block((RX - 6.0, 7.0, RZ - 7.84), (5.2, 4.2, 0.06), (25, 30, 70)),
                                   ball((RX - 4.9, 8.0, RZ - 7.78), 1.5, (245, 242, 215), "Neon")])
NIGHT = [(T_THU, T_THEN + 0.0), (T_ANDN, 99)]
smooth("win_day", [(0, (0, 0, 0)), (T_THU - 0.001, (0, 0, 0)), (T_THU, None), (T_SO - 0.001, None), (T_SO, (0, 0, 0)), (T_ANDN - 0.001, (0, 0, 0)), (T_ANDN, None)])
smooth("win_night", [(0, None), (T_THU - 0.001, None), (T_THU, (0, 0, 0)), (T_SO - 0.001, (0, 0, 0)), (T_SO, None), (T_ANDN - 0.001, None), (T_ANDN, (0, 0, 0))])
block((RX - 6.0, 7.0, RZ - 7.77), (0.2, 4.2, 0.04), WHITE)
# bunk bed (frame along x, back to the wall): lower mattress top y 1.9, upper mattress top y 6.1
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
# ladder at the right end
for k in range(4):
    block((BX + 3.4, 1.4 + k * 1.3, BZ + 1.6), (0.12, 0.12, 0.9), (150, 100, 60))
# calendar
sign((RX + 0.9, 9.6, RZ - 7.95), (4.4, 1.0, 0.1), "DECEMBER", WHITE, (200, 60, 60), yaw=180)
sign((RX + 0.9, 8.3, RZ - 7.95), (4.4, 1.5, 0.1), "FRI: FULL MOON", (40, 40, 60), (250, 245, 230), yaw=180)
group_parts("cal_x", lambda: [block((RX + 0.9 + dx, 8.3, RZ - 7.86), (0.18, 1.3, 0.05), (220, 40, 40), "SmoothPlastic", (0, 0, a)) for dx, a in ((-1.6, 30), (-1.6, -30))])
shown("cal_x", T_THU)
# poster + rug + desk
sign((RX + 9.5, 9.0, RZ - 7.95), (3.6, 2.4, 0.1), "DRAGONS", (250, 200, 60), (60, 40, 90), yaw=180)
block((RX - 2.0, 0.12, RZ + 1.0), (8.0, 0.06, 6.0), (240, 200, 90))
block((RX - 9.0, 2.0, RZ - 5.0), (4.0, 0.3, 2.5), (150, 100, 60))
for sx in (-1, 1):
    block((RX - 9.0 + sx * 1.8, 1.0, RZ - 5.0), (0.3, 1.9, 2.3), (150, 100, 60))
vcyl(RX - 9.6, 2.15, RZ - 5.2, 1.0, 0.6, (250, 230, 120), "Neon")
# the egg on the pillow hatches; Pop on the bed / on the floor
EGG = (PIL[0], PIL[1] + 0.25, PIL[2])
group_parts("egg_g", lambda: place(egg_parts(1.1, (200, 240, 200), POPG), EGG[0], EGG[1], EGG[2], 0))
shown("egg_g", T_HOOK, T_DRAGON + 0.15)
poof("hatch_poof", EGG[0], EGG[1] - 0.4, EGG[2], T_DRAGON + 0.15, size=0.5, dur=0.5)
for k, (dx, dz, a) in enumerate(((-0.9, 0.5, 40), (0.8, 0.6, -30), (0.2, -0.7, 70))):
    group_parts(f"shell{k}", lambda dx=dx, dz=dz, a=a: part("Ball", (EGG[0] + dx, EGG[1] + 0.2, EGG[2] + dz), (0.7, 0.3, 0.6), (200, 240, 200), r=(a, 0, 20)))
    shown(f"shell{k}", T_DRAGON + 0.15, T_BUT)
popd("pop_pillow", EGG[0] + 0.1, EGG[1], EGG[2] + 0.2, 10, keys=[(0, None), (T_DRAGON + 0.149, None), (T_DRAGON + 0.15, (0, 0, 0)), (T_BUT - 0.001, (0, 0, 0)), (T_BUT, None),
                                                                     (T_MINE - 0.001, None), (T_MINE, (0, 0, 0)), (T_HE - 0.001, (0, 0, 0)), (T_HE, None)])
# FOREVER: a dragon sinks back into its egg (bottom shell + top shell closing)
FX, FZ = RX - 2.0, RZ + 1.0
group_parts("egg_bot", lambda: part("Ball", (FX, 0.3, FZ), (2.6, 1.4, 2.6), (200, 240, 200)))
shown("egg_bot", T_EGG, T_MINE)
group_parts("egg_top", lambda: part("Ball", (FX, 1.3, FZ), (2.6, 1.8, 2.6), (200, 240, 200)))
smooth("egg_top", [(0, None), (T_EGG - 0.001, None), (T_EGG, (0, 3.0, 0)), (T_FOREVER, (0, 1.6, 0)), (T_FOREVER + 0.35, (0, 0, 0)), (T_MINE - 0.001, (0, 0, 0)), (T_MINE, None)])
popd("pop_sink", FX, 0.55, FZ, 0, s=0.5, keys=[(0, None), (T_EGG - 0.001, None), (T_EGG, (0, 0, 0)), (T_FOREVER, (0, -0.3, 0)), (T_FOREVER + 0.35, (0, -1.0, 0)), (T_FOREVER + 0.351, None)])
# Pop at the edge of the bed, flapping (can't get off)
group_parts("pop_edge", lambda: place(dragon_parts(0.55, POPG, POPB, POPW), BX + 1.6, 2.0, BZ + 1.3, 0))
GROUPS["pop_edge"] = {"type": "wag", "base": [BX + 1.6, 2.6, BZ + 1.3], "axis": "z", "amp": 10, "freq": 6.0,
                      "track": [[0, HIDE], [T_HE - 0.001, HIDE], [T_HE, [0, 0, 0]], [T_TRY1 - 0.001, [0, 0, 0]], [T_TRY1, HIDE], [99, HIDE]]}
# Try one: jumps off the top bunk ... SPLAT on the floor
popd("pop_top", BX + 1.6, 6.15, BZ + 1.3, 0, keys=[(0, None), (T_TRY1 - 0.001, None), (T_TRY1, (0, 0, 0)), (T_SPLAT - 0.35, (0, 0, 0)),
                                                     (T_SPLAT - 0.34, (0, 0, 0.8)), (T_SPLAT - 0.01, (0.2, -5.9, 3.4)), (T_SPLAT, None)])
group_parts("pop_flat", lambda: place(dragon_parts(0.55, POPG, POPB, POPW, flat=True), BX + 1.8, 0.1, BZ + 4.7, 0))
shown("pop_flat", T_SPLAT, T_TRY2)
poof("splat_poof", BX + 1.8, 0.1, BZ + 4.7, T_SPLAT, size=0.5, dur=0.45)
# Thursday night: Pop beside Finn on the lower bunk / top bunk scared
popd("pop_thu", BX + 0.9, 2.0, BZ + 0.6, -20, t0=T_THU, t1=T_SO)
# the red egg on Finn's pillow at the end, cracking + shaking
group_parts("red_egg", lambda: place(egg_parts(1.25, (240, 110, 80), (250, 200, 60)), EGG[0], EGG[1], EGG[2], 0))
GROUPS["red_egg"] = {"type": "move", "track": [[0, HIDE], [T_ANDN - 0.001, HIDE], [T_ANDN, [0, 0, 0]], [99, [0, 0, 0]]], "jitter": [T_ANDC, 99, 0.08]}
crack_lines(EGG[0], EGG[1], EGG[2], 1.25, T_CRACK)
GROUPS["cracks"] = {"type": "move", "track": [[0, HIDE], [T_CRACK - 0.001, HIDE], [T_CRACK, [0, 0, 0]], [99, [0, 0, 0]]], "jitter": [T_CRACK, 99, 0.08]}
group_parts("egg_glow", lambda: part("Ball", (EGG[0], EGG[1] + 0.8, EGG[2] + 0.4), (0.6, 0.6, 0.2), (255, 220, 80), "Neon"))
shown("egg_glow", T_CRACK + 0.15)

# ================================================================== the park (PARK)
KX, KY, KZ = PARK
block((KX, 0.04, KZ), (120, 0.08, 100), (100, 180, 80))
block((KX, 0.1, KZ - 2.0), (40, 0.04, 30), (230, 200, 140))
# slide: ladder at x+, ramp down to x-  (ramp from (KX+4, 6) to (KX-4, 0.6))
SLX, SLZ = KX - 10.0, KZ - 6.0
for sx in (0.0, 1.8):
    for sz in (-1, 1):
        block((SLX + 5.0 + sx, 3.2, SLZ + sz * 1.0), (0.3, 6.4, 0.3), (240, 200, 60), "Metal")
block((SLX + 5.9, 6.2, SLZ), (2.2, 0.3, 2.3), (240, 200, 60), "Metal")
for k in range(5):
    block((SLX + 6.8, 1.0 + k * 1.1, SLZ), (0.15, 0.15, 2.0), (240, 200, 60), "Metal")
seg((SLX + 4.8, 6.0, SLZ), (SLX - 3.5, 0.8, SLZ), 0.3, (240, 80, 60))
block((SLX + 0.65, 3.6, SLZ - 0.95), (9.8, 0.6, 0.12), (240, 80, 60), r=(0, 0, 32))
block((SLX + 0.65, 3.6, SLZ + 0.95), (9.8, 0.6, 0.12), (240, 80, 60), r=(0, 0, 32))
seg((SLX + 4.8, 6.1, SLZ), (SLX - 3.5, 0.9, SLZ), 1.9, (240, 80, 60))
# Pop slides down, flies off the end into the water bowl
BOWL = (SLX - 7.0, SLZ + 5.0)
popd("pop_slide", SLX + 4.6, 6.25, SLZ, -90, s=0.5,
     keys=[(0, None), (T_TRY2 - 0.001, None), (T_TRY2, (0, 0, 0)), (T_HE2 - 0.25, (-7.6, -5.2, 0)), (T_HE2 - 0.02, (BOWL[0] - SLX - 4.6, -4.8, BOWL[1] - SLZ)), (T_HE2, None)])
vcyl(BOWL[0], 0.1, BOWL[1], 1.4, 4.4, (200, 60, 60))
vcyl(BOWL[0], 1.2, BOWL[1], 0.25, 3.8, (80, 170, 240), "Glass")
sign((BOWL[0], 0.8, BOWL[1] + 2.2), (2.4, 0.6, 0.1), "BLAZE", WHITE, (200, 60, 60), yaw=180)
group_parts("pop_bowl", lambda: [place(dragon_parts(0.5, POPG, POPB, POPW), BOWL[0], 0.7, BOWL[1], 20)])
shown("pop_bowl", T_HE2, T_TRY3)
group_parts("bowl_splash", lambda: [ball((BOWL[0] + math.cos(a) * 1.8, 2.0 + (k % 2) * 0.8, BOWL[1] + math.sin(a) * 1.8), 0.9, (200, 230, 255)) for k, a in enumerate([j * 0.9 for j in range(7)])])
GROUPS["bowl_splash"] = {"type": "scale", "base": [BOWL[0], 1.2, BOWL[1]], "track": [[0, 0], [T_HE2 - 0.001, 0], [T_HE2, 0.4], [T_HE2 + 0.15, 1.2], [T_HE2 + 0.6, 0]]}
# Brody's giant fire dragon Blaze (behind the bowl)
DGX, DGZ = SLX - 4.0, SLZ - 4.0
group_parts("blaze", lambda: place(dragon_parts(3.4, REDD, REDB, REDW), DGX, 0.1, DGZ, -20))
shown("blaze", T_TRY2, T_TRY3)
group_parts("blaze_fire", lambda: place([q for q in dragon_parts(3.4, REDD, REDB, REDW, fire=True)[-2:]], DGX, 0.1, DGZ, -20))
shown("blaze_fire", T_BRODY, T_TRY3)
# Brody's big red egg at night ("never flew")
group_parts("blaze_egg", lambda: place(egg_parts(3.6, (240, 110, 80), (250, 200, 60)), DGX - 2.0, 0.1, DGZ + 4.0, 0))
shown("blaze_egg", T_BUTB, T_ANDN)
for x, z in ((KX - 30, KZ - 20), (KX + 28, KZ - 18), (KX - 22, KZ + 18), (KX + 30, KZ + 14)):
    plain_tree(x, z)
for k in range(9):
    block((KX - 20 + k * 5, 1.0, KZ - 26), (0.3, 2.0, 0.3), WHITE)
block((KX, 1.6, KZ - 26), (42, 0.25, 0.2), WHITE)
block((KX, 0.8, KZ - 26), (42, 0.25, 0.2), WHITE)
nice_house(KX - 30.0, (240, 210, 170), (150, 90, 60), z=-48.0)
nice_house(KX + 30.0, (170, 200, 230), (60, 80, 140), z=-48.0)

# ================================================================== Grandma's yard + pond (YARD)
YX, YY, YZ = YARD
nice_house(YX, (240, 190, 200), (130, 70, 90), z=YZ - 18.0)
for side in (-1, 1):
    for k in range(3):
        bush(YX + side * 10.5, YZ - 12 + k * 2.8, 0.9)
flowers(YX - 5.5, YZ - 6.6, 5)
POND = (YX - 9.0, YZ + 2.0)
vcyl(POND[0], 0.03, POND[1], 0.1, 11.0, (150, 140, 120))
vcyl(POND[0], 0.06, POND[1], 0.12, 10.0, (60, 150, 220), "Glass")
for k in range(10):
    a = k * 2 * math.pi / 10
    ball((POND[0] + math.cos(a) * 5.4, 0.3, POND[1] + math.sin(a) * 5.4), 1.2, (160, 160, 165), "Concrete")
for dx, dz in ((-2.0, 1.5), (2.2, -1.0)):
    vcyl(POND[0] + dx, 0.2, POND[1] + dz, 0.06, 1.4, (80, 170, 80))
STUMP = (YX + 4.0, YZ + 1.0)
vcyl(STUMP[0], 0.0, STUMP[1], 1.4, 1.8, (130, 90, 50))
vcyl(STUMP[0], 1.4, STUMP[1], 0.05, 1.6, (200, 160, 110))
popd("pop_stump", STUMP[0], 1.45, STUMP[1], 20, s=0.5, keys=[(0, None), (T_TRY3 - 0.001, None), (T_TRY3, (0, 0, 0)), (T_WHOOSH, (0, 0, 0)),
                                                                (T_WHOOSH + 0.3, (-5.0, 3.0, 0.4)), (T_POND - 0.02, (POND[0] - STUMP[0] + 0.5, -1.0, POND[1] - STUMP[1])), (T_POND, None)])
group_parts("pop_pond", lambda: place(dragon_parts(0.5, POPG, POPB, POPW), POND[0] + 0.5, -0.45, POND[1], 20))
shown("pop_pond", T_POND, T_THU)
group_parts("pond_splash", lambda: [ball((POND[0] + 0.5 + math.cos(a) * 2.2, 1.0 + (k % 3) * 0.9, POND[1] + math.sin(a) * 2.2), 1.1, (200, 230, 255)) for k, a in enumerate([j * 0.8 for j in range(8)])])
GROUPS["pond_splash"] = {"type": "scale", "base": [POND[0] + 0.5, 0.2, POND[1]], "track": [[0, 0], [T_POND - 0.001, 0], [T_POND, 0.4], [T_POND + 0.15, 1.25], [T_POND + 0.6, 0]]}
for k in range(4):
    group_parts(f"wind{k}", lambda k=k: block((STUMP[0] - 1.0 - k * 1.3, 2.2 + (k % 2) * 0.5, STUMP[1] + 0.2), (1.0, 0.12, 0.12), WHITE))
    shown(f"wind{k}", T_WHOOSH - 0.1, T_STRAIGHT)
for x, z in ((YX + 16, YZ + 2), (YX - 22, YZ - 4)):
    plain_tree(x, z)
save(__file__)
