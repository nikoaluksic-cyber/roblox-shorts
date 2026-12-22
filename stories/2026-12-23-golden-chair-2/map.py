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


T = lambda i: _W[i][1]
T_PART, T_OUR, T_LAW1, T_FETCH, T_EVEN, T_POLICE, T_LAW2, T_MAIL, T_BANNED, T_LAW3, T_SQ, T_JAIL = T(11), T(13), T(19), T(22), T(23), T(25), T(26), T(29), T(30), T(31), T(33), T(36)
T_BRO, T_SO, T_HE, T_MASSIVE, T_THEN, T_A, T_SHE, T_THREW, T_ZOOM, T_BISC, T_JUMPED, T_RUBY = T(37), T(44), T(49), T(54), T(56), T(67), T(69), T(70), T(72), T(73), T(74), T(76)
T_SAT, T_MAYORR, T_HUGE, T_THEN2, T_GMA, T_SATG, T_LAP, T_MAYORG, T_LAWB, T_BED, T_CHAT = T(77), T(79), T(81), T(83), T(84), T(85), T(88), T(89), T(91), T(93), T(96)
END = _j.load(open(os.path.join(HERE, "words.json")))["duration"] + 2.0
GOLD2, GLOW = (245, 200, 60), (255, 230, 120)
BDX, BDZ = BOARD
RSX, RSZ = RULESIGN
JX, JZ = 15.0, -3.0
# ================================================================== ground + plaza
block((150, -0.5, 0), (700, 1, 400), (98, 165, 72), "Grass")
block((0, 0.05, -2), (70, 0.1, 52), (215, 205, 190), "Concrete")         # plaza tiles, top 0.1
for k in range(12):
    block((-33 + k * 6, 0.11, -2), (0.15, 0.02, 52), (195, 185, 170))
road(-120, 32, 120, 32, 14)
sidewalk(-120, 25, 120, 25, 4)

# platform + carpet
block((0, PLAT_Y / 2, -8), (10, PLAT_Y, 8), (240, 240, 235))
block((0, 0.15, -3.5), (5, 0.3, 1.0), (240, 240, 235))
block((0, PLAT_Y + 0.02, -8.0), (3.6, 0.04, 8.0), (200, 30, 40))
block((0, 0.12, 4.0), (3.6, 0.04, 14.0), (200, 30, 40))
for sx_ in (-1, 1):
    for zz in (-11.4, -4.6):
        vcyl(sx_ * 4.6, PLAT_Y, zz, 1.4, 0.35, GOLD2, "Metal")
        ball((sx_ * 4.6, PLAT_Y + 1.6, zz), 0.6, GLOW, "Neon")

# the GOLDEN CHAIR (seat centre (0, -9), faces +Z)
for lx in (-1.4, 1.4):
    for lz in (-10.2, -7.8):
        block((lx, PLAT_Y + 0.85, lz), (0.4, 1.7, 0.4), GOLD2, "Metal")
block((0, 2.55, -9.0), (3.4, 0.5, 3.0), GOLD2, "Metal")
block((0, 2.86, -9.0), (3.0, 0.12, 2.6), (200, 30, 40))
block((0, 5.3, -10.75), (3.4, 5.0, 0.5), GOLD2, "Metal")
block((0, 5.0, -10.45), (2.8, 3.8, 0.1), (200, 30, 40))
for sx_ in (-1, 1):
    ball((sx_ * 1.7, 8.0, -10.75), 0.7, GLOW, "Neon")
    block((sx_ * 1.75, 3.65, -9.0), (0.4, 0.35, 3.0), GOLD2, "Metal")
    block((sx_ * 1.75, 3.1, -7.75), (0.4, 0.8, 0.4), GOLD2, "Metal")
block((0, 8.3, -10.75), (1.6, 1.0, 0.5), GOLD2, "Metal")
for k in range(3):
    block((-0.55 + k * 0.55, 9.0, -10.75), (0.3, 0.5, 0.3), GLOW, "Neon")
