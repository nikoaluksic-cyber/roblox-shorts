import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARKED = (-600, -600)

T_NOON, T_THE, T_LAVA, T_FOR, T_GRANDMA, T_MAILBOX, T_THEM, T_POGO, T_THERES, T_TOUCH, T_OR, T_RISE = w(6), w(7), w(11), w(12), w(14), w(18), w(19), w(24), w(25), w(29), w(32), w(36)
T_THEN, T_DROPPED, T_PHONE, T_AND, T_STEPPED, T_DOWN, T_SIZZLE, T_THE2, T_UP, T_HOUSES, T_OVER, T_ROOFS = w(37), w(39), w(41), w(42), w(45), w(46), w(47), w(48), w(52), w(54), w(55), w(57)
T_ITS, T_EVERY, T_TOWER, T_CHAT, T_THEN3, T_PIP, T_SHE, T_KICKED, T_VALVE, T_SPLASH, T_WATER, T_AND2 = w(58), w(61), w(64), w(65), w(69), w(73), w(77), w(78), w(81), w(82), w(83), w(85)
T_ROCK, T_HUGE, T_PIP2, T_AURA, T_ANDKAI, T_HIS, T_STUCK, T_BRO2, T_GROUNDED, T_LIT = w(91), w(92), w(94), w(99), w(100), w(102), w(105), w(109), w(111), w(112)

TX, TZ = TOWER
bx, bz = BENCH
mx, mz = MAILBOX
cx, cz = CLOCK
rx, rz = RULE
KAI_STUCK = (2.0, 2.0)
PIP_END = (KAI_STUCK[0] + 4.2, KAI_STUCK[1] + 1.2)
PIP_ROOF = (TX + 2.6, TZ + 4.2)

PHONE = [P("Right Arm", "Block", [0.6, 1.0, 0.1], [0, -1.05, -0.56], (30, 30, 35), show=[[0, T_DROPPED]]),
         P("Right Arm", "Block", [0.5, 0.85, 0.04], [0, -1.05, -0.63], (90, 170, 255), mat="Neon", show=[[0, T_DROPPED]])]
POGO = [P("Torso", "Block", [0.22, 3.2, 0.22], [0, -1.7, -1.05], (60, 60, 65), mat="Metal"),
        P("Torso", "Block", [0.4, 0.8, 0.4], [0, -2.9, -1.05], (200, 200, 205), mat="Metal"),
        P("Torso", "Block", [4.4, 0.22, 0.22], [0, -0.55, -1.05], (220, 40, 45)),
        P("Torso", "Block", [1.4, 0.14, 0.4], [0, -2.3, -1.05], (40, 40, 45))]
MAILBAG = [P("Torso", "Block", [1.2, 1.0, 0.5], [0.6, -0.6, 0.75], (150, 100, 60)), P("Torso", "Block", [1.25, 0.3, 0.52], [0.6, -0.15, 0.75], (120, 80, 45))]

