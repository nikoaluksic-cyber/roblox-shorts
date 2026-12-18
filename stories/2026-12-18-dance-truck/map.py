import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from kit import *
from mapfx import *
from world import *
import json as _j

HERE = os.path.dirname(os.path.abspath(__file__))
reset(seed=1818)
_W = _j.load(open(os.path.join(HERE, "words.json")))["words"]
w = lambda i: _W[i][1]

T_UP, T_BOOM, T_CRABS, T_DANCED, T_SHARK, T_NOCAP, T_THE_L, T_ROBOT, T_THEN_K, T_OFF = w(49), w(50), w(57), w(58), w(60), w(64), w(66), w(70), w(71), w(75)
T_BRO, T_PLUG, T_SILENCE, T_THREE, T_MAX = w(43), w(106), w(107), w(114), w(36)

TX, TZ = TRUCK
PX, PY, PZ = PANEL
SAND, SAND2, WET = (240, 222, 165), (232, 210, 150), (210, 190, 135)


def norm(p, s=1.0):
    return [(q[0], tuple(v * s for v in q[1]), tuple(v * s for v in q[2]), q[3], "SmoothPlastic", q[4] if len(q) > 4 else (0, 0, 0)) for q in p]


# ================================================================== models
def truck(x, z, yaw=0):
    """ice cream truck; local +X is the front"""
    W, PK, DK = (250, 250, 250), (250, 130, 175), (60, 60, 70)
    p = [("Block", (-0.6, 2.9, 0), (6.4, 4.2, 3.6), W), ("Block", (3.4, 2.1, 0), (1.8, 2.8, 3.4), W), ("Block", (4.33, 2.8, 0), (0.06, 1.2, 2.8), (150, 200, 235)),
         ("Block", (-0.6, 1.0, 0), (6.5, 0.5, 3.65), PK), ("Block", (-0.6, 5.07, 0), (6.5, 0.14, 3.7), PK),
         ("Block", (-0.2, 3.2, 1.83), (2.6, 1.5, 0.06), DK), ("Block", (-0.2, 3.2, -1.83), (2.6, 1.5, 0.06), DK),
         ("Block", (-0.2, 2.3, 2.1), (2.8, 0.2, 0.6), PK), ("Block", (-0.2, 2.3, -2.1), (2.8, 0.2, 0.6), PK),
         ("Block", (-1.6, 6.2, 0), (1.3, 1.3, 1.3), (230, 180, 110), (45, 0, 0)), ("Ball", (-1.6, 7.3, 0), (1.9, 1.7, 1.9), PK), ("Ball", (-1.6, 8.2, 0), (0.5, 0.5, 0.5), (220, 40, 50)),
         ("Ball", (4.35, 1.4, 1.2), (0.3, 0.5, 0.5), (255, 240, 180)), ("Ball", (4.35, 1.4, -1.2), (0.3, 0.5, 0.5), (255, 240, 180)),
         # roof speaker (cone faces +Z, the beach)
         ("Block", (1.6, 6.0, 0), (1.8, 1.7, 1.5), (40, 40, 46)), ("Cylinder", (1.6, 6.0, 0.8), (0.12, 1.3, 1.3), (90, 90, 100), (0, 90, 0)),
         ("Cylinder", (1.6, 6.0, 0.88), (0.06, 0.5, 0.5), (25, 25, 28), (0, 90, 0)), ("Block", (1.6, 5.1, 0), (0.4, 0.2, 0.4), (40, 40, 46)),
         # volume panel (rear of the +Z side)
         ("Block", (-3.1, 2.7, 1.86), (1.3, 2.5, 0.06), (45, 45, 55))]
    for wx in (-2.6, 2.6):
        for wz in (-1.75, 1.75):
            p.append(("Cylinder", (wx, 0.75, wz), (0.6, 1.5, 1.5), (30, 30, 32), (0, 90, 0)))
    place(norm(p), x, 0, z, yaw)
    sign((x - 0.6, 4.35, z + 1.9), (3.6, 0.7, 0.06), "ICE CREAM", (220, 60, 120), (255, 255, 255), yaw=180)
    sign((x - 0.6, 4.35, z - 1.9), (3.6, 0.7, 0.06), "ICE CREAM", (220, 60, 120), (255, 255, 255), yaw=0)