for (x, y, z) in ((-3.2, 6.6, -10.0), (3.1, 7.4, -10.2), (-2.6, 3.9, -7.0), (2.9, 4.6, -7.2), (0.0, 10.1, -10.6)):
    block((x, y, z), (0.35, 0.35, 0.35), GLOW, "Neon", (45, 45, 0))

# rule sign
block((RSX, 4.2, RSZ), (5.6, 4.6, 0.2), (40, 60, 140))
for i, (txt, h) in enumerate((("RULE:", 1.1), ("NEVER LEAVE", 1.0), ("THE CHAIR EMPTY!", 1.0))):
    sign((RSX, 5.6 - i * 1.3, RSZ + 0.13), (5.0, h, 0.04), txt, (255, 230, 120) if i == 0 else (255, 255, 255), (40, 60, 140), yaw=180)
for sx_ in (-1, 1):
    block((RSX + sx_ * 2.4, 1.0, RSZ - 0.3), (0.3, 2.0, 0.3), (80, 80, 85), "Metal")

# law board
block((BDX, 5.0, BDZ), (6.4, 4.2, 0.2), (250, 245, 230))
block((BDX, 7.4, BDZ), (6.8, 0.6, 0.3), GOLD2, "Metal")
for sx_ in (-1, 1):
    block((BDX + sx_ * 2.8, 1.45, BDZ - 0.3), (0.3, 2.9, 0.3), (120, 80, 50))
# town hall
block((0, 7.4, -32), (40, 14, 14), (240, 235, 220))
for k in range(3):
    block((0, 0.25 + k * 0.3, -24.0 + k * 0.6), (26, 0.3, 2.4 - k * 0.6), (225, 220, 210))
for k in range(6):
    vcyl(-12.5 + k * 5, 1.0, -23.0, 11.8, 1.4, (250, 250, 245))
block((0, 13.4, -23.0), (30, 1.2, 4.0), (240, 235, 220))
sign((0, 13.4, -20.94), (12, 1.0, 0.06), "TOWN HALL", (60, 50, 40), (240, 235, 220), yaw=180)
block((0, 15.2, -23.0), (21.5, 2.4, 3.8), (240, 235, 220), "SmoothPlastic", (0, 0, 0))
ball((0, 18.0, -32.0), 13.0, (120, 180, 170))
vcyl(0, 24.0, -32, 3.5, 0.3, GOLD2, "Metal")
for wx in (-15.0, -10.0, -5.0, 5.0, 10.0, 15.0):
    block((wx, 6.0, -24.94), (2.2, 3.6, 0.1), (250, 250, 250))
    block((wx, 6.0, -24.88), (1.8, 3.2, 0.06), GLASS, "Glass")
block((0, 3.4, -24.94), (3.6, 5.6, 0.1), (250, 250, 250))
block((0, 3.3, -24.88), (3.0, 5.2, 0.06), (110, 70, 45))
for sx_ in (-1, 1):
    vcyl(sx_ * 18, 0.1, -21.0, 14.0, 0.25, (220, 220, 225), "Metal")
    block((sx_ * 18 + 1.3, 13.0, -21.0), (2.6, 1.6, 0.08), (60, 90, 200) if sx_ < 0 else (220, 40, 40))

# fountain, benches, lamps, trees
vcyl(-20, 0.1, 12, 1.2, 7.0, (200, 200, 205))
vcyl(-20, 0.12, 12, 1.25, 6.2, (80, 170, 230))
vcyl(-20, 0.1, 12, 4.0, 0.8, (200, 200, 205))
ball((-20, 4.2, 12), 1.6, (120, 200, 250))
for (bx, bz) in ((18, 12), (-26, 0)):
    block((bx, 1.0, bz), (5, 0.3, 1.6), (140, 90, 50))
    block((bx, 1.8, bz - 0.7), (5, 1.2, 0.2), (140, 90, 50))
    for sx_ in (-1, 1):
        block((bx + sx_ * 2.2, 0.5, bz), (0.3, 1.0, 1.4), (50, 50, 55), "Metal")
for lx in (-30, 30):
    for lz in (-14, 14):
        lamp(lx, lz)
