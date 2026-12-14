import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *
from wardrobe import _cap

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARKED = (-600, -600)

T_STEP, T_TELE, T_ONE, T_YOU, T_PARK, T_TWO, T_JAYZAP, T_MALL = 1.26, w(11), w(12), w(15), w(20), w(21), 5.12, w(23)
T_SO, T_NEVER, T_EVERY, T_UNTIL, T_NATE, T_NATE2, T_JUMP, T_BIGGEST = w(25), w(29), w(34), w(37), w(38), w(39), w(40), w(43)
T_ZAP1, T_DESERT, T_DES, T_ZAP2, T_WHALE, T_WHALE_W, T_ZAP3, T_CAGE = w(47), w(48), w(52), w(53), w(54), w(58), w(59), w(60)
T_HUNGRY, T_HUNGRY_W, T_NEEDED, T_CRACK2, T_FOUND, T_RIGHT, T_HE, T_STOMPED = w(64), w(67), w(68), w(72), w(76), w(79), w(84), w(85)
T_ZAP4, T_HOME, T_AND, T_LION = w(88), w(89), w(92), w(96)
T_STOMPHIT = T_STOMPED + 0.42


def briefcase(win):
    return [P("Right Arm", "Block", [0.3, 0.3, 0.9], [0, -1.15, 0], (40, 40, 45), show=win),
            P("Right Arm", "Block", [0.45, 1.3, 1.8], [0, -1.95, 0], (110, 70, 40), show=win)]


