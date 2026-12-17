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

T_CLAP, T_CLOSEST, T_DOUBLES, T_CLAP2, T_COOKIES, T_HUGE, T_CLAP3, T_TWO, T_MASSIVE = w(6), w(7), w(10), w(11), w(16), w(17), w(19), w(23), w(25)
T_SO, T_ZOO, T_THEN, T_SAW, T_BRO, T_CC, T_TWO2, T_FOUR, T_HE, T_EIGHT, T_LIONS = w(27), w(35), w(36), w(40), w(46), w(52), w(53), w(55), w(57), w(61), w(62)
T_A, T_PENG, T_THE, T_POP, T_NAH, T_WHOLE, T_MAIN, T_SO2, T_THOUS, T_DRIVING, T_EVERY, T_INSIDE = w(63), w(65), w(66), w(68), w(69), w(73), w(78), w(79), w(87), w(91), w(96), w(100)
T_GOATED, T_THEN2, T_GIVE, T_AND, T_CLAPPED, T_AT, T_FIFTY, T_ZANES, T_CHAT = w(101), w(105), w(109), w(114), w(118), w(119), w(121), w(122), w(123)

KX, KZ = KITCHEN
SX, SZ = STREET
GX = SX + GATE_DX
PY = 0.22     # zoo path top
WY = 0.3      # sidewalk top
RY = 0.1      # road top


def zane_look(name):
    return dressed(name, "c", 0.75, top=hoodie((220, 50, 50), graphic=logo_star((255, 220, 60))), bottom=jeans((45, 60, 120)), shoes=sneakers((250, 250, 250), accent=(220, 50, 50)),
                   hair=hair_spiky((60, 40, 25)), extras=[watch((30, 30, 30))])


CAST = {
    "zane": zane_look("Zane"),
    "me": dressed("Jess", "c", 0.8, top=tshirt((150, 90, 220), graphic=logo_heart((255, 255, 255))), bottom=shorts((40, 50, 80)), shoes=sneakers((250, 200, 60)),
                  hair=ponytail((60, 40, 25), tie=(250, 200, 60)), extras=[backpack((60, 160, 120))]),
    "mia": dressed("Mia", "b", 0.75, top=dress_top((250, 200, 60), belt=(250, 250, 250)), bottom=slacks((250, 170, 40)), shoes=sneakers((240, 90, 130)),
                   hair=pigtails((30, 20, 15), tie=(240, 90, 130)), extras=[bow((240, 90, 130))]),
    "owen": dressed("Owen", "a", 0.75, top=longsleeve((70, 170, 100), graphic=logo_number((250, 250, 250), (70, 170, 100))), bottom=track_pants((50, 50, 60)), shoes=sneakers((40, 40, 40)),
                    hair=curly((200, 120, 50)), extras=[glasses((40, 40, 40), round_=True)]),
    "keeper": dressed("Zookeeper", "d", 1.0, top=buttoned((190, 170, 110), buttons=(120, 100, 60), collar=(170, 150, 95), pocket=True), bottom=shorts((150, 130, 85)), shoes=boots((100, 70, 40)),
                      hair=cap_hat((120, 140, 70), logo=(250, 250, 250)), extras=[badge(), beard((60, 40, 25))]),
    "t0": dressed("Mr. Bell", "a", 1.0, top=jacket((60, 90, 160), inner=(250, 250, 250)), bottom=slacks((60, 60, 70)), shoes=dress_shoes(),
                  hair=bald_ring((90, 70, 50)), extras=[mustache((90, 70, 50)), glasses()]),
    "t1": dressed("Mrs. Kay", "b", 1.0, top=dress_top((230, 90, 110), belt=(250, 250, 250)), bottom=slacks((150, 50, 70)), shoes=dress_shoes((120, 40, 60)),
                  hair=curly((240, 210, 120)), extras=[necklace()]),
    "t2": dressed("Big Rico", "d", 1.0, top=tshirt((250, 150, 40), graphic=logo_stripes((250, 250, 250))), bottom=jeans((40, 50, 80)), shoes=sneakers((250, 250, 250)),
                  hair=afro((25, 20, 20)), extras=[headphones((30, 30, 30), cups=(250, 150, 40))]),
}

# the clones (all look exactly like Zane)
CLONES = []
for row, rz in enumerate((0.0, -3.6, 3.6, -7.2)):
    for i in range(-3, 4):
        x = SX + 5 + i * 3.6
        if (row == 0 and i == 0) or (row == 3 and i > 2):
            continue
        CLONES.append((x, WY if rz < -7 else RY, rz))
for k in range(len(CLONES)):
    CAST[f"z{k}"] = zane_look("Zane")


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


