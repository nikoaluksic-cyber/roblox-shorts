import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

HERE = os.path.dirname(os.path.abspath(__file__))
st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARKED = (-600, -600)

T_SCHOOLBUS, T_LOUD, T_YELL, T_PIZZA, T_PARKS, T_PIZZA2, T_YELL2, T_POOLW, T_SPLASH, T_SO, T_RULE, T_WHISPER = w(5), w(9), w(12), w(13), w(14), w(19), w(21), w(22), w(23), w(24), w(26), w(32)
T_THEN, T_BRUNO2, T_WHEN, T_BIRDS, T_SKY, T_MON, T_HUGE, T_BREATH, T_SPACE, T_THEBUS, T_UP, T_PAST = w(33), w(36), w(43), w(46), w(51), w(52), w(57), w(58), w(61), w(62), w(65), w(66)
T_PAST2, T_PLANE, T_PILOT, T_THEN2, T_MOON, T_ALIEN, T_IT, T_TICKETS, T_WE, T_BUT, T_OUTYELL, T_EXCEPT = w(69), w(71), w(72), w(75), w(77), w(78), w(84), w(89), w(90), w(95), w(98), w(100)
T_MISS, T_DOLORES, T_THIRTY, T_SHE, T_HOME, T_BOOM, T_PERFECT, T_THEN3, T_AH, T_OZ, T_NOW, T_ROOS = w(104), w(105), w(112), w(114), w(120), w(121), w(126), w(128), w(131), w(133), w(134), w(137)

IX, IZ = INT
MX, MZ = MOON
FL = ROAD + BUS_FLOOR          # standing on the bus floor (Earth interior set sits on the road height)


def iseat(side, rz, s=0.75):   # Earth interior bus (yaw 0)
    return (IX + side * 1.7, ROAD + SEAT_TOP - 0.5 * s, IZ + rz)


def mseat(side, rz, s=0.75):   # moon bus (yaw -90: local z -> world -x, local x -> world +z)
    return (MX - rz, SEAT_TOP - 0.5 * s, MZ + side * 1.7)


MIC = [P("Right Arm", "Block", [0.35, 0.35, 0.35], [0, -1.15, 0], (40, 40, 45), show=[[T_SHE + 0.15, END]]),
       P("Right Arm", "Ball", [0.5, 0.5, 0.5], [0, -1.55, 0], (70, 70, 75), show=[[T_SHE + 0.15, END]]),
       P("Right Arm", "Block", [0.08, 0.08, 0.9], [0, -1.15, 0.5], (30, 30, 30), show=[[T_SHE + 0.15, END]])]
PIZZA_TRAY = [P("Right Arm", "Cylinder", [0.12, 2.0, 2.0], [0.0, -1.15, -0.55], (240, 190, 70), rot=[0, 0, 90]),
              P("Right Arm", "Cylinder", [0.06, 1.7, 1.7], [0.0, -1.15, -0.63], (220, 60, 50), rot=[0, 0, 90]),
              P("Left Arm", "Block", [0.2, 0.2, 0.2], [0, -1.15, 0], (240, 190, 70))]
CHEF_HAT = [P("Head", "Cylinder", [1.2, 1.3, 1.3], [0, 1.15, 0], (250, 250, 250), rot=[0, 0, 90]), P("Head", "Ball", [1.5, 0.8, 1.5], [0, 1.8, 0], (250, 250, 250))]
ANTENNA = [P("Head", "Block", [0.1, 0.8, 0.1], [-0.35, 0.95, 0], (90, 180, 70), rot=[0, 0, 15]), P("Head", "Block", [0.1, 0.8, 0.1], [0.35, 0.95, 0], (90, 180, 70), rot=[0, 0, -15]),
           P("Head", "Ball", [0.32, 0.32, 0.32], [-0.48, 1.38, 0], (250, 230, 60)), P("Head", "Ball", [0.32, 0.32, 0.32], [0.48, 1.38, 0], (250, 230, 60))]
