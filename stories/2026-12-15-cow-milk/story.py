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

T_ASK, T_CHOC, T_STRAW, T_MOO, T_MY, T_COFFEE, T_NOW, T_SO, T_DRINKS, T_THEN, T_WYATT, T_BIG, T_BERTHA, T_BIGGEST = (
    w(8), w(10), w(13), w(14), w(15), w(19), w(20), w(25), w(34), w(35), w(38), w(42), w(43), w(45))
T_AND, T_MONEY, T_BERTHA2, T_CHING, T_COINS, T_BARN, T_THE, T_ONE, T_YACHT, T_GOLD, T_WY3, T_SINK = (
    w(50), w(52), w(53), w(55), w(56), w(64), w(66), w(70), w(74), w(75), w(85), w(87))
T_GRANDPA, T_BERTHA3, T_LEM, T_SPLASH, T_A, T_RIVER, T_THE2, T_WY4, T_NOW2, T_YEST, T_SODA, T_SHE, T_THE3, T_FELL, T_AGAIN = (
    w(88), w(94), w(95), w(96), w(97), w(105), w(106), w(110), w(114), w(120), w(126), w(127), w(131), w(133), w(135))

MUG = [P("Right Arm", "Cylinder", [0.9, 0.7, 0.7], [0, -1.2, 0], (250, 250, 250), rot=[0, 0, 90], show=[[T_MY, T_NOW]]),
       P("Right Arm", "Block", [0.15, 0.4, 0.25], [0.42, -1.2, 0], (250, 250, 250), show=[[T_MY, T_NOW]])]
BUCKET = [P("Right Arm", "Cylinder", [1.2, 1.3, 1.3], [0, -1.2, 0], (170, 170, 180), rot=[0, 0, 90], mat="Metal", show=[[T_GRANDPA, T_A]]),
          P("Right Arm", "Cylinder", [0.06, 1.15, 1.15], [0, -1.83, 0], (250, 235, 110), rot=[0, 0, 90], show=[[T_GRANDPA, T_A]])]
GLASS = [P("Right Arm", "Cylinder", [1.0, 0.5, 0.5], [0, -1.2, -0.45], (240, 240, 245), rot=[0, 90, 0], show=[[T_NOW2, T_YEST]]),
         P("Right Arm", "Cylinder", [0.8, 0.42, 0.42], [0, -1.2, -0.5], (120, 70, 40), rot=[0, 90, 0], show=[[T_NOW2, T_YEST]])]
