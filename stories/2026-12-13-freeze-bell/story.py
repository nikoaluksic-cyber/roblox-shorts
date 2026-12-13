import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi                     # start time of word i (indices from words.json)
PARK = (600, 600)

F = st.t("FREEZE")            # 3.14 everybody freezes
T_BITE, T_SNEEZE, T_JUMP = w(13), w(14), w(15)
T_YOU, T_AGAIN = w(16), st.t("AGAIN")
T_MR, T_BIKE, T_HE, T_HOUR = w(24), st.t("BIKE"), w(31), st.t("HOUR")
T_BUT, T_SO, T_SHE, T_TOOK, T_BELL = w(39), w(43), w(50), w(54), st.t("BELL", 2)
T_NOW, T_WHICH, T_UNF = w(58), w(64), w(69)
T_DAY1, T_ICE, T_DAY2, T_RACE = w(70), w(76), w(77), w(83)
T_WEEKS_S, T_WEEKS, T_AVA_END, T_BORED = w(84), w(88), w(89), w(92)

# ------------------------------------------------------------------ cast
CONE = lambda show, x=0.0, z=0.0, arm="Right Arm", c=(255, 190, 215): [          # upright cone in a forward-held hand
    P(arm, "Block", [0.4, 0.4, 0.75], [x, -1.0, -0.5 - z], (225, 180, 110), show=show),       # arm-local -Z is up when the arm is held forward
    P(arm, "Ball", [0.62, 0.62, 0.62], [x, -1.0, -1.0 - z], c, show=show)]
