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

T_LAUGH, T_YOU, T_ATE, T_MY, T_POOF1, T_PANCAKE, T_MY2, T_NOW, T_TACO, T_SHE, T_BINGOW = w(5), w(6), w(13), w(14), w(19), w(20), w(21), w(26), w(29), w(30), w(34)
T_SO, T_CAFE, T_BUT, T_FUNNY, T_SHE2, T_JUMPED, T_TOLD, T_POOF2, T_THE, T_HOTDOG = w(35), w(43), w(44), w(48), w(53), w(54), w(60), w(62), w(63), w(68)
T_THE2, T_SPAG, T_THE3, T_NUG, T_AND, T_KEVIN, T_BEANS, T_FOUR, T_ROLL, T_HALLW, T_IVY3 = w(69), w(72), w(73), w(77), w(78), w(82), w(86), w(87), w(90), w(93), w(94)
T_A, T_UNL, T_WHY, T_CROSS, T_SIL, T_POOF3, T_EVERY, T_THEN, T_LAUGHED, T_HER, T_BITE, T_PICKLE, T_SHES, T_JAR = (
    w(99), w(104), w(106), w(110), w(113), w(114), w(115), w(118), w(120), w(125), w(127), w(129), w(130), w(135))

KX, KZ = KIT
BX, BZ = BINGO
CX, CZ = CAF
HX, HZ = HALL

PICKLE_HAND = [P("Right Arm", "Cylinder", [1.1, 0.42, 0.42], [0, -1.2, 0], (95, 150, 50), rot=[0, 0, 90], show=[[T_THEN, T_PICKLE]])]
CAST = {
    "dad": dressed("Dad", "a", 1.0, top=buttoned((150, 200, 240), tie=(40, 60, 140)), bottom=slacks((70, 70, 80)), shoes=dress_shoes(),
                   hair=hair_side_part((80, 55, 35)), extras=[glasses((30, 30, 30)), mustache((70, 45, 30)), watch()]),
    "grandma": dressed("Grandma", "b", 0.95, top=longsleeve((150, 90, 190), graphic=logo_heart((250, 200, 220))), bottom=slacks((90, 70, 110)), shoes=dress_shoes((90, 50, 40)),
                       hair=curly((205, 205, 210)), extras=[glasses((90, 40, 110), round_=True), necklace((250, 250, 250))]),
    "walter": dressed("Walter", "d", 0.95, top=jacket((130, 90, 60), inner=(240, 230, 210)), bottom=slacks((80, 70, 60)), shoes=dress_shoes(),
                      hair=bald_ring((235, 235, 235)), extras=[glasses((40, 40, 40)), beard((235, 235, 235))]),
    "ivy": dressed("Ivy", "c", 0.75, top=hoodie((250, 200, 40), graphic=logo_star((230, 50, 60))), bottom=jeans((60, 80, 140)), shoes=sneakers((230, 50, 60)),
                   hair=pigtails((45, 30, 25), tie=(230, 50, 60)), extras=[PICKLE_HAND]),
    "kevin": dressed("Kevin", "a", 0.75, top=tshirt((70, 170, 90), graphic=logo_circle((250, 250, 250))), bottom=shorts((70, 70, 90)), shoes=sneakers((250, 250, 250)),
                     hair=cap_hat((240, 120, 30), backwards=True)),
    "principal": dressed("Principal Hart", "b", 1.05, top=buttoned((250, 250, 250), tie=(200, 30, 40)), bottom=slacks((60, 60, 70)), shoes=dress_shoes(),
                         hair=bald_ring((60, 45, 35)), extras=[glasses((30, 30, 30)), badge()]),
    "lady": dressed("Lunch Lady", "d", 1.0, top=tshirt((250, 250, 250)), bottom=slacks((60, 90, 150)), shoes=sneakers((250, 250, 250)),
                    hair=bun((50, 35, 30)), extras=[apron((60, 130, 210))]),
}
SKINS = ["a", "c", "d", "b"]
for i in range(4):
    CAST["p%d" % i] = dressed("Tiger %d" % (i + 1), SKINS[i], 0.8, top=tshirt((200, 40, 45), graphic=logo_number((250, 250, 250), (200, 40, 45))), bottom=shorts((250, 250, 250)),
                              shoes=sneakers((30, 30, 30)), hair=helmet((200, 40, 45)))


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