MIA = (KX + TABLE[0], 0, KZ + TABLE[1] - 2.7)
OWEN = (KX + DESK[0], 0, KZ + DESK[1] - 2.6)
Z_SEAL = (SEAL_X - 1.8, PY, 1.0)
ME_SEAL = (SEAL_X + 2.6, PY, 1.2)
Z_LION = (LION_X + 1.5, PY, 1.0)
Z_PENG = (PENG_X - 1.5, PY, 1.0)
ME_PENG = (PENG_X + 3.2, PY, 1.2)
ME_TRUCK = (SX + TRUCK_DX + 7.5, WY, SZ - 10.2)
Z_END = (SX + 5, RY, SZ)
KEEP = (SX + 19, WY, SZ - 8.2)
T0S, T1S = (SX - 3, WY, SZ - 10.5), (SX + 8, WY, SZ - 10.5)
FOLK = {"t0": (SX - 2, WY, SZ + 9.8), "t1": (SX + 3, WY, SZ + 9.8), "t2": (SX + 8, WY, SZ + 9.8), "me": (SX + 13, WY, SZ + 9.8)}

TRACKS = {}
TRACKS["mia"] = [K(0, MIA, 180, "clap", "happy", cut=True), K(T_DOUBLES, MIA, 180, "shockedPose", "amazed"), K(T_CLAP2, MIA, 180, "clap", "hungry"),
                 K(T_COOKIES, MIA, 180, "shockedPose", "starstruck"), K(T_HUGE, MIA, 180, "waveHigh", "love"), park(T_SO)]
TRACKS["owen"] = [K(0, OWEN, 180, "idle", "bored", cut=True), K(T_CLAP3, OWEN, 180, "clap", "bored"), K(T_TWO, OWEN, 180, "shockedPose", "shocked"),
                  K(T_MASSIVE, OWEN, 180, "tired", "sobbing"), park(T_SO)]
TRACKS["zane"] = [park(0), K(T_THEN, Z_SEAL, 180, "idle", "happy", cut=True), K(T_SAW, Z_SEAL, 180, "lookUp", "amazed"),
                  K(T_BRO, Z_SEAL, 180, "waveHigh", "starstruck"), K(T_CC, Z_SEAL, 180, "clap", "grin"), K(T_TWO2, Z_SEAL, 180, "clap", "laugh"),
                  K(T_HE, Z_LION, 180, "clap", "mischievous", cut=True), K(T_EIGHT, Z_LION, 180, "clap", "evil"),
                  K(T_A, Z_PENG, 180, "clap", "laugh", cut=True), K(T_THE, Z_PENG, 180, "shockedPose", "shocked"), park(T_WHOLE),
                  K(T_THEN2, Z_END, 180, "idle", "smile", cut=True), K(T_GIVE, Z_END, 180, "proud", "proud"), K(T_AND, Z_END, 180, "waveHigh", "cool"),
                  K(T_AT, Z_END, 180, "idle", "awkward"), K(T_FIFTY, Z_END, 180, "shockedPose", "shocked"), K(T_CHAT, Z_END, 180, "shockedPose", "dizzy")]
TRACKS["me"] = [park(0), K(T_THEN, ME_SEAL, 180, "idle", "smile", cut=True), K(T_CC, ME_SEAL, 160, "shockedPose", "worried"),
                K(T_A, ME_PENG, 200, "shockedPose", "nervous", cut=True), K(T_NAH, ME_PENG, 180, "shockedPose", "shocked"), park(T_WHOLE),
                K(T_SO2, ME_TRUCK, 154, "idle", "determined", cut=True), K(T_SO2 + 0.35, ME_TRUCK, 154, "clap", "mischievous"),
                K(T_THOUS, ME_TRUCK, 160, "waveHigh", "starstruck"), K(T_GOATED, ME_TRUCK, 160, "proud", "cool"),
                K(T_THEN2, FOLK["me"], 0, "idle", "happy", cut=True), K(T_AND, FOLK["me"], 0, "clap", "happy"),
                K(T_FIFTY, FOLK["me"], 0, "shockedPose", "shocked"), K(T_CHAT, FOLK["me"], 0, "shockedPose", "dead")]
TRACKS["keeper"] = [park(0), K(T_THEN2, KEEP, 140, "speech", "happy", cut=True), K(T_GIVE, KEEP, 140, "waveHigh", "laugh"),
                    K(T_AND, KEEP, 140, "clap", "happy"), K(T_FIFTY, KEEP, 140, "shockedPose", "shocked")]
