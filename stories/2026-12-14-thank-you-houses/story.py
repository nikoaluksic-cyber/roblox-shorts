import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *

st = Story(__file__)
D = st.duration
w = lambda i: st.W[i][1]   # exact word index (st.at matches substrings)
PARK = (600, 600)

# ------------------------------------------------------------------ cast
BAGS = [[15.32, 16.43]]
WRENCH = [[17.85, 19.51]]
PIE = [[0.0, 2.83]]
CAST = {
    "leo": person("Leo", "a", (60, 170, 90), pants=(50, 60, 90), scale=0.82, parts=hair_messy([110, 65, 35]) + [
        P("Torso", "Block", [1.2, 0.5, 0.25], [0, 0.95, 0.55], (50, 150, 80)),                       # hood
        P("Right Arm", "Block", [0.9, 1.1, 0.7], [0, -1.55, -0.1], (190, 150, 100), show=BAGS),
        P("Left Arm", "Block", [0.9, 1.1, 0.7], [0, -1.55, -0.1], (190, 150, 100), show=BAGS),
        P("Right Arm", "Ball", [0.5, 0.5, 0.5], [0.1, -0.95, -0.15], (230, 60, 60), show=BAGS),     # apple on top
        P("Right Arm", "Block", [0.22, 0.22, 1.5], [0, -1.05, -0.6], (170, 170, 180), mat="Metal", show=WRENCH)]),
    "grandma": person("Grandma Rose", "b", (150, 90, 170), pants=(90, 90, 110), scale=0.95, parts=hair_bun([235, 235, 240]) + [
        P("Head", "Block", [0.36, 0.04, 0.03], [-0.3, 0.27, -0.655], (60, 40, 30)), P("Head", "Block", [0.36, 0.04, 0.03], [0.3, 0.27, -0.655], (60, 40, 30)),
        P("Head", "Block", [0.2, 0.04, 0.03], [0, 0.22, -0.655], (60, 40, 30))]),
    "mailman": person("Mailman", "d", (70, 110, 190), pants=(40, 60, 110), parts=cap([40, 70, 150], [30, 50, 110]) + [
        P("Torso", "Block", [0.9, 1.0, 0.6], [1.2, -0.6, 0], (150, 100, 60)), P("Torso", "Block", [0.15, 2.2, 0.1], [0.2, 0.2, -0.52], (120, 80, 50), [0, 0, 40])]),
    "mayor": person("Mayor", "b", (32, 32, 38), pants=(28, 28, 34), parts=[
        P("Head", "Cylinder", [1.2, 1.15, 1.15], [0, 1.05, 0], (20, 20, 22), [0, 0, 90]),
        P("Head", "Cylinder", [0.1, 1.7, 1.7], [0, 0.5, 0], (20, 20, 22), [0, 0, 90]),
        P("Head", "Cylinder", [0.18, 1.18, 1.18], [0, 0.62, 0], (170, 30, 30), [0, 0, 90]),
        P("Head", "Block", [0.7, 0.12, 0.08], [0, -0.24, -0.64], (70, 50, 40)),
        P("Torso", "Block", [0.7, 1.9, 0.06], [0, 0.0, -0.52], (245, 245, 245)),
        P("Torso", "Block", [0.22, 1.4, 0.06], [0, 0.1, -0.555], (190, 25, 30)),
        P("Torso", "Block", [2.1, 0.5, 0.4], [0, 0.65, -0.35], (200, 160, 40), [20, 0, 0], "Metal")]),
    "n1": person("Neighbour", "b", (236, 100, 160), pants=(60, 60, 70), parts=hair_long([200, 140, 60]) + [
        P("Right Arm", "Cylinder", [0.3, 1.4, 1.4], [-0.5, -1.15, 0.45], (200, 140, 70), [90, 0, 0], show=PIE),
        P("Right Arm", "Cylinder", [0.32, 1.1, 1.1], [-0.5, -1.15, 0.5], (170, 60, 70), [90, 0, 0], show=PIE)]),
    "n2": person("Neighbour", "e", (80, 170, 140), pants=(70, 70, 80), parts=hair_short([25, 20, 18])),
    "n3": person("Mrs. Lee", "c", (220, 180, 90), pants=(90, 80, 70), scale=0.92, parts=hair_bun([170, 170, 175])),
    "n4": person("Neighbour", "a", (255, 150, 40), pants=(40, 40, 50), parts=hair_messy([25, 20, 18])),
    "n5": person("Neighbour", "d", (140, 140, 150), pants=(70, 70, 80), parts=cap([240, 240, 240], [200, 40, 40])),
    "n6": person("Neighbour", "c", (90, 200, 230), pants=(230, 230, 230), parts=hair_long([30, 25, 20])),
    "kid": person("Kid", "b", (220, 50, 50), pants=(40, 40, 60), scale=0.7, parts=cap([30, 30, 30])),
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
CROWD = {"grandma": (-3.2, 8.0), "mailman": (0.0, 7.4), "mayor": (3.2, 8.0), "n1": (-4.8, 5.2), "n2": (-1.6, 4.9),
         "n3": (1.6, 4.9), "n4": (4.8, 5.2), "kid": (-0.9, 10.3), "n5": (-6.6, 8.3), "n6": (6.6, 8.3)}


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
    "n1": [K(0, (20.6, -15.5), -135, "holdTray", "happy"), K(T_POPSHOT, (20.4, -15.0), 180, "lookUp", "happy", cut=True)] + crowd("n1"),
    "n2": [K(0, (23.4, -15.5), 135, "idle", "smile"), K(t_ty, (23.4, -15.5), 135, "talk", "happy"),
           K(T_POPSHOT, (23.6, -15.0), 180, "lookUp", "shocked", cut=True)] + crowd("n2"),
    "grandma": [park(0), K(T_GRAN, (-35.2, -7.0), 180, "walk", "happy", cut=True), K(w(20), (-35.2, -2.4), 180, "walk", "happy"),
                K(w(20) + 0.01, (-35.2, -2.4), 180, "idle", "happy"), park(w(20) + 0.02)] + crowd("grandma"),
    "kid": [park(0), K(T_GRAN, (-33.6, -7.0), 180, "walk", "smile", cut=True), K(w(20), (-33.6, -2.4), 180, "walk", "smile"),
            park(w(20) + 0.02)] + crowd("kid"),
    "mailman": [park(0), K(T_MAIL, (52.0, -8.0), -90, "walk", "happy", cut=True), K(w(31), (54.6, -8.0), -90, "walk", "happy"),
                K(w(31) + 0.25, (63.6, -12.6), 180, "proud", "smug", cut=True), park(T_ST - 0.01)] + crowd("mailman"),
    "leo": [park(0),
            K(st.at("But"), LEO_SHED, 0, "idle", "nervous", cut=True, look="left"),
            K(st.at("Because"), LEO_SHED, 0, "idle", "sad"),
            K(st.at("So", 2) if False else st.at("decided") - 0.3, LEO_SHED, 0, "proud", "determined"),
            K(st.at("carried") - 0.15, (-36.0, 9.4), 90, "walk", "happy", cut=True),
            K(st.at("saved") - 0.12, (-40.0, 9.4), 90, "walk", "happy"),
            K(st.at("saved") - 0.11, (30.6, 0.3, 10.7), 180, "climb", "determined", cut=True),
            K(st.at("even") - 0.18, (30.6, 1.7, 11.2), 180, "climb", "determined"),
            K(st.at("even") - 0.17, (-10.4, -12.0), 90, "holdPaper", "determined", cut=True),
            K(st.at("BIKE"), (-10.4, -12.0), 90, "holdPaper", "smug"),
            K(T_ST, LEO_SPOT, 0, "proud", "happy", cut=True),
            K(T_TY2, LEO_SPOT, 0, "laugh", "laugh"),
            K(T_RUM, LEO_SPOT, 0, "stumble", "shocked"),
            K(T_GROW, LEO_SPOT, 180, "lookUp", "shocked", cut=True),
            K(w(90), LEO_SPOT, 180, "lookUp", "happy"),
            K(T_SUN, LEO_SPOT, 180, "lookUp", "happy"),
            K(T_END, (0.0, 17.2), 0, "wave", "nervous", cut=True)],
    "n3": [park(0), K(st.at("carried") - 0.15, (-37.6, 11.6), 90, "walk", "happy", cut=True),
           K(st.at("saved") - 0.12, (-41.6, 11.6), 90, "walk", "happy"), park(st.at("saved") - 0.11)] + crowd("n3"),
    "n4": [park(0)] + crowd("n4"),
    "n5": [park(0)] + crowd("n5"),
    "n6": [park(0)] + crowd("n6"),
    "mayor": [park(0), K(st.at("even") - 0.17, (-15.6, -11.0), -70, "proud", "neutral", cut=True), K(st.at("BIKE"), (-15.6, -11.0), -70, "laugh", "happy")] + crowd("mayor"),
    "cat": [K(0, (30.0, 5.35, 12.0), 0, "idle", "nervous"), K(st.at("CAT"), (30.0, 5.35, 12.0), 0, "idle", "happy")],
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
    S(0.8, T_POPSHOT, ((22, 4.0, -4.6), (22, 3.6, -15.5)), ((22, 3.9, -5.6), (22, 3.6, -15.5)), (54, 50), "out", 0.02,
      note="Neighbour brings a pie, the other says THANK YOU"),
    S(T_POPSHOT, T_GRAN, ((22, 2.0, 3.0), (22, 10.5, -26)), ((22, 2.3, 2.0), (22, 11.5, -26)), (68, 66), "inOut", 0.02, kick=[3.7, 0.4],
      note="Her house pops BIGGER"),
    S(T_GRAN, w(20), ((-27.5, 3.4, 5.5), (-34.4, 3.3, -3.6)), ((-28.2, 3.4, 4.8), (-34.4, 3.3, -3.4)), (48, 46), "linear", 0.025,
      note="Grandma Rose helps a kid cross the street"),
    S(w(20), T_MAIL, ((-58, 2.0, 5), (-58, 9, -22)), ((-58, 2.6, 8), (-58, 22, -30)), (66, 70), "out", 0.02, kick=[st.at("MANSION"), 0.4],
      note="Tilt up the MANSION"),
    S(T_MAIL, t_zip_shot, ((45.0, 2.4, 3.0), (66, 13, -30)), ((46.0, 2.6, 3.4), (68, 14, -30)), (70, 70), "linear", 0.02,
      note="The mailman walks past his enormous house"),
    S(t_zip_shot, t_but, ((57.6, 4.0, 1.6), (60, 4.4, -14.25)), ((57.8, 4.1, 0.4), (60, 4.4, -14.25)), (66, 60), "out", 0.03, kick=[st.at("ZIP"), 0.5],
      note="The giant mailbox: ZIP CODE 00001"),
    S(t_but, t_bec, ((1.7, 3.2, 8.2), (1.5, 2.6, 19.6)), ((1.7, 3.1, 9.4), (1.5, 2.6, 19.6)), (54, 50), "out", 0.02, kick=[st.at("SHED"), 0.5],
      note="Leo and his tiny SHED"),
    S(t_bec, t_so, ((2.6, 4.3, 5.5), (lx, 3.6, lz)), ((2.8, 4.2, 6.2), (lx, 3.6, lz)), (38, 36), "linear", 0.015,
      note="Nobody ever thanked Leo: people walk past"),
    S(t_so, t_car, ((lx - 0.4, 3.6, lz - 6.4), (lx, 3.2, lz)), ((lx - 0.3, 3.55, lz - 5.2), (lx, 3.25, lz)), (46, 42), "out", 0.015, kick=[st.at("HELP"), 0.5],
      note="Leo decides to HELP"),
    S(t_car, t_sav, ((-45.5, 3.0, 3.6), (-38.4, 2.8, 10.4)), ((-45.5, 3.0, 4.0), (-39.6, 2.8, 10.4)), (50, 48), "linear", 0.025,
      note="Carrying Mrs. Lee's groceries"),
    S(t_sav, t_even, ((37.0, 6.2, 6.4), (30.1, 4.4, 11.8)), ((36.6, 6.4, 6.8), (30.1, 4.6, 11.8)), (58, 56), "linear", 0.025, kick=[st.at("CAT"), 0.4],
      note="Climbing up to save the CAT"),
    S(t_even, T_ST, ((-6.4, 3.8, -2.6), (-11.8, 2.4, -12.2)), ((-6.8, 3.7, -3.4), (-11.8, 2.4, -12.2)), (58, 54), "out", 0.02, kick=[st.at("BIKE"), 0.4],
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
    S(T_END, D, ((0.6, 1.6, 3.0), (0, 9.6, 19.75)), ((0.5, 1.7, 4.2), (0, 9.2, 19.75)), (70, 66), "linear", 0.02, light="shade",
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

st.save(CAST, TRACKS, SHOTS, SFX, LIGHTS_)