def bench(x, s=0.75):
    return (CX + x, BENCH_TOP - 0.5 * s, CZ + BENCH_Z)


def tbench(x, s=0.8):
    return (CX + x, BENCH_TOP - 0.5 * s, CZ + TEAM_BZ)


IVY_TOP = (CX + IVY_T[0], TABLE_TOP, CZ + IVY_T[1] + 0.4)
TRACKS = {}
DADP = (KX + DAD[0], FLOOR, KZ + DAD[1])
TRACKS["dad"] = [K(0, DADP, 180, "laugh", "laugh", cut=True), K(T_MY, DADP, 180, "laugh", "laugh"), park(T_POOF1)]
GP = lambda who, s=0.95: (BX + BINGO_SEATS[who][0], CHAIR_TOP - 0.5 * s, BZ + BINGO_SEATS[who][1])
TRACKS["grandma"] = [park(0), K(T_MY2, GP("grandma"), 180, "sit", "laugh", cut=True), park(T_NOW)]
TRACKS["walter"] = [park(0), K(T_MY2, GP("walter"), 205, "sit", "smile", cut=True), K(T_NOW, GP("walter"), 225, "sit", "shocked"),
                    K(T_SHE, GP("walter"), 225, "sit", "annoyed"), park(T_SO)]
TRACKS["ivy"] = [park(0), K(T_BUT, bench(0), 180, "sit", "mischievous", cut=True), K(T_FUNNY, bench(0), 180, "sit", "evil"),
                 K(T_JUMPED, IVY_TOP, 180, "proud", "grin", cut=True), K(T_TOLD, IVY_TOP, 180, "speech", "smug"),
                 K(T_POOF2, IVY_TOP, 180, "shockedPose", "shocked"), K(T_THE, IVY_TOP, 180, "shockedPose", "gasp"),
                 K(T_IVY3, IVY_TOP, 180, "handsHips", "determined"), K(T_A, IVY_TOP, 180, "idle", "suspicious"), K(T_UNL, IVY_TOP, 180, "proud", "determined"),
                 K(T_WHY, IVY_TOP, 180, "speech", "smirk"), K(T_SIL, IVY_TOP, 180, "idle", "awkward", frz=True), K(T_POOF3, IVY_TOP, 180, "shockedPose", "amazed"),
                 K(T_EVERY, IVY_TOP, 180, "waveHigh", "relieved"), K(T_THEN, IVY_TOP, 180, "laugh", "laugh"),
                 K(T_HER, IVY_TOP, 180, "raiseRight", "nervous", frz=True), park(T_PICKLE)]
TRACKS["kevin"] = [park(0), K(T_BUT, bench(KIDS_X["kevin"]), 180, "sit", "happy", cut=True), K(T_JUMPED, bench(KIDS_X["kevin"]), 160, "sit", "smile"),
                   K(T_TOLD + 0.15, bench(KIDS_X["kevin"]), 160, "sit", "laugh"), park(T_POOF2),
                   K(T_POOF3, bench(KIDS_X["kevin"]), 180, "sit", "dizzy", cut=True), K(T_EVERY, bench(KIDS_X["kevin"]), 180, "sit", "confused"),
                   K(T_THEN, bench(KIDS_X["kevin"]), 160, "sit", "shocked"), park(T_SHES)]
for i, dx in enumerate(TEAM_X):
    f1 = ["laugh", "laugh", "laugh", "laugh"][i]
    f2 = ["bored", "annoyed", "skeptical", "bored"][i]
    TRACKS["p%d" % i] = [park(0), K(T_SO, tbench(dx), 180, "sit", ["happy", "smile", "grin", "cool"][i], cut=True),
                         K(T_TOLD + 0.1 + 0.05 * i, tbench(dx), 180, "sit", f1), park(T_POOF2),
                         K(T_POOF3, tbench(dx), 180, "sit", f2, cut=True), K(T_THEN, tbench(dx), 180, "sit", "shocked"), park(T_SHES)]
PRP = (CX + PRINCIPAL[0], FLOOR, CZ + PRINCIPAL[1])
TRACKS["principal"] = [park(0), K(T_SO, PRP, 200, "handsHips", "suspicious", cut=True), K(T_TOLD + 0.1, PRP, 200, "laugh", "laugh"), park(T_POOF2),
                       K(T_POOF3, PRP, 200, "idle", "annoyed", cut=True), K(T_THEN, PRP, 200, "shockedPose", "shocked")]
