import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARK = (600, 600)
X, H, Y = DINNER, HALL, STAGE_Y

T_DAD, T_JOKE, T_DRIZ, T_SO, T_EVERY, T_UNTIL, T_GUS = w(15), w(19), w(22), w(23), w(32), w(35), w(36)
T_AT, T_GUS2, T_GRAB, T_WHY, T_COW, T_BEC, T_BOOM, T_THUNDER = w(37), w(41), w(42), w(47), w(50), w(54), w(55), w(56)
T_THE, T_SOAKED, T_STREETS, T_RIVERS, T_PEOPLE, T_BOATS = w(57), w(61), w(62), w(66), w(67), w(70)
T_ONLY, T_LAUGH, T_BUT, T_THEN, T_DUCK, T_SLIP, T_AND, T_LANDED, T_HEAD = w(73), w(82), w(83), w(87), w(89), w(90), w(91), w(92), w(97)
T_WHOLE, T_LAUGHED, T_SUNW, T_SUN, T_THEN2, T_WANT, T_ANOTHER, T_EVERYB, T_RAN = w(98), w(101), w(104), w(105), w(108), w(111), w(114), w(116), w(117)
T_DUCKON = T_LANDED + 0.35


def showing(parts, win):
    return [dict(p, show=win) for p in parts]


def head_duck(win):
    """the same duck as the map's, sitting on the top hat (head local, top-hat top y 1.65); mayor faces +Z so head-local -X is world +X"""
    Wt, O, K_ = (250, 250, 250), (250, 150, 30), (20, 20, 25)
    y, d = 1.65, -1
    out = [P("Head", "Block", [1.4, 0.75, 0.95], [0, y + 0.5, 0], Wt), P("Head", "Block", [0.35, 0.35, 0.6], [-0.75 * d, y + 0.75, 0], Wt, [0, 0, -25 * d]),
           P("Head", "Block", [0.18, 0.5, 0.3], [0.45 * d, y + 1.05, 0], Wt), P("Head", "Ball", [0.65, 0.65, 0.65], [0.55 * d, y + 1.4, 0], Wt),
           P("Head", "Block", [0.38, 0.14, 0.3], [0.98 * d, y + 1.34, 0], O)]
    for s in (-1, 1):
        out.append(P("Head", "Ball", [0.13, 0.13, 0.13], [0.75 * d, y + 1.52, s * 0.22], K_))
        out.append(P("Head", "Block", [0.35, 0.1, 0.22], [0, y + 0.06, s * 0.22], O))
    return showing(out, win)