def crab_parts():
    r, dk = (230, 70, 50), (180, 45, 35)
    p = [("Ball", (0, 0.45, 0), (1.3, 0.6, 0.9), r), ("Block", (0.9, 0.55, 0.35), (0.6, 0.12, 0.12), r, (0, -30, 25)), ("Block", (-0.9, 0.55, 0.35), (0.6, 0.12, 0.12), r, (0, 30, -25)),
         ("Ball", (1.2, 0.8, 0.55), (0.45, 0.35, 0.3), dk), ("Ball", (-1.2, 0.8, 0.55), (0.45, 0.35, 0.3), dk)]
    for sx in (-1, 1):
        p += [("Block", (sx * 0.2, 0.85, 0.3), (0.08, 0.4, 0.08), dk), ("Ball", (sx * 0.2, 1.1, 0.32), (0.2, 0.2, 0.2), (250, 250, 250)),
              ("Ball", (sx * 0.2, 1.12, 0.41), (0.09, 0.09, 0.05), (15, 15, 15))]
        for k in range(3):
            p.append(("Block", (sx * 0.75, 0.2, -0.25 + k * 0.25), (0.5, 0.08, 0.08), dk, (0, 0, sx * -35)))
    return norm(p)


def shark_upright(s=1.0):
    """standing on its tail, head up, facing +Z (mouth toward the camera)"""
    g, wb = (120, 135, 150), (240, 240, 245)
    p = [("Block", (0, 4.4, 0), (2.0, 6.0, 2.0), g), ("Block", (0, 4.6, 0.6), (1.9, 5.2, 0.8), wb), ("Ball", (0, 7.5, 0), (1.9, 2.0, 1.9), g),
         ("Block", (0, 4.8, -1.5), (0.3, 1.6, 1.6), g, (30, 0, 0)), ("Block", (0.6, 0.8, -0.3), (0.3, 1.4, 0.5), g, (0, 0, 40)), ("Block", (-0.6, 0.8, -0.3), (0.3, 1.4, 0.5), g, (0, 0, -40)),
         ("Block", (1.2, 5.6, 0.2), (1.2, 0.3, 0.8), g, (0, 0, -35)), ("Block", (-1.2, 5.6, 0.2), (1.2, 0.3, 0.8), g, (0, 0, 35)),
         ("Block", (0, 6.9, 0.92), (1.6, 0.6, 0.12), (60, 20, 25)), ("Ball", (0, 8.6, 0.2), (1.4, 1.2, 1.4), g),
         ("Block", (1.5, 5.4, 0.3), (1.8, 0.35, 0.9), g, (0, 0, -45)), ("Block", (-1.5, 5.4, 0.3), (1.8, 0.35, 0.9), g, (0, 0, 45))]
    for sx in (-1, 1):
        p += [("Ball", (sx * 0.5, 7.9, 0.85), (0.38, 0.38, 0.12), (250, 250, 250)), ("Ball", (sx * 0.5, 7.9, 0.92), (0.18, 0.18, 0.06), (15, 15, 15))]
    for k in range(5):
        p.append(("Block", (-0.6 + k * 0.3, 7.12, 0.99), (0.18, 0.22, 0.06), (255, 255, 255), (0, 0, 45)))
        p.append(("Block", (-0.6 + k * 0.3, 6.68, 0.99), (0.18, 0.22, 0.06), (255, 255, 255), (0, 0, 45)))
    return norm(p, s)


def note(x, y, z, c=(30, 30, 35)):
    part("Cylinder", (x, y, z), (0.12, 0.55, 0.55), c, "SmoothPlastic", (0, 90, 0))
    block((x + 0.24, y + 0.75, z), (0.1, 1.5, 0.1), c)
    block((x + 0.5, y + 1.42, z), (0.5, 0.18, 0.1), c, "SmoothPlastic", (0, 0, -20))


def note_stream(gid, x0, y0, z0, t0, t1, rise=3.2, period=0.9, seed=1, big=1.0):
    """notes rising out of a speaker, looping (each loop: up `rise`, then jump back down)"""
    rr = random.Random(seed)

    def b():
        for k in range(3):
            note(x0 + rr.uniform(-1.2, 1.2) * big, y0 + k * 1.2 * big, z0 + rr.uniform(-0.2, 0.2), rr.choice([(30, 30, 35), (230, 60, 120), (60, 120, 230)]))
    group_parts(gid, b)
    keys = [(0, None), (t0 - 0.001, None)]
    t = t0
    while t < t1:
        keys += [(t, (0, 0, 0)), (min(t + period - 0.002, t1 - 0.001), (0, rise, 0))]
        t += period
    keys.append((t1, None))
    smooth(gid, keys)