for k in range(10):
    plain_tree(-70 + k * 16 + random.uniform(-3, 3), random.uniform(-58, -44), random.uniform(1.1, 1.5))
for i in range(14):
    cloud(random.uniform(-150, 500), random.uniform(60, 90), random.uniform(-200, -80), random.uniform(1.0, 1.6))


# ---------------------------------------------------------------- law board texts
LAWS = [("l1", "LAW 1:", "EVERYBODY FETCH", T_LAW1, T_LAW2), ("l2", "LAW 2:", "NO MAILMEN", T_LAW2, T_LAW3), ("l3", "LAW 3:", "SQUIRRELS TO JAIL", T_LAW3, T_BRO),
        ("lb", "LAW 1:", "BEDTIME AT 6", T_LAWB, END)]
for gid, a, b, t0, t1 in LAWS:
    group_parts(gid, lambda a=a, b=b: [sign((BDX, 6.0, BDZ + 0.13), (5.0, 1.3, 0.04), a, (200, 30, 40), (250, 245, 230), yaw=180),
                                         sign((BDX, 4.5, BDZ + 0.13), (5.8, 1.4, 0.04), b, (30, 30, 30), (250, 245, 230), yaw=180)])
    shown(gid, t0, t1)
# cold open: the same fetch board under the hook
group_parts("l1c", lambda: [sign((BDX, 6.0, BDZ + 0.13), (5.0, 1.3, 0.04), "LAW 1:", (200, 30, 40), (250, 245, 230), yaw=180),
                             sign((BDX, 4.5, BDZ + 0.13), (5.8, 1.4, 0.04), "EVERYBODY FETCH", (30, 30, 30), (250, 245, 230), yaw=180)])
shown("l1c", 0, T_PART)

# Biscuit the dog
DC, DC2 = (215, 160, 80), (250, 235, 205)


