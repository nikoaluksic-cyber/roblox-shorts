import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)
NX, NY, NZ = NURSERY
RX, RY, RZ = RING
MX, MY, MZ = MANSION
CX, CY, CZ = CLASS
BX, BY, BZ = BATH
GX = GOLD_X

T_SWAP, T_MY, T_HE, T_BOTTLE, T_GMA, T_AND, T_MR, T_HAS, T_NOT, T_NOBODY, T_ME, T_AND1, T_SO, T_ROCK1, T_HE1, T_I1, T_PAPER, T_WOKE = \
    w(12), w(13), w(19), w(30), w(33), w(38), w(43), w(51), w(54), w(59), w(63), w(66), w(71), w(78), w(81), w(84), w(86), w(87)
T_GOLD, T_BUTLER, T_TIGER0, T_TIGER, T_IT, T_BUT, T_THEN, T_IF, T_FOREVER, T_ANDH, T_ELEVEN, T_FOUND, T_ROCK2, T_HE2, T_FIFTY, T_SO2, T_I2, T_LOST, T_SWAP2 = \
    w(93), w(95), w(97), w(99), w(100), w(104), w(115), w(118), w(127), w(128), w(131), w(134), w(141), w(144), w(147), w(151), w(155), w(156), w(159)
T_BACK, T_HUGE, T_BUT2, T_AND3, T_LOSTM, T_SCI = w(160), w(162), w(164), w(170), w(174), w(180)
STONE, PAPER_C, BLACK, GOLD = (140, 140, 145), (252, 252, 248), (20, 20, 25), (240, 195, 50)


def rock(show):
    return [P("Right Arm", "Ball", [0.95, 0.85, 0.9], [0, -1.2, 0], STONE, mat="Concrete", show=show)]


def paper(show):
    return [P("Right Arm", "Block", [1.0, 0.05, 1.2], [0, -1.08, -0.35], PAPER_C, show=show)]


def scissors(show):
    return [P("Right Arm", "Block", [0.12, 1.1, 0.07], [0.16, -1.7, -0.1], (200, 205, 210), mat="Metal", rot=[0, 0, 10], show=show),
            P("Right Arm", "Block", [0.12, 1.1, 0.07], [-0.16, -1.7, -0.1], (200, 205, 210), mat="Metal", rot=[0, 0, -10], show=show),
            P("Right Arm", "Block", [0.62, 0.35, 0.2], [0, -1.12, -0.1], (220, 40, 40), show=show)]


def hardhat(show):
    return [P("Head", "Block", [1.3, 0.45, 1.3], [0, 0.78, 0], (250, 200, 30), show=show), P("Head", "Block", [1.5, 0.08, 1.6], [0, 0.58, -0.1], (250, 200, 30), show=show)]


def chefhat(show):
    return [P("Head", "Cylinder", [1.0, 1.25, 1.25], [0, 1.05, 0], (250, 250, 250), rot=[0, 0, 90], show=show),
            P("Head", "Block", [1.3, 0.3, 1.3], [0, 0.65, 0], (250, 250, 250), show=show)]


