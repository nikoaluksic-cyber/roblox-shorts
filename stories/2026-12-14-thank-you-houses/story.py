import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = lambda i: st.W[i][1]   # exact word index (st.at matches substrings)
PARK = (600, 600)

# ------------------------------------------------------------------ cast
BAGS = [[15.32, 16.43]]
WRENCH = [[17.85, 19.51]]
PIE = [[0.0, 2.83]]
CAST = {
    "leo": dressed("Leo", "a", 0.82, top=hoodie((60, 170, 90), strings=(250, 250, 250), graphic=logo_circle((250, 250, 250), (60, 170, 90))),
                   bottom=jeans((50, 70, 120)), shoes=sneakers((250, 250, 250), accent=(230, 70, 60)),
                   hair=hair_side_part((110, 65, 35)), extras=[[
        P("Right Arm", "Block", [0.9, 1.1, 0.7], [0, -1.55, -0.1], (190, 150, 100), show=BAGS),
        P("Left Arm", "Block", [0.9, 1.1, 0.7], [0, -1.55, -0.1], (190, 150, 100), show=BAGS),
        P("Right Arm", "Ball", [0.5, 0.5, 0.5], [0.1, -0.95, -0.15], (230, 60, 60), show=BAGS),     # apple on top
        P("Right Arm", "Block", [0.22, 0.22, 1.5], [0, -1.05, -0.6], (170, 170, 180), mat="Metal", show=WRENCH)]]),
    "grandma": dressed("Grandma Rose", "b", 0.95, top=longsleeve((150, 90, 170), graphic=logo_heart((240, 200, 230))),
                       bottom=slacks((90, 90, 110)), shoes=dress_shoes((90, 60, 50)), hair=bun((235, 235, 240)),
                       extras=[glasses((60, 40, 30)), necklace((250, 250, 250)), scarf((240, 200, 120))]),
    "mailman": dressed("Mailman", "d", top=buttoned((70, 110, 190), buttons=(230, 200, 80), collar=(70, 110, 190), short=True),
                       bottom=shorts((40, 60, 110)), shoes=boots((40, 30, 25)), hair=cap_hat((40, 70, 150), (30, 50, 110), logo=(230, 200, 80)),
                       extras=[badge(), [P("Torso", "Block", [0.9, 1.0, 0.6], [1.2, -0.6, 0], (150, 100, 60)),
                                         P("Torso", "Block", [0.15, 2.2, 0.1], [0.2, 0.2, -0.52], (120, 80, 50), [0, 0, 40])]]),
    "mayor": person("Mayor", "b", (32, 32, 38), pants=(28, 28, 34), parts=[
        P("Head", "Cylinder", [1.2, 1.15, 1.15], [0, 1.05, 0], (20, 20, 22), [0, 0, 90]),
        P("Head", "Cylinder", [0.1, 1.7, 1.7], [0, 0.5, 0], (20, 20, 22), [0, 0, 90]),
        P("Head", "Cylinder", [0.18, 1.18, 1.18], [0, 0.62, 0], (170, 30, 30), [0, 0, 90]),
        P("Head", "Block", [0.7, 0.12, 0.08], [0, -0.24, -0.64], (70, 50, 40)),
        P("Torso", "Block", [0.7, 1.9, 0.06], [0, 0.0, -0.52], (245, 245, 245)),
        P("Torso", "Block", [0.22, 1.4, 0.06], [0, 0.1, -0.555], (190, 25, 30)),
        P("Torso", "Block", [2.1, 0.5, 0.4], [0, 0.65, -0.35], (200, 160, 40), [20, 0, 0], "Metal")]),
    "n1": dressed("Neighbour", "b", top=tshirt((236, 100, 160)), bottom=jeans((60, 60, 90)), shoes=sneakers((250, 250, 250)),
                  hair=long_hair((200, 140, 60)), extras=[apron((250, 250, 250)), [
        P("Right Arm", "Cylinder", [0.3, 1.4, 1.4], [-0.5, -1.15, 0.45], (200, 140, 70), [90, 0, 0], show=PIE),
        P("Right Arm", "Cylinder", [0.32, 1.1, 1.1], [-0.5, -1.15, 0.5], (170, 60, 70), [90, 0, 0], show=PIE)]]),
    "n2": dressed("Neighbour", "e", top=buttoned((80, 170, 140), short=True), bottom=slacks((70, 70, 80)), shoes=dress_shoes(),
                  hair=buzz((25, 20, 18)), extras=[glasses(), watch()]),
    "n3": dressed("Mrs. Lee", "c", 0.92, top=dress_top((220, 180, 90), belt=(150, 100, 50)), bottom=shorts((220, 180, 90)),
                  shoes=dress_shoes((150, 100, 50)), hair=bun((170, 170, 175)), extras=[necklace()]),
    "n4": dressed("Neighbour", "a", top=hoodie((255, 150, 40), strings=(40, 40, 50)), bottom=track_pants((40, 40, 50)),
                  shoes=sneakers((40, 40, 50), accent=(255, 150, 40)), hair=hair_spiky((25, 20, 18)), extras=[headphones()]),
    "n5": dressed("Neighbour", "d", top=jacket((140, 140, 150), inner=(200, 40, 40)), bottom=jeans((70, 70, 80)),
                  shoes=boots((60, 45, 35)), hair=cap_hat((240, 240, 240), (200, 40, 40)), extras=[beard((30, 25, 20))]),
    "n6": dressed("Neighbour", "c", top=tshirt((90, 200, 230), graphic=logo_stripes((250, 250, 250), 1)), bottom=shorts((230, 230, 230)),
                  shoes=sneakers((250, 250, 250), accent=(90, 200, 230)), hair=pigtails((30, 25, 20), tie=(250, 250, 250)),
                  extras=[sunglasses()]),
    "kid": dressed("Kid", "b", 0.7, top=tshirt((220, 50, 50), graphic=logo_star((250, 220, 60))), bottom=shorts((40, 40, 60)),
                   shoes=sneakers((250, 250, 250), accent=(220, 50, 50)), hair=cap_hat((30, 30, 30), backwards=True),
                   extras=[backpack((40, 120, 220))]),
    "cat": {"name": "Cat", "scale": 0.45, "skin": [235, 150, 60], "shirt": [235, 150, 60], "arms": [235, 150, 60], "pants": [215, 130, 50],
            "parts": [P("Head", "Block", [0.35, 0.45, 0.2], [-0.4, 0.75, 0.0], (235, 150, 60), [0, 0, 15]),
                      P("Head", "Block", [0.35, 0.45, 0.2], [0.4, 0.75, 0.0], (235, 150, 60), [0, 0, -15]),
                      P("Head", "Block", [0.18, 0.25, 0.1], [-0.4, 0.72, -0.08], (250, 190, 190)),
                      P("Head", "Block", [0.18, 0.25, 0.1], [0.4, 0.72, -0.08], (250, 190, 190)),
                      P("Torso", "Block", [1.3, 1.5, 0.06], [0, -0.1, -0.52], (250, 235, 215)),
                      P("Torso", "Block", [0.4, 0.4, 2.6], [0, -0.6, 1.6], (235, 150, 60), [-35, 0, 0])]},
}