CAST = {
    "kai": dressed("Kai", "a", 0.75, top=hoodie((40, 170, 220), graphic=logo_circle((250, 250, 250), (40, 170, 220))), bottom=jeans((60, 60, 70)), shoes=sneakers((250, 250, 250), accent=(250, 80, 60)),
                   hair=beanie((250, 80, 60), pom=(250, 250, 250)), extras=[headphones((30, 30, 30), cups=(250, 80, 60)), PHONE]),
    "pip": dressed("Pip", "c", 0.65, top=overalls((230, 90, 150), (250, 250, 250)), bottom=shorts((230, 90, 150)), shoes=sneakers((250, 220, 60)),
                   hair=pigtails((40, 25, 20), tie=(250, 220, 60)), extras=[glasses((230, 90, 150), round_=True)]),
    "grandma": dressed("Grandma", "b", 0.95, top=longsleeve((150, 110, 190), cuffs=(250, 250, 250)), bottom=slacks((90, 70, 120)), shoes=dress_shoes((70, 50, 60)),
                       hair=bun((225, 225, 230)), extras=[glasses((80, 50, 90), round_=True), necklace((250, 250, 250))]),
    "mail": dressed("Mailman", "d", 1.0, top=buttoned((90, 130, 200), buttons=(250, 250, 250), collar=(60, 90, 150), pocket=True), bottom=shorts((40, 60, 110)), shoes=boots((40, 40, 45)),
                    hair=cap_hat((40, 60, 110), logo=(250, 250, 250)), extras=[mustache((40, 30, 25)), POGO, MAILBAG]),
    "t0": dressed("Mr. Diaz", "c", 1.0, top=tshirt((250, 200, 60), graphic=logo_stripes((40, 40, 40))), bottom=jeans((40, 50, 80)), shoes=sneakers((40, 40, 40)),
                  hair=hair_side_part((30, 25, 20)), extras=[beard((30, 25, 20)), watch()]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


KAI_B = (bx, SEAT_Y, bz)
KAI_D = (bx, LAVA_Y, bz - 2.2)
GMA = (mx, MB_TOP, mz)
T0P = (28.0, 2.8, -7.0)
ROOF = {"grandma": (TX - 4.0, TZ + 1.5), "mail": (TX - 2.0, TZ - 3.2), "t0": (TX + 2.6, TZ - 3.4), "kai": (TX + 0.6, TZ + 1.6), "pip": PIP_ROOF}
R3 = {k: (v[0], ROOF_Y, v[1]) for k, v in ROOF.items()}

TRACKS = {}
TRACKS["kai"] = [K(0, KAI_B, 0, "holdPaper", "happy", cut=True), K(T_LAVA, KAI_B, 0, "holdPaper", "cool"), K(T_DROPPED, KAI_B, 0, "shockedPose", "shocked"),
                 K(T_AND, KAI_B, 0, "idle", "determined"), K(T_STEPPED, KAI_B, 0, "walk", "determined"), K(T_DOWN, KAI_D, 0, "idle", "nervous"),
                 K(T_SIZZLE, KAI_D, 0, "shockedPose", "yelling"), park(T_THE2),
                 K(T_EVERY, R3["kai"], 180, "shockedPose", "nervous", cut=True), K(T_CHAT, R3["kai"], 180, "shockedPose", "worried"),
                 K(T_SPLASH, R3["kai"], 160, "shockedPose", "amazed"), K(T_HUGE, R3["kai"], 180, "waveHigh", "happy"),
                 K(T_ANDKAI, (KAI_STUCK[0], LAVA_Y - 0.8, KAI_STUCK[1]), 200, "shockedPose", "confused", cut=True),
                 K(T_HIS, (KAI_STUCK[0], LAVA_Y - 0.8, KAI_STUCK[1]), 200, "stumble", "angry"),
                 K(T_BRO2, (KAI_STUCK[0], LAVA_Y - 0.8, KAI_STUCK[1]), 200, "tired", "sad"), K(T_LIT, (KAI_STUCK[0], LAVA_Y - 0.8, KAI_STUCK[1]), 200, "tired", "sobbing")]
TRACKS["pip"] = [park(0), K(T_EVERY, R3["pip"], 180, "idle", "nervous", cut=True), K(T_THEN3, R3["pip"], 180, "idle", "nerd"), K(T_PIP, R3["pip"], 180, "proud", "smirk"),
                 K(T_SHE, R3["pip"], -53, "idle", "determined"), K(T_KICKED, R3["pip"], -53, "kick", "furious"), K(T_SPLASH, R3["pip"], -53, "idle", "amazed"),
                 K(T_HUGE, R3["pip"], 180, "waveHigh", "happy"), K(T_PIP2, R3["pip"], 180, "proud", "cool"),
                 K(T_ANDKAI, (PIP_END[0], LAVA_Y, PIP_END[1]), 140, "idle", "smirk", cut=True), K(T_STUCK, (PIP_END[0], LAVA_Y, PIP_END[1]), 140, "laugh", "laugh")]
TRACKS["grandma"] = [K(0, GMA, 180, "handsHips", "smug", cut=True), K(T_GRANDMA, GMA, 180, "proud", "proud"), K(T_THEM, GMA, 180, "handsHips", "smug"), park(T_UP),
                     K(T_EVERY, R3["grandma"], 170, "shockedPose", "scared", cut=True), K(T_CHAT, R3["grandma"], 170, "shockedPose", "shocked"),
                     K(T_SPLASH, R3["grandma"], 170, "shockedPose", "amazed"), K(T_HUGE, R3["grandma"], 180, "waveHigh", "laugh")]
# the mailman bounces down the sidewalk on his pogo stick
mk = [K(0, (2.5, LAVA_Y, -7.4), -115, "shockedPose", "cool", cut=True)]
t, x, up = 0.0, 2.5, False
while t < T_THERES:
    t += 0.19
    x += 0.22
    up = not up
    mk.append(K(round(t, 3), (x, LAVA_Y + (1.6 if up else 0.0), -7.4), -115, "shockedPose", "cool" if t < T_THERES else "happy"))
mk = [k for k in mk if k["t"] < T_THERES] + [park(T_THERES)]
TRACKS["mail"] = mk + [K(T_EVERY, R3["mail"], 190, "shockedPose", "scared", cut=True), K(T_CHAT, R3["mail"], 190, "shockedPose", "gasp"),
                       K(T_SPLASH, R3["mail"], 190, "shockedPose", "amazed"), K(T_HUGE, R3["mail"], 180, "shockedPose", "laugh")]
TRACKS["t0"] = [K(0, T0P, 180, "idle", "cool", cut=True), K(T_LAVA, T0P, 180, "handsHips", "smirk"), park(T_UP),
                K(T_EVERY, R3["t0"], 170, "shockedPose", "worried", cut=True), K(T_SPLASH, R3["t0"], 170, "shockedPose", "amazed"),
                K(T_HUGE, R3["t0"], 180, "waveHigh", "starstruck")]


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


RY = ROOF_Y
SHOTS = [
    still(0.0, T_THE, (cx, 7.4, cz - 13.0), (cx, 7.0, cz), 50, push=2.0, kick=[T_NOON, 0.8], note="Hook: the clock hits 12:00 on TUESDAY"),
    still(T_THE, T_FOR, (-14.0, 9.0, 30.0), (-6.0, 2.0, -6.0), 62, push=1.0, kick=[T_LAVA, 1.0], shake=0.02, note="the floor turns into LAVA"),
    still(T_FOR, T_GRANDMA, (8.0, 1.8, 4.0), (-10.0, 1.6, -2.0), 60, push=0.8, note="For real (low over the lava)"),
    still(T_GRANDMA, T_THEM, (mx + 1.5, 7.2, mz + 12.5), (mx, 5.6, mz), 56, push=0.8, kick=[T_MAILBOX, 0.9], note="Grandma lives on her MAILBOX"),
    S2(T_THEM, T_THERES, ((8.1, 4.4, 4.0), (8.1, 2.8, -7.4)), ((9.9, 4.4, 4.0), (9.9, 2.8, -7.4)), (62, 60), kick=[T_POGO, 0.8], note="mailman on a POGO STICK"),
    S2(T_THERES, T_OR, ((rx, 5.0, rz - 15.0), (rx, 4.4, rz)), ((rx, 5.0, rz - 12.5), (rx, 4.4, rz)), (58, 56), kick=[T_TOUCH, 0.6], note="rule: DON'T TOUCH THE LAVA"),
    still(T_OR, T_THEN, (-20.0, 1.3, 6.0), (-20.0, 2.0, -9.0), 64, push=1.2, kick=[T_RISE, 1.0], shake=0.015, note="or it starts to RISE"),
    still(T_THEN, T_AND, (bx + 1.0, 4.4, bz - 8.0), (bx, 3.4, bz), 54, push=0.8, note="Kai drops his phone"),
    still(T_AND, T_SIZZLE, (bx + 4.0, 3.8, bz - 10.0), (bx, 2.4, bz - 1.2), 58, push=0.8, kick=[T_DOWN, 0.8], note="bro just stepped DOWN"),
    still(T_SIZZLE, T_THE2, (bx + 2.5, 3.4, bz - 13.0), (bx, 2.0, bz - 2.2), 56, push=0.6, kick=[T_SIZZLE, 1.0], shake=0.03, note="SIZZLE"),
    still(T_THE2, T_UP, (0.0, 6.0, 26.0), (0.0, 5.0, -14.0), 64, push=0.8, shake=0.015, note="the lava started rising"),
    still(T_UP, T_OVER, (4.0, 9.5, 14.0), (4.0, 6.0, -9.5), 62, push=1.0, kick=[T_HOUSES, 0.8], shake=0.015, note="up the HOUSES"),
    still(T_OVER, T_ITS, (4.0, 22.0, 18.0), (4.0, 12.0, -18.0), 64, push=1.0, kick=[T_ROOFS, 0.8], shake=0.015, note="over the ROOFS"),
    S2(T_ITS, T_EVERY, ((0.0, 40.0, 50.0), (8.0, 14.0, -20.0)), ((6.0, 42.0, 46.0), (10.0, 16.0, -24.0)), (66, 64), note="It's giving volcano"),
    still(T_EVERY, T_CHAT, (TX + 2.0, 32.0, TZ + 24.0), (TX, 27.0, TZ), 60, push=1.0, kick=[T_TOWER, 0.8], note="everybody climbed the WATER TOWER"),
    still(T_CHAT, T_THEN3, (TX - 3.5, 31.2, TZ + 9.5), (TX - 3.0, 29.5, TZ - 1.0), 54, push=0.6, note="Chat, is this real?"),
    still(T_THEN3, T_SHE, (PIP_ROOF[0] - 0.2, 31.0, PIP_ROOF[1] + 6.5), (PIP_ROOF[0], 29.6, PIP_ROOF[1]), 48, push=0.6, kick=[T_PIP, 0.5], note="Kai's little sister Pip had an idea"),
    still(T_SHE, T_SPLASH, (TX + 11.4, 30.0, TZ + 5.7), (TX + 3.8, 28.4, TZ + 3.3), 58, push=0.8, kick=[T_VALVE, 1.0], note="she kicked the tower's VALVE"),
    still(T_SPLASH, T_WATER, (TX + 6.0, 26.0, TZ + 34.0), (TX, 20.0, TZ), 66, push=1.0, kick=[T_SPLASH, 1.2], shake=0.03, note="SPLASH"),
    still(T_WATER, T_AND2, (0.0, 24.0, 34.0), (4.0, 4.0, -14.0), 66, push=0.8, shake=0.01, note="water everywhere, the lava drops"),
    still(T_AND2, T_HUGE, (-6.0, 10.0, 22.0), (0.0, 1.0, -6.0), 62, push=0.8, kick=[T_ROCK, 1.0], note="all the lava turned to ROCK"),
    still(T_HUGE, T_PIP2, (TX + 1.0, 31.0, TZ + 15.0), (TX, 28.6, TZ), 60, push=0.8, note="Huge W (everyone cheers on the tower)"),
    still(T_PIP2, T_ANDKAI, (PIP_ROOF[0] - 0.4, 31.0, PIP_ROOF[1] + 7.0), (PIP_ROOF[0], 29.6, PIP_ROOF[1]), 52, push=0.6, kick=[T_AURA, 0.6], note="Pip got +1000 aura"),
    still(T_ANDKAI, T_HIS, (KAI_STUCK[0] + 0.6, 3.4, KAI_STUCK[1] + 7.0), (KAI_STUCK[0], 2.2, KAI_STUCK[1]), 52, push=0.6, note="And Kai?"),
    still(T_HIS, T_BRO2, (KAI_STUCK[0] + 1.2, 2.0, KAI_STUCK[1] + 6.0), (KAI_STUCK[0], 1.3, KAI_STUCK[1]), 54, push=0.5, kick=[T_STUCK, 0.6], note="his sneaker was stuck in the rock"),
    still(T_BRO2, T_LIT, (KAI_STUCK[0] + 2.5, 3.8, KAI_STUCK[1] + 11.0), (KAI_STUCK[0] + 2.0, 2.2, KAI_STUCK[1] + 0.5), 56, push=0.8, kick=[T_GROUNDED, 1.0], note="Bro got GROUNDED"),
    still(T_LIT, D, (KAI_STUCK[0] + 0.3, 2.9, KAI_STUCK[1] + 4.2), (KAI_STUCK[0], 2.5, KAI_STUCK[1]), 46, push=0.6, note="Literally."),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_NOON, T_LAVA, T_DOWN, T_SIZZLE, T_VALVE, T_SPLASH, T_ROCK, T_GROUNDED]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_LAVA, T_POGO, T_POGO + 0.38, T_ROCK, T_AURA],
    "hit": [T_DOWN, T_VALVE, T_GROUNDED],
    "boom": [T_LAVA + 0.05, T_SPLASH],
    "ding": [T_NOON, T_PIP],
    "alarm": [[T_NOON, T_NOON + 0.9]],
    "slide": [[T_SIZZLE, T_SIZZLE + 0.45], [T_WATER, T_AND2]],
    "rumble": [[T_THE2, T_EVERY]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=qa)