# ================================================================== BEACH
block((0, -0.5, 0), (900, 1, 900), SAND, "Sand")
for i in range(40):
    x, z = random.uniform(-110, 110), random.uniform(SHORE_Z + 2, 60)
    block((x, 0.02 + (i % 6) * 0.004, z), (random.uniform(4, 10), 0.04, random.uniform(4, 10)), SAND2, "Sand", (0, random.uniform(0, 90), 0))
block((0, 0.03, SHORE_Z + 1.2), (600, 0.04, 3.0), WET, "Sand")
block((0, 0.15, SHORE_Z - 150), (900, 0.3, 300), (60, 150, 220))
for k in range(26):
    block((random.uniform(-100, 100), 0.33, SHORE_Z - random.uniform(2, 60)), (random.uniform(4, 9), 0.05, 0.8), (235, 248, 255))
block((0, 0.32, SHORE_Z - 0.6), (600, 0.04, 1.1), (245, 250, 255))
sky_clouds(30)

# boardwalk + beach huts behind the beach (+Z)
block((0, 0.5, 34), (220, 0.4, 8), (180, 130, 85), "WoodPlanks")
for k in range(-6, 7):
    hx = k * 16
    c = [(250, 140, 150), (120, 200, 240), (250, 220, 90), (150, 220, 160)][k % 4]
    block((hx, 4.0, 42), (10, 7, 7), c)
    block((hx, 7.9, 42), (11, 0.8, 8), (250, 250, 250))
    block((hx, 2.8, 38.45), (2.6, 4.6, 0.12), (250, 250, 250))
    block((hx, 2.6, 38.32), (2.0, 4.2, 0.12), tuple(int(v * 0.7) for v in c))
for px in (-44, -36, 40, 50):
    vcyl(px, 0, 22 + (px % 5), 11, 0.8, (150, 105, 60), "Wood")
    for a in range(6):
        ang = a * 60 + px
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        block((px + ca * 2.2, 11.0, 22 + (px % 5) + sa * 2.2), (4.6, 0.25, 1.3), (60, 160, 70), "SmoothPlastic", (0, -ang, -18))

# umbrellas + towels (off the walking lanes)
for ux, uz, c in ((-40.0, 17.0, (240, 80, 80)), (20.0, 10.0, (80, 150, 240)), (-36.0, -2.0, (250, 200, 60)), (28.0, -4.0, (150, 90, 220))):
    vcyl(ux, 0, uz, 6.0, 0.25, (240, 240, 240))
    part("Cylinder", (ux, 6.0, uz), (0.5, 6.5, 6.5), c, "SmoothPlastic", (0, 0, 90))
    ball((ux, 6.3, uz), 0.5, (250, 250, 250))
    block((ux + 2.6, 0.08, uz + 0.5), (2.2, 0.06, 4.2), tuple(min(255, v + 20) for v in c))
for bx, bz, c in ((-30.0, 22.0, (250, 120, 60)), (26.0, 20.0, (60, 200, 160))):
    ball((bx, 0.9, bz), 1.8, c)

# lifeguard tower
X0, Z0 = TOWER
for lx in (-1.6, 1.6):
    for lz in (-1.6, 1.6):
        block((X0 + lx, 3.0, Z0 + lz), (0.35, 6.0, 0.35), (250, 250, 250))
block((X0, 6.2, Z0), (4.6, 0.4, 4.6), (250, 250, 250))
block((X0, 8.0, Z0 - 0.6), (4.0, 3.2, 3.2), (230, 60, 50))
block((X0, 9.8, Z0 - 0.6), (4.8, 0.4, 4.2), (250, 250, 250))
block((X0, 8.0, Z0 + 1.02), (2.6, 1.6, 0.06), (160, 210, 240), "Glass")
sign((X0, 7.0, Z0 + 2.35), (4.4, 0.9, 0.1), "LIFEGUARD", (255, 255, 255), (230, 60, 50), yaw=180)
for k in range(5):
    block((X0 + 2.6, 0.6 + k * 1.2, Z0 + 2.0 + k * 0.05), (1.6, 0.14, 0.4), (250, 250, 250))