BELL_PROP = [[T_TOOK + 0.12, T_DAY1]]
BIRD = [[T_HE + 0.45, T_BUT]]
CONES = [[T_DAY1, T_DAY2]]
CAST = {
    # every named character: a layered outfit + real hairstyle + 2-3 accessories (owner: match the reference channels' detail)
    "ava": dressed("Ava", "a", 0.8, top=hoodie((150, 80, 210), strings=(255, 235, 250), graphic=logo_star((255, 220, 90))),
                   bottom=jeans((55, 75, 130)), shoes=sneakers((255, 120, 170), accent=(255, 255, 255)),
                   hair=ponytail((120, 70, 35), tie=(255, 120, 170)), extras=[watch((255, 120, 170), arm="Left Arm"),
        [P("Right Arm", "Ball", [2.2, 2.2, 2.2], [0, -2.1, 0], (240, 190, 40), mat="Metal", show=BELL_PROP),
         P("Right Arm", "Cylinder", [1.2, 2.6, 2.6], [0, -2.9, 0], (240, 190, 40), [0, 0, 90], "Metal", show=BELL_PROP)],
        CONE(CONES, 0) + CONE(CONES, 0, 0, "Left Arm", (140, 90, 60))]),          # ONE cone per hand, never two
    "bob": dressed("Bob", "c", top=tshirt((90, 170, 90), graphic=logo_stripes((250, 250, 250))), bottom=shorts((70, 80, 110)),
                   shoes=sneakers((60, 60, 70), accent=(90, 170, 90)), hair=cap_hat((230, 70, 60), backwards=True),
                   extras=[beard((95, 62, 38)), CONE([[0, T_DAY1]])]),
    "lily": dressed("Lily", "b", 0.95, top=dress_top((240, 130, 170), belt=(255, 255, 255)), bottom=shorts((240, 130, 170)),
                    shoes=dress_shoes((250, 250, 250)), hair=bun((200, 140, 60)), extras=[necklace(), bow((255, 255, 255))]),
    "kid": dressed("Kid", "d", 0.68, top=tshirt((220, 60, 50), graphic=logo_number((255, 255, 255), (220, 60, 50))),
                   bottom=shorts((40, 40, 60)), shoes=sneakers((255, 255, 255), accent=(30, 120, 220)),
                   hair=hair_spiky((30, 25, 20)), extras=[watch((30, 120, 220), (255, 255, 255))]),
    "tom": dressed("Mr. Tom", "a", top=tshirt((250, 200, 60), graphic=logo_stripes((40, 120, 220), 1)), bottom=track_pants((40, 40, 55)),
                   shoes=sneakers((40, 120, 220)), hair=helmet((40, 120, 220)), extras=[sunglasses(), [
        P("Head", "Block", [0.5, 0.45, 0.5], [0.15, 1.1, 0.1], (120, 85, 60), show=BIRD),                 # bird on the helmet
        P("Head", "Ball", [0.36, 0.36, 0.36], [0.15, 1.45, -0.15], (120, 85, 60), show=BIRD),
        P("Head", "Block", [0.15, 0.1, 0.25], [0.15, 1.43, -0.42], (250, 180, 40), show=BIRD)]]),
    "gramps": dressed("Grandpa", "b", top=buttoned((150, 110, 80), buttons=(240, 220, 170), collar=(240, 235, 220)),
                      bottom=slacks((80, 80, 90)), shoes=dress_shoes((60, 40, 30)), hair=bald_ring((220, 220, 225)),
                      extras=[glasses((60, 40, 30)), mustache((225, 225, 230)), belt()]),
    "n1": dressed("Neighbour", "e", top=jacket((40, 70, 140), inner=(250, 250, 250), graphic=None), bottom=jeans((40, 40, 50)),
                  shoes=sneakers((250, 250, 250), accent=(230, 60, 60)), hair=beanie((230, 60, 60), pom=(250, 250, 250)),
                  extras=[headphones()]),
    "n2": dressed("Neighbour", "c", top=overalls((60, 100, 170), (250, 150, 40)), bottom=jeans((60, 100, 170), cuffs=False),
                  shoes=boots((110, 70, 40)), hair=pigtails((30, 25, 20), tie=(250, 150, 40)), extras=[]),
    "r1": dressed("Runner", "a", 0.72, top=tshirt((230, 50, 50), graphic=logo_number((230, 50, 50))), bottom=shorts((30, 30, 40)),
                  shoes=sneakers((250, 250, 250), accent=(230, 50, 50)), hair=hair_side_part((60, 40, 25)),
                  extras=[[P("Head", "Block", [1.36, 0.18, 1.36], [0, 0.42, 0], (250, 250, 250))]]),          # headband
    "r2": dressed("Runner", "d", 0.72, top=tshirt((60, 200, 120), graphic=logo_number((40, 140, 80))), bottom=shorts((30, 30, 40)),
                  shoes=sneakers((30, 30, 40), accent=(60, 200, 120)), hair=curly((20, 20, 20))),
    "r3": dressed("Runner", "b", 0.72, top=tshirt((250, 220, 60), graphic=logo_number((40, 40, 40))), bottom=shorts((30, 30, 40)),
                  shoes=sneakers((250, 250, 250)), hair=cap_hat((250, 250, 250), (230, 50, 50), logo=(230, 50, 50))),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


def freeze_walk(cid, a, b, yaw, face_walk, pose, face):
    """walk from a to b, then freeze on the spot at F"""
    return [K(0, a, yaw, "walk", face_walk), K(F, b, yaw, "walk", face_walk), K(F, b, yaw, pose, face, frz=True)]


# ------------------------------------------------------------------ tracks (everything south of the tower; lanes never cross)
AVA_FROZEN = (2.0, 2.0)
TRACKS = {
    "bob": freeze_walk("bob", (-7.0, 0.7), (-7.0, 4.0), 180, "happy", "holdTray", "hungry"),
    "lily": freeze_walk("lily", (7.0, 0.7), (7.0, 5.0), 180, "smile", "stumble", "sneeze"),
    "n1": freeze_walk("n1", (13.6, -3.0), (13.6, 3.0), 180, "smile", "walk", "gasp"),
    "n2": freeze_walk("n2", (-14.0, -4.0), (-14.0, 1.0), 180, "smile", "walk", "worried"),
    "gramps": [K(0, (-12.0, 13.0), 160, "wave", "happy"), K(F, (-12.0, 13.0), 160, "waveHigh", "laugh", frz=True)],
    "kid": [K(0, (-4.0, 0, 6.6), 180, "walk", "happy"), K(F - 0.45, (-4.0, 0, 8.6), 180, "walk", "happy"),
            K(F - 0.2, (-4.0, 1.0, 9.4), 180, "waveHigh", "amazed"), K(F, (-4.0, 1.8, 10.0), 180, "waveHigh", "amazed"),
            K(F, (-4.0, 1.8, 10.0), 180, "waveHigh", "amazed", frz=True)],
    "tom": [K(0, (12.6, 0.9, 15.2), 165, "stumble", "shocked"), K(F, (12.6, 0.9, 15.2), 165, "stumble", "shocked", frz=True)],
    "ava": [K(0, (AVA_FROZEN[0], -4.0), 180, "walk", "smile"), K(F, AVA_FROZEN, 180, "walk", "smile"),
            K(F, AVA_FROZEN, 180, "walk", "annoyed", frz=True),                       # frozen mid-step like everyone; only her face moves
            K(T_BUT + 0.6, AVA_FROZEN, 180, "walk", "annoyed", look="right", frz=True),
            K(st.t("hated"), AVA_FROZEN, 180, "walk", "angry", frz=True),
            # noon: she sneaks to the ladder (east side of the tower) between the frozen people
            # noon: she sneaks AROUND the tower (never through it) to the ladder on the east face
            K(T_SO, (2.6, -5.6), -90, "walk", "mischievous", cut=True),
            K(T_SO + (T_SHE - T_SO) * 0.38, (6.6, -5.6), -90, "walk", "mischievous"),
            K(T_SO + (T_SHE - T_SO) * 0.46, (6.6, -6.2), 0, "walk", "mischievous"),
            K(T_SHE - 0.01, (6.6, -11.4), 0, "walk", "mischievous"),
            # climbing FACING the ladder (yaw 90 faces -X, the tower wall)
            K(T_SHE, (5.45, 0.0, -12.0), 90, "climb", "determined", cut=True),
            K(T_TOOK - 0.02, (5.45, 23.0, -12.0), 90, "climb", "determined"),
            K(T_TOOK, (0.0, 30.5, -9.6), 180, "raiseRight", "evil", cut=True),
            K(T_NOW, (0.0, 30.5, -9.2), 180, "proud", "smug", cut=True),
            K(T_DAY1, (STAND[0], STAND[1] + 3.4), 180, "holdTray", "hungry", cut=True),
            K(T_ICE, (STAND[0], STAND[1] + 3.4), 180, "holdTray", "love"),
            K(T_DAY2, (58.0, TRACK_Z + 6), -90, "walk", "determined", cut=True),
            K(T_RACE, (70.0, TRACK_Z + 6), -90, "walk", "laugh"),
            K(T_WEEKS_S, (78.0, TRACK_Z + 6), -90, "waveHigh", "laugh"),
            K(T_WEEKS_S + 0.01, (0.2, -5.4), 180, "tired", "bored", cut=True),
            K(T_AVA_END, (0.0, 3.0), 180, "tired", "bored", cut=True),
            K(T_BORED, (0.0, 3.0), 180, "tired", "sleepy")],
    "r1": [park(0), K(T_DAY2, (61.0, TRACK_Z + 2.4), -90, "walk", "determined", cut=True, frz=True), park(T_WEEKS_S)],
    "r2": [park(0), K(T_DAY2, (64.5, TRACK_Z), -90, "walk", "tired", cut=True, frz=True), park(T_WEEKS_S)],
    "r3": [park(0), K(T_DAY2, (59.0, TRACK_Z - 3), -90, "walk", "gasp", cut=True, frz=True), park(T_WEEKS_S)],
}

# ------------------------------------------------------------------ shots   (cameras look north = -Z; screen-right is +X)
race = []
for i in range(7):
    t = T_DAY2 + (T_WEEKS_S - T_DAY2) * i / 6
    k = min(1, (t - T_DAY2) / (T_WEEKS_S - T_DAY2))
    ax = 58 + 20 * k
    race.append(CK(t, (ax - 9.0, 4.6, TRACK_Z + 15), (ax + 0.5, 2.2, TRACK_Z + 1), 56))
climb = []
for i in range(5):
    t = T_SHE + (T_TOOK - T_SHE) * i / 4
    y = 23.0 * i / 4
    climb.append(CK(t, (17.0, 3.5 + y, -2.0), (5.4, 2.5 + y, -12.0), 54))

SHOTS = [
    S(0.0, w(3), ((7, 1.4, 26), (0, 20, -12)), ((6.5, 1.6, 24.5), (0, 22, -12)), (74, 72), "out", 0.02,
      note="Hook: low angle across the plaza up to the clock tower"),
    S(w(3), w(9), ((4.0, 31.6, -1.0), (0, 33.2, -12)), ((3.4, 31.9, -2.2), (0, 33.2, -12)), (44, 40), "out", 0.03, kick=[w(8), 0.5],
      note="The bell swinging and ringing"),
    S(w(9), T_BITE, ((0, 4.6, 20), (0, 3.0, 3)), ((0, 4.4, 18.2), (0, 3.0, 3)), (62, 58), "out", 0.02, kick=[F, 0.7],
      note="The plaza: everyone walking ... FREEZE"),
    S(T_BITE, T_SNEEZE, ((-9.6, 5.0, 13.8), (-7.0, 3.4, 4.0)), ((-9.4, 4.9, 13.0), (-7.0, 3.4, 4.0)), (44, 42), "linear", 0.012,
      note="Mid-bite"),
    S(T_SNEEZE, T_JUMP, ((8.8, 4.6, 12.6), (7.0, 3.7, 5.0)), ((8.6, 4.5, 11.8), (7.0, 3.7, 5.0)), (42, 40), "linear", 0.012,
      note="Mid-sneeze"),
    S(T_JUMP, T_YOU, ((-2.6, 0.7, 16.0), (-4.0, 3.2, 10.0)), ((-2.7, 0.8, 15.4), (-4.0, 3.3, 10.0)), (52, 50), "out", 0.015, kick=[T_JUMP, 0.5],
      note="Mid-JUMP over the puddle"),
    S(T_YOU, T_MR, ((15.0, 5.0, 25.0), (-2, 3, 3)), ((12.0, 4.7, 22.0), (-2, 3, 3)), (60, 58), "linear", 0.012, kick=[T_AGAIN, 0.4],
      note="Slow push past the frozen town"),
    S(T_MR, T_HE, ((19.5, 4.6, 26.0), (12.4, 2.8, 14.6)), ((18.8, 4.4, 24.6), (12.4, 2.8, 14.6)), (54, 50), "out", 0.012, kick=[T_BIKE, 0.5],
      note="Mr. Tom frozen halfway off his BIKE"),
    S(T_HE, T_BUT, ((14.4, 6.8, 21.5), (12.6, 5.4, 15.2)), ((14.2, 6.7, 20.7), (12.6, 5.4, 15.2)), (42, 40), "linear", 0.01, kick=[T_HOUR, 0.4],
      note="A whole HOUR: a bird lands on his helmet"),
    S(T_BUT, T_SO, ((2.0, 3.4, 7.0), (2.0, 3.2, 2.0)), ((2.0, 3.35, 6.3), (2.0, 3.2, 2.0)), (40, 36), "out", 0.012,
      note="Ava, frozen and furious"),
    S(T_SO, T_SHE, ((-14.0, 15.0, 22.0), (3, 1, -4)), ((-13.0, 14.5, 21.0), (4, 1, -6)), (58, 56), "linear", 0.012, light="day",
      note="Noon: Ava sneaks between the frozen people"),
    S(T_SHE, T_TOOK, None, None, (54, 54), "linear", 0.02, keys=climb, note="She climbs the tower"),
    S(T_TOOK, T_NOW, ((4.6, 33.4, 2.0), (0, 32.6, -10)), ((4.0, 33.4, 0.8), (0, 32.6, -10)), (46, 42), "out", 0.03, kick=[T_BELL, 0.6],
      note="...and took the BELL"),
    S(T_NOW, T_WHICH, ((2.5, 1.4, 14.0), (0, 32.4, -9.2)), ((2.4, 1.6, 12.0), (0, 32.4, -9.2)), (30, 26), "out", 0.02,
      note="Low angle: Ava on top of the tower with the bell"),
    S(T_WHICH, T_DAY1, ((0, 11.0, 30.0), (0, 3, 0)), ((0, 17.0, 40.0), (0, 3, 0)), (58, 60), "out", 0.015, kick=[T_UNF, 0.5],
      note="Nobody can ever UNFREEZE: pull back over the frozen plaza"),
    S(T_DAY1, T_DAY2, ((-15.8, 4.4, 21.0), (-18.0, 2.8, 11.4)), ((-16.2, 4.3, 20.0), (-18.0, 2.8, 11.4)), (48, 44), "out", 0.015,
      kick=[T_ICE, 0.5], note="Day one: everybody's ICE CREAM"),
    S(T_DAY2, T_WEEKS_S, None, None, (52, 52), "linear", 0.02, keys=race, kick=[T_RACE, 0.5],
      note="Day two: she wins every RACE against frozen runners"),
    S(T_WEEKS_S, T_AVA_END, ((1.2, 3.6, 1.2), (-1.6, 3.0, -7.0)), ((1.1, 3.5, 0.2), (-1.6, 3.0, -7.0)), (48, 44), "out", 0.012,
      kick=[T_WEEKS, 0.5], note="DAY 21"),
    S(T_AVA_END, D, ((0, 5.0, 14.0), (0, 2.6, 2.0)), ((0, 9.0, 21.0), (0, 2.6, 2.0)), (54, 58), "inOut", 0.012, kick=[T_BORED, 0.4],
      note="Ava, alone and BORED, in the frozen town"),
]

# a frozen world must look still: almost no handheld shake once everybody froze
for sh in SHOTS:
    if sh["t0"] >= F - 0.5:
        sh["shake"] = min(sh["shake"], 0.004)
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "ding": [w(8) - 0.05, T_AGAIN],
    "hit": [F],
    "pop": [T_BITE, T_SNEEZE, T_JUMP, T_BIKE, T_HOUR, T_BELL, T_ICE, T_RACE, T_WEEKS, T_BORED],
    "rise": [[T_SHE, T_TOOK]],
}

QA_OK = [("camera", T_RACE - 0.3, T_RACE + 0.3, "the finish-line pole sweeps past the lens"), ("ava", T_SHE, T_TOOK, "climbing the tower ladder"), ("ava", T_TOOK, T_DAY1, "standing in the belfry next to the bell")]
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=QA_OK)