CAST = {
    "wyatt": dressed("Wyatt", "c", 0.75, top=overalls((60, 100, 190), (230, 60, 50)), bottom=jeans((60, 100, 190)), shoes=boots((110, 70, 40)),
                     hair=hair_spiky((230, 180, 80)), extras=[GLASS]),
    "grandpa": dressed("Grandpa", "a", 1.0, top=buttoned((200, 60, 50), buttons=(250, 250, 250), collar=(200, 60, 50)), bottom=jeans((70, 90, 130)), shoes=boots((90, 60, 35)),
                       hair=cap_hat((60, 130, 70), logo=(250, 250, 250)), extras=[beard((235, 235, 235)), glasses((40, 40, 40)), MUG, BUCKET]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


WX, WZ = WY_ASK
WA = (WX, 0.0, WZ)
SINK = (WX, -0.9, WZ)
LESSON = (WX, 0.0, WZ + 10.0)
TRACKS = {}
TRACKS["wyatt"] = [park(0),
                   K(T_THEN, (WX - 7.0, 0.0, WZ), -90, "walk", "smug", cut=True), K(T_BIG - 0.05, WA, -90, "walk", "smug"),
                   K(T_BIG, WA, WY_ASK_YAW, "lookUp", "amazed"), K(T_AND, WA, WY_ASK_YAW, "speech", "yelling"), K(T_BERTHA2, WA, WY_ASK_YAW, "handsHips", "grin"),
                   K(T_CHING, WA, WY_ASK_YAW, "waveHigh", "starstruck"), K(T_BARN, WA, WY_ASK_YAW, "shockedPose", "shocked"),
                   K(T_GOLD, WA, 205, "shockedPose", "scared"), K(T_WY3, (WX, -0.3, WZ), 205, "waveHigh", "scared"),
                   K(T_GRANDPA, SINK, 205, "waveHigh", "crying"), park(T_A),
                   K(T_WY4, LESSON, 180, "tired", "sad", cut=True), K(T_NOW2, LESSON, 180, "holdPaper", "happy"),
                   K(T_YEST, WA, WY_ASK_YAW, "speech", "happy", cut=True), K(T_SHE, WA, WY_ASK_YAW, "shockedPose", "shocked"),
                   K(T_THE3, WA, WY_ASK_YAW + 50, "shockedPose", "awkward")]
GF = (FIELD[2][0] - 5.0, 0.0, FIELD[2][1] + 5.0)
GB = (BALE[0], BALE_TOP, BALE[1])
TRACKS["grandpa"] = [park(0), K(T_MY, GF, 200, "raiseRight", "happy", cut=True), K(T_COFFEE, GF, 200, "raiseRight", "cool"), park(T_NOW),
                     K(T_GRANDPA, GB, -120, "raiseRight", "determined", cut=True), K(T_BERTHA3, GB, -120, "raiseRight", "yelling"),
                     K(T_SPLASH, GB, -120, "raiseRight", "shocked"), park(T_A)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["far"] = dict(LIGHTS["day"], fogStart=220, fogEnd=700)
LIGHTS2["night"] = dict(LIGHTS["day"], skyTop=[10, 16, 50], skyBottom=[40, 50, 100], fog=[30, 40, 80], fogStart=120, fogEnd=500, ambient=[150, 155, 190],
                        sun=[190, 200, 255], sunPower=1.6, stars=True, tint=[215, 225, 255])


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="far", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


F0, F1, F2 = FIELD
BEX, BEZ = BERTHA
BX_, BZ_ = BARN
PX, PZ = PEN
QX, QZ = POND
GX, GY, GZ = GB
LX, LY, LZ = LESSON
# the lemonade wave front (map: offset BEX-8 at SPLASH+0.45 -> RIVER_X+4 at RIVER)
def wave_x(t):
    a, b = T_SPLASH + 0.45, T_RIVER
    return (BEX - 8.0) + (RIVER_X + 4.0 - (BEX - 8.0)) * (t - a) / (b - a)


WA0, WA1 = wave_x(T_A), wave_x(T_RIVER)
SHOTS = [
    still(0.0, T_CHOC, (F0[0] + 5.0, 4.8, F0[1] + 12.0), (F0[0] + 1.6, 3.6, F0[1]), 56, push=1.4, kick=[T_ASK, 0.8], note="Hook: cows make whatever milk you ASK for"),
    still(T_CHOC, T_STRAW, (F0[0] + 1.5, 3.8, F0[1] + 7.0), (F0[0] - 0.6, 1.2, F0[1] - 0.3), 60, push=0.8, note="Chocolate milk? Easy."),
    still(T_STRAW, T_MY, (F1[0] + 2.4, 5.4, F1[1] + 15.0), (F1[0] + 1.6, 4.4, F1[1]), 58, kick=[T_MOO, 1.0], note="Strawberry? MOO"),
    still(T_MY, T_NOW, (F2[0] - 2.0, 5.2, F2[1] + 21.0), (F2[0] - 2.0, 4.0, F2[1] + 2.0), 58, kick=[T_COFFEE, 0.9], note="Grandpa asked for COFFEE"),
    still(T_NOW, T_SO, (F2[0] + 9.0, 6.4, F2[1] + 13.0), (F2[0] + 3.0, 5.0, F2[1] + 2.0), 56, shake=0.015, light="night", note="Now that cow never sleeps (night)"),
    S2(T_SO, T_THEN, ((BX_, 8.0, BZ_ + 30.0), (BX_, 11.0, BZ_ + 6.0)), ((BX_, 10.0, BZ_ + 22.0), (BX_, 11.5, BZ_ + 6.0)), (60, 58), kick=[T_DRINKS, 0.8],
       note="The rule: only ask for DRINKS"),
    S2(T_THEN, T_BIG, ((WX - 6.0, 3.6, WZ + 10.0), (WX - 6.0, 2.6, WZ)), ((WX + 0.5, 3.6, WZ + 10.0), (WX + 0.5, 2.6, WZ)), (56, 56), ease="linear",
       note="Wyatt walked up to"),
    still(T_BIG, T_AND, (WX - 3.0, 2.6, WZ + 14.0), (BEX - 7.0, 11.0, BEZ + 1.0), 64, push=2.0, kick=[T_BIGGEST, 0.8], note="Big Bertha, the biggest cow in the world"),
    still(T_AND, T_BERTHA2, (WX + 5.5, 4.4, WZ + 9.0), (WX, 3.8, WZ), 56, kick=[T_MONEY, 1.0], note="MONEY!"),
    still(T_BERTHA2, T_CHING, (BEX + 6.0, 4.6, BEZ + 15.0), (BEX + 2.0, 4.4, BEZ - 0.8), 56, shake=0.012, note="Bertha squeezed..."),
    still(T_CHING, T_COINS, (BEX + 9.0, 8.0, BEZ + 26.0), (BEX + 10.0, 6.0, BEZ - 6.0), 60, kick=[T_CHING, 1.0], shake=0.025, note="CHA-CHING"),
    still(T_COINS, T_BARN, (BX_ + 10.0, 8.0, BZ_ + 32.0), (BX_ - 2.0, 6.0, BZ_ + 4.0), 60, shake=0.015, note="Coins shot out so fast"),
    still(T_BARN, T_THE, (BX_ + 4.0, 10.0, BZ_ + 38.0), (BX_, 3.0, BZ_ + 2.0), 60, kick=[T_BARN, 1.0], shake=0.04, note="they knocked the BARN down"),
    still(T_THE, T_ONE, (PX + 1.0, 8.0, PZ + 13.0), (PX, 1.6, PZ), 58, kick=[T_THE + 0.3, 0.6], note="The pigs got rich"),
    still(T_ONE, T_GOLD, (QX + 6.0, 6.0, QZ + 17.0), (QX, 2.6, QZ), 58, kick=[T_YACHT, 1.0], note="One pig bought a YACHT"),
    still(T_GOLD, T_WY3, (BEX - 10.0, 28.0, 38.0), (BEX - 10.0, 0.0, BEZ), 60, push=2.0, shake=0.01, note="Gold filled the whole farm"),
    still(T_WY3, T_GRANDPA, (WX + 5.0, 4.8, WZ + 8.5), (WX, 2.6, WZ), 56, kick=[T_SINK, 1.0], shake=0.015, note="Wyatt was SINKING"),
    still(T_GRANDPA, T_BERTHA3, (GX + 8.0, 7.6, GZ + 11.0), (GX, 6.2, GZ), 56, note="Grandpa grabbed the bucket"),
    still(T_BERTHA3, T_SPLASH, (GX + 7.0, 8.4, GZ + 10.0), (GX + 0.8, 7.4, GZ), 58, kick=[T_LEM, 1.0], note="Bertha! LEMONADE!"),
    still(T_SPLASH, T_A, (BEX + 4.0, 12.0, BEZ + 36.0), (BEX - 7.0, 5.0, BEZ + 7.0), 60, kick=[T_SPLASH, 1.0], shake=0.035, note="SPLASH"),
    S2(T_A, T_RIVER, ((WA0 - 12.0, 9.0, 26.0), (WA0 - 3.0, 3.0, -6.0)), ((WA1 - 12.0, 9.0, 26.0), (WA1 - 3.0, 3.0, -6.0)), (60, 60), ease="linear",
       note="a lemonade wave washed every coin"),
    still(T_RIVER, T_THE2, (RIVER_X + 10.0, 9.0, 20.0), (RIVER_X, 0.5, -6.0), 58, kick=[T_RIVER, 1.0], note="into the RIVER"),
    still(T_THE2, T_WY4, (PX + 1.0, 8.0, PZ + 13.0), (PX, 2.2, PZ), 58, kick=[T_THE2 + 0.6, 0.6], note="The pigs were furious (HMPH)"),
    still(T_WY4, T_NOW2, (LX + 0.6, 4.2, LZ + 9.0), (LX, 2.9, LZ), 54, note="Wyatt learned his lesson"),
    still(T_NOW2, T_YEST, (LX + 0.4, 3.9, LZ + 7.0), (LX, 2.7, LZ), 54, note="Now he only asks for drinks (chocolate milk)"),
    still(T_YEST, T_SHE, (WX + 5.5, 4.4, WZ + 9.0), (WX, 3.8, WZ), 56, kick=[T_SODA, 1.0], note="asked Bertha for a SODA"),
    still(T_SHE, T_THE3, (BEX - 30.0, 11.0, BEZ + 14.0), (BEX - 13.0, 12.5, BEZ + 4.5), 60, kick=[T_SHE + 0.15, 1.0], shake=0.04, note="She burped so hard..."),
    still(T_THE3, D, (BX_ - 5.0, 9.0, BZ_ + 32.0), (BX_ - 4.0, 5.0, BZ_), 60, push=1.4, kick=[T_AGAIN, 1.0], shake=0.03, note="the barn fell down AGAIN"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_CHING, T_BARN, T_SPLASH, T_FELL]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_MOO, T_SHE + 0.1],
    "ding": [T_CHING, T_YACHT],
    "hit": [T_SPLASH, T_BARN + 0.1],
    "boom": [T_BARN, T_FELL],
    "rise": [[T_BERTHA2, T_CHING]],
    "rumble": [[T_GOLD, T_WY3], [T_SHE, T_THE3]],
    "slide": [[T_A, T_RIVER]],
    "duck": [],
}
qa = [("wyatt", T_GOLD, T_A, "sinking in the gold flood (the gold is a moving group)"), ("grandpa", T_GRANDPA, T_A, "standing on the hay bales")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