# ------------------------------------------------------------------ crowd for "the whole street said THANK YOU"
T_ST = st.at("Then")            # 19.51
T_RUM = w(79)  # 22.21 "The ground started to RUMBLE"
T_GROW = w(84)           # 23.75
T_SUN = st.at("Now")             # 26.52
T_END = w(104)       # 29.57 "And nobody has said..."
T_TY2 = w(74)
LEO_SPOT = (0.0, 16.5)
CROWD = {"n5": (-8.8, 8.6), "grandma": (-4.4, 8.4), "mailman": (0.0, 8.2), "mayor": (4.4, 8.4), "n6": (8.8, 8.6),
         "n1": (-6.6, 4.4), "n2": (-2.2, 4.2), "n3": (2.2, 4.2), "n4": (6.6, 4.4), "kid": (10.8, 4.6)}


def crowd(cid):
    x, z = CROWD[cid]
    return [K(T_ST, (x, z), 180, "wave", "happy", cut=True), K(T_TY2, (x, z), 180, "waveHigh", "laugh"),
            K(T_RUM, (x, z), 180, "stumble", "shocked"), K(T_GROW, (x + 0.01, z), 180, "lookUp", "shocked"),
            K(T_SUN, (x, z), 180, "handsHips", "angry"),
            K(T_END, (x + (1 if x >= 0 else -1) * 3.5, z), -90 if x >= 0 else 90, "walk", "angry", cut=True), K(D, (x + (1 if x >= 0 else -1) * (3.5 + 3.0 * (D - T_END)), z), -90 if x >= 0 else 90, "walk", "angry")]


