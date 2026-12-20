import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)
X0, Y0, Z0 = PW
CX, CY, CZ = CHAT
GX, GY, GZ = CANDY
SX, SY, SZ = SCR
PX = PET_X

T_INSIDE, T_MY, T_WEEK, T_GMA, T_STUCK, T_AND, T_BLINKS, T_ME, T_ONEP, T_NOCH, T_ZAP, T_I = \
    w(12), w(18), w(34), w(37), w(44), w(53), w(74), w(75), w(82), w(87), w(93), w(94)
T_AND2, T_MR, T_NOBODY, T_FOREVER, T_NAH, T_BUT, T_NEVER, T_SO, T_RUBBED, T_CAT, T_STATIC, T_ZAP2, T_ONE, T_IFLEW, T_HUGE, T_THEN, T_BUZZ, T_FROM, T_ZERO = \
    w(104), w(114), w(116), w(124), w(125), w(129), w(139), w(142), w(152), w(158), w(161), w(162), w(163), w(165), w(169), w(171), w(174), w(178), w(184)
RED_SCR, DARK_SCR, BLACK = (230, 40, 40), (40, 60, 110), (20, 20, 25)


def phone(show, scr=RED_SCR):
    return [P("Right Arm", "Block", [0.62, 0.07, 1.05], [0, -1.08, -0.32], BLACK, show=show),
            P("Right Arm", "Block", [0.52, 0.02, 0.9], [0, -1.13, -0.32], scr, mat="Neon", show=show)]