HOOK1 = [[0, T_SWAP]]
HOOK2 = [[T_SWAP, D + 1]]
THROW = [[0.85, T_SWAP]]
CAST = {
    "burt": dressed("Burt", "b", 1.0, top=overalls((230, 120, 40), (90, 120, 170)), bottom=jeans((60, 80, 120)), shoes=boots((80, 55, 35)),
                    hair=buzz((40, 30, 25)), extras=[hardhat(HOOK1), chefhat(HOOK2), rock(THROW), beard((40, 30, 25))]),
    "ana": dressed("Ana", "c", 0.95, top=buttoned((250, 250, 250), buttons=(30, 30, 30), collar=(250, 250, 250)), bottom=slacks((40, 40, 50)),
                   shoes=dress_shoes(), hair=buzz((60, 35, 20)), extras=[chefhat(HOOK1), hardhat(HOOK2), scissors(THROW), apron((250, 250, 250))]),
    "dad": dressed("Dad", "a", 1.0, top=tshirt((250, 250, 250), graphic=logo_heart((240, 120, 160))), bottom=shorts((120, 180, 240)), shoes=sneakers((250, 250, 250)),
                   hair=hair_side_part((90, 60, 35)), extras=[mustache((90, 60, 35)),
                   [P("Right Arm", "Cylinder", [1.0, 0.5, 0.5], [0, -1.2, 0], (250, 250, 250), rot=[0, 0, 90], show=[[T_HE, T_GMA]]),
                    P("Right Arm", "Ball", [0.35, 0.35, 0.35], [0, -1.8, 0], (240, 190, 140), show=[[T_HE, T_GMA]])]]),
    "baby": dressed("Baby", "a", 0.48, top=buttoned((40, 50, 80), buttons=(250, 250, 250), collar=(250, 250, 250), tie=(200, 30, 40)), bottom=slacks((40, 50, 80)),
                    shoes=dress_shoes(), hair=bald_ring((230, 200, 140)), extras=[sunglasses()]),
    "gma": dressed("Grandma", "e", 0.95, top=tshirt((200, 40, 40), graphic=logo_star((250, 220, 60))), bottom=track_pants((40, 40, 50)), shoes=boots((30, 30, 35)),
                   hair=bun((220, 220, 225)), extras=[glasses((200, 40, 40), round_=True),
                   [P("Torso", "Block", [2.15, 0.5, 1.15], [0, -0.55, 0], GOLD, mat="Metal"), P("Torso", "Block", [0.9, 0.7, 0.1], [0, -0.55, -0.6], (255, 230, 120), mat="Metal")]]),
    "wrestler": dressed("Crusher", "d", 1.25, top=tshirt((40, 40, 45)), bottom=track_pants((200, 40, 40)), shoes=boots((30, 30, 35)),
                        hair=helmet((200, 40, 40)), extras=[]),
    "mailman": dressed("Mailman", "b", 1.0, top=buttoned((60, 90, 170), buttons=(250, 250, 250), collar=(60, 90, 170)), bottom=shorts((60, 90, 170)),
                       shoes=sneakers((30, 30, 35)), hair=cap_hat((60, 90, 170)), extras=[backpack((120, 80, 50))]),
    "gold": dressed("Mr. Goldbag", "a", 1.12, top=buttoned(GOLD, buttons=(250, 250, 250), collar=(250, 250, 250), tie=(30, 30, 30)), bottom=slacks((215, 165, 30)),
                    shoes=dress_shoes(), hair=top_hat(BLACK, band=GOLD), extras=[mustache((220, 220, 225)), glasses(GOLD, round_=True),
                    rock([[T_HE1, T_WOKE], [T_HE2, T_SWAP2]])]),
    "ty": dressed("Ty", "e", 0.75, top=hoodie((120, 70, 200), graphic=logo_number((250, 250, 250), bg=(120, 70, 200))), bottom=jeans((50, 60, 100)),
                  shoes=sneakers((60, 200, 120)), hair=afro((30, 20, 15)),
                  extras=[paper([[T_I1, T_WOKE]]), scissors([[T_SO2, T_SWAP2]]),
                          [P("Head", "Block", [1.25, 0.28, 0.1], [0, 0.12, -0.62], BLACK, show=[[T_IT, T_BUT]])],
                          [P("Right Arm", "Block", [0.8, 0.12, 0.6], [0, -1.12, -0.3], (120, 80, 50), show=[[T_AND1, T_SO]])]]),
    "butler": dressed("Butler", "c", 1.05, top=buttoned(BLACK, buttons=(250, 250, 250), collar=(250, 250, 250)), bottom=slacks(BLACK), shoes=dress_shoes(),
                      hair=hair_side_part((200, 200, 205)), extras=[bow(BLACK), mustache((200, 200, 205)),
                      [P("Right Arm", "Cylinder", [0.12, 2.0, 2.0], [0.0, -1.15, -0.55], (230, 190, 60), mat="Metal", rot=[0, 0, 90]),
                       P("Right Arm", "Cylinder", [0.7, 0.5, 0.5], [0.0, -1.45, -0.55], (240, 210, 90), mat="Metal", rot=[0, 0, 90])]]),
    "kid1": dressed("Zara", "b", 0.72, top=tshirt((240, 90, 90)), bottom=jeans((60, 70, 120)), shoes=sneakers((250, 250, 250)), hair=pigtails((30, 20, 15))),
    "kid2": dressed("Omar", "d", 0.74, top=hoodie((60, 170, 110)), bottom=jeans((40, 50, 80)), shoes=sneakers((30, 30, 35)), hair=hair_spiky((25, 20, 15))),
    "mom": dressed("Mom", "c", 1.0, top=longsleeve((240, 150, 60)), bottom=jeans((70, 80, 110)), shoes=sneakers((250, 250, 250)),
                   hair=ponytail((40, 25, 15)), extras=[apron((120, 200, 220)), rock([[T_AND3, D + 1]])]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


# street spots (houses front at z -9, sidewalk z 2..7)
ANA, BURT = (MID_X - 2.6, 0.1, 1.0), (MID_X + 2.6, 0.1, 1.0)
GMA_RING, WRES = (RX - 2.0, 1.8, RZ - 2.0), (RX + 2.8, 1.8, RZ - 4.0)
MAIL = (MID_X + 4.0, 0.1, 1.5)
GMA_ST = (MID_X - 1.2, 0.1, 1.2)
GOLD_ST = (GX + 2.4, 0.1, 0.8)
TY_HOME = (TYH_X - 0.4, 0.1, 1.4)
TY_W0, TY_W1 = (GX - 10.0, 0.1, 1.8), (GX - 3.0, 0.1, 1.8)
BED_SIT = (MX - 2.0, 2.4 - 0.5 * 0.75, MZ - 2.7)
TY_M = (MX + 1.4, 0.1, MZ - 1.0)
BUT_M = (MX - 9.0, 0.1, MZ - 4.0)
GOLD_SEAT = (CX, 1.4 - 0.5 * 1.12, CZ - 0.2)
GOLD_UP = (CX + 0.6, 0.1, CZ + 6.5)
TY_B, GOLD_B = (BX - 2.6, 0.1, BZ + 1.0), (BX + 2.6, 0.1, BZ + 1.0)
GOLD_STALL = (BX, 0.1, BZ - 6.4)
TY_B0 = (BX - 5.0, 0.1, BZ + 2.4)
MOM_H = (TYH_X + 0.6, 0.1, -0.6)

TRACKS = {}
TRACKS["ana"] = [K(0, ANA, 232, "talk", "smug", cut=True), K(0.85, ANA, 232, "holdPaper", "determined"), K(T_SWAP, ANA, 232, "shockedPose", "shocked"), park(T_MY)]
TRACKS["burt"] = [K(0, BURT, 128, "talk", "determined", cut=True), K(0.85, BURT, 128, "holdPaper", "grin"), K(T_SWAP, BURT, 128, "shockedPose", "confused"), park(T_MY)]
TRACKS["baby"] = [park(0), K(T_MY, (NX + 5.0, 1.7 - 0.5 * 0.48, NZ - 5.2), 180, "sit", "cool", cut=True), park(T_HE)]
TRACKS["dad"] = [park(0), K(T_HE, (NX - 4.0, 1.45, NZ - 3.0), 180, "chug", "sad", cut=True), K(T_BOTTLE, (NX - 4.0, 1.45, NZ - 3.0), 180, "chug", "crying"), park(T_GMA)]
TRACKS["gma"] = [park(0), K(T_GMA, GMA_RING, 200, "proud", "cool", cut=True), park(T_AND),
                 K(T_AND, GMA_ST, 160, "handsHips", "smug", cut=True), park(T_MR)]
TRACKS["wrestler"] = [park(0), K(T_GMA, WRES, 90, "worm", "dizzy", cut=True, frz=True), park(T_AND)]
TRACKS["mailman"] = [park(0), K(T_AND, MAIL, -90, "worm", "dizzy", cut=True, frz=True), park(T_MR)]
TRACKS["gold"] = [park(0), K(T_MR, GOLD_ST, 180, "handsHips", "smug", cut=True), K(T_HAS, GOLD_ST, 180, "proud", "cool"), K(T_NOBODY, GOLD_ST, 180, "handsHips", "shadow_grin"),
                  K(T_SO, GOLD_ST, 125, "idle", "smirk", cut=True), K(T_ROCK1, GOLD_ST, 125, "talk", "smug"), K(T_HE1, GOLD_ST, 125, "holdPaper", "smug"),
                  K(T_I1 + 0.2, GOLD_ST, 125, "holdPaper", "shocked"), park(T_WOKE),
                  K(T_BUT, GOLD_SEAT, 180, "sit", "confused", cut=True), K(T_THEN, GOLD_SEAT, 180, "sit", "smirk"),
                  K(T_IF, GOLD_UP, 180, "speech", "evil", cut=True), K(T_FOREVER - 0.1, GOLD_UP, 180, "speech", "shadow_grin"), park(T_ANDH),
                  K(T_FOUND, GOLD_STALL, 180, "shockedPose", "scared", cut=True), K(T_ROCK2, GOLD_B, 125, "talk", "angry", cut=True),
                  K(T_HE2, GOLD_B, 125, "holdPaper", "smug"), K(T_LOST, GOLD_B, 125, "holdPaper", "confused"), park(T_SWAP2)]
TRACKS["ty"] = [park(0), K(T_ME, TY_HOME, 180, "wave", "smile", cut=True), K(T_AND1, TY_HOME, 180, "holdPaper", "sad"), park(T_SO),
                K(T_SO, TY_W0, -90, "walk", "determined", cut=True), K(T_ROCK1 - 0.1, TY_W1, -90, "walk", "determined"), K(T_ROCK1, TY_W1, 235, "talk", "determined"),
                K(T_I1, TY_W1, 235, "holdPaper", "mischievous"), park(T_WOKE),
                K(T_WOKE, BED_SIT, 180, "sitShock", "amazed", cut=True), park(T_GOLD),
                K(T_IT, TY_M, 200, "proud", "cool", cut=True), park(T_BUT),
                K(T_FOUND, TY_B0, 150, "pointLeft", "determined", cut=True), K(T_ROCK2, TY_B, 235, "talk", "determined", cut=True),
                K(T_FIFTY, TY_B, 235, "idle", "mischievous"), K(T_SO2, TY_B, 235, "holdPaper", "smirk"), K(T_LOST, TY_B, 235, "holdPaper", "laugh"), park(T_SWAP2),
                K(T_BACK, TY_HOME, 180, "dance", "laugh", cut=True), K(T_BUT2, TY_HOME, 160, "shockedPose", "shocked"), park(T_AND3)]
TRACKS["butler"] = [park(0), K(T_BUTLER, BUT_M, 160, "holdTray", "proud", cut=True), park(T_TIGER0)]
TRACKS["kid1"] = [park(0), K(T_BUT, (CX - 6.0, 1.4 - 0.5 * 0.72, CZ - 0.2), 180, "sit", "suspicious", cut=True), park(T_ELEVEN)]
TRACKS["kid2"] = [park(0), K(T_BUT, (CX + 6.0, 1.4 - 0.5 * 0.74, CZ - 0.2), 180, "sit", "confused", cut=True), park(T_ELEVEN)]
TRACKS["mom"] = [park(0), K(T_AND3, MOM_H, 235, "holdPaper", "determined", cut=True), K(T_LOSTM, MOM_H, 235, "shockedPose", "shocked"), park(T_LOSTM + 0.05)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["room"] = dict(LIGHTS["day"], ambient=[168, 162, 160], fogStart=300, fogEnd=900)
LIGHTS2["arena"] = dict(LIGHTS["dawn"], skyTop=[15, 15, 25], skyBottom=[40, 40, 60], fog=[30, 30, 45], fogStart=200, fogEnd=900, ambient=[180, 175, 185],
                        sun=[255, 245, 230], sunPower=1.4, tint=[255, 240, 230], bright=0.0)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


def near(p, dx, dy, dz, ly=2.6):
    return (p[0] + dx, dy, p[2] + dz), (p[0], ly, p[2])


add(0.0, T_MY, (MID_X, 4.2, 17.0), (MID_X, 3.0, 1.0), 60, push=2.0, kick=[T_SWAP, 1.0], note="Hook: rock beats scissors, POOF, they swap lives (hats swap)")
add(T_MY, T_HE, (NX + 5.0, 3.1, NZ + 1.0), (NX + 5.0, 2.7, NZ - 5.2), 46, push=0.6, light="room", note="dad lost to a baby (baby runs his desk)")
add(T_HE, T_GMA, (NX - 4.0, 4.8, NZ + 11.0), (NX - 4.0, 4.0, NZ - 3.0), 56, push=1.0, kick=[T_BOTTLE, 1.0], light="room", note="dad in a crib drinking from a BOTTLE")
add(T_GMA, T_AND, (RX + 0.2, 7.4, RZ + 14.0), (RX + 0.2, 4.0, RZ - 3.0), 60, push=1.2, light="arena", note="grandma beat a pro wrestler")
add(T_AND, T_MR, (MID_X + 1.4, 4.2, 14.5), (MID_X + 1.4, 2.0, 1.4), 60, push=0.8, kick=[w(40), 0.8], note="and body slammed the mailman")
SHOTS.append(S2(T_MR, T_HAS, ((GX, 9.0, 30.0), (GX, 9.0, -9.0)), ((GOLD_ST[0], 4.2, 10.5), (GOLD_ST[0], 3.4, 0.8)), (60, 54), kick=[w(50), 0.6],
                note="the richest man in town: Mr. Goldbag"))
add(T_HAS, T_NOBODY, (GX + 8.0, 3.6, 9.5), (GX + 8.0, 2.8, -1.4), 56, push=1.0, kick=[w(53), 0.7], note="never lost, not once in fifty years (NEVER LOST sign)")
add(T_NOBODY, T_ME, (GOLD_ST[0], 4.2, 6.6), (GOLD_ST[0], 4.0, 0.8), 46, push=0.6, note="nobody knows his secret")
add(T_ME, T_AND1, (TY_HOME[0], 3.0, TY_HOME[2] + 8.2), (TY_HOME[0], 2.5, TY_HOME[2]), 50, push=0.5, note="Me? I'm Ty")
add(T_AND1, T_SO, (TY_HOME[0] - 0.6, 3.0, TY_HOME[2] + 5.6), (TY_HOME[0], 2.6, TY_HOME[2]), 46, push=0.4, note="bro, I was broke (empty wallet)")
add(T_SO, T_ROCK1, (GX - 6.0, 4.0, 14.0), (GX - 4.0, 2.6, 1.0), 58, push=0.8, note="Ty walks up to Mr. Goldbag")
add(T_ROCK1, T_HE1, ((TY_W1[0] + GOLD_ST[0]) / 2, 4.0, 15.0), ((TY_W1[0] + GOLD_ST[0]) / 2, 3.0, 1.0), 60, push=0.6, note="Rock, paper, scissors")
add(T_HE1, T_I1, (GOLD_ST[0] - 4.6, 4.2, GOLD_ST[2] + 7.5), (GOLD_ST[0] - 1.4, 3.6, GOLD_ST[2] + 1.0), 56, push=0.4, note="he threw rock")
add(T_I1, T_WOKE, (TY_W1[0] + 4.0, 3.4, TY_W1[2] + 6.4), (TY_W1[0] + 1.2, 2.6, TY_W1[2] + 0.8), 54, push=0.4, kick=[T_PAPER, 1.0], note="I threw PAPER")
add(T_WOKE, T_GOLD, (MX - 2.0, 4.2, MZ + 4.5), (MX - 2.0, 3.0, MZ - 3.0), 54, push=1.0, light="room", note="woke up in a mansion (gold bed)")
add(T_GOLD, T_BUTLER, (MX + 13.0, 4.6, MZ - 2.0), (MX + 13.0, 2.4, MZ - 9.0), 52, push=0.8, light="room", note="gold toilet")
add(T_BUTLER, T_TIGER0, (BUT_M[0] + 1.0, 4.0, BUT_M[2] + 7.0), (BUT_M[0], 3.2, BUT_M[2]), 50, push=0.5, light="room", note="a butler")
add(T_TIGER0, T_IT, (MX + 5.6, 3.6, MZ + 5.5), (MX + 5.0, 2.8, MZ - 0.6), 50, push=0.6, kick=[T_TIGER, 1.0], light="room", note="a pet TIGER")
add(T_IT, T_BUT, (MX + 3.6, 3.8, MZ + 10.0), (MX + 3.6, 2.8, MZ - 2.0), 58, push=0.6, light="room", note="it was giving billionaire (shades, tiger)")
add(T_BUT, T_THEN, (CX + 1.0, 5.4, CZ + 13.5), (CX, 2.8, CZ), 58, push=1.0, light="room", note="Goldbag in my class taking my math test")
add(T_THEN, T_IF, (CX, 3.8, CZ + 8.0), (CX, 3.4, CZ - 0.2), 44, push=0.5, light="room", note="then he smirked")
add(T_IF, T_ANDH, (GOLD_UP[0] - 0.6, 4.4, GOLD_UP[2] + 7.2), (GOLD_UP[0], 4.0, GOLD_UP[2]), 50, push=0.8, kick=[T_FOREVER, 1.0], shake=0.012, light="room", note="the swap is FOREVER")
add(T_ANDH, T_ELEVEN, (CX + 0.4, 4.0, CZ + 10.0), (CX, 2.2, CZ + 3.0), 52, push=0.6, light="room", note="and he hid (empty desk)")
add(T_ELEVEN, T_FOUND, (BX + 11.0, 9.6, BZ - 3.0), (BX + 12.0, 10.6, BZ - 10.0), 50, push=0.8, kick=[T_ELEVEN, 0.7], light="room", note="11:59")
add(T_FOUND, T_ROCK2, (BX - 2.6, 4.0, BZ + 11.0), (BX - 2.4, 2.8, BZ - 3.0), 58, push=0.8, light="room", note="found him in the school bathroom")
add(T_ROCK2, T_HE2, (BX, 4.0, BZ + 13.0), (BX, 3.0, BZ + 1.0), 58, push=0.6, light="room", note="Rock, paper, scissors!")
add(T_HE2, T_FIFTY, (GOLD_B[0] - 4.6, 4.2, GOLD_B[2] + 7.5), (GOLD_B[0] - 1.4, 3.6, GOLD_B[2] + 1.0), 56, push=0.4, light="room", note="he threw rock")
add(T_FIFTY, T_SO2, (TY_B[0] + 1.4, 2.9, TY_B[2] + 4.8), (TY_B[0] + 0.3, 2.6, TY_B[2]), 46, push=0.4, light="room", note="fifty years, same move")
add(T_SO2, T_I2, (TY_B[0] + 4.0, 3.4, TY_B[2] + 6.4), (TY_B[0] + 1.2, 2.6, TY_B[2] + 0.8), 54, push=0.4, light="room", note="so I threw scissors")
add(T_I2, T_SWAP2, (BX, 4.0, BZ + 14.5), (BX, 3.0, BZ + 1.0), 60, push=1.0, kick=[T_LOST, 1.0], light="room", note="I LOST on purpose")
add(T_SWAP2, T_BACK, (BX, 4.2, BZ + 14.0), (BX, 2.4, BZ + 1.0), 60, push=0.6, kick=[T_SWAP2, 0.8], light="room", note="Swap (poof)")
add(T_BACK, T_BUT2, (TY_HOME[0], 3.2, TY_HOME[2] + 9.0), (TY_HOME[0], 2.6, TY_HOME[2]), 54, push=0.6, note="back home, huge W")
add(T_BUT2, T_AND3, (TY_HOME[0] + 2.8, 4.0, 15.0), (TY_HOME[0] + 2.8, 2.8, 0.0), 60, push=0.8, kick=[w(166), 0.8], note="but the tiger followed me home")
add(T_AND3, D, (MOM_H[0] + 2.6, 4.0, 15.0), (MOM_H[0] + 2.6, 2.8, -0.8), 60, push=1.0, kick=[T_LOSTM, 1.0], note="mom just lost to it (tiger paper beats her rock)")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_SWAP, T_BOTTLE, T_PAPER, T_TIGER, T_FOREVER, T_LOST, T_SWAP2, T_LOSTM]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_SWAP, T_SWAP2],
    "pop": [T_PAPER, T_LOST, T_LOSTM],
    "hit": [w(40), T_FOREVER, T_TIGER],
    "ding": [T_HUGE, T_GOLD],
}
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2)