for cid, p0, fo in (("t0", T0S, "shocked"), ("t1", T1S, "scared")):
    TRACKS[cid] = [park(0), K(T_WHOLE, p0, 180, "shockedPose", fo, cut=True), K(T_MAIN, p0, 160 if cid == "t0" else 200, "shockedPose", "gasp"),
                   K(T_SO2, p0, 180, "idle", "worried"), K(T_THEN2, FOLK[cid], 0, "idle", "smile", cut=True), K(T_AND, FOLK[cid], 0, "clap", "happy"),
                   K(T_FIFTY, FOLK[cid], 0, "shockedPose", "shocked")]
TRACKS["t2"] = [park(0), K(T_THEN2, FOLK["t2"], 0, "idle", "grin", cut=True), K(T_AND, FOLK["t2"], 0, "clap", "laugh"), K(T_FIFTY, FOLK["t2"], 0, "shockedPose", "gasp")]
FACES_C = ["grin", "wink", "happy", "cheeky", "smug", "laugh", "cool", "mischievous"]
for k, (x, y, z) in enumerate(CLONES):
    yw = 180 + ((k * 37) % 40 - 20)
    pose_ = "waveHigh" if k % 3 == 0 else ("clap" if k % 3 == 1 else "idle")
    TRACKS[f"z{k}"] = [park(0), K(T_FIFTY + 0.01 * k, (x, y, z), yw, pose_, FACES_C[k % len(FACES_C)], cut=True)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["room"] = dict(LIGHTS["day"], ambient=[182, 178, 172], sunPower=1.8, fogStart=250, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


mx = MIA[0]
SHOTS = [
    still(0.0, T_CLOSEST, (mx + 0.3, 3.3, 3.4), (mx + 0.5, 2.6, -4.7), 56, push=0.8, kick=[T_CLAP, 0.8], light="room", note="Hook: Mia claps"),
    still(T_CLOSEST, T_CLAP2, (mx + 1.6, 3.6, 5.5), (mx + 1.8, 2.4, -2.5), 56, push=0.6, kick=[T_DOUBLES, 1.0], light="room", note="the closest thing DOUBLES (fishbowl x2)"),
    still(T_CLAP2, T_HUGE, (mx - 0.6, 3.3, 3.6), (mx - 0.9, 2.4, -3.0), 54, push=0.8, kick=[T_COOKIES, 1.0], light="room", note="Clap at your cookie: two COOKIES"),
    still(T_HUGE, T_CLAP3, (mx + 0.2, 3.4, 2.6), (mx, 2.9, MIA[2]), 54, push=0.6, light="room", note="Huge W"),
    still(T_CLAP3, T_MASSIVE, (OWEN[0] + 0.2, 3.4, 3.6), (OWEN[0] + 0.2, 2.4, -4.0), 58, push=1.0, kick=[T_TWO, 1.0], light="room", note="homework x2"),
    still(T_MASSIVE, T_SO, (OWEN[0] + 0.2, 3.3, 0.8), (OWEN[0], 2.9, OWEN[2]), 48, push=0.6, light="room", note="Massive L (Owen sobbing)"),
    S2(T_SO, T_THEN, ((SX + 4, 6.0, SZ + 3), (GX, 8.0, SZ - 4)), ((GX - 13, 5.4, SZ - 8.5), (GX - 3.2, 5.0, SZ - 12.5)), (60, 52), kick=[T_ZOO, 0.8],
       note="rule: never clap at the ZOO (gate + NO CLAPPING sign)"),
    still(T_THEN, T_SAW, (SEAL_X + 0.4, 4.8, 12.6), (SEAL_X + 0.4, 3.0, 1.0), 58, push=0.8, note="my brother Zane (and me) at the seal pool"),
    still(T_SAW, T_BRO, (SEAL_X + 6.0, 4.2, 6.5), (SEAL_X, 2.8, 12.0), 52, push=0.6, note="a seal does a flip"),
    still(T_BRO, T_CC, (Z_SEAL[0], 4.0, 6.8), (Z_SEAL[0], 3.2, 1.0), 46, push=0.6, note="Bro thought it was a concert"),
    still(T_CC, T_TWO2, (Z_SEAL[0] + 0.8, 3.6, 7.5), (Z_SEAL[0], 2.8, 1.0), 52, push=1.0, kick=[T_CC, 1.0], note="CLAP CLAP CLAP"),
    still(T_TWO2, T_FOUR, (SEAL_X, 10.0, 0.0), (SEAL_X, 1.0, 11.0), 58, push=0.8, kick=[T_TWO2 + 0.05, 0.6], note="Two seals"),
    still(T_FOUR, T_HE, (SEAL_X + 4.0, 8.0, 20.0), (SEAL_X, 1.0, 10.0), 60, push=0.8, kick=[T_FOUR + 0.1, 0.6], note="Four seals"),
    still(T_HE, T_EIGHT, (LION_X + 6.5, 4.5, 4.2), (Z_LION[0], 3.0, 1.0), 56, push=0.6, note="He would not stop (at the lions)"),
    still(T_EIGHT, T_A, (LION_X, 19.0, 2.0), (LION_X, 3.5, 12.5), 62, push=0.8, kick=[T_LIONS, 1.0], note="Eight LIONS"),
    still(T_A, T_THE, (PENG_X + 1.0, 9.0, -4.0), (PENG_X, 1.0, 10.0), 62, push=0.8, kick=[T_PENG, 1.0], note="A hundred PENGUINS"),
    still(T_THE, T_NAH, (0.0, 20.0, -22.0), (0.0, 2.0, 9.0), 70, push=1.0, kick=[T_POP, 1.0], shake=0.03, note="the cages POPPED"),
    still(T_NAH, T_WHOLE, (ME_PENG[0] + 0.3, 4.0, 7.0), (ME_PENG[0], 3.3, ME_PENG[2]), 46, push=0.6, note="Nah, this is crazy (me)"),
    S2(T_WHOLE, T_SO2, ((SX - 14, 3.0, SZ + 11.5), (SX + 20, 3.0, SZ + 2)), ((SX - 14, 3.2, SZ + 11.0), (SX + 4, 3.0, SZ + 2)), (62, 60), kick=[T_MAIN, 0.8], shake=0.02,
       note="the whole zoo storms down MAIN STREET"),
    still(T_SO2, T_THOUS, (SX - 1.0, 5.5, SZ + 5.0), (SX - 12.8, 3.2, SZ - 5.5), 68, push=0.8, note="I clapped at the ice cream truck"),
    still(T_THOUS, T_DRIVING, (SX - 10, 24.0, SZ + 30), (SX - 2, 2.0, SZ - 2), 64, push=1.0, kick=[T_THOUS, 1.0], note="A THOUSAND ice cream trucks"),
    S2(T_DRIVING, T_EVERY, ((SX - 36, 7.0, SZ + 14), (GX, 5.0, SZ - 2)), ((SX - 30, 7.0, SZ + 14), (GX, 5.0, SZ - 2)), (56, 56), note="driving back into the zoo"),
    still(T_EVERY, T_GOATED, (GX - 10, 5.0, SZ + 17), (GX - 4, 3.0, SZ), 62, push=0.6, kick=[T_INSIDE, 0.8], note="every animal chased them INSIDE"),
    still(T_GOATED, T_THEN2, (ME_TRUCK[0] + 1.5, 4.0, SZ - 3.0), (ME_TRUCK[0], 3.4, ME_TRUCK[2]), 48, push=0.6, note="Goated move, no cap"),
    still(T_THEN2, T_GIVE, (KEEP[0] - 3.0, 4.8, SZ - 1.0), (KEEP[0], 4.0, KEEP[2]), 50, push=0.6, note="Then the zookeeper yelled"),
    still(T_GIVE, T_AND, (SX + 16.5, 6.5, SZ + 5.5), (SX + 18.5, 6.4, SZ - 7.5), 62, push=1.0, note="GIVE IT UP FOR ZANE!"),
    still(T_AND, T_AT, (SX + 7, 7.5, SZ - 9.5), (SX + 5, 3.0, SZ + 9.8), 70, push=0.8, kick=[T_CLAPPED, 0.8], note="the whole town CLAPPED"),
    still(T_AT, T_FIFTY, (Z_END[0] + 0.3, 3.8, SZ + 5.0), (Z_END[0], 3.2, SZ), 46, push=0.6, note="At Zane"),
    still(T_FIFTY, T_CHAT, (SX + 4, 11.0, SZ + 18), (SX + 5, 2.5, SZ - 2), 62, push=1.0, kick=[T_ZANES, 1.0], note="Fifty ZANES"),
    S2(T_CHAT, D, ((SX + 9, 12.0, SZ + 24), (SX + 6, 2.0, SZ - 2)), ((SX + 9, 22.0, SZ + 30), (SX + 6, 0.0, SZ - 2)), (60, 64), note="Chat, we're cooked"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_DOUBLES, T_COOKIES, T_TWO, T_CC, T_TWO2, T_FOUR, T_LIONS, T_PENG, T_POP, T_THOUS, T_FIFTY]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_DOUBLES, T_COOKIES, T_TWO, T_TWO2, T_FOUR, T_FOUR + 0.12, T_LIONS, T_PENG, T_THOUS, T_FIFTY, T_ZANES],
    "hit": [T_CLAP, T_CLAP2, T_CLAP3, T_CC, T_CC + 0.27, T_CC + 0.54, T_CLAPPED],
    "boom": [T_POP],
    "ding": [T_SO2 + 0.4],
    "rumble": [[T_WHOLE, T_SO2]],
    "slide": [[T_DRIVING, T_INSIDE]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