PUNCH = [P("Right Arm", "Block", [0.5, 0.25, 0.8], [0, -1.15, -0.2], (200, 40, 40)), P("Left Arm", "Block", [0.05, 0.7, 1.2], [0, -1.2, -0.3], (250, 230, 120))]

CAST = {
    "leo": dressed("Leo", "a", 0.75, top=tshirt((60, 140, 230), graphic=logo_stripes((250, 250, 250))), bottom=shorts((80, 80, 90)), shoes=sneakers((240, 90, 60)),
                   hair=cap_hat((230, 60, 60), backwards=True)),
    "maya": dressed("Maya", "b", 0.75, top=hoodie((160, 90, 220), graphic=logo_heart((250, 140, 190))), bottom=jeans((60, 70, 120)), shoes=sneakers((250, 250, 250)),
                    hair=ponytail((40, 25, 20), tie=(250, 200, 60))),
    "sam": dressed("Sam", "d", 0.75, top=longsleeve((60, 170, 90), graphic=logo_circle((250, 220, 60))), bottom=jeans((40, 50, 80)), shoes=sneakers((30, 30, 30)),
                   hair=afro((30, 25, 20))),
    "priya": dressed("Priya", "c", 0.75, top=dress_top((250, 200, 50)), bottom=None, shoes=sneakers((250, 120, 160)), hair=long_hair((25, 20, 20)),
                     extras=[bow((240, 70, 110))]),
    "bruno": dressed("Bruno", "c", 0.9, top=tshirt((220, 40, 40), graphic=logo_number((250, 250, 250), (220, 40, 40))), bottom=track_pants((40, 40, 50)),
                     shoes=sneakers((250, 250, 250), accent=(220, 40, 40)), hair=buzz((40, 30, 25)), extras=[watch((250, 250, 250))]),
    "dolores": dressed("Miss Dolores", "a", 0.95, top=jacket((40, 60, 120), inner=(250, 250, 250)), bottom=slacks((40, 60, 120)), shoes=dress_shoes(),
                       hair=curly((200, 200, 205)), extras=[glasses((60, 60, 70)), badge(), MIC]),
    "chef": dressed("Tony", "b", 1.0, top=buttoned((250, 250, 250)), bottom=slacks((60, 60, 70)), shoes=dress_shoes(), hair=hair_side_part((30, 25, 20)),
                    extras=[mustache((30, 25, 20)), apron((220, 50, 50)), CHEF_HAT, PIZZA_TRAY]),
    "guard": dressed("Lifeguard", "d", 1.0, top=tshirt((230, 50, 50), graphic=logo_star((250, 250, 250))), bottom=shorts((240, 200, 60)), shoes=sneakers((250, 250, 250)),
                     hair=buzz((30, 25, 20)), extras=[necklace((250, 250, 250))]),
    "pilot": dressed("Pilot", "a", 0.8, top=buttoned((250, 250, 250), tie=(40, 60, 140)), bottom=slacks((40, 50, 80)), shoes=dress_shoes(),
                     hair=cap_hat((30, 40, 90)), extras=[badge()]),
    "alien": dressed("Alien", (120, 210, 90), 0.9, top=jacket((190, 195, 210), inner=(140, 255, 170)), bottom=slacks((150, 155, 170)), shoes=boots((80, 80, 90)),
                     hair=None, extras=[ANTENNA, PUNCH]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


# the four seated kids appear in the Earth bus, the moon bus and on kangaroos in Australia
SEATS = {"leo": (-1, -2.0), "maya": (1, -2.0), "sam": (-1, 3.0), "priya": (1, 3.0)}
ROO_OF = {"leo": "roo0", "maya": "roo1", "sam": "roo2", "priya": "roo3"}
ROOS = [(-9.0, 3.5), (-3.5, -2.0), (2.0, 3.5), (7.5, -2.0)]
roo_keys = json.load(open(os.path.join(HERE, "roo_keys.json")))
AX, AZ = OZ


def rider(kid, face):
    k = int(ROO_OF[kid][3:])
    rx, rz = ROOS[k]
    out = []
    for t, (dx, dy, dz) in roo_keys[ROO_OF[kid]]:
        if t < T_NOW - 0.1:
            continue
        out.append(K(t, (AX + rx - 0.6 + dx, 5.2 + dy, AZ + rz + dz), -90, "sit", face, cut=(not out)))
    return out


def kid(name, faces):
    """faces: dict of story beats -> (face, yaw offset)"""
    side, rz = SEATS[name]
    e = lambda t, f, yo=0, a="sit", cut=False: K(t, iseat(side, rz), 0 + yo, a, f, cut=cut)
    m = lambda t, f, yo=0, a="sit", cut=False: K(t, mseat(side, rz), -90 + yo, a, f, cut=cut)
    return e, m


TRACKS = {}
# ---------------------------------------------------------------- Leo (left front)
e, m = kid("leo", {})
TRACKS["leo"] = [e(0, "happy", cut=True), e(T_LOUD, "yelling"), e(T_YELL, "laugh"), e(T_YELL2, "yelling"), e(T_SPLASH, "laugh"),
                 e(T_SO, "smile"), e(T_WHISPER, "shy", -90, "talk"), e(T_THEN, "shocked", 20), e(T_WHEN, "nervous", 20),
                 e(T_MON, "scared", 160), e(T_SPACE, "shocked", 160), park(T_THEBUS + 0.01),
                 m(T_ALIEN, "shocked", 90, cut=True), m(T_WE, "worried", 30), m(T_EXCEPT, "worried", 0), m(T_HOME, "shocked", 0), park(T_BOOM),
                 e(T_THEN3, "nervous", 160, cut=True), e(T_AH, "scared", 160), e(T_OZ, "shocked", 160), park(T_NOW - 0.11)] + rider("leo", "laugh")
e, m = kid("maya", {})
TRACKS["maya"] = [e(0, "smile", cut=True), e(T_LOUD, "laugh"), e(T_PIZZA, "yelling"), e(T_PARKS, "happy"), e(T_YELL2, "laugh"),
                  e(T_SO, "smile"), e(T_WHISPER, "shy", 90, "talk"), e(T_THEN, "gasp", -20), e(T_WHEN, "worried", -20),
                  e(T_MON, "scared", 200), e(T_SPACE, "scared", 200), park(T_THEBUS + 0.01),
                  m(T_ALIEN, "shocked", 90, cut=True), m(T_IT, "scared", 90), m(T_WE, "worried", -30), m(T_EXCEPT, "worried", 0), m(T_HOME, "shocked", 0), park(T_BOOM),
                  e(T_THEN3, "worried", 200, cut=True), e(T_AH, "scared", 200), e(T_OZ, "shocked", 200), park(T_NOW - 0.11)] + rider("maya", "starstruck")
e, m = kid("sam", {})
TRACKS["sam"] = [e(0, "happy", cut=True), e(T_LOUD, "laugh"), e(T_SO, "smile"), e(T_WHISPER, "shy"), e(T_THEN, "shocked", 20), e(T_WHEN, "nervous", 20),
                 e(T_MON, "scared", 160), park(T_THEBUS + 0.01),
                 m(T_ALIEN, "scared", 90, cut=True), m(T_WE, "worried", 30), m(T_EXCEPT, "worried", 0), m(T_HOME, "shocked", 0), park(T_BOOM),
                 e(T_THEN3, "nervous", 160, cut=True), e(T_OZ, "shocked", 160), park(T_NOW - 0.11)] + rider("sam", "happy")
e, m = kid("priya", {})
TRACKS["priya"] = [e(0, "smile", cut=True), e(T_LOUD, "happy"), e(T_SO, "smile"), e(T_WHISPER, "shy"), e(T_THEN, "gasp", -20), e(T_WHEN, "worried", -20),
                   e(T_MON, "scared", 200), park(T_THEBUS + 0.01),
                   m(T_ALIEN, "amazed", 90, cut=True), m(T_WE, "worried", -30), m(T_EXCEPT, "worried", 0), m(T_HOME, "shocked", 0), park(T_BOOM),
                   e(T_THEN3, "worried", 200, cut=True), e(T_OZ, "shocked", 200), park(T_NOW - 0.11)] + rider("priya", "laugh")

# ---------------------------------------------------------------- Bruno
B_AISLE0, B_AISLE1 = (IX, FL, IZ - 5.0), (IX, FL, IZ - 1.5)
B_STAND = (IX, FL, IZ + 4.4)
TX_, TZ_ = TREE
TRACKS["bruno"] = [park(0),
                   K(T_THEN, B_AISLE0, 180, "walk", "smug", cut=True), K(T_BRUNO2 - 0.05, B_AISLE1, 180, "walk", "smug"),
                   K(T_BRUNO2, B_AISLE1, 180, "proud", "smug"), K(T_BRUNO2 + 0.8, B_AISLE1, 180, "handsHips", "cool"),
                   K(T_WHEN, (TX_, SW, TZ_ + 8.0), 195, "idle", "gasp", cut=True), K(T_WHEN + 0.25, (TX_, SW, TZ_ + 8.0), 195, "stumble", "sneeze"),
                   K(T_BIRDS + 0.3, (TX_, SW, TZ_ + 8.0), 195, "idle", "awkward"),
                   K(T_MON, B_STAND, 0, "idle", "mischievous", cut=True), K(T_HUGE, B_STAND, 0, "proud", "determined"), K(T_BREATH, B_STAND, 0, "proud", "gasp"),
                   K(T_SPACE, B_STAND, 0, "speech", "yelling"), park(T_THEBUS + 0.01),
                   K(T_ALIEN, (MX - BACK_Z, SEAT_TOP - 0.45, MZ), -90, "sit", "cool", cut=True), K(T_WE, (MX - BACK_Z, SEAT_TOP - 0.45, MZ), -90, "sit", "smug"),
                   K(T_BUT, (MX - BACK_Z, SEAT_TOP - 0.45, MZ), -90, "sit", "smug"), K(T_EXCEPT, (MX - BACK_Z, SEAT_TOP - 0.45, MZ), -90, "sit", "bored"),
                   K(T_HOME, (MX - BACK_Z, SEAT_TOP - 0.45, MZ), -90, "sit", "shocked"), park(T_BOOM),
                   K(T_THEN3, B_STAND, 0, "idle", "gasp", cut=True), K(T_AH, B_STAND, 0, "lookUp", "gasp"), K(T_OZ, B_STAND, 0, "stumble", "sneeze"), park(T_NOW - 0.11),
                   K(T_NOW, (AX - 12.0, 0.0, AZ - 7.5), 160, "wave", "laugh", cut=True)]
# ---------------------------------------------------------------- Miss Dolores (the driver)
DRV_E = (IX + DRIVER[0], ROAD + SEAT_TOP - 0.475, IZ + DRIVER[1])
DRV_M = (MX - DRIVER[1], SEAT_TOP - 0.475, MZ + DRIVER[0])
DRV_LOT = (LOT[0] - DRIVER[1], 0.08 + SEAT_TOP - 0.475, LOT[1] + DRIVER[0])
TRACKS["dolores"] = [K(0, DRV_E, 0, "sit", "bored", cut=True), K(T_SO, DRV_E, 0, "sit", "bored"), park(T_THEBUS + 0.01),
                     K(T_ALIEN, DRV_M, -90, "sit", "bored", cut=True), K(T_MISS, DRV_M, -90, "sit", "bored", frz=True), K(T_THIRTY, DRV_M, -90, "sit", "suspicious"),
                     K(T_SHE, DRV_M, -90, "sit", "determined"), K(T_HOME, DRV_M, -90, "sitShock", "yelling"), park(T_BOOM),
                     K(T_PERFECT, DRV_LOT, -90, "sit", "cool", cut=True), park(T_THEN3)]
TRACKS["chef"] = [park(0), K(T_PARKS, (PIZZA[0] + 7.0, 0.1, PIZZA[1] + 6.6), 200, "holdTray", "shocked", cut=True), park(T_YELL2)]
TRACKS["guard"] = [park(0), K(T_SPLASH, (POOL[0] - 5.0, 0.3, POOL[1] + 10.8), 160, "shockedPose", "shocked", cut=True), park(T_SO)]
PL = (LOT[0] + 20.0 - 10.0, 84.0 - 2.1, LOT[1] - 26.0 + 1.1)
TRACKS["pilot"] = [park(0), K(T_PAST2, PL, 160, "wave", "happy", cut=True), K(T_THEN2 - 0.01, (PL[0] - 8.0, PL[1], PL[2]), 160, "wave", "happy"), park(T_THEN2)]
TRACKS["alien"] = [park(0), K(T_ALIEN, (MX + 2.0, 0.0, MZ + 4.7), 0, "wave", "happy", cut=True), K(T_IT, (MX + 2.0, 0.0, MZ + 4.7), 0, "holdPaper", "suspicious"),
                   park(T_WE)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["far"] = dict(LIGHTS["day"], fogStart=220, fogEnd=800)
LIGHTS2["indoor"] = dict(LIGHTS["day"], ambient=[176, 174, 180], sunPower=2.0, fogStart=250, fogEnd=900)
LIGHTS2["sky"] = dict(LIGHTS["day"], fogStart=260, fogEnd=1100, skyTop=[60, 130, 235], skyBottom=[175, 215, 255])
LIGHTS2["space"] = dict(LIGHTS["day"], skyTop=[2, 2, 10], skyBottom=[12, 12, 30], fog=[10, 10, 25], fogStart=300, fogEnd=1400, ambient=[165, 165, 185],
                        sun=[255, 255, 255], sunPower=2.6, stars=True, saturation=0.05, contrast=0.1)
LIGHTS2["outback"] = dict(LIGHTS["day"], skyBottom=[250, 215, 170], fog=[245, 210, 170], fogStart=200, fogEnd=700, tint=[255, 244, 228], sunPower=3.0)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="far", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


QX, QZ = POOL
PX_, PZ_ = PIZZA
LX, LZ = LOT
PLX, PLY, PLZ = PL
SHOTS = [
    S2(0.0, T_LOUD, ((HOOK1 + 12.0, 3.4, 20.0), (HOOK0 + 6.0, 3.6, 7.0)), ((HOOK1 + 10.0, 3.4, 19.0), (HOOK1 - 2.0, 3.6, 7.0)), (60, 58), kick=[T_SCHOOLBUS, 0.6],
       note="Hook: the school bus drives down the street"),
    still(T_LOUD, T_YELL, (IX - 0.2, 5.4, IZ - 7.4), (IX - 1.3, 4.2, IZ - 2.0), 60, kick=[T_LOUD, 0.9], light="indoor", note="the LOUDEST kid yells (Leo)"),
    still(T_YELL, T_PARKS, (IX + 0.2, 5.4, IZ - 7.4), (IX + 1.2, 4.6, IZ - 2.0), 60, kick=[T_PIZZA, 1.0], light="indoor", note="Maya yells PIZZA!"),
    still(T_PARKS, T_YELL2, (PX_ + 4.0, 8.5, PZ_ + 34.0), (PX_ + 1.0, 6.0, PZ_), 60, kick=[T_PIZZA2, 0.7], note="the bus parked INSIDE the pizza place"),
    still(T_YELL2, T_SPLASH, (IX - 0.2, 5.4, IZ - 7.4), (IX - 1.2, 4.6, IZ - 2.0), 60, kick=[T_POOLW, 1.0], light="indoor", note="Leo yells POOL!"),
    still(T_SPLASH, T_SO, (QX + 8.0, 6.0, QZ + 24.0), (QX - 1.0, 2.6, QZ), 60, kick=[T_SPLASH, 1.0], shake=0.02, note="SPLASH: the bus in the pool"),
    S2(T_SO, T_THEN, ((IX + 0.3, 5.6, IZ + 3.0), (IX, 6.0, IZ - 8.8)), ((IX + 0.2, 5.8, IZ + 0.5), (IX, 6.3, IZ - 8.8)), (56, 54), kick=[T_WHISPER, 0.8], light="indoor",
       note="So the rule is: on the bus, you WHISPER (push in on the sign)"),
    S2(T_THEN, T_BRUNO2, ((IX + 0.3, 5.2, IZ + 6.6), (IX, 4.2, IZ - 4.0)), ((IX + 0.3, 5.0, IZ + 5.8), (IX, 4.2, IZ - 2.0)), (58, 56), light="indoor",
       note="Then came Bruno (walks down the aisle)"),
    still(T_BRUNO2, T_WHEN, (IX + 0.4, 5.8, IZ + 6.0), (IX, 4.4, IZ - 1.5), 54, kick=[T_BRUNO2 + 0.6, 0.6], light="indoor", note="the loudest voice in history"),
    still(T_WHEN, T_BIRDS, (TX_ + 0.8, 4.4, TZ_ + 17.0), (TX_ + 0.8, 4.4, TZ_ + 7.0), 58, kick=[T_WHEN + 0.25, 0.9], note="When he sneezes (ACHOO!)"),
    still(T_BIRDS, T_MON, (TX_ + 1.0, 5.4, TZ_ + 21.0), (TX_ + 0.5, 5.0, TZ_ + 2.0), 60, kick=[T_SKY, 0.9], note="birds fall out of the SKY"),
    still(T_MON, T_BREATH, (IX + 0.4, 4.8, IZ - 6.8), (IX, 4.4, IZ + 4.0), 56, kick=[T_HUGE, 0.6], light="indoor", note="Monday: Bruno takes a huge breath"),
    still(T_BREATH, T_SPACE, (IX + 0.3, 5.2, IZ - 1.2), (IX, 4.8, IZ + 4.4), 56, light="indoor", note="(inhale)"),
    still(T_SPACE, T_THEBUS, (IX + 0.2, 5.0, IZ - 2.6), (IX - 0.9, 5.0, IZ + 4.0), 60, kick=[T_SPACE, 1.0], shake=0.03, light="indoor", note="SPACE!"),
    still(T_THEBUS, T_PAST, (LX + 16.0, 1.6, LZ + 24.0), (LX, 7.0, LZ), 60, kick=[T_UP, 1.0], shake=0.02, note="The bus went UP"),
    S2(T_PAST, T_PAST2, ((LX + 20.0, 50.0, LZ + 26.0), (LX, 50.0, LZ)), ((LX + 20.0, 54.0, LZ + 25.0), (LX, 54.0, LZ)), (58, 58), light="sky", ease="linear",
       note="Past the birds"),
    S2(T_PAST2, T_PILOT, ((LX + 10.0, 87.0, LZ + 30.0), (LX + 10.0, 84.5, LZ - 14.0)), ((LX + 9.0, 87.5, LZ + 29.0), (LX + 9.0, 85.0, LZ - 14.0)), (62, 60), kick=[T_PLANE, 0.9],
       light="sky", note="Past a PLANE"),
    S2(T_PILOT, T_THEN2, ((PLX - 4.0 + 1.5, PLY + 3.6, PLZ + 9.0), (PLX - 4.0, PLY + 3.2, PLZ)), ((PLX - 8.0 + 1.5, PLY + 3.6, PLZ + 8.6), (PLX - 8.0, PLY + 3.2, PLZ)), (54, 54),
       light="sky", ease="linear", note="The pilot waved"),
    still(T_THEN2, T_ALIEN, (MX + 16.0, 6.5, MZ + 26.0), (MX + 2.0, 9.0, MZ - 40.0), 62, kick=[T_MOON, 1.0], light="space", note="Then... the MOON"),
    still(T_ALIEN, T_IT, (MX + 9.0, 4.4, MZ + 14.0), (MX + 1.0, 3.8, MZ + 2.0), 56, kick=[T_ALIEN + 0.4, 0.7], light="space", note="An alien knocked on the window"),
    still(T_IT, T_WE, (MX + 3.4, 5.6, MZ - 1.6), (MX + 2.6, 4.0, MZ + 5.0), 56, kick=[T_TICKETS, 0.9], light="space", note="It wanted to see our TICKETS"),
    still(T_WE, T_BUT, (MX + 7.6, 5.0, MZ + 0.6), (MX - 4.0, 3.8, MZ), 58, light="space", note="We had to get home (worried kids)"),
    still(T_BUT, T_EXCEPT, (MX + 0.5, 4.4, MZ + 0.3), (MX - BACK_Z, 3.8, MZ), 56, kick=[T_OUTYELL, 0.6], light="space", note="nobody could out-yell Bruno"),
    still(T_EXCEPT, T_MISS, (MX + 20.0, 5.2, MZ + 2.0), (MX + 6.6, 4.4, MZ - 1.2), 56, light="space", note="Except the bus driver"),
    still(T_MISS, T_SHE, (MX + 14.5, 5.8, MZ - 0.6), (MX + 6.6, 5.0, MZ - 1.8), 50, push=1.4, kick=[T_DOLORES, 0.6], light="space",
          note="Miss Dolores had not said one word in thirty years"),
    still(T_SHE, T_HOME, (MX + 15.0, 5.8, MZ - 0.2), (MX + 6.6, 5.2, MZ - 1.4), 54, light="space", note="She grabbed the mic"),
    still(T_HOME, T_BOOM, (MX + 16.0, 6.0, MZ + 0.2), (MX + 6.6, 5.6, MZ - 0.4), 60, kick=[T_HOME, 1.0], shake=0.035, light="space", note="HOOOOME!"),
    still(T_BOOM, T_PERFECT, (LX + 18.0, 3.6, LZ + 24.0), (LX, 4.0, LZ), 60, kick=[T_BOOM, 1.0], shake=0.03, note="BOOM. Right back at school"),
    still(T_PERFECT, T_THEN3, (LX + 19.0, 4.8, LZ + 4.0), (LX + 6.6, 4.0, LZ - 1.8), 54, note="Perfect landing (Miss Dolores, cool)"),
    still(T_THEN3, T_OZ, (IX + 0.4, 4.8, IZ - 6.0), (IX, 4.4, IZ + 4.4), 56, push=1.4, kick=[T_AH, 0.6], light="indoor", note="Then Bruno sneezed. Ah... ah..."),
    still(T_OZ, T_NOW, (IX + 0.2, 5.0, IZ - 2.6), (IX - 0.9, 5.0, IZ + 4.0), 60, kick=[T_OZ, 1.0], shake=0.035, light="indoor", note="AUSTRALIA!"),
    S2(T_NOW, D, ((AX + 0.5, 6.6, AZ + 16.0), (AX + 0.5, 5.0, AZ + 2.0)), ((AX + 5.5, 6.6, AZ + 15.5), (AX + 5.5, 5.0, AZ + 2.0)), (58, 58), kick=[T_ROOS, 1.0], light="outback",
       ease="linear", note="Now we ride KANGAROOS to class"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_SPLASH, T_UP, T_BOOM, T_OZ]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_WHEN + 0.25, T_OZ + 0.1],
    "boom": [T_BOOM, T_UP - 0.1],
    "hit": [T_BIRDS + 0.62, T_BIRDS + 0.9],
    "ding": [T_PIZZA2, T_PERFECT],
    "rise": [[T_THEBUS, T_THEN2]],
    "rumble": [[T_HOME, T_BOOM]],
    "plane": [[T_PAST2, T_THEN2]],
}
qa = [(k, 0, END, "seated in a bus seat (QA has no sitting model)") for k in ("leo", "maya", "sam", "priya", "dolores")]
qa += [("bruno", T_THEN, T_WHEN, "walks/stands in the narrow bus aisle between the seats"), ("bruno", T_MON, T_THEBUS, "stands in the bus aisle"),
       ("bruno", T_ALIEN, T_BOOM, "sits on the back bench"), ("bruno", T_THEN3, T_NOW, "stands in the bus aisle"),
       ("pilot", T_PAST2, T_THEN2, "stands in the plane's cockpit"), ("alien", T_ALIEN, T_WE, "knocks on the bus window"),
       ("chef", T_PARKS, T_YELL2, "next to the parked bus")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
