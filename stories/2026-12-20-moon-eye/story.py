import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)
OX, OY, OZ = MOON
RX, RY, RZ = ROOM
PX, PZ = POOL

T_BEAMS, T_FOREVER, T_MY, T_AT, T_GONE, T_NOW, T_AND, T_EVERY, T_WAVES, T_ME, T_LAST, T_BEDTIME, T_IT, T_FIFTEEN, T_BRO, T_RAN, T_GRAB, T_ANDM, T_OPENED = \
    w(12), w(15), w(16), w(22), w(26), w(27), w(40), w(49), w(53), w(54), w(57), w(64), w(67), w(70), w(71), w(75), w(78), w(80), w(83)
T_NAH, T_FLOAT, T_PAST, T_PAST2, T_STRAIGHT, T_MOON, T_AND2, T_LOWKEY, T_THEN, T_ROLLED, T_NOBODY, T_BUT, T_BEDT2, T_AND3, T_MOM, T_SO, T_MOMQ, T_FINE = \
    w(84), w(88), w(91), w(94), w(97), w(100), w(101), w(109), w(111), w(116), w(119), w(121), w(126), w(127), w(131), w(132), w(136), w(142)
T_ITW, T_THE, T_SPLASH, T_GMA, T_HUGE, T_THEN2, T_ITS, T_MID, T_BEDT3, T_AND4, T_OUT = \
    w(146), w(151), w(157), w(162), w(166), w(168), w(173), w(174), w(175), w(176), w(181)
BROWN, DARKB, TAN, BLACK = (190, 125, 60), (110, 70, 35), (235, 200, 150), (20, 20, 25)


def held_dog(show):
    """Biscuit carried on the forearms (holdTray: arm-local -Y forward, -Z up)"""
    def q(shape, pos, size, c, **kw):
        x, y, z = pos
        sx, sy, sz = size
        return P("Right Arm", shape, [sx * 0.75, sz * 0.75, sy * 0.75], [x * 0.75 - 0.8, -0.85 - z * 0.75, -0.25 - (y - 0.55) * 0.75], c, show=show, **kw)
    p = [q("Block", (0, 0.95, 0), (0.9, 0.8, 1.6), BROWN), q("Block", (0, 1.55, 0.95), (0.85, 0.8, 0.8), BROWN), q("Block", (0, 1.35, 1.45), (0.5, 0.38, 0.4), TAN),
         q("Block", (0, 1.15, 0.75), (0.92, 0.16, 0.22), (220, 40, 50))]
    for sx in (-1, 1):
        p += [q("Block", (sx * 0.47, 1.6, 0.85), (0.14, 0.65, 0.4), DARKB), q("Block", (sx * 0.2, 1.72, 1.36), (0.15, 0.15, 0.06), BLACK)]
    return p


def phone(show):
    return [P("Right Arm", "Block", [0.62, 0.07, 1.05], [0, -1.08, -0.32], BLACK, show=show),
            P("Right Arm", "Block", [0.52, 0.02, 0.9], [0, -1.13, -0.32], (90, 200, 120), mat="Neon", show=show)]