LDP = (CX + LADY[0], FLOOR, CZ + LADY[1])
TRACKS["lady"] = [park(0), K(T_SO, LDP, 180, "handsHips", "suspicious", cut=True), K(T_TOLD + 0.12, LDP, 180, "laugh", "laugh"), park(T_POOF2),
                  K(T_POOF3, LDP, 180, "idle", "bored", cut=True), K(T_SHES, LDP, 120, "idle", "smirk")]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["indoor"] = dict(LIGHTS["day"], ambient=[178, 176, 182], sunPower=2.0, fogStart=250, fogEnd=900)
LIGHTS2["hall"] = dict(LIGHTS["day"], ambient=[182, 182, 178], sunPower=1.6, fogStart=60, fogEnd=160, fog=[220, 220, 210])


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="indoor", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


dX, dZ = DADP[0], DADP[2]
GX, GZ = GP("grandma")[0], GP("grandma")[2]
IX, IY, IZ = IVY_TOP
KVX = CX + KIDS_X["kevin"]
WIDE = ((CX + 2.5, 9.8, CZ + 20.0), (CX + 2.5, 3.6, CZ - 7.0))
SHOTS = [
    still(0.0, T_YOU, (dX + 0.6, 4.6, dZ + 10.0), (dX, 4.0, dZ), 58, push=1.0, kick=[T_LAUGH, 0.9], note="Hook: dad LAUGHS"),
    still(T_YOU, T_MY, (KX + 3.8, 5.2, 6.4), (KX + 3.8, 2.9, 1.8), 50, push=1.2, kick=[T_ATE, 0.9], note="the last thing you ATE (pancakes on the plate)"),
    still(T_MY, T_POOF1, (dX + 2.0, 5.0, dZ + 13.0), (dX + 1.0, 3.8, dZ), 60, note="My dad laughed after breakfast"),
    still(T_POOF1, T_MY2, (dX + 0.3, 4.4, dZ + 9.5), (dX, 2.0, dZ), 58, push=1.0, kick=[T_POOF1, 1.0], shake=0.02, note="POOF. Pancake (with his glasses and mustache)"),
    still(T_MY2, T_NOW, (GX + 0.6, 4.6, GZ + 8.5), (GX + 0.6, 3.6, GZ), 58, note="Grandma laughed after lunch"),
    still(T_NOW, T_SHE, (GX + 0.3, 5.4, GZ + 9.0), (GX, 4.4, GZ), 56, kick=[T_TACO, 1.0], shake=0.02, note="POOF: now she's a TACO"),
    still(T_SHE, T_SO, (GX + 1.6, 5.8, GZ + 13.5), (GX + 1.6, 4.8, GZ), 60, kick=[T_BINGOW, 0.7], note="She still wins at bingo (BINGO!)"),
    S2(T_SO, T_BUT, ((CX, 7.0, CZ + 6.0), (CX, 8.6, CZ - 20.0)), ((CX, 8.0, CZ - 2.0), (CX, 9.6, CZ - 20.0)), (60, 56), kick=[T_CAFE, 0.8],
       note="the rule: NO JOKES in the CAFETERIA"),
    still(T_BUT, T_JUMPED, (CX + 0.6, 4.2, CZ - 0.8), (CX, 3.0, CZ + BENCH_Z), 54, push=1.0, kick=[T_FUNNY, 0.6], note="But Ivy had the funniest joke"),
    still(T_JUMPED, T_TOLD, (IX + 0.4, 4.6, IZ + 11.0), (IX, 4.4, IZ), 58, kick=[T_JUMPED + 0.1, 0.6], note="She jumped on a lunch table"),
    still(T_TOLD, T_POOF2, WIDE[0], WIDE[1], 60, push=1.0, note="...and told it (everyone laughs)"),
    still(T_POOF2, T_THE, WIDE[0], WIDE[1], 60, push=0.8, kick=[T_POOF2, 1.0], shake=0.03, note="POOF"),
    still(T_THE, T_THE2, (CX + PRINCIPAL[0] - 1.0, 6.0, CZ + PRINCIPAL[1] + 13.0), (CX + PRINCIPAL[0], 4.6, CZ + PRINCIPAL[1]), 60, kick=[T_HOTDOG, 1.0],
          note="The principal became a giant HOT DOG"),
    still(T_THE2, T_THE3, (CX + LADY[0] + 0.3, 5.2, CZ - 4.5), (CX + LADY[0], 3.6, CZ + LADY[1]), 56, kick=[T_SPAG, 1.0], note="The lunch lady? SPAGHETTI"),
    S2(T_THE3, T_AND, ((CX - 4.0, 4.8, CZ + 12.5), (CX - 4.0, 2.6, CZ + 2.0)), ((CX + 3.5, 4.8, CZ + 12.5), (CX + 3.5, 2.6, CZ + 2.0)), (58, 58), ease="linear", kick=[T_NUG, 1.0], note="The whole football team? NUGGETS"),
    still(T_AND, T_FOUR, (KVX + 0.3, 6.2, CZ - 3.6), (KVX, 1.3, CZ + BENCH_Z), 54, push=0.9, kick=[T_BEANS, 1.0], note="Kevin had only eaten BEANS"),
    still(T_FOUR, T_ROLL, (KVX + 1.0, 8.5, CZ + 8.0), (KVX, 0.5, CZ - 4.5), 58, note="Four hundred beans (table and floor)"),
    S2(T_ROLL, T_IVY3, ((HX + 0.6, 2.4, HZ + 9.0), (HX, 1.4, HZ - 20.0)), ((HX + 0.6, 2.2, HZ + 8.6), (HX, 1.2, HZ - 20.0)), (58, 56), kick=[T_HALLW, 0.9],
       light="hall", ease="linear", note="Rolling down the HALL"),
    still(T_IVY3, T_A, (IX + 5.0, 7.6, IZ + 14.0), (IX + 0.5, 3.8, IZ - 2.0), 60, note="Ivy had to fix it (foods all around)"),
    still(T_A, T_WHY, (IX + 0.4, 5.4, IZ + 9.5), (IX, 4.6, IZ), 54, push=1.2, kick=[T_UNL, 0.7], note="a joke so bad it un-laughs everybody"),
    still(T_WHY, T_SIL, (IX + 1.6, 7.2, IZ + 12.0), (IX + 1.6, 5.4, IZ), 58, note="Why did the chicken cross the road?"),
    still(T_SIL, T_POOF3, WIDE[0], WIDE[1], 60, push=0.15, shake=0.0, kick=[T_SIL, 0.4], note="SILENCE (everything frozen)"),
    still(T_POOF3, T_THEN, WIDE[0], WIDE[1], 60, push=0.6, kick=[T_POOF3, 1.0], shake=0.03, note="POOF. Everybody came back"),
    still(T_THEN, T_HER, (IX + 0.6, 4.6, IZ + 9.0), (IX, 4.0, IZ), 56, kick=[T_LAUGHED, 0.7], note="Then Ivy laughed at her own joke (pickle in hand)"),
    still(T_HER, T_PICKLE, (IX - 0.6, 6.0, IZ + 6.5), (IX - 0.6, 5.7, IZ), 54, push=0.8, kick=[T_BITE, 0.8], note="Her last bite?"),
    still(T_PICKLE, T_SHES, (IX + 0.2, 6.4, IZ + 11.0), (IX, 3.8, IZ), 56, kick=[T_PICKLE, 1.0], shake=0.02, note="A PICKLE"),
    still(T_SHES, D, (CX + JAR[0] + 1.2, 5.6, CZ + JAR[1] + 12.0), (CX + JAR[0] + 1.0, 4.6, CZ + JAR[1]), 56, push=1.6, kick=[T_JAR, 1.0],
          note="She's been living in a JAR ever since"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
POOFS = [T_POOF1, T_NOW, T_POOF2, T_POOF3, T_PICKLE]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in POOFS)],
    "pop": POOFS,
    "boom": [T_POOF2],
    "ding": [T_BINGOW],
    "hit": [T_JAR],
    "slide": [[T_ROLL, T_IVY3]],
    "duck": [[T_SIL - 0.05, T_POOF3]],
}
qa = [("grandma", T_MY2, T_NOW, "seated on a chair"), ("walter", T_MY2, T_SO, "seated on a chair"),
      ("ivy", T_BUT, T_JUMPED, "seated on the bench"), ("ivy", T_JUMPED, T_PICKLE, "standing on the lunch table"),
      ("kevin", T_BUT, END, "seated on the bench")]
qa += [("p%d" % i, T_SO, END, "seated on the bench") for i in range(4)]
qa += [("lady", T_SO, END, "behind the serving counter")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