CAST = {
    "kyle": dressed("Kyle", "c", 0.9, top=hoodie((240, 140, 40)), bottom=track_pants((50, 50, 60)), shoes=sneakers((250, 250, 250)),
                    hair=hair_spiky((40, 30, 25)), extras=[phone([[0, T_INSIDE]])]),
    "dad": dressed("Dad", "b", 1.0, top=buttoned((70, 110, 190), buttons=(250, 250, 250), collar=(250, 250, 250), tie=(170, 30, 30)), bottom=slacks((50, 50, 60)),
                   shoes=dress_shoes(), hair=hair_side_part((60, 40, 25)), extras=[glasses(), mustache((60, 40, 25))]),
    "gma": dressed("Grandma", "a", 0.95, top=dress_top((230, 120, 170)), bottom=slacks((120, 70, 110)), shoes=dress_shoes((60, 40, 60)),
                   hair=bun((215, 215, 220)), extras=[glasses((120, 80, 160), round_=True), necklace((250, 250, 250))]),
    "leo": dressed("Leo", "d", 0.75, top=hoodie((60, 110, 220), graphic=logo_star((250, 220, 60))), bottom=jeans((50, 60, 100)),
                   shoes=sneakers((240, 60, 60)), hair=cap_hat((30, 30, 35), backwards=True),
                   extras=[phone([[T_ME, T_ZAP]]), phone([[T_THEN, D + 1]], DARK_SCR)]),
    "mia": dressed("Mia", "d", 0.66, top=tshirt((240, 110, 170), graphic=logo_heart((250, 250, 250))), bottom=shorts((80, 60, 140)),
                   shoes=sneakers((250, 250, 250)), hair=pigtails((40, 25, 20)), extras=[phone([[T_SO, T_IFLEW]], DARK_SCR)]),
    "dial": dressed("Mr. Dial-Up", "a", 1.12, top=buttoned((175, 175, 185), buttons=(60, 60, 65), collar=(220, 220, 220), tie=(40, 170, 70)),
                    bottom=slacks((80, 80, 90)), shoes=dress_shoes(), hair=bald_ring((190, 190, 195)),
                    extras=[glasses(), mustache((190, 190, 195)),
                            [P("Head", "Cylinder", [1.5, 0.12, 0.12], [0.45, 1.25, 0.1], (60, 60, 65), rot=[0, 0, 90]),
                             P("Head", "Ball", [0.34, 0.34, 0.34], [0.45, 2.0, 0.1], (240, 40, 40), mat="Neon")]]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


def yaw_to(a, b):
    return math.degrees(math.atan2(-(b[0] - a[0]), -(b[2] - a[2])))


HOOK = (-2.0, 0.1, 3.0)
LEO = (4.0, 0.1, 4.0)
LEO_IN = (X0 - 0.6, 0.1, Z0 + 0.5)
DIAL0, DIAL1 = (X0 + 7.0, 0.1, Z0 - 21.0), (X0 + 7.0, 0.1, Z0 - 11.0)
MIA0, MIA1 = (PX + 4.2, 0.1, -9.0), (PX + 4.6, 0.1, -24.0)
LEO_OUT = (PX + 3.6, 0.1, -20.4)
MIA_W = (PX + 0.2, 0.1, -20.8)

TRACKS = {}
TRACKS["kyle"] = [K(0, HOOK, 180, "holdPaper", "nervous", cut=True), K(1.2, HOOK, 180, "holdPaper", "scared"), park(T_INSIDE)]
TRACKS["dad"] = [park(0), K(T_MY, (CX, 2.3, CZ), 180, "waveHigh", "worried", cut=True), K(T_WEEK - 0.1, (CX, 2.3, CZ), 180, "tired", "sobbing"), park(T_GMA)]
TRACKS["gma"] = [park(0), K(T_GMA, (GX, 0.55, GZ), 180, "tired", "tired", cut=True), K(T_STUCK, (GX, 0.55, GZ), 180, "shockedPose", "crying"), park(T_AND)]
TRACKS["leo"] = [park(0), K(T_ME, LEO, 180, "wave", "smile", cut=True), K(T_ONEP - 0.1, LEO, 180, "holdPaper", "nervous"),
                 K(T_NOCH, LEO, 180, "shockedPose", "scared", cut=True), park(T_ZAP),
                 K(T_I, LEO_IN, 200, "lookUp", "amazed", cut=True), park(T_AND2),
                 K(T_NAH, LEO_IN, 200, "shockedPose", "shocked", cut=True), K(T_BUT, LEO_IN, 200, "handsHips", "determined"), K(T_NEVER, LEO_IN, 200, "handsHips", "mischievous"),
                 park(T_SO),
                 K(T_IFLEW, LEO_OUT, 180, "backflip", "starstruck", cut=True), K(T_HUGE, LEO_OUT, 180, "dance", "laugh"),
                 K(T_THEN, LEO_OUT, 180, "holdPaper", "happy"), K(T_BUZZ, LEO_OUT, 180, "holdPaper", "nervous"), park(T_FROM)]
TRACKS["mia"] = [park(0), K(T_SO, MIA0, yaw_to(MIA0, MIA1), "walk", "determined", cut=True), K(T_RUBBED - 0.15, MIA1, yaw_to(MIA0, MIA1), "walk", "determined"),
                 K(T_RUBBED, MIA1, 90, "wave", "mischievous"), K(T_STATIC, MIA1, 90, "shockedPose", "shocked"), park(T_IFLEW),
                 K(T_IFLEW, MIA_W, 160, "clap", "happy", cut=True), K(T_HUGE, MIA_W, 160, "dance", "laugh"), park(T_THEN)]
TRACKS["dial"] = [park(0), K(T_AND2, DIAL0, 180, "walk", "evil", cut=True), K(T_MR - 0.2, DIAL1, 180, "walk", "evil"), K(T_MR, DIAL1, 180, "handsHips", "shadow_grin"),
                  K(T_NOBODY, DIAL1, 180, "speech", "evil"), K(T_FOREVER - 0.1, DIAL1, 180, "speech", "furious"), park(T_NAH)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["mall"] = dict(LIGHTS["day"], ambient=[170, 165, 165], fogStart=300, fogEnd=900)
LIGHTS2["phone"] = dict(LIGHTS["dawn"], skyTop=[8, 8, 30], skyBottom=[30, 50, 120], fog=[20, 30, 80], fogStart=200, fogEnd=1300, ambient=[175, 175, 215],
                        sun=[190, 200, 255], sunPower=1.2, tint=[215, 220, 255], bright=0.0, stars=True)
LIGHTS2["chat"] = dict(LIGHTS["day"], ambient=[175, 175, 180])
LIGHTS2["candy"] = dict(LIGHTS["day"], ambient=[175, 160, 175], tint=[255, 225, 245])


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="mall", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


add(0.0, T_MY, (HOOK[0] + 0.6, 3.6, HOOK[2] + 11.0), (HOOK[0], 2.6, HOOK[2]), 52, push=1.6, kick=[T_INSIDE, 1.0], note="Hook: phone hits 0%, ZAP, he's sucked inside (phone drops)")
add(T_MY, T_GMA, (CX + 1.0, 5.2, CZ + 14.0), (CX, 4.8, CZ - 3.0), 58, push=1.0, kick=[T_WEEK, 0.8], light="chat", note="dad lived in the group chat for a WEEK")
add(T_GMA, T_AND, (GX, 5.2, GZ + 9.0), (GX, 3.8, GZ - 4.0), 58, push=1.0, kick=[T_STUCK, 0.6], light="candy", note="grandma stuck on candy level 4000 since 2012")
SHOTS.append(S2(T_AND, T_ME, ((LF_X, 7.0, 2.0), (LF_X, 6.0, -15.0)), ((LF_X + 0.1, 5.5, -9.0), (LF_X + 0.1, 5.1, -14.0)), (52, 42),
                kick=[T_BLINKS, 1.0], note="the dead flip phone in the lost and found still BLINKS"))
add(T_ME, T_NOCH, (LEO[0], 3.0, LEO[2] + 8.6), (LEO[0], 2.5, LEO[2]), 50, push=0.5, note="Me? I'm Leo, at 1% at the mall")
add(T_NOCH, T_ZAP, (LEO[0] - 0.6, 3.0, LEO[2] + 5.6), (LEO[0], 2.9, LEO[2]), 46, push=0.6, shake=0.012, note="No charger. Bro, I was cooked")
add(T_ZAP, T_I, (LEO[0], 5.0, LEO[2] + 10.0), (LEO[0], 1.2, LEO[2]), 54, push=0.6, kick=[T_ZAP, 1.0], note="ZAP: Leo gone, phone on the floor")
add(T_I, T_AND2, (X0 + 0.4, 3.4, Z0 + 8.0), (X0 - 1.2, 4.4, Z0 - 10.0), 60, push=1.4, light="phone", note="inside the phone: every app is a building")
add(T_AND2, T_NOBODY, (X0 + 5.0, 3.6, Z0 - 1.0), (X0 + 7.0, 3.4, Z0 - 14.0), 56, push=1.0, kick=[T_MR, 1.0], light="phone", note="Mr. Dial-Up walks out")
add(T_NOBODY, T_NAH, (X0 + 6.0, 4.4, Z0 - 3.4), (X0 + 7.0, 4.4, Z0 - 11.0), 50, push=0.8, kick=[T_FOREVER, 1.0], shake=0.012, light="phone", note="You're stuck here FOREVER")
add(T_NAH, T_BUT, (LEO_IN[0] - 1.6, 3.0, LEO_IN[2] + 5.4), (LEO_IN[0], 2.8, LEO_IN[2]), 46, push=0.4, light="phone", note="Nah, this is crazy")
add(T_BUT, T_SO, (LEO_IN[0] + 2.4, 3.2, LEO_IN[2] + 5.6), (LEO_IN[0], 2.8, LEO_IN[2]), 50, push=0.5, light="phone", note="the rule never says HOW it gets charged")
add(T_SO, T_RUBBED, (PX + 7.0, 4.6, 2.0), (PX + 3.0, 3.6, -20.0), 54, push=1.2, note="little sister runs into the pet store")
add(T_RUBBED, T_STATIC, (PX + 0.4, 3.2, -17.6), (PX + 3.0, 2.4, -24.0), 50, push=0.6, kick=[T_CAT, 1.0], note="rubs the phone on the fluffiest CAT")
add(T_STATIC, T_ONE, (PX + 2.6, 3.6, -19.6), (PX + 2.6, 3.2, -24.2), 48, push=0.6, kick=[T_ZAP2, 1.0], shake=0.02, note="Static. ZAP (cat puffs up)")
add(T_ONE, T_IFLEW, (X0, 15.0, Z0 - 22.0), (X0, 23.6, Z0 - 44.0), 50, push=1.5, light="phone", note="battery: 1%")
add(T_IFLEW, T_HUGE, (PX + 2.6, 4.0, -10.0), (PX + 2.4, 2.8, -21.0), 58, push=0.8, kick=[T_IFLEW, 0.8], note="Leo flies right out")
add(T_HUGE, T_THEN, (PX + 1.9, 3.4, -11.2), (PX + 1.9, 2.6, -21.0), 58, push=0.4, note="Huge W")
add(T_THEN, T_FROM, (LEO_OUT[0] - 0.4, 3.0, LEO_OUT[2] + 6.0), (LEO_OUT[0], 2.8, LEO_OUT[2]), 48, push=0.4, kick=[T_BUZZ, 0.7], shake=0.01, note="then my phone buzzed")
add(T_FROM, D, (SX, 6.4, SZ + 14.0), (SX, 6.2, SZ), 52, push=1.0, kick=[T_ZERO, 1.0], light="mall", note="text from Mr. Dial-Up: See you at ZERO")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_INSIDE, T_ZAP, T_MR, T_FOREVER, T_CAT, T_ZAP2, T_IFLEW, T_ZERO]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_ZAP, T_ZAP2],
    "pop": [T_INSIDE, T_BLINKS, T_IFLEW],
    "hit": [T_FOREVER, T_ZERO, T_WEEK],
    "ding": [T_HUGE, T_BUZZ],
    "rumble": [[T_NOBODY, T_NAH]],
    "rise": [[T_STATIC, T_ZAP2]],
}
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2)