seg((X0 + 1.85, 0, Z0 + 2.0), (X0 + 1.85, 6.2, Z0 + 2.2), 0.18, (250, 250, 250))
seg((X0 + 3.35, 0, Z0 + 2.0), (X0 + 3.35, 6.2, Z0 + 2.2), 0.18, (250, 250, 250))

# rule board (text faces +Z)
RX, RZ = RULE
for sx in (-1, 1):
    vcyl(RX + sx * 5.4, 0.0, RZ - 0.3, 7.4, 0.4, (150, 105, 60), "Wood")
block((RX, 5.2, RZ), (10.0, 5.0, 0.3), (250, 245, 230))
sign((RX, 6.7, RZ + 0.2), (9.4, 1.3, 0.1), "BEACH RULE:", (200, 40, 45), (250, 245, 230), yaw=180)
sign((RX, 5.2, RZ + 0.2), (9.4, 1.2, 0.1), "NEVER TURN THE", (40, 40, 50), (250, 245, 230), yaw=180)
sign((RX, 3.7, RZ + 0.2), (9.4, 1.3, 0.1), "MUSIC TO MAX!", (40, 40, 50), (250, 245, 230), yaw=180)

# truck + volume meter + power post
truck(TX, TZ)
sign((PX, 3.75, PZ + 0.05), (1.1, 0.3, 0.04), "VOLUME", (255, 255, 255), (45, 45, 55), yaw=180)
BAR_C = [(80, 210, 90), (80, 210, 90), (240, 220, 60), (250, 150, 40), (240, 50, 50)]
for k in range(2):
    block((PX, 2.95 + k * 0.17, PZ + 0.05), (0.9, 0.12, 0.04), BAR_C[k], "Neon")
group_parts("bars", lambda: [block((PX, 2.95 + k * 0.17, PZ + 0.05), (0.9, 0.12, 0.04), BAR_C[k], "Neon") for k in range(2, 5)])
shown("bars", T_UP - 0.15, T_PLUG)
group_parts("bars_lo", lambda: [block((PX, 2.95 + k * 0.17, PZ + 0.05), (0.9, 0.12, 0.04), (70, 70, 80)) for k in range(2, 5)])
smooth("bars_lo", [(0, (0, 0, 0)), (T_UP - 0.151, (0, 0, 0)), (T_UP - 0.15, None), (T_PLUG - 0.001, None), (T_PLUG, (0, 0, 0))])
sign((PX, 1.75, PZ + 0.05), (1.0, 0.3, 0.04), "MAX ->", (240, 60, 60), (45, 45, 55), yaw=180)


def knob():
    part("Cylinder", (PX, 2.3, PZ + 0.2), (0.32, 0.75, 0.75), (220, 220, 225), "Metal", (0, 90, 0))
    block((PX, 2.5, PZ + 0.38), (0.1, 0.36, 0.04), (240, 50, 50))


OFFK = [(0, (0, 0, 0)), (T_OFF - 0.001, (0, 0, 0)), (T_OFF + 0.25, (0.4, 2.2, 2.2)), (T_OFF + 0.7, (1.2, 3.0, 5.0)), (T_OFF + 1.0, (1.6, 1.0, 7.0)),
        (T_OFF + 1.15, (1.7, -2.15, 7.4))]
wag("knob", knob, (PX, 2.3, PZ), 0, amp=70, freq=1.6, axis="z", keys=OFFK)
GROUPS["knob"]["on"] = [T_BRO, T_OFF + 1.1]

# cable + plug + post
X1, Z1 = POST
vcyl(X1, 0, Z1, 2.6, 0.35, (150, 105, 60), "Wood")
block((X1, 1.4, Z1 + 0.28), (0.6, 0.7, 0.2), (240, 240, 240))
seg((TX - 4.0, 1.1, TZ - 0.6), (X1 + 0.3, 0.1, Z1 - 0.4), 0.14, (30, 30, 32))
seg((X1 + 0.3, 0.1, Z1 - 0.4), (X1 + 0.15, 0.1, Z1 + 1.0), 0.14, (30, 30, 32))


def plug():
    block((X1, 1.4, Z1 + 0.6), (0.4, 0.4, 0.45), (250, 200, 50))
    seg((X1, 1.4, Z1 + 0.82), (X1 + 0.15, 0.1, Z1 + 1.0), 0.14, (30, 30, 32))


