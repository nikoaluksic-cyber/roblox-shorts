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

T_SAYS, T_SKY, T_HE, T_SHAMPOO, T_HE2, T_BOWL, T_SO, T_DAD = w(6), w(11), w(12), w(15), w(17), w(20), w(23), w(29)
T_THEN, T_THEO1, T_LIVE, T_TOM, T_PIZZA, T_PIZZA2, T_HUGE, T_BUT = w(33), w(36), w(40), w(43), w(49), w(50), w(52), w(54)
T_AND, T_BOUNCY, T_BOING, T_AND2, T_SHARKS, T_SHARKS2, T_ON, T_OKAY, T_MY = w(58), w(59), w(60), w(61), w(62), w(63), w(65), w(69), w(72)
T_BREAK, T_UMB, T_BOOM, T_THE, T_OCEAN, T_THEO, T_BANNED, T_SO2 = w(78), w(82), w(83), w(84), w(92), w(93), w(95), w(99)
T_A, T_SCHOOL, T_AND3, T_FELL, T_HOUSE = w(108), w(114), w(115), w(118), w(121)
T_LAND = T_FELL + 0.25

SX, SZ = STUDIO
RX, RZ = BEDROOM
DX, DZ = HALLWAY
SIDE_Y = 0.3


def mic(show):
    return [P("Right Arm", "Block", [0.3, 0.6, 0.3], [0, -1.15, 0], (40, 40, 45), show=show),
            P("Right Arm", "Ball", [0.5, 0.5, 0.5], [0, -1.6, 0], (70, 70, 75), mat="Metal", show=show)]


DAD_MIC = mic([[0, T_THEN], [T_MY, END]])
THEO_MIC = mic([[T_THEN, T_MY]])
BANANA = [P("Right Arm", "Cylinder", [1.2, 0.36, 0.36], [0, -1.25, 0], (250, 220, 60), rot=[0, 0, 90], show=[[T_SO2, END]])]