def park(t):
    return K(t, PARK, 0, "idle", "smile")


# ------------------------------------------------------------------ tracks
t_ty = st.at("THANK")
T_POPSHOT = st.at("your", 2) if False else st.at("house") - 0.12   # 2.83 "your house grows a little BIGGER"
T_GRAN = st.at("Grandma")
T_MAIL = w(26)
LEO_SHED = (2.1, 17.4)
TRACKS = {
    "n1": [K(0, (19.4, -15.5), -125, "holdTray", "happy"), K(T_POPSHOT, (19.4, -15.0), 180, "lookUp", "happy", cut=True)] + crowd("n1"),
    "n2": [K(0, (24.6, -15.5), 125, "idle", "smile"), K(t_ty, (24.6, -15.5), 125, "talk", "happy"),
           K(T_POPSHOT, (24.6, -15.0), 180, "lookUp", "shocked", cut=True)] + crowd("n2"),
    "grandma": [park(0), K(T_GRAN, (-35.8, -7.0), 180, "walk", "happy", cut=True), K(w(20), (-35.8, -2.4), 180, "walk", "happy"),
                K(w(20) + 0.01, (-35.8, -2.4), 180, "idle", "happy"), park(w(20) + 0.02)] + crowd("grandma"),
    "kid": [park(0), K(T_GRAN, (-32.6, -7.0), 180, "walk", "smile", cut=True), K(w(20), (-32.6, -2.4), 180, "walk", "smile"),
            park(w(20) + 0.02)] + crowd("kid"),
    "mailman": [park(0), K(T_MAIL, (52.0, -8.0), -90, "walk", "happy", cut=True), K(w(31), (54.6, -8.0), -90, "walk", "happy"),
                K(w(31) + 0.25, (63.6, -12.6), 180, "proud", "smug", cut=True), park(T_ST - 0.01)] + crowd("mailman"),
    "leo": [park(0),
            K(st.at("But"), LEO_SHED, 0, "idle", "nervous", cut=True, look="left"),
            K(st.at("Because"), LEO_SHED, 0, "idle", "sad"),
            K(st.at("So", 2) if False else st.at("decided") - 0.3, LEO_SHED, 0, "proud", "determined"),
            K(st.at("carried") - 0.15, (-36.0, 8.9), 90, "walk", "happy", cut=True),
            K(st.at("saved") - 0.12, (-40.0, 8.9), 90, "walk", "happy"),
            K(st.at("saved") - 0.11, (LADDER_X, 0.6, 6.55), 180, "climb", "determined", cut=True),
            K(st.at("even") - 0.18, (LADDER_X, 1.5, 6.68), 180, "climb", "determined"),
            K(st.at("even") - 0.17, (-11.2, -15.0), 180, "holdPaper", "determined", cut=True),
            K(st.at("BIKE"), (-11.2, -15.0), 180, "holdPaper", "smug"),
            K(T_ST, LEO_SPOT, 0, "proud", "happy", cut=True),
            K(T_TY2, LEO_SPOT, 0, "laugh", "laugh"),
            K(T_RUM, LEO_SPOT, 0, "stumble", "shocked"),
            K(T_GROW, LEO_SPOT, 180, "lookUp", "shocked", cut=True),
            K(w(90), LEO_SPOT, 180, "lookUp", "happy"),
            K(T_SUN, LEO_SPOT, 180, "lookUp", "happy"),
            K(T_END, (0.0, 17.2), 0, "wave", "nervous", cut=True)],
    "n3": [park(0), K(st.at("carried") - 0.15, (-37.6, 12.5), 90, "walk", "happy", cut=True),
           K(st.at("saved") - 0.12, (-41.6, 12.5), 90, "walk", "happy"), park(st.at("saved") - 0.11)] + crowd("n3"),
    "n4": [park(0)] + crowd("n4"),
    "n5": [park(0)] + crowd("n5"),
    "n6": [park(0)] + crowd("n6"),
    "mayor": [park(0), K(st.at("even") - 0.17, (-15.6, -11.0), -70, "proud", "neutral", cut=True), K(st.at("BIKE"), (-15.6, -11.0), -70, "laugh", "happy")] + crowd("mayor"),
    "cat": [K(0, CAT, 0, "idle", "nervous"), K(st.at("CAT"), CAT, 0, "idle", "happy")],
}