CAST = {
    "walter": dressed("Walter", "c", top=longsleeve((205, 170, 60), graphic=logo_stripes((140, 95, 40))), bottom=slacks((95, 75, 55)),
                      shoes=dress_shoes((70, 45, 30)), hair=hair_side_part((70, 50, 35)), extras=[glasses((60, 40, 30))]),
    "dad": dressed("Dad", "b", top=longsleeve((130, 40, 55), cuffs=(250, 250, 250)), bottom=jeans((50, 60, 90)), shoes=sneakers((60, 60, 65)),
                   hair=buzz((45, 32, 25)), extras=[beard((45, 32, 25))]),
    "mia": dressed("Mia", "e", 0.8, top=tshirt((250, 210, 60), graphic=logo_heart((240, 80, 120))), bottom=shorts((80, 120, 200)),
                   shoes=sneakers((255, 140, 180)), hair=pigtails((90, 55, 30))),
    "sam": dressed("Sam", "a", 0.8, top=hoodie((60, 130, 230), graphic=logo_number((250, 250, 250), (60, 130, 230))), bottom=track_pants((40, 40, 45)),
                   shoes=sneakers((250, 250, 250), accent=(60, 130, 230)), hair=cap_hat((230, 60, 60), backwards=True)),
    "guard": dressed("Crossing guard", "d", top=jacket((250, 130, 30), inner=(250, 240, 90)), bottom=slacks((40, 40, 48)), shoes=boots((30, 30, 30)),
                     hair=cap_hat((250, 250, 250), brim=(250, 130, 30)), extras=[badge()]),
    "benny": dressed("Benny", "e", top=buttoned((150, 60, 190), collar=(250, 250, 250), tie=(250, 200, 60)), bottom=slacks((45, 30, 65)),
                     shoes=dress_shoes(), hair=afro((35, 28, 22)), extras=[mustache((35, 28, 22))]),
    "gus": dressed("Gus", "a", 0.85, top=tshirt((140, 210, 60), graphic=logo_circle((250, 250, 250), (240, 120, 40))), bottom=shorts((60, 60, 70)),
                   shoes=sneakers((240, 120, 40)), hair=curly((230, 120, 40)), extras=[glasses((30, 30, 35), round_=True)]),
    "hank": dressed("Grandpa", "c", top=buttoned((185, 125, 80), collar=(250, 250, 250)), bottom=slacks((95, 95, 105)), shoes=dress_shoes((60, 40, 30)),
                    hair=bald_ring((230, 230, 235)), extras=[beard((230, 230, 235)), watch((200, 170, 60))]),
    "rosa": dressed("Rosa", "d", top=jacket((40, 170, 170), inner=(250, 250, 250)), bottom=jeans((40, 50, 80)), shoes=sneakers((250, 250, 250)),
                    hair=ponytail((30, 25, 20)), extras=[necklace()]),
    "coach": dressed("Coach", "b", top=hoodie((220, 50, 50), graphic=logo_stripes((250, 250, 250))), bottom=track_pants((30, 30, 35)),
                     shoes=sneakers((250, 250, 250)), hair=cap_hat((30, 30, 35), logo=(250, 250, 250)), extras=[sunglasses()]),
    "teacher": dressed("Teacher", "e", top=dress_top((90, 160, 90), belt=(250, 250, 250)), bottom=shorts((90, 160, 90), skin_legs=False),
                       shoes=dress_shoes((60, 40, 30)), hair=bun((60, 40, 30)), extras=[glasses()]),
    "mayor": dressed("Mayor", "a", top=buttoned((30, 30, 35), collar=(250, 250, 250), tie=(200, 30, 40)), bottom=slacks((30, 30, 35)), shoes=dress_shoes(),
                     hair=top_hat(), extras=[mustache((150, 150, 155)), badge(), head_duck([[T_DUCKON, END]])]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


# ---- places
WALK0, WALK1 = (-96.0, 0.6), (-84.0, 0.6)
GUS_MIC = (-1.2, Y, -22.6)
GUS_SIDE = (7.5, Y, -26.0)
BENNY_MIC = (-1.2, Y, -22.6)
SEATS = {"hank": (-3.4, BENCH_TOP, -12.0), "rosa": (3.4, BENCH_TOP, -12.0), "coach": (-3.4, BENCH_TOP, -7.0), "teacher": (3.4, BENCH_TOP, -7.0)}
LAWN_Z = -15.6
LAWN = {"hank": -9.2, "rosa": -4.6, "coach": 0.0, "teacher": 4.6, "walter": 9.2}
STREET = {"rosa": (H - 2.3, 6.0), "coach": (H + 2.3, 6.0), "hank": (H, 10.2)}
BA0, BB0, BDX = (60.0, 4.4), (47.0, 8.6), 13.0
MAYOR = (H, 9.2, -4.6)


def boat_rider(x0, z, dx, t0=T_PEOPLE, face="determined"):
    return [K(t0, (x0, 2.0, z), -90, "sit", face, cut=True), K(T_THEN, (x0 + BDX, 2.0, z), -90, "sit", face), park(T_THEN + 0.001)]


TRACKS = {
    "walter": [K(0, (WALK0[0], 0.07, WALK0[1]), -90, "walk", "sad", cut=True), K(T_DAD - 0.02, (WALK1[0], 0.07, WALK1[1]), -90, "walk", "sad"), park(T_DAD),
               K(T_THE, (H - 14.0, 0.07, 0.0), 180, "lookUp", "shocked", cut=True), K(T_STREETS, (H - 14.0, 0.07, 0.0), 180, "shockedPose", "scared"),
               park(T_PEOPLE),
               K(T_THEN2, (LAWN["walter"], 0.08, LAWN_Z), 0, "idle", "smile", cut=True), K(T_EVERYB, (LAWN["walter"], 0.08, LAWN_Z), 0, "idle", "awkward"),
               K(T_EVERYB + 0.25, (LAWN["walter"], 0.08, LAWN_Z), 90, "idle", "scared"),
               K(T_EVERYB + 0.3, (LAWN["walter"] - 0.2, 0.08, LAWN_Z), 90, "walk", "scared"), K(END, (LAWN["walter"] - 0.2 - 9.0 * (END - T_EVERYB - 0.3), 0.08, LAWN_Z), 90, "walk", "scared")],
    "dad": [park(0), K(T_DAD, (X, 2.0, -4.9), 180, "sit", "laugh", cut=True), K(T_JOKE, (X, 2.0, -4.9), 180, "sit", "smug"),
            K(T_DRIZ, (X, 2.0, -4.9), 180, "sit", "awkward"), park(T_SO)],
    "mia": [park(0), K(T_DAD, (X - 4.4, 2.0, -4.9), 190, "sit", "bored", cut=True), K(T_DRIZ, (X - 4.4, 2.0, -4.9), 190, "sit", "smirk"), park(T_SO),
            *boat_rider(BA0[0] - 1.9, BA0[1], BDX, face="determined")],
    "sam": [park(0), K(T_DAD, (X + 4.4, 2.0, -4.9), 170, "sit", "annoyed", cut=True), K(T_DRIZ, (X + 4.4, 2.0, -4.9), 170, "sit", "laugh"), park(T_SO),
            *boat_rider(BA0[0] + 1.7, BA0[1], BDX, face="happy")],
    "guard": [park(0), K(T_SO, (-54.8, 0.07, -1.6), 180, "pointLeft", "proud", cut=True), park(T_EVERY),
              K(T_THE, (H - 9.4, 0.07, 0.0), 200, "lookUp", "gasp", cut=True), K(T_STREETS, (H - 9.4, 0.07, 0.0), 200, "shockedPose", "shocked"), park(T_PEOPLE),
              *boat_rider(BB0[0] - 1.9, BB0[1], BDX, face="cool")],
    "benny": [park(0), K(T_EVERY, BENNY_MIC, 180, "speech", "laugh", cut=True), park(T_UNTIL)],
    "gus": [park(0), K(T_UNTIL, GUS_SIDE, 200, "handsHips", "mischievous", cut=True),
            K(T_GUS2 - 0.55, GUS_SIDE, 200, "handsHips", "mischievous"),
            K(T_GUS2 - 0.5, (GUS_SIDE[0] - 0.2, Y, GUS_SIDE[2] + 0.1), 112, "walk", "grin"),
            K(T_GRAB - 0.02, (GUS_MIC[0] + 0.1, Y, GUS_MIC[2] - 0.05), 112, "walk", "grin"),
            K(T_GRAB, GUS_MIC, 180, "holdPaper", "grin"), K(T_WHY, GUS_MIC, 180, "holdPaper", "smug"),
            K(T_BEC, GUS_MIC, 180, "holdPaper", "cheeky"), K(T_BOOM, GUS_MIC, 180, "shockedPose", "shocked"), K(T_THUNDER, GUS_MIC, 180, "shockedPose", "scared"),
            park(T_THE),
            K(T_THEN2, GUS_MIC, 180, "holdPaper", "grin", cut=True), K(T_WANT, GUS_MIC, 180, "holdPaper", "mischievous"),
            K(T_EVERYB, GUS_MIC, 180, "holdPaper", "awkward")],
    "mayor": [park(0), K(T_ONLY, MAYOR, 180, "speech", "yelling", cut=True), K(T_BUT, MAYOR, 180, "handsHips", "annoyed"),
              K(T_THEN, MAYOR, 180, "handsHips", "annoyed"), K(T_DUCKON, MAYOR, 180, "shockedPose", "shocked"),
              K(T_WHOLE, MAYOR, 180, "idle", "awkward"), K(T_SUN, MAYOR, 180, "idle", "smile"), park(T_THEN2)],
}
# bench audience -> street townspeople -> lawn (final)
for cid, face_bored in (("hank", "bored"), ("rosa", "annoyed"), ("coach", "skeptical"), ("teacher", "bored")):
    sx, sy, sz = SEATS[cid]
    tr = [park(0), K(T_EVERY, (sx, sy, sz), 0, "laugh", "laugh", cut=True), K(T_UNTIL, (sx, sy, sz), 0, "sit", "smile"),
          K(T_BEC, (sx, sy, sz), 0, "sit", face_bored), K(T_BOOM, (sx, sy, sz), 0, "sitShock", "scared")]
    if cid in STREET:
        px, pz = STREET[cid]
        tr += [park(T_THE), K(T_ONLY, (px, 0.09, pz), 0, "lookUp", "annoyed", cut=True), K(T_BUT, (px, 0.09, pz), 0, "handsHips", "annoyed"),
               K(T_WHOLE, (px, 0.09, pz), 0, "laugh", "laugh"), K(T_SUN, (px, 0.09, pz), 0, "waveHigh", "happy"), park(T_THEN2)]
    else:
        tr += [park(T_THE)]
    lx = LAWN[cid]
    tr += [K(T_THEN2, (lx, 0.08, LAWN_Z), 0, "idle", "smile"), K(T_EVERYB, (lx, 0.08, LAWN_Z), 0, "idle", "scared"),
           K(T_EVERYB + 0.25, (lx, 0.08, LAWN_Z), 90, "idle", "scared"),
           K(T_EVERYB + 0.3, (lx - 0.2, 0.08, LAWN_Z), 90, "walk", "scared"), K(END, (lx - 0.2 - 9.0 * (END - T_EVERYB - 0.3), 0.08, LAWN_Z), 90, "walk", "scared")]
    for k in tr:
        if k["t"] == T_THEN2 and k.get("p") != list(PARK):
            k["cut"] = True
    TRACKS[cid] = tr

STORM = {"clock": 13.0, "sun": [175, 180, 195], "sunPower": 1.3, "ambient": [168, 172, 188], "outdoor": [120, 124, 138],
         "skyTop": [68, 72, 88], "skyBottom": [135, 140, 155], "fog": [120, 126, 142], "fogStart": 70, "fogEnd": 420,
         "sunDir": [-0.3, 0.9, 0.3], "tint": [220, 226, 240], "saturation": -0.12, "contrast": 0.1, "bright": 0.03}
LIGHTS2 = dict(LIGHTS, storm=STORM)


def S2(t0, t1, frm, to, fov, shake=0.006, light="day", kick=None, note="", keys=None):
    return S(t0, t1, frm, to, fov, "out", shake, light=light, kick=kick, note=note, keys=keys)


SHOTS = [
    S2(0.0, T_DAD, None, None, (60, 60), kick=[w(11), 0.7], keys=[CK(0.0, (-94.6, 5.8, 15.0), (-95.0, 5.8, 0.6), 58), CK(T_DAD, (-86.0, 5.6, 16.0), (-85.4, 5.6, 0.6), 58)],
       note="Hook: Walter walks down the street under his own little RAIN CLOUD"),
    S2(T_DAD, T_DRIZ, ((X, 8.0, 13.0), (X, 4.6, -3.0)), ((X, 7.9, 12.2), (X, 4.6, -3.0)), (62, 60), kick=[w(18), 0.6],
       note="Dad tells a bad joke at dinner; the kids are not impressed"),
    S2(T_DRIZ, T_SO, ((X, 6.2, 4.6), (X, 5.6, -4.9)), ((X, 6.2, 3.8), (X, 5.7, -4.9)), (58, 56), kick=[T_DRIZ, 0.8],
       note="DRIZZLE: a little cloud pops over Dad"),
    S2(T_SO, T_EVERY, ((-51.4, 5.0, 14.6), (-51.4, 4.4, -2.6)), ((-51.4, 5.0, 13.8), (-51.4, 4.4, -2.6)), (62, 60), kick=[w(30), 0.7],
       note="The rule: ONLY GOOD JOKES! (crossing guard points at the sign)"),
    S2(T_EVERY, T_UNTIL, ((2.8, 7.2, -26.0), (0.0, 3.4, -9.5)), ((2.6, 7.0, -25.4), (0.0, 3.4, -9.5)), (62, 60),
       note="Everybody followed it: the audience laughs at Benny's good jokes"),
    S2(T_UNTIL, T_AT, ((7.0, 6.0, -17.0), (7.4, 5.4, -26.0)), ((7.1, 5.9, -18.0), (7.4, 5.4, -26.0)), (50, 48), kick=[T_GUS, 0.8],
       note="...until GUS (grinning side-stage)"),
    S2(T_AT, T_WHY, ((1.4, 6.8, -4.0), (1.4, 5.6, -24.0)), ((0.8, 6.6, -5.5), (0.2, 5.6, -24.0)), (60, 58), kick=[w(44), 0.7],
       note="At the TALENT SHOW Gus grabs the mic"),
    S2(T_WHY, T_BEC, ((0.6, 6.6, -15.4), (-1.2, 5.5, -22.6)), ((0.4, 6.6, -16.2), (-1.2, 5.5, -22.6)), (48, 46), kick=[T_COW, 0.6],
       note="Why did the COW cross the road?"),
    S2(T_BEC, T_BOOM, ((0.4, 13.0, -24.2), (0.0, 3.0, -9.5)), ((0.4, 12.8, -23.8), (0.0, 3.0, -9.5)), (62, 60),
       note="...Because. (silent, unimpressed audience)"),
    S2(T_BOOM, T_THUNDER, ((0.4, 6.0, -5.0), (-1.0, 8.6, -24.0)), ((0.4, 6.0, -6.5), (-1.0, 8.8, -24.0)), (62, 60), shake=0.03, light="storm", kick=[T_BOOM, 1.0],
       note="BOOM! a giant storm cloud over Gus"),
    S2(T_THUNDER, T_THE, ((0.0, 3.0, -15.0), (2.0, 26.0, -38.0)), ((0.0, 3.2, -15.5), (2.0, 27.0, -38.0)), (66, 64), shake=0.03, light="storm", kick=[T_THUNDER, 1.0],
       note="THUNDER! lightning behind the stage"),
    S2(T_THE, T_STREETS, ((H - 11.7, 5.6, 16.5), (H - 11.7, 5.0, 0.0)), ((H - 11.7, 5.6, 15.2), (H - 11.7, 5.0, 0.0)), (60, 58), shake=0.01, light="storm",
       kick=[T_SOAKED, 0.8], note="The whole town got SOAKED"),
    S2(T_STREETS, T_PEOPLE, ((H - 22.0, 10.0, 24.0), (H - 4.0, 1.5, -2.0)), ((H - 21.0, 9.0, 22.0), (H - 4.0, 1.5, -2.0)), (62, 60), shake=0.01, light="storm",
       kick=[T_RIVERS, 0.8], note="The streets turned into RIVERS (water rising)"),
    S2(T_PEOPLE, T_ONLY, None, None, (60, 58), shake=0.008, light="storm", kick=[T_BOATS, 0.7],
       keys=[CK(T_PEOPLE, (61.5, 6.0, 18.5), (60.2, 4.0, 2.0), 58), CK(T_ONLY, (65.9, 6.0, 18.5), (64.6, 4.2, 2.0), 56)],
       note="People rowing BOATS to SCHOOL"),
    S2(T_ONLY, T_BUT, ((H, 11.6, 7.5), (H, 12.6, -4.6)), ((H, 11.6, 6.5), (H, 12.6, -4.6)), (56, 54), shake=0.008, light="storm", kick=[T_LAUGH, 0.8],
       note="The mayor: the only thing that stops the rain is a LAUGH"),
    S2(T_BUT, T_THEN, ((H, 5.4, -3.6), (H, 4.8, 8.0)), ((H, 5.4, -3.2), (H, 4.8, 8.0)), (62, 60), shake=0.008, light="storm",
       note="But nobody was laughing (grumpy, soaked townspeople)"),
    S2(T_THEN, T_AND, ((H - 1.6, 17.2, 4.0), (H - 1.8, 17.8, -6.2)), ((H - 1.4, 17.2, 3.4), (H - 1.5, 17.8, -6.2)), (46, 44), shake=0.008, light="storm",
       kick=[T_SLIP, 0.8], note="Then a duck SLIPPED (off the roof edge)"),
    S2(T_AND, T_WHOLE, ((H, 12.6, 5.5), (H, 14.2, -4.6)), ((H, 12.6, 4.6), (H, 14.2, -4.6)), (52, 50), shake=0.008, light="storm", kick=[T_HEAD, 0.9],
       note="...and landed right on the mayor's HEAD"),
    S2(T_WHOLE, T_SUNW, ((H, 5.4, -3.6), (H, 5.0, 8.0)), ((H, 5.5, -3.2), (H, 5.0, 8.0)), (62, 60), shake=0.01, light="storm", kick=[T_LAUGHED, 0.8],
       note="The whole town LAUGHED"),
    S2(T_SUNW, T_THEN2, ((H, 9.0, 26.0), (H + 8.0, 36.0, -60.0)), ((H, 9.2, 24.5), (H + 8.0, 37.0, -60.0)), (64, 62), light="day", kick=[T_SUN, 0.9],
       note="...the SUN came out (clouds lift, rainbow)"),
    S2(T_THEN2, T_EVERYB, ((0.6, 6.6, -15.4), (-1.2, 5.5, -22.6)), ((0.4, 6.6, -16.4), (-1.2, 5.5, -22.6)), (48, 46), kick=[T_ANOTHER, 0.7],
       note="Then Gus said: want to hear ANOTHER one?"),
    S2(T_EVERYB, D, ((-24.0, 6.4, -8.4), (0.0, 4.4, -19.0)), ((-24.4, 6.4, -8.0), (0.0, 4.4, -19.0)), (60, 58), kick=[T_RAN, 0.8],
       note="Everybody RAN (Gus alone at the mic)"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": [c for c in cuts if c not in (T_BOOM, T_THUNDER)],
    "pop": [T_DRIZ, T_GRAB, T_DUCKON - 0.35, T_SUN],
    "hit": [T_DUCKON],
    "boom": [T_BOOM, T_THUNDER],
    "rumble": [[T_BOOM, T_SUNW]],
    "ding": [T_SUN + 0.1],
}
QA_OK = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=QA_OK)