CAST = {
    "dad": dressed("Dad", "a", 1.0, top=buttoned((40, 50, 90), tie=(220, 40, 45)), bottom=slacks((40, 50, 90)), shoes=dress_shoes(),
                   hair=hair_side_part((60, 40, 25)), extras=[watch(), DAD_MIC]),
    "theo": dressed("Theo", "c", 0.75, top=hoodie((240, 120, 30), graphic=logo_star((250, 250, 250))), bottom=jeans((50, 70, 130)), shoes=sneakers((30, 30, 30), accent=(240, 120, 30)),
                    hair=cap_hat((30, 160, 90), backwards=True), extras=[THEO_MIC, BANANA]),
    "lady": dressed("Mrs. Pell", "b", 0.95, top=dress_top((150, 90, 200), belt=(250, 250, 250)), bottom=slacks((90, 60, 130)), shoes=dress_shoes((90, 40, 70)),
                    hair=bun((200, 170, 90)), extras=[necklace(), glasses((90, 40, 110), round_=True)]),
    "man": dressed("Mr. Ortiz", "d", 1.0, top=jacket((200, 60, 50), inner=(250, 250, 250)), bottom=jeans((40, 50, 80)), shoes=boots((90, 60, 40)),
                   hair=bald_ring((40, 30, 25)), extras=[mustache((40, 30, 25))]),
    "kid1": dressed("Maya", "b", 0.75, top=tshirt((90, 200, 230), graphic=logo_heart((250, 90, 130))), bottom=shorts((250, 250, 250)), shoes=sneakers((250, 90, 130)),
                    hair=pigtails((40, 25, 20), tie=(250, 90, 130))),
    "kid2": dressed("Leo", "a", 0.75, top=longsleeve((250, 210, 60), graphic=logo_number((40, 40, 40), (250, 210, 60))), bottom=track_pants((60, 60, 70)), shoes=sneakers((250, 250, 250)),
                    hair=hair_spiky((200, 120, 50)), extras=[headphones()]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


DADP = (SX + DAD[0], 0, SZ + DAD[1])
THP = (SX + THEO[0], 0, SZ + THEO[1])
DOORP = (DX - 1.8, 0, DZ - 2.2)
BEDP = (RX - 1.4, 0, RZ - 1.5)
LP = (LADY[0], SIDE_Y, LADY[1])
MP = (MAN[0], SIDE_Y, MAN[1])
K1 = (KID1[0], SIDE_Y, KID1[1])
K2 = (KID2[0], SIDE_Y, KID2[1])
HOMEDAD = (HOME_X + 8.5, SIDE_Y, -8.0)

TRACKS = {}
TRACKS["dad"] = [K(0, DADP, 180, "talk", "happy", cut=True), K(T_SKY, DADP, 180, "talk", "smile"), K(T_HE2, DADP, 180, "talk", "smug"),
                 K(T_SO, DADP, 180, "proud", "proud"),
                 K(T_THEN, DADP, 140, "shockedPose", "shocked"), K(T_TOM, DADP, 140, "shockedPose", "worried"),
                 K(T_AND, DADP, 140, "shockedPose", "nervous"), K(T_AND2, DADP, 140, "shockedPose", "scared"),
                 K(T_MY, DADP, 140, "proud", "determined"), K(T_BREAK, DADP, 180, "talk", "determined", cut=True), K(T_BOOM, DADP, 180, "proud", "proud"),
                 K(T_THEO, DADP, 140, "handsHips", "annoyed"), park(T_SO2),
                 K(T_AND3, HOMEDAD, 150, "shockedPose", "shocked", cut=True)]
TRACKS["theo"] = [park(0), K(T_SO, THP, 200, "idle", "mischievous", cut=True), K(T_THEN, THP, 220, "raiseRight", "evil"),
                  K(T_TOM, THP, 180, "talk", "grin", cut=True), K(T_PIZZA2, THP, 180, "talk", "happy"), K(T_BUT, THP, 180, "talk", "evil"),
                  K(T_AND2, THP, 180, "raiseRight", "evil"), K(T_SHARKS2, THP, 180, "talk", "mischievous"),
                  K(T_MY, THP, 220, "shockedPose", "shocked"), K(T_BREAK, THP, 220, "idle", "awkward"), park(T_THEO),
                  K(T_THEO, DOORP, 180, "tired", "sad", cut=True), K(T_BANNED, DOORP, 180, "tired", "crying"),
                  K(T_SO2, BEDP, 215, "talk", "grin", cut=True), K(T_A, BEDP, 200, "talk", "mischievous"), K(T_SCHOOL, BEDP, 200, "raiseRight", "evil"), park(T_AND3)]
TRACKS["lady"] = [K(0, LP, 180, "idle", "smile", cut=True), K(T_SHAMPOO, LP, 180, "shockedPose", "disgusted"), K(T_SO, LP, 180, "idle", "annoyed"),
                  K(T_PIZZA2, LP, 160, "idle", "hungry"), K(T_SHARKS2, LP, 180, "lookUp", "scared"), K(T_BOOM + 0.2, LP, 180, "lookUp", "amazed"), park(T_THEO)]
TRACKS["man"] = [K(0, MP, 180, "idle", "neutral", cut=True), K(T_BOWL, MP, 180, "stumble", "dizzy"), K(T_SO, MP, 180, "idle", "annoyed"),
                 K(T_SHARKS2, MP, 200, "lookUp", "shocked"), K(T_BOOM + 0.2, MP, 200, "lookUp", "relieved"), park(T_THEO)]
TRACKS["kid1"] = [K(0, K1, 180, "idle", "smile", cut=True), K(T_PIZZA2, K1, 180, "waveHigh", "love"), K(T_BUT, K1, 180, "idle", "happy"),
                  K(T_SHARKS2, K1, 180, "lookUp", "scared"), K(T_BOOM + 0.2, K1, 180, "waveHigh", "happy"), park(T_THEO)]
TRACKS["kid2"] = [K(0, K2, 180, "idle", "cool", cut=True), K(T_PIZZA2, K2, 170, "laugh", "laugh"), K(T_BUT, K2, 180, "idle", "grin"),
                  K(T_SHARKS2, K2, 170, "lookUp", "gasp"), K(T_BOOM + 0.2, K2, 170, "waveHigh", "starstruck"), park(T_THEO)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["studio"] = dict(LIGHTS["day"], ambient=[176, 176, 186], sunPower=1.8, fogStart=250, fogEnd=900)
LIGHTS2["hall"] = dict(LIGHTS["day"], ambient=[182, 182, 178], sunPower=1.6, fogStart=60, fogEnd=160, fog=[220, 220, 210])
LIGHTS2["room"] = dict(LIGHTS["day"], ambient=[180, 176, 176], sunPower=1.8, fogStart=250, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


dX, dZ = DADP[0], DADP[2]
tX, tZ = THP[0], THP[2]
mX = (dX + tX) / 2
SHOTS = [
    still(0.0, T_SKY, (dX + 0.3, 5.0, dZ + 12.0), (dX, 4.6, dZ - 3.0), 60, push=1.4, kick=[T_SAYS, 0.8], light="studio", note="Hook: the weatherman at the map"),
    S2(T_SKY, T_HE, ((0.0, 6.0, 16.0), (0.0, 20.0, -6.0)), ((0.0, 6.0, 15.0), (0.0, 22.0, -6.0)), (64, 62), kick=[T_SKY, 0.6], note="...falls out of the SKY"),
    still(T_HE, T_SHAMPOO, (dX + 0.8, 5.6, dZ + 9.5), (dX + 0.4, 5.6, dZ), 56, light="studio", note="He says SHOWERS?"),
    still(T_SHAMPOO, T_HE2, (LP[0] + 0.4, 5.0, LP[2] + 10.0), (LP[0], 3.4, LP[2]), 58, push=1.0, kick=[T_SHAMPOO, 1.0], shake=0.015, note="SHAMPOO everywhere"),
    still(T_HE2, T_BOWL, (dX - 1.4, 5.2, dZ + 9.0), (dX + 0.4, 5.6, dZ), 54, light="studio", note="He says HAIL?"),
    still(T_BOWL, T_SO, (MP[0] + 0.4, 5.4, MP[2] + 11.0), (MP[0], 3.6, MP[2]), 60, push=1.0, kick=[T_BOWL, 1.0], shake=0.02, note="BOWLING BALLS (man stumbles)"),
    S2(T_SO, T_THEN, ((SX - 4.0, 8.0, SZ + 14.0), (SX - 5.0, 6.0, SZ - 10.0)), ((SX - 9.5, 6.4, SZ + 1.0), (SX - 9.5, 6.0, SZ - 10.0)), (60, 52),
       kick=[T_DAD, 0.6], light="studio", note="rule: only DAD does the weather (Theo lurking)"),
    still(T_THEN, T_LIVE, (mX, 5.4, dZ + 17.0), (mX, 3.6, dZ), 62, push=0.8, kick=[T_THEO1 + 0.25, 0.7], light="studio", note="Theo grabs the mic"),
    still(T_LIVE, T_TOM, (tX - 2.0, 5.6, tZ + 13.0), (tX - 2.0, 6.6, tZ - 4.0), 60, push=1.2, kick=[T_LIVE, 0.6], light="studio", note="LIVE: Theo under the ON AIR sign"),
    still(T_TOM, T_PIZZA2, (tX + 0.2, 4.6, tZ + 12.5), (tX, 4.6, tZ), 58, push=1.0, kick=[T_PIZZA, 1.0], light="studio", note="Theo: 100% PIZZA"),
    S2(T_PIZZA2, T_BUT, ((K1[0] + 2.0, 4.0, 4.0), (K1[0] + 2.0, 4.2, -10.0)), ((K1[0] + 2.0, 4.4, 3.0), (K1[0] + 2.0, 4.6, -10.0)), (62, 60),
       kick=[T_HUGE, 0.6], note="Pizza rain, kids love it"),
    still(T_BUT, T_AND, (tX + 0.1, 3.4, tZ + 5.5), (tX, 3.2, tZ), 52, push=0.8, light="studio", note="But bro got greedy (evil)"),
    S2(T_AND, T_AND2, ((2.0, 6.0, 24.0), (2.0, 5.0, -8.0)), ((2.0, 6.5, 22.0), (2.0, 5.5, -8.0)), (64, 62), kick=[T_BOING, 1.0], shake=0.02,
       note="BOUNCY BALLS... BOING"),
    still(T_AND2, T_SHARKS2, (tX + 0.6, 2.6, tZ + 12.0), (tX, 4.6, tZ), 58, push=1.0, kick=[T_SHARKS, 1.0], light="studio", note="Theo: ...SHARKS!"),
    S2(T_SHARKS2, T_OKAY, ((0.0, 6.0, 46.0), (0.0, 32.0, 0.0)), ((0.0, 6.0, 43.0), (0.0, 30.0, 0.0)), (70, 68), kick=[T_ON, 0.6],
       note="Sharks falling on the whole town"),
    still(T_OKAY, T_MY, (-1.5, 5.4, 8.0), (-1.5, 4.4, -10.0), 62, push=0.8, shake=0.012, note="We're cooked: people look up"),
    still(T_MY, T_BREAK, (mX + 0.5, 5.6, dZ + 17.0), (mX, 3.6, dZ), 62, push=0.8, kick=[T_MY + 0.35, 0.6], light="studio", note="Dad grabs the mic back"),
    still(T_BREAK, T_BOOM, (dX + 0.3, 5.6, dZ + 13.0), (dX + 0.3, 5.6, dZ), 60, push=1.0, kick=[T_UMB, 1.0], light="studio", note="ONE GIANT UMBRELLA"),
    still(T_BOOM, T_THE, (0.0, 12.0, 62.0), (0.0, 18.0, 0.0), 70, push=1.0, kick=[T_BOOM, 1.2], shake=0.04, note="BOOM: umbrella"),
    S2(T_THE, T_THEO, ((24.0, 20.0, 70.0), (20.0, 28.0, 0.0)), ((34.0, 18.0, 70.0), (70.0, 8.0, 0.0)), (72, 70), ease="linear", kick=[T_OCEAN, 0.9],
       note="Sharks bounce into the OCEAN"),
    still(T_THEO, T_SO2, (DOORP[0] + 1.2, 3.8, DOORP[2] + 10.0), (DOORP[0] + 1.2, 3.8, DOORP[2] - 1.5), 56, push=0.8, light="hall", kick=[T_BANNED, 0.6],
          note="Theo banned (NO THEO door)"),
    still(T_SO2, T_A, (RX - 0.5, 5.0, RZ + 10.0), (RX - 0.5, 3.6, RZ - 3.0), 60, push=1.0, light="room", note="Weather from his bedroom (banana mic)"),
    still(T_A, T_AND3, (RX - 0.2, 4.6, RZ + 11.5), (RX - 0.2, 4.6, RZ - 1.5), 58, push=1.0, kick=[T_SCHOOL, 1.0], light="room", note="no SCHOOL"),
    S2(T_AND3, D, ((HOME_X + 4.0, 10.0, 30.0), (HOME_X + 2.0, 16.0, -11.0)), ((HOME_X + 4.0, 9.0, 28.0), (HOME_X + 2.0, 7.0, -11.0)), (64, 62),
       kick=[T_HOUSE, 1.2], shake=0.02, note="The school fell on our HOUSE"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_SHAMPOO, T_BOWL, T_BOING, T_BOOM, T_OCEAN, T_LAND]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_SHAMPOO, T_PIZZA2, T_BOING, T_SHARKS2],
    "hit": [T_BOWL, T_BOWL + 0.3, T_OCEAN],
    "boom": [T_BOOM, T_LAND],
    "ding": [T_LIVE],
    "rise": [[T_SHARKS2, T_OKAY]],
    "slide": [[T_THE, T_OCEAN]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