# ------------------------------------------------------------------ shots
sx, sz = SHED
grow_shots = []
bounds = [T_GROW, w(87), w(89), T_SUN]   # grew / and grew / and GREW
kicks = [T_GROW + 0.02, w(88), w(90)]
for j in range(3):
    keys = []
    a, b = bounds[j], bounds[j + 1]
    for i in range(9):
        t = a + (b - a) * i / 8
        k = shed_k(t)
        keys.append(CK(t, (10 + 0.6 * k, 2.5 + 3.0 * k, 12 - 4.0 * k), (0, 2.4 * k, SHED_FRONT + 1.5 * k), 60 + 0.9 * k))
    grow_shots.append(S(a, b, None, None, (60, 72), "linear", 0.12, keys=keys, kick=[kicks[j], 1.1 if j < 2 else 1.5],
                        note=["Shed grows (1)", "...and grows (2)", "...and GROWS (3)"][j]))

lx, lz = LEO_SHED
t_but, t_bec, t_so, t_car, t_sav, t_even = st.at("But"), st.at("Because"), st.at("decided") - 0.3, st.at("carried") - 0.15, st.at("saved") - 0.11, st.at("even") - 0.17
t_zip_shot = w(31) + 0.25
SHOTS = [
    S(0.0, 0.8, ((6, 1.4, 6), (-30, 11, -24)), ((5.5, 2.2, 5.0), (-32, 14, -26)), (78, 76), "out", 0.02,
      note="Hook: low angle down the street, big houses"),
    S(0.8, T_POPSHOT, ((22, 4.2, -1.4), (22, 3.4, -15.5)), ((22, 4.1, -2.4), (22, 3.4, -15.5)), (54, 52), "out", 0.02,
      note="Neighbour brings a pie, the other says THANK YOU"),
    S(T_POPSHOT, T_GRAN, ((22, 2.0, 3.0), (22, 10.5, -26)), ((22, 2.3, 2.0), (22, 11.5, -26)), (68, 66), "inOut", 0.02, kick=[3.7, 0.4],
      note="Her house pops BIGGER"),
    S(T_GRAN, w(20), ((-25.6, 3.6, 7.2), (-34.2, 3.0, -3.6)), ((-26.2, 3.6, 6.6), (-34.2, 3.0, -3.4)), (50, 48), "linear", 0.025,
      note="Grandma Rose helps a kid cross the street"),
    S(w(20), T_MAIL, ((-58, 2.0, 5), (-58, 9, -22)), ((-58, 2.6, 8), (-58, 22, -30)), (66, 70), "out", 0.02, kick=[st.at("MANSION"), 0.4],
      note="Tilt up the MANSION"),
    S(T_MAIL, t_zip_shot, ((70.0, 4.0, 6.0), (53.6, 8.0, -16.0)), ((69.0, 4.2, 5.0), (54.2, 8.5, -16.0)), (66, 64), "linear", 0.02,
      note="The mailman walks past his enormous house"),
    S(t_zip_shot, t_but, ((57.6, 4.0, 1.6), (60, 4.4, -14.25)), ((57.8, 4.1, 0.4), (60, 4.4, -14.25)), (66, 60), "out", 0.03, kick=[st.at("ZIP"), 0.5],
      note="The giant mailbox: ZIP CODE 00001"),
    S(t_but, t_bec, ((1.7, 3.2, 8.2), (1.5, 2.6, 19.6)), ((1.7, 3.1, 9.4), (1.5, 2.6, 19.6)), (54, 50), "out", 0.02, kick=[st.at("SHED"), 0.5],
      note="Leo and his tiny SHED"),
    S(t_bec, t_so, ((2.6, 4.3, 5.5), (lx, 3.6, lz)), ((2.8, 4.2, 6.2), (lx, 3.6, lz)), (38, 36), "linear", 0.015,
      note="Nobody ever thanked Leo: people walk past"),
    S(t_so, t_car, ((lx - 0.4, 3.6, lz - 6.4), (lx, 3.2, lz)), ((lx - 0.3, 3.55, lz - 5.2), (lx, 3.25, lz)), (46, 42), "out", 0.015, kick=[st.at("HELP"), 0.5],
      note="Leo decides to HELP"),
    S(t_car, t_sav, ((-45.5, 3.0, 3.6), (-38.4, 2.8, 10.7)), ((-45.5, 3.0, 4.0), (-39.6, 2.8, 10.7)), (50, 48), "linear", 0.025,
      note="Carrying Mrs. Lee's groceries"),
    S(t_sav, t_even, ((37.5, 3.2, -1.8), (29.6, 5.6, 8.2)), ((37.0, 3.3, -1.2), (29.6, 5.8, 8.2)), (52, 50), "linear", 0.025, kick=[st.at("CAT"), 0.4],
      note="Climbing up to save the CAT"),
    S(t_even, T_ST, ((-6.4, 4.4, -2.6), (-12.2, 2.8, -13.4)), ((-6.8, 4.3, -3.4), (-12.2, 2.8, -13.4)), (58, 54), "out", 0.02, kick=[st.at("BIKE"), 0.4],
      note="Fixing the mayor's BIKE"),
    S(T_ST, T_TY2 - 0.25, ((2.4, 4.8, 19.3), (-0.4, 3.2, 7.0)), ((2.3, 4.7, 19.0), (-0.4, 3.2, 7.0)), (60, 58), "linear", 0.02,
      note="Over Leo's shoulder: the whole street"),
    S(T_TY2 - 0.25, T_RUM, ((13.0, 8.5, 13.5), (0, 2.6, 10.0)), ((12.4, 8.2, 13.2), (0, 2.6, 10.0)), (58, 54), "out", 0.02, kick=[T_TY2, 0.35],
      note="Reverse: everyone says THANK YOU at once"),
    S(T_RUM, T_GROW, ((-11.0, 5.5, 13.5), (0, 3.2, 15)), ((-10.6, 5.6, 13.0), (0, 3.2, 15)), (62, 62), "linear", 0.45, kick=[T_RUM + 0.08, 1.5],
      note="The ground RUMBLES"),
] + grow_shots + [
    S(T_SUN, st.at("SUN") - 0.2, ((-72, 8, -10), (0, 26, 30)), ((-70, 9, -9), (0, 28, 30)), (70, 70), "linear", 0.02, light="shade",
      note="The street in the shadow of Leo's house"),
    S(st.at("SUN") - 0.2, T_END, ((2.6, 5.4, 15.8), (0.0, 2.8, 6.0)), ((2.5, 5.3, 15.4), (0.0, 2.8, 6.0)), (68, 64), "out", 0.02, light="shade",
      kick=[st.at("SUN"), 0.4], note="Neighbours in the shade, annoyed"),
    S(T_END, D, ((16.0, 9.0, -14.0), (0, 14.0, 20.0)), ((15.0, 8.6, -12.5), (0, 13.0, 20.0)), (74, 72), "linear", 0.02, light="shade",
      note="Leo waves at the giant door; everyone walks away"),
]