CAST = {
    "max": dressed("Max", "c", 0.75, top=hoodie((240, 140, 40)), bottom=jeans((50, 60, 100)), shoes=sneakers((250, 250, 250)), hair=cap_hat((40, 120, 220)),
                   extras=[backpack((60, 160, 90))]),
    "dad": dressed("Dad", "b", 1.0, top=longsleeve((120, 120, 200), graphic=logo_stripes((250, 250, 250))), bottom=track_pants((60, 60, 90)), shoes=sneakers((90, 60, 40)),
                   hair=hair_side_part((40, 30, 20)), extras=[glasses(), beard((40, 30, 20)),
                   [P("Right Arm", "Ball", [1.2, 1.3, 1.2], [0, -1.55, 0], (30, 30, 35), show=[[T_MY, T_GONE]]),
                    P("Right Arm", "Block", [0.3, 0.4, 0.3], [0, -1.0, 0], (30, 30, 35), show=[[T_MY, T_GONE]]),
                    P("Right Arm", "Ball", [0.85, 0.75, 0.8], [0, -1.2, 0], (165, 165, 170), mat="Concrete", show=[[T_NOW, T_AND]])]]),
    "gma": dressed("Grandma", "a", 0.95, top=dress_top((240, 120, 170)), bottom=slacks((120, 70, 110)), shoes=dress_shoes((60, 40, 60)),
                   hair=bun((225, 225, 230)), extras=[glasses((150, 80, 160), round_=True), necklace((250, 250, 250)),
                   [P("Head", "Block", [1.25, 0.28, 0.1], [0, 0.12, -0.62], BLACK, show=[[T_LOWKEY, T_THEN]])]]),
    "zoe": dressed("Zoe", "e", 0.75, top=longsleeve((150, 200, 250), graphic=logo_star((250, 230, 90))), bottom=track_pants((150, 200, 250), stripe=(250, 250, 250)),
                   shoes=sneakers((250, 120, 170)), hair=pigtails((30, 20, 15)),
                   extras=[held_dog([[T_GRAB, T_MOON]]), phone([[T_SO, T_FINE]])]),
    "mom": dressed("Mom", "c", 1.0, top=buttoned((200, 80, 90), buttons=(250, 250, 250), collar=(250, 250, 250)), bottom=slacks((60, 50, 70)),
                   shoes=dress_shoes(), hair=ponytail((50, 30, 20)), extras=[watch(), phone([[T_MOM, T_ITW]])]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


MAXP = (-4.0, 0.1, 6.0)
DAD0, DAD1 = (4.4, 0.1, -2.8), (CANS[0] - 2.8, 0.1, CANS[1] + 2.4)
DAD_M = (OX - 28.0, 0.2, OZ - 0.6)
GMA_F = (410.0, 0.2, -6.4)
ZOE_R = (RX - 1.0, 0.1, RZ - 2.0)
ZRUN0, ZRUN1 = (3.0, 0.1, -1.0), (4.6, 0.1, 4.6)
ZUP = (ZOE_UP[0], 0.1, ZOE_UP[1])
ZM = (OX - 2.0, 0.2, OZ - 2.0)
GSHOP, DSHOP, MSHOP = (OX - 14.0, 0.2, OZ - 14.4), (OX - 19.4, 0.2, OZ - 13.6), (OX - 8.2, 0.2, OZ - 13.8)
MOM_K = (RX - 8.0, 0.1, RZ + 6.2)
PZ_ZOE, PZ_DAD, PZ_GMA = (PX - 3.0, 0.15, PZ - 2.4), (PX + 0.2, 0.15, PZ - 5.6), (PX + 3.0, 0.15, PZ - 2.1)
MOM_P = (-2.0, 0.1, -6.4)


def fall(p, face):
    return [K(T_THE, (p[0], 34.0, p[2]), 180, "shockedPose", face, cut=True), K(T_SPLASH - 0.02, (p[0], 2.6, p[2]), 180, "shockedPose", face),
            K(T_SPLASH, p, 180, "laugh", "laugh", cut=True)]


TRACKS = {}
TRACKS["max"] = [K(0, MAXP, 180, "idle", "whistle", cut=True), K(T_BEAMS, MAXP, 180, "shockedPose", "shocked"), K(T_FOREVER + 0.4, (MAXP[0], 7.5, MAXP[2]), 180, "shockedPose", "scared"),
                 K(T_MY - 0.01, (MAXP[0], 9.0, MAXP[2]), 180, "shockedPose", "scared"), park(T_MY),
                 K(T_AND2, MSHOP, 160, "tired", "tired", cut=True), park(T_LOWKEY)]
TRACKS["dad"] = [park(0), K(T_MY, DAD0, -90, "walk", "bored", cut=True), K(T_AT, DAD1, -90, "walk", "bored"), K(T_AT + 0.01, DAD1, -90, "idle", "bored"),
                 K(T_GONE - 0.3, DAD1, -90, "lookUp", "shocked"), park(T_GONE),
                 K(T_NOW, DAD_M, 235, "holdPaper", "sad", cut=True), K(w(38), DAD_M, 235, "holdPaper", "crying"), park(T_AND),
                 K(T_AND2, DSHOP, 200, "wave", "happy", cut=True), park(T_LOWKEY)] + fall(PZ_DAD, "scared") + [K(T_HUGE, PZ_DAD, 180, "clap", "happy"), K(T_AND4, PZ_DAD, 180, "lookUp", "shocked")]
TRACKS["gma"] = [park(0), K(T_AND, GMA_F, 200, "proud", "smug", cut=True), K(T_EVERY, GMA_F, 200, "waveHigh", "happy"), park(T_ME),
                 K(T_AND2, GSHOP, 180, "speech", "proud", cut=True), K(T_LOWKEY, GSHOP, 180, "handsHips", "cool"), park(T_THEN)] + \
                fall(PZ_GMA, "amazed") + [K(T_HUGE, PZ_GMA, 180, "dance", "laugh"), K(T_AND4, PZ_GMA, 180, "lookUp", "scared")]
TRACKS["zoe"] = [park(0), K(T_ME, ZOE_R, 180, "wave", "smile", cut=True), park(T_LAST),
                 K(T_BRO, ZOE_R, 180, "handsHips", "determined", cut=True), park(T_RAN),
                 K(T_RAN, ZRUN0, -15, "walk", "determined", cut=True), K(T_GRAB - 0.01, ZRUN1, -15, "walk", "determined"),
                 K(T_GRAB, ZUP, 180, "holdTray", "happy", cut=True), K(T_OPENED, ZUP, 180, "holdTray", "shocked"),
                 K(T_FLOAT, ZUP, 180, "holdTray", "scared"), K(T_PAST, (ZUP[0], 6.5, ZUP[2]), 180, "holdTray", "scared"),
                 K(T_PAST + 0.01, (ZUP[0], 8.0, ZUP[2]), 180, "holdTray", "amazed", cut=True), K(T_PAST2, (ZUP[0], 14.0, ZUP[2]), 180, "holdTray", "amazed"),
                 K(T_PAST2 + 0.01, (ZUP[0], 56.0, ZUP[2]), 180, "holdTray", "starstruck", cut=True), K(T_STRAIGHT, (ZUP[0], 62.0, ZUP[2]), 180, "holdTray", "starstruck"),
                 K(T_STRAIGHT + 0.01, (ZM[0], 7.0, ZM[2]), 180, "holdTray", "shocked", cut=True), K(T_MOON, ZM, 180, "holdTray", "shocked"),
                 K(T_MOON + 0.01, ZM, 180, "idle", "amazed"), park(T_AND2),
                 K(T_THEN, ZM, 0, "shockedPose", "scared", cut=True), park(T_BUT),
                 K(T_BUT, ZM, 180, "handsHips", "determined", cut=True), K(T_AND3, ZM, 180, "handsHips", "mischievous"),
                 K(T_SO, ZM, 180, "holdPaper", "smile"), K(T_MOMQ, ZM, 180, "holdPaper", "happy"), park(T_FINE)] + fall(PZ_ZOE, "shocked") + \
                [K(T_HUGE, PZ_ZOE, 180, "dance", "laugh"), K(T_AND4, PZ_ZOE, 180, "lookUp", "shocked")]
TRACKS["mom"] = [park(0), K(T_MOM, MOM_K, 180, "holdPaper", "suspicious", cut=True), K(T_FINE, MOM_K, 180, "holdPaper", "annoyed"), park(T_ITW),
                 K(T_THEN2, MOM_P, 200, "lookUp", "suspicious", cut=True), K(T_ITS, MOM_P, 180, "speech", "smug"), K(T_BEDT3, MOM_P, 180, "speech", "yelling"), park(T_AND4)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[10, 12, 40], skyBottom=[40, 45, 100], fog=[26, 30, 70], fogStart=250, fogEnd=1400, ambient=[168, 170, 210],
                        sun=[190, 200, 255], sunPower=1.2, tint=[210, 215, 255], bright=0.0, stars=True)
LIGHTS2["space"] = dict(LIGHTS2["night"], skyTop=[2, 2, 8], skyBottom=[8, 8, 20], fog=[5, 5, 15], fogStart=400, fogEnd=2000, ambient=[178, 178, 190],
                        sun=[255, 255, 245], sunPower=1.5, tint=[235, 235, 245])
LIGHTS2["room_night"] = dict(LIGHTS2["night"], ambient=[175, 170, 205], sunPower=1.0, fogStart=300, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="night", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


SHOTS.append(S2(0.0, T_MY, ((MAXP[0], 3.2, 13.0), (MAXP[0], 2.8, MAXP[2])), ((MAXP[0], 3.0, 16.0), (MAXP[0], 8.0, MAXP[2])), (54, 58), ease="linear", kick=[T_BEAMS, 1.0],
                note="Hook: the moon BEAMS Max up (outside after bedtime)"))
add(T_MY, T_AT, (6.4, 4.0, 9.0), (6.8, 2.8, -3.0), 56, push=0.6, note="dad took the trash out")
add(T_AT, T_GONE, (-4.6, 7.4, -3.0), (-4.6, 8.8, -8.6), 46, push=0.6, note="at 9:01")
add(T_GONE, T_NOW, (DAD1[0], 4.4, 9.0), (DAD1[0], 3.0, -3.0), 58, push=0.6, kick=[T_GONE, 1.0], note="GONE (beam, trash bag left)")
add(T_NOW, T_AND, (DAD_M[0] + 1.4, 4.4, DAD_M[2] + 11.5), (DAD_M[0] + 1.4, 3.4, DAD_M[2] - 1.0), 56, push=0.8, light="space", note="now he lives on the moon, mails moon rocks")
add(T_AND, T_EVERY, (GMA_F[0] + 0.8, 4.2, 3.6), (GMA_F[0] + 1.4, 4.0, -7.0), 54, push=0.8, light="space", note="grandma up there since 1970")
add(T_EVERY, T_ME, (GMA_F[0] - 0.6, 2.6, 4.2), (GMA_F[0] + 1.6, 5.0, -10.0), 58, push=0.8, kick=[T_WAVES, 1.0], light="space", note="every full moon she WAVES")
add(T_ME, T_LAST, (ZOE_R[0], 3.0, ZOE_R[2] + 8.6), (ZOE_R[0], 2.8, ZOE_R[2]), 50, push=0.5, light="room_night", note="Me? I'm Zoe")
add(T_LAST, T_BEDTIME, (5.0, 3.0, 9.5), (5.0, 1.2, -4.0), 54, push=0.6, note="Biscuit ran outside")
add(T_BEDTIME, T_IT, (RX + 1.0, 8.4, RZ + 3.5), (RX + 1.0, 9.4, RZ - 7.9), 50, push=0.6, light="room_night", note="bedtime was nine")
add(T_IT, T_BRO, (RX + 9.2, 5.6, RZ - 2.4), (RX + 9.2, 5.6, RZ - 7.7), 44, push=0.6, kick=[T_FIFTEEN, 0.8], light="room_night", note="it was 9:15")
add(T_BRO, T_RAN, (ZOE_R[0] - 0.6, 3.2, ZOE_R[2] + 6.4), (ZOE_R[0], 3.0, ZOE_R[2]), 46, push=0.4, light="room_night", note="bro, I had to")
add(T_RAN, T_GRAB, (4.0, 3.6, 14.0), (4.2, 2.0, 2.0), 56, push=0.6, note="I ran out")
add(T_GRAB, T_ANDM, (ZUP[0] + 1.6, 3.2, ZUP[2] + 7.4), (ZUP[0] - 0.2, 2.6, ZUP[2]), 52, push=0.4, note="grabbed Biscuit")
add(T_ANDM, T_NAH, (-18.0, 3.0, 10.0), MOONSKY, 24, push=4.0, kick=[T_OPENED, 1.0], note="the moon OPENED ITS EYE")
add(T_NAH, T_FLOAT, (ZUP[0], 3.2, ZUP[2] + 7.4), (ZUP[0], 2.6, ZUP[2]), 52, push=0.4, shake=0.01, note="nah, this is crazy (in the beam)")
add(T_FLOAT, T_PAST, (ZUP[0], 4.0, ZUP[2] + 13.0), (ZUP[0], 5.0, ZUP[2]), 58, push=0.6, note="we floated up")
add(T_PAST, T_PAST2, (ZUP[0] - 4.0, 11.0, ZUP[2] + 13.0), (ZUP[0] + 2.0, 11.0, ZUP[2] - 2.0), 60, push=0.6, note="past the trees")
add(T_PAST2, T_STRAIGHT, (ZUP[0], 58.0, ZUP[2] + 13.0), (ZUP[0], 59.5, ZUP[2]), 60, push=0.6, note="past the clouds")
add(T_STRAIGHT, T_AND2, (ZM[0], 4.0, ZM[2] + 9.0), (ZM[0], 3.0, ZM[2]), 56, push=0.6, kick=[T_MOON, 1.0], light="space", note="straight onto the MOON")
add(T_AND2, T_LOWKEY, (GSHOP[0], 5.0, GSHOP[2] + 15.0), (GSHOP[0], 4.4, GSHOP[2] - 2.0), 60, push=1.0, light="space", note="Grandma running the whole place")
add(T_LOWKEY, T_THEN, (GSHOP[0], 4.6, GSHOP[2] + 5.4), (GSHOP[0], 4.4, GSHOP[2]), 46, push=0.4, light="space", note="lowkey iconic (shades)")
add(T_THEN, T_NOBODY, (OX - 1.0, 5.0, OZ + 5.0), (OX - 0.4, 4.0, OZ - 22.0), 58, push=1.0, light="space", note="the giant eye rolled toward us")
add(T_NOBODY, T_BUT, (OX, 4.6, OZ - 10.0), (OX, 4.4, OZ - 19.0), 54, push=0.8, kick=[T_NOBODY, 1.0], shake=0.014, light="space", note="Nobody leaves.")
add(T_BUT, T_AND3, (ZM[0] - 0.4, 3.2, ZM[2] + 6.6), (ZM[0], 3.0, ZM[2]), 48, push=0.4, kick=[T_BEDT2, 1.0], light="space", note="but the rule says after BEDTIME")
add(T_AND3, T_MOM, (ZM[0] + 2.0, 3.2, ZM[2] + 6.4), (ZM[0], 3.0, ZM[2]), 50, push=0.4, light="space", note="who decides bedtime?")
add(T_MOM, T_MOMQ, (MOM_K[0], 4.2, MOM_K[2] + 9.0), (MOM_K[0], 3.8, MOM_K[2]), 50, push=0.5, light="room_night", note="Mom. So I called her")
add(T_MOMQ, T_FINE, (ZM[0] - 0.4, 3.2, ZM[2] + 6.6), (ZM[0], 3.0, ZM[2]), 48, push=0.4, light="space", note="Mom, can I stay up late?")
add(T_FINE, T_ITW, (MOM_K[0] + 0.6, 4.4, MOM_K[2] + 7.4), (MOM_K[0], 4.0, MOM_K[2]), 46, push=0.4, light="room_night", note="Fine. Bedtime is midnight")
add(T_ITW, T_THE, (OX, 6.0, OZ - 6.0), (OX, 4.2, OZ - 20.0), 56, push=0.8, light="space", note="not after bedtime anymore (eye confused)")
add(T_THE, T_SPLASH, (PX, 6.0, PZ + 22.0), (PX, 16.0, PZ - 3.0), 60, push=0.6, note="the moon had to drop us")
add(T_SPLASH, T_GMA, (PX, 6.0, PZ + 14.0), (PX, 2.8, PZ - 3.6), 58, push=0.8, kick=[T_SPLASH, 1.0], note="SPLASH right into our pool")
add(T_GMA, T_HUGE, (PX + 1.6, 5.0, PZ + 10.0), (PX + 1.6, 3.2, PZ - 3.8), 54, push=0.5, note="Grandma and Dad too")
add(T_HUGE, T_THEN2, (PX, 5.6, PZ + 13.0), (PX, 3.0, PZ - 3.6), 58, push=0.6, note="Huge W")
add(T_THEN2, T_ITS, (-3.0, 5.0, 2.0), (-3.4, 6.0, -8.0), 54, push=0.6, note="Mom checked the clock (11:59)")
add(T_ITS, T_BEDT3, (-4.6, 7.6, -3.6), (-4.6, 8.8, -8.6), 44, push=0.5, kick=[T_MID, 0.8], note="It's midnight (12:00)")
add(T_BEDT3, T_AND4, (MOM_P[0], 4.4, MOM_P[2] + 8.0), (MOM_P[0], 4.0, MOM_P[2]), 48, push=0.5, kick=[T_BEDT3, 1.0], note="BEDTIME.")
add(T_AND4, D, (PX, 5.0, PZ + 20.0), (PX, 9.0, PZ - 10.0), 60, push=1.0, kick=[T_OUT, 0.8], note="and we were all still outside (beam hits the pool)")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_BEAMS, T_GONE, T_WAVES, T_OPENED, T_MOON, T_NOBODY, T_BEDT2, T_SPLASH, T_BEDT3, T_OUT]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_OPENED, T_SPLASH],
    "pop": [T_GONE, T_MOON, T_WAVES],
    "hit": [T_NOBODY, T_BEDT3, T_BEDT2],
    "ding": [T_HUGE, T_MID],
    "rise": [[T_BEAMS, T_MY], [T_FLOAT, T_STRAIGHT], [T_OUT - 0.4, D]],
}
qa = [(c, T_SPLASH, D, "standing in the pool water") for c in ("zoe", "dad", "gma")]
qa += [("max", T_BEAMS - 0.1, T_MY, "inside the moon beam"), ("dad", T_GONE - 0.15, T_GONE, "inside the moon beam"), ("zoe", T_OPENED + 0.3, T_STRAIGHT, "inside the moon beam")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