CAST = {
    "zoe": dressed("Zoe", "b", 0.8, top=hoodie((150, 80, 220), graphic=logo_heart((250, 120, 170))), bottom=track_pants((50, 50, 70), stripe=(250, 120, 170)),
                   shoes=sneakers((250, 250, 250), accent=(150, 80, 220)), hair=ponytail((60, 40, 30)), extras=[backpack((60, 200, 180))]),
    "jay": dressed("Jay", "d", 0.8, top=tshirt((250, 140, 40), graphic=logo_number((250, 250, 250), (250, 140, 40))), bottom=shorts((60, 80, 140)),
                   shoes=sneakers((40, 40, 45), accent=(250, 140, 40)), hair=cap_hat((40, 120, 220), backwards=True)),
    "grandma": dressed("Grandma", "a", top=jacket((180, 150, 200), inner=(250, 240, 230)), bottom=slacks((120, 120, 130)), shoes=dress_shoes((90, 60, 50)),
                       hair=_cap((205, 205, 210)) + bangs((205, 205, 210), "straight") + [P("Head", "Ball", [0.7, 0.7, 0.7], [0, 0.78, 0.4], (205, 205, 210))], extras=[glasses((120, 60, 140), round_=True), necklace((240, 240, 245))]),
    "biz": dressed("Businessman", "c", top=buttoned((250, 250, 250), tie=(40, 60, 160)), bottom=slacks((40, 50, 80)), shoes=dress_shoes(),
                   hair=hair_side_part((40, 30, 25)), extras=[watch((30, 30, 30)), briefcase([[0, END]])]),
    "nate": dressed("Nate", "b", 0.85, top=longsleeve((40, 170, 170), graphic=logo_circle((250, 220, 60), (250, 120, 40))), bottom=jeans((50, 70, 120)),
                    shoes=sneakers((230, 50, 50)), hair=hair_spiky((120, 70, 30), tips=(240, 200, 90)), extras=[watch((240, 80, 60))]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


HX, HZ = HOOK
NX, NZ = NATE_CAGE
SX_, SZ_ = STOMP
TRACKS = {
    "zoe": [K(0, (HX - 4.2, SW, HZ), -90, "walk", "happy", cut=True), K(T_STEP - 0.05, (HX - 0.2, SW, HZ), -90, "walk", "happy"),
            K(T_STEP, (HX, SW, HZ), -90, "idle", "gasp"), K(T_STEP + 0.25, (HX, SW, HZ), 180, "shockedPose", "shocked"), park(T_TELE + 0.1),
            K(T_YOU, (PARK, 0.05, 0.0), 180, "shockedPose", "dizzy", cut=True), K(T_PARK, (PARK, 0.05, 0.0), 180, "laugh", "laugh"), park(T_TWO)],
    "jay": [park(0), K(T_TWO, (TWO[0], SW, TWO[1]), 180, "idle", "nervous", cut=True), K(T_JAYZAP - 0.25, (TWO[0], SW, TWO[1]), 180, "shockedPose", "shocked"),
            park(T_JAYZAP + 0.1), K(T_MALL, (MALL, 0.08, 0.0), 180, "shockedPose", "amazed", cut=True), K(T_MALL + 0.35, (MALL, 0.08, 0.0), 180, "waveHigh", "starstruck"),
            park(T_SO)],
    "biz": [park(0), K(T_EVERY, (WALK_X + 12.0, SW, -2.3), 90, "walk", "nervous", cut=True), K(T_UNTIL, (WALK_X + 5.6, SW, -2.3), 90, "walk", "nervous"),
            park(T_UNTIL + 0.001)],
    "grandma": [park(0), K(T_EVERY, (WALK_X + 9.0, SW, 2.3), 90, "walk", "worried", cut=True), K(T_UNTIL, (WALK_X + 4.0, SW, 2.3), 90, "walk", "worried"),
                park(T_UNTIL + 0.001)],
    "nate": [park(0), K(T_UNTIL, (NATE0[0], SW, NATE0[1]), 180, "handsHips", "mischievous", cut=True), K(T_NATE2, (NATE0[0], SW, NATE0[1]), 180, "proud", "evil"),
             K(T_JUMP, (NATE0[0], SW, NATE0[1]), 180, "proud", "grin"), K(T_JUMP + 0.26, (60.2, 3.4, 5.2), 180, "waveHigh", "laugh"),
             K(T_BIGGEST - 0.02, (LAND[0], 0.18, LAND[1]), 180, "waveHigh", "laugh"), K(T_BIGGEST, (LAND[0], 0.18, LAND[1]), 180, "handsHips", "cool"),
             K(T_ZAP1 - 0.25, (LAND[0], 0.18, LAND[1]), 180, "shockedPose", "shocked"), park(T_ZAP1 + 0.12),
             K(T_DESERT, (DESERT, 0.0, 0.0), 180, "shockedPose", "dizzy", cut=True), K(T_DES, (DESERT, 0.0, 0.0), 180, "tired", "tired"),
             K(T_ZAP2 - 0.2, (DESERT, 0.0, 0.0), 180, "shockedPose", "shocked"), park(T_ZAP2 + 0.12),
             K(T_WHALE, (OCEAN, WHALE_TOP, 0.0), 235, "stumble", "scared", cut=True), K(T_WHALE_W, (OCEAN, WHALE_TOP, 0.0), 235, "shockedPose", "shocked"),
             park(T_ZAP3 + 0.12),
             K(T_CAGE, (NX, CAGE_Y, NZ), 180, "shockedPose", "shocked", cut=True), K(T_CAGE + 0.45, (NX, CAGE_Y, NZ), 215, "shockedPose", "scared"),
             K(T_NEEDED, (NX, CAGE_Y, NZ), 180, "idle", "worried"), K(T_NEEDED + 0.7, (NX, CAGE_Y, NZ), 150, "idle", "nervous"),
             K(T_CRACK2 + 0.3, (NX, CAGE_Y, NZ), 205, "idle", "worried"), K(T_FOUND - 0.1, (NX, CAGE_Y, NZ), 180, "idle", "worried"),
             K(T_FOUND, (NX, CAGE_Y, NZ), 180, "pointLeft", "gasp"), K(T_RIGHT, (NX, CAGE_Y, NZ), 180, "pointLeft", "worried"),
             K(T_HE, (NX, CAGE_Y, NZ), -100, "walk", "determined"), K(T_HE + 0.34, (SX_, CAGE_Y, SZ_), -100, "walk", "determined"),
             K(T_HE + 0.35, (SX_, CAGE_Y, SZ_), -130, "handsHips", "angry"), K(T_STOMPHIT - 0.14, (SX_, CAGE_Y + 1.1, SZ_), -130, "raiseRight", "yelling"),
             K(T_STOMPHIT, (SX_, CAGE_Y, SZ_), -130, "proud", "determined"), K(T_ZAP4 - 0.12, (SX_, CAGE_Y, SZ_), -130, "shockedPose", "shocked"),
             park(T_ZAP4 + 0.12),
             K(T_HOME, (HOME[0], SW, HOME[1]), 180, "shockedPose", "relieved", cut=True), K(T_HOME + 0.3, (HOME[0], SW, HOME[1]), 180, "proud", "relieved"),
             K(T_AND, (HOME[0], SW, HOME[1]), 180, "proud", "happy"), K(T_AND + 0.3, (HOME[0], SW, HOME[1]), 225, "shockedPose", "shocked"),
             K(T_LION, (HOME[0], SW, HOME[1]), 225, "idle", "awkward")],
}

LIGHTS2 = dict(LIGHTS)
LIGHTS2["far"] = dict(LIGHTS["day"], fogStart=170, fogEnd=480)
LIGHTS2["desert"] = dict(LIGHTS["day"], fogStart=120, fogEnd=460, fog=[245, 225, 190], skyBottom=[250, 225, 185], tint=[255, 244, 225], sunPower=3.0)
LIGHTS2["ocean"] = dict(LIGHTS["day"], fogStart=150, fogEnd=470, fog=[190, 220, 250], skyBottom=[190, 225, 255])


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", keys=None, light="far"):
    return S(t0, t1, frm, to, fov, "out", shake, light=light, kick=kick, note=note, keys=keys)


Z, LX = ZOO, LION[0]
SHOTS = [
    S2(0.0, T_STEP, ((HX - 2.2, 3.4, 11.5), (HX - 2.0, 2.0, 0.0)), ((HX - 1.8, 3.4, 11.0), (HX - 1.7, 2.0, 0.0)), (60, 58), kick=[0.95, 0.5],
       note="Hook: Zoe walks along the sidewalk toward a glowing crack"),
    S2(T_STEP, T_ONE, ((HX, 2.6, 7.0), (HX, 1.7, 0.0)), ((HX, 2.6, 6.4), (HX, 1.7, 0.0)), (50, 48), kick=[T_TELE, 1.0], shake=0.01,
       note="she steps on it... ZAP, teleported"),
    S2(T_ONE, T_YOU, ((HX + 0.4, 4.6, 3.8), (HX, 0.0, 0.0)), ((HX + 0.3, 4.3, 3.4), (HX, 0.0, 0.0)), (50, 48), kick=[T_ONE + 0.25, 0.7],
       note="One little crack? (the empty glowing crack)"),
    S2(T_YOU, T_TWO, ((PARK + 1.0, 3.4, 11.0), (PARK, 2.4, 0.0)), ((PARK + 1.0, 3.3, 10.4), (PARK, 2.4, 0.0)), (60, 58), kick=[T_PARK, 0.7],
       note="You end up at the PARK (Zoe pops in, dizzy)"),
    S2(T_TWO, T_MALL, ((TWO[0], 2.4, 9.4), (TWO[0], 1.9, 0.0)), ((TWO[0], 2.4, 8.8), (TWO[0], 1.9, 0.0)), (56, 54), kick=[T_TWO + 0.15, 0.7], shake=0.01,
       note="Two cracks? (Jay with a foot on each crack) ZAP"),
    S2(T_MALL, T_SO, ((MALL, 2.6, 10.5), (MALL, 6.0, -10.0)), ((MALL, 2.6, 10.0), (MALL, 6.0, -10.0)), (62, 60), kick=[T_MALL + 0.1, 0.7],
       note="The MALL"),
    S2(T_SO, T_NEVER, ((RULE[0], 5.2, 11.6), (RULE[0], 5.0, RULE[1])), ((RULE[0], 5.2, 10.8), (RULE[0], 5.0, RULE[1])), (56, 54), kick=[w(27), 0.6],
       note="So the rule is: NEVER STEP ON A CRACK!"),
    S2(T_NEVER, T_EVERY, ((RULE[0] + 0.3, 1.7, 9.6), (RULE[0], 3.2, RULE[1])), ((RULE[0] + 0.3, 1.7, 9.0), (RULE[0], 3.2, RULE[1])), (62, 60), kick=[T_NEVER, 0.8],
       note="never step on a crack (glowing crack under the sign)"),
    S2(T_EVERY, T_UNTIL, ((WALK_X - 6.5, 3.0, 0.3), (WALK_X + 6.0, 2.2, 0.0)), ((WALK_X - 6.2, 3.0, 0.3), (WALK_X + 6.0, 2.2, 0.0)), (56, 56),
       note="Everybody followed it: people walk carefully around the cracks"),
    S2(T_UNTIL, T_NATE2, ((NATE0[0], 3.6, 8.8), (NATE0[0], 3.0, NATE0[1])), ((NATE0[0], 3.6, 8.2), (NATE0[0], 3.0, NATE0[1])), (46, 44), kick=[T_NATE, 0.8],
       note="...until NATE (grin by the biggest crack)"),
    S2(T_NATE2, T_BIGGEST, ((60.2, 6.4, 27.0), (60.2, 1.6, 5.0)), ((60.2, 6.2, 26.0), (60.2, 1.6, 5.0)), (54, 54), kick=[T_JUMP, 0.6],
       note="Nate JUMPED on the biggest crack in town"),
    S2(T_BIGGEST, T_ZAP1, ((LAND[0], 3.4, 16.4), (LAND[0], 2.0, LAND[1])), ((LAND[0], 3.4, 15.8), (LAND[0], 2.0, LAND[1])), (50, 48), kick=[T_BIGGEST, 0.8],
       note="lands on it, the crack glows"),
    S2(T_ZAP1, T_DESERT, ((LAND[0], 4.0, 18.0), (LAND[0], 3.6, LAND[1])), ((LAND[0], 4.2, 19.0), (LAND[0], 3.8, LAND[1])), (60, 62), kick=[T_ZAP1, 1.0], shake=0.03,
       note="ZAP!"),
    S2(T_DESERT, T_WHALE, ((DESERT + 1.5, 3.4, 10.0), (DESERT, 2.6, 0.0)), ((DESERT + 1.5, 3.4, 9.4), (DESERT, 2.6, 0.0)), (54, 52), kick=[T_DES, 0.7],
       note="He landed in the DESERT (cracked ground) ... ZAP", light="desert"),
    S2(T_WHALE, T_ZAP3, ((OCEAN + 25.0, 9.0, 19.0), (OCEAN + 5.5, 2.8, 1.0)), ((OCEAN + 24.2, 8.8, 18.4), (OCEAN + 5.5, 2.8, 1.0)), (60, 58), kick=[T_WHALE_W, 0.8],
       note="On top of a WHALE (spout)", light="ocean"),
    S2(T_ZAP3, T_CAGE, ((OCEAN + 9.0, 6.2, 9.0), (OCEAN + 0.5, 5.6, 0.0)), ((OCEAN + 9.4, 6.4, 9.4), (OCEAN + 0.5, 5.8, 0.0)), (58, 60), kick=[T_ZAP3, 1.0], shake=0.03,
       note="ZAP!", light="ocean"),
    S2(T_CAGE, T_HUNGRY, ((Z + 0.5, 6.0, 26.0), (Z + 0.5, 3.6, -1.0)), ((Z + 0.5, 6.0, 25.0), (Z + 0.5, 3.6, -1.0)), (62, 60), kick=[w(62), 0.7],
       note="Inside a LION'S cage (through the bars)"),
    S2(T_HUNGRY, T_NEEDED, ((Z - 5.0, 5.6, -4.6), (Z + 1.0, 5.9, -2.0)), ((Z - 4.4, 5.6, -4.4), (Z + 1.0, 5.9, -2.0)), (48, 46), kick=[T_HUNGRY_W, 0.8],
       note="The lion looked HUNGRY (licks its lips)"),
    S2(T_NEEDED, T_CRACK2, ((NX - 0.4, 3.4, 8.6), (NX, 2.8, NZ)), ((NX - 0.4, 3.4, 8.0), (NX, 2.8, NZ)), (48, 46), kick=[T_NEEDED + 0.3, 0.5],
       note="Nate needed one more crack"),
    S2(T_CRACK2, T_FOUND, ((Z - 3.0, 10.0, 10.0), (Z - 1.6, 0.3, -0.5)), ((Z - 3.0, 10.4, 10.4), (Z - 1.6, 0.3, -0.5)), (60, 60), kick=[T_CRACK2, 0.6],
       note="to get home (looking around the cage floor)"),
    S2(T_FOUND, T_RIGHT, ((Z - 3.0, 3.4, 9.2), (Z - 2.6, 2.6, 0.8)), ((Z - 3.0, 3.4, 8.7), (Z - 2.6, 2.6, 0.8)), (56, 54), kick=[T_FOUND + 0.1, 0.7],
       note="He found one... (points)"),
    S2(T_RIGHT, T_HE, ((Z - 0.2, 1.5, 4.8), (Z + 3.4, 1.9, -0.9)), ((Z + 0.0, 1.5, 4.4), (Z + 3.4, 1.9, -0.9)), (60, 58), kick=[w(83), 0.8],
       note="right under the lion's PAW"),
    S2(T_HE, T_ZAP4, ((Z - 1.5, 4.0, 10.2), (Z - 1.0, 2.6, 0.0)), ((Z - 1.5, 4.0, 9.8), (Z - 1.0, 2.6, 0.0)), (62, 62), kick=[T_STOMPHIT, 1.0], shake=0.01,
       note="He STOMPED on it"),
    S2(T_ZAP4, T_HOME, ((Z - 0.8, 5.0, 10.0), (Z - 0.4, 4.4, -0.5)), ((Z - 0.8, 5.2, 10.5), (Z - 0.4, 4.6, -0.5)), (64, 66), kick=[T_ZAP4, 1.0], shake=0.035,
       note="ZAP! (Nate AND the lion)"),
    S2(T_HOME, T_AND, ((HOME[0], 3.4, 9.0), (HOME[0], 2.9, HOME[1])), ((HOME[0], 3.4, 8.4), (HOME[0], 2.9, HOME[1])), (46, 44), kick=[T_HOME + 0.1, 0.7],
       note="Nate was HOME (relieved)"),
    S2(T_AND, D, ((3.3, 4.6, 19.0), (3.3, 3.2, 0.0)), ((3.3, 4.8, 20.5), (3.3, 3.2, 0.0)), (58, 58), kick=[T_LION, 0.9],
       note="And so was the LION (sitting next to him, licking its lips)"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
ZAPT = [T_TELE, T_JAYZAP, T_ZAP1, T_ZAP2, T_ZAP3, T_ZAP4]
ARRIVE = [T_YOU, T_MALL, T_DESERT, T_WHALE, T_CAGE, T_HOME]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in ZAPT + ARRIVE)],
    "ding": ZAPT,
    "pop": ARRIVE,
    "hit": [T_BIGGEST, T_STOMPHIT],
    "boom": [T_ZAP4],
    "rise": [[T_BIGGEST + 0.4, T_ZAP1], [T_STOMPHIT, T_ZAP4]],
    "rumble": [[T_HUNGRY, T_HUNGRY + 1.1]],
}
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=[])