def dog_parts(s=1.0):
    c, c2 = DC, DC2
    parts = [("Block", (0, 1.3 * s, 0.1 * s), (1.2 * s, 1.0 * s, 2.2 * s), c), ("Block", (0, 2.1 * s, -1.25 * s), (1.0 * s, 1.0 * s, 1.0 * s), c),
             ("Block", (0, 1.88 * s, -1.95 * s), (0.62 * s, 0.5 * s, 0.5 * s), c2), ("Ball", (0, 2.05 * s, -2.22 * s), (0.28 * s, 0.24 * s, 0.2 * s), BLACK),
             ("Block", (-0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), (150, 100, 50)), ("Block", (0.5 * s, 2.35 * s, -1.15 * s), (0.22 * s, 0.75 * s, 0.45 * s), (150, 100, 50)),
             ("Ball", (-0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22)), ("Ball", (0.24 * s, 2.32 * s, -1.77 * s), (0.18 * s, 0.18 * s, 0.08 * s), (20, 20, 22)),
             ("Block", (0, 1.95 * s, 1.35 * s), (0.22 * s, 0.9 * s, 0.22 * s), c, (-35, 0, 0)), ("Block", (0, 1.72 * s, -0.86 * s), (1.04 * s, 0.22 * s, 0.24 * s), (60, 120, 220)),
             ("Block", (0, 1.58 * s, -2.05 * s), (0.26 * s, 0.06 * s, 0.34 * s), PINK, (25, 0, 0))]
    for lx in (-0.38, 0.38):
        for lz in (-0.7, 0.85):
            parts.append(("Block", (lx * s, 0.42 * s, lz * s), (0.34 * s, 0.84 * s, 0.34 * s), c))
    return [(q[0], q[1], q[2], q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in parts]



DOG_S = 1.3
D2 = (0.0, SEAT_TOP, -9.0)
group_parts("dog_chair", lambda: place(dog_parts(DOG_S), D2[0], D2[1], D2[2] + 0.6, 180))
shown("dog_chair", 0, T_ZOOM + 0.05)


def dog_crown(dx=0.0, dy=0.0, dz=0.0):
    y = D2[1] + 2.6 * DOG_S + 0.15 + dy
    z = D2[2] + 0.6 + 1.25 * DOG_S + dz
    block((dx, y, z), (1.0, 0.3, 1.0), GOLD2, "Metal")
    for sx_ in (-0.38, 0.38):
        for sz_ in (-0.38, 0.38):
            block((dx + sx_, y + 0.28, z + sz_), (0.2, 0.3, 0.2), GOLD2, "Metal")


group_parts("dog_crown", dog_crown)
shown("dog_crown", 0, T_ZOOM + 0.05)
# shades for "more aura than the president"
group_parts("dog_shades", lambda: [block((0, D2[1] + 2.32 * DOG_S, D2[2] + 0.6 + 1.85 * DOG_S), (1.2, 0.38, 0.16), (15, 15, 18), "SmoothPlastic")])
shown("dog_shades", T_BRO, T_SO)
# the treat: in the dog's mouth for a moment, then gone
group_parts("treat_mouth", lambda: block((0, D2[1] + 1.95 * DOG_S, D2[2] + 0.6 + 2.35 * DOG_S), (1.3, 0.3, 0.35), (240, 230, 205)))
shown("treat_mouth", T_HE, T(51) + 0.15)
# Biscuit leaps off after the ball (a running dog that only exists from ZOOM on)
DR0 = (0.0, SEAT_TOP, -8.4)
group_parts("dog_run", lambda: place(dog_parts(DOG_S), DR0[0], DR0[1], DR0[2], 180))
smooth("dog_run", [(0, None), (T_ZOOM + 0.049, None), (T_ZOOM + 0.05, (0, 0, 0)), (T_ZOOM + 0.25, (0, 1.2, 3.5)), (T_BISC, (0, -SEAT_TOP + 0.1, 9.0)),
                   (T_RUBY, (0, -SEAT_TOP + 0.1, 22.0)), (T_RUBY + 0.001, None)])
# tennis ball flying away
group_parts("tball", lambda: ball((2.6, 4.2, -4.6), 0.6, (210, 240, 60), "SmoothPlastic"))
smooth("tball", [(0, None), (T_THREW + 0.15, None), (T_THREW + 0.16, (0, 0, 0)), (T_ZOOM, (-1.0, 4.0, 8.0)), (T_BISC + 0.2, (-2.0, 0.5, 22.0)), (T_RUBY, (-2.0, -0.5, 26.0)), (T_RUBY + 0.001, None)])
# the stick everybody fetches (cold open + law one)
group_parts("stick", lambda: block((0, 4.6, -7.4), (0.3, 0.3, 2.4), (130, 85, 45), "Wood", (0, 60, 30)))
smooth("stick", [(0, (0, 0, 0)), (0.5, (1.0, 5.0, 6.0)), (T_PART, (2.0, 2.0, 14.0)), (T_PART + 0.001, None),
                 (T_FETCH - 0.001, None), (T_FETCH, (0, 0, 0)), (T_FETCH + 0.4, (1.0, 5.0, 6.0)), (T_LAW2, (2.0, 2.0, 14.0)), (T_LAW2 + 0.001, None)])

# ---------------------------------------------------------------- squirrel jail
for k in range(9):
    vcyl(JX - 2.4 + k * 0.6, 0.1, JZ + 1.6, 3.6, 0.14, (60, 60, 65), "Metal")
    vcyl(JX - 2.4 + k * 0.6, 0.1, JZ - 1.6, 3.6, 0.14, (60, 60, 65), "Metal")
for k in range(6):
    vcyl(JX - 2.5, 0.1, JZ - 1.5 + k * 0.6, 3.6, 0.14, (60, 60, 65), "Metal")
    vcyl(JX + 2.5, 0.1, JZ - 1.5 + k * 0.6, 3.6, 0.14, (60, 60, 65), "Metal")
block((JX, 3.8, JZ), (5.3, 0.3, 3.5), (70, 70, 75), "Metal")
block((JX, 0.15, JZ), (5.3, 0.1, 3.5), (120, 120, 125), "Metal")
sign((JX, 4.7, JZ + 1.8), (4.6, 1.0, 0.06), "SQUIRREL JAIL", (255, 255, 255), (200, 40, 40), yaw=180)


def squirrel(x, z, yaw):
    fur, belly = (165, 105, 60), (235, 205, 165)
    place([("Block", (0, 0.55, 0), (0.6, 0.8, 0.5), fur, "SmoothPlastic", (0, 0, 0)), ("Block", (0, 0.5, -0.27), (0.4, 0.55, 0.04), belly, "SmoothPlastic", (0, 0, 0)),
           ("Block", (0, 1.15, -0.05), (0.5, 0.45, 0.45), fur, "SmoothPlastic", (0, 0, 0)),
           ("Ball", (-0.12, 1.22, -0.28), (0.1, 0.1, 0.05), BLACK, "SmoothPlastic", (0, 0, 0)), ("Ball", (0.12, 1.22, -0.28), (0.1, 0.1, 0.05), BLACK, "SmoothPlastic", (0, 0, 0)),
           ("Block", (-0.16, 1.45, 0.0), (0.12, 0.22, 0.08), fur, "SmoothPlastic", (0, 0, 0)), ("Block", (0.16, 1.45, 0.0), (0.12, 0.22, 0.08), fur, "SmoothPlastic", (0, 0, 0)),
           ("Block", (0, 1.0, 0.55), (0.45, 1.2, 0.4), fur, "SmoothPlastic", (-20, 0, 0)), ("Block", (0, 1.7, 0.75), (0.5, 0.6, 0.45), fur, "SmoothPlastic", (-50, 0, 0)),
           # tiny striped jail shirt
           ("Block", (0, 0.75, -0.26), (0.62, 0.12, 0.06), (250, 250, 250), "SmoothPlastic", (0, 0, 0)), ("Block", (0, 0.45, -0.26), (0.62, 0.12, 0.06), (250, 250, 250), "SmoothPlastic", (0, 0, 0))],
          x, 0.2, z, yaw)


for (x, z, yaw) in ((JX - 1.3, JZ + 0.6, 180), (JX, JZ + 0.4, 170), (JX + 1.3, JZ + 0.6, 195)):
    squirrel(x, z, yaw)

# ---------------------------------------------------------------- letters flying off the banned mailman
for k in range(5):
    gid = "mail%d" % k
    group_parts(gid, lambda k=k: block((-6.0 + k * 0.5, 3.0, 4.0), (0.8, 0.05, 0.55), (250, 250, 245), "SmoothPlastic", (k * 25, k * 40, 10)))
    smooth(gid, [(0, None), (T_BANNED - 0.001, None), (T_BANNED, (0, 0, 0)), (T_LAW3, (-3.0 + k * 1.2, 3.0 + k * 0.6, 4.0 - k)), (T_LAW3 + 0.001, None)])

# ---------------------------------------------------------------- poofs + bubbles
poof("p_r", 0, PLAT_Y + 1.0, -8.0, T_SAT, 0.8, 0.5)
poof("p_g", 0, PLAT_Y + 1.4, -7.6, T_SATG + 0.2, 0.8, 0.5)
bubble("b_part", 0.0, 9.2, -8.6, "PART 2!", T_PART, T_OUR, wd=3.8, tail=-1)
bubble("b_ban", -7.5, 6.8, 3.5, "BANNED!", T_BANNED, T_LAW3, wd=4.0, tail=-1)
bubble("b_rubyy", 0.0, 7.4, -8.6, "MAYOR RUBY!", T_MAYORR, T_HUGE, wd=4.8, tail=-1)
bubble("b_gma", 0.0, 8.6, -8.6, "MAYOR GRANDMA!", T_MAYORG, T_LAWB, wd=6.2, tail=-1)
bubble("b_q", 0.0, 8.4, -8.0, "YOUR LAW 1?", T_CHAT, END, wd=5.2, tail=-1)
for i, (x, z) in enumerate(((-6.9, 1.0), (-2.3, 1.5), (2.3, 1.0), (6.9, 1.5))):
    bubble("zz%d" % i, x + 0.4, 6.2 + (i % 2) * 0.6, z, "Z z z", T_BED, END, wd=2.6, tail=-1)

save(__file__)