LIGHTS_ = dict(LIGHTS)
LIGHTS_["shade"] = {"clock": 13.6, "sun": [255, 247, 230], "sunPower": 1.0, "ambient": [150, 156, 178], "outdoor": [132, 138, 160],
                    "skyTop": [62, 118, 205], "skyBottom": [160, 190, 225], "fog": [160, 180, 210], "fogStart": 200, "fogEnd": 900,
                    "sunDir": [-0.42, 0.82, 0.38], "tint": [212, 220, 255], "saturation": -0.04, "contrast": 0.06, "bright": 0.0}

cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": [c for c in cuts if c not in (w(87), w(89))],
    "pop": [3.7, st.at("MANSION"), st.at("ZIP"), st.at("SHED"), st.at("HELP"), st.at("CAT"), st.at("BIKE"), st.at("SUN")],
    "hit": [T_TY2, w(88), w(90)],
    "boom": [T_RUM + 0.05],
    "rumble": [[T_RUM, w(90) + 0.6]],
    "rise": [[T_GROW, w(90) + 0.5]],
}

QA_OK = [("leo", t_sav, t_even, "climbing the ladder: hands and feet on the rungs"),
         ("camera", T_MAIL, t_zip_shot, "the giant mailbox is meant to fill the foreground while the mailman walks past")]
st.save(CAST, TRACKS, SHOTS, SFX, LIGHTS_, qa_ok=QA_OK)