group_parts("plug", plug)
smooth("plug", [(0, (0, 0, 0)), (T_PLUG - 0.001, (0, 0, 0)), (T_PLUG + 0.3, (-1.2, 1.6, 1.4)), (T_PLUG + 0.6, (-2.0, -1.25, 2.0))])
poof("plug_poof", X1 - 0.6, 0.6, Z1 + 1.0, T_PLUG, size=0.45, dur=0.5)
poof("knob_poof", PX + 0.3, 1.9, PZ + 0.2, T_OFF, size=0.22, dur=0.4)
poof("boom", TX + 1.6, 4.5, TZ + 2.0, T_BOOM, size=1.0, dur=0.55)

note_stream("notes", TX + 1.6, 6.6, TZ + 1.4, 0, T_UP, period=0.9, seed=3)
note_stream("notes_big", TX + 1.6, 6.6, TZ + 1.4, T_UP, T_PLUG, rise=5.0, period=0.6, seed=5, big=1.6)

# crabs (each rocks side to side once the music is maxed)
for k, (cx, cz) in enumerate(((-6.0, -9.0), (-3.0, -8.2), (0.0, -9.2), (3.0, -8.4), (-1.5, -11.0))):
    gid = f"crab{k}"
    wag(gid, lambda cx=cx, cz=cz: place(crab_parts(), cx, 0, cz, 0), (cx, 0.0, cz), 0, amp=22, freq=3.2 + 0.3 * k, axis="z")
    GROUPS[gid]["on"] = [T_UP, T_PLUG]

# shark: shown from the BOOM, moonwalks backward (-X) along the waterline
SX0, SZ0 = SHARK0
wag("shark", lambda: place(shark_upright(0.9), SX0, -0.3, SZ0, 15), (SX0, 0.0, SZ0), 0, amp=7, freq=2.0, axis="z",
    keys=[(0, None), (T_UP - 0.001, None), (T_UP, (0, 0, 0)), (T_SHARK - 0.2, (0, 0, 0)), (T_SHARK + 1.2, (-3.0, 0, 0)), (T_PLUG - 0.001, (-3.0, 0, 0)), (T_PLUG, None)])
GROUPS["shark"]["on"] = [T_UP, T_PLUG]
for k in range(6):
    block((SX0 - 1.0 - k * 0.6, 0.34 + k * 0.003, SZ0 + 0.2), (0.5, 0.05, 1.6), (240, 250, 255))

# lighthouse on rocks; its top does the robot (swings) once the music is maxed
LX, LZ = LIGHT
for k in range(5):
    ball((LX + random.uniform(-5, 5), 0.8, LZ + random.uniform(-4, 4)), random.uniform(4, 7), (120, 115, 110))
for k in range(6):
    vcyl(LX, 2.0 + k * 3.4, LZ, 3.4, 5.4 - k * 0.35, (240, 50, 50) if k % 2 == 0 else (250, 250, 250))


def light_top():
    y0 = 22.4
    vcyl(LX, y0, LZ, 0.5, 4.6, (40, 40, 46))
    vcyl(LX, y0 + 0.5, LZ, 3.2, 3.0, (255, 240, 150), "Neon")
    vcyl(LX, y0 + 3.7, LZ, 1.2, 3.6, (240, 50, 50))
    ball((LX, y0 + 5.2, LZ), 1.0, (40, 40, 46))
    # robot arms (bent at the elbow) + a face on the lamp room
    for sx in (-1, 1):
        block((LX + sx * 3.2, y0 - 1.2, LZ), (3.0, 0.8, 0.8), (240, 50, 50))
        block((LX + sx * 4.3, y0 + 0.3, LZ), (0.8, 2.6, 0.8), (240, 50, 50))
        block((LX + sx * 4.3, y0 + 1.8, LZ), (1.0, 0.6, 1.0), (40, 40, 46))
        ball((LX + sx * 0.6, y0 + 2.6, LZ + 1.45), 0.5, (20, 20, 24))
    block((LX, y0 + 1.3, LZ + 1.5), (1.4, 0.25, 0.1), (20, 20, 24))


wag("light_top", light_top, (LX, 22.0, LZ), 0, amp=35, freq=1.25, axis="y")
GROUPS["light_top"]["on"] = [T_UP, T_PLUG]

# "3 DAYS LATER" card for the last shot
LOX, LOZ = LOU
group_parts("later", lambda: sign((LOX - 0.3, 5.2, LOZ - 1.6), (5.0, 1.2, 0.2), "3 DAYS LATER", (255, 255, 255), (40, 40, 60), yaw=-140))
shown("later", T_THREE, END)

save(__file__)
