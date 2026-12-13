import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARK = (600, 600)

# ------------------------------------------------------------------ beats (word index -> time)
T_BAKERY, T_SCHOOL, T_EVEN, T_BUT = w(10), w(14), w(18), w(24)
T_SO, T_BLUE = w(28), w(36)
T_NEXT, T_MAYOR, T_HOUR, T_LEAVE = w(37), w(48), w(52), w(59)
T_STORE, T_OUT = w(65), w(69)
T_ROSA, T_MIXED, T_TOGETHER = w(73), w(77), w(82)
T_PAINTS, T_FINISHED, T_NOW, T_AND, T_LEO = w(83), w(91), w(95), w(101), w(104)

# ------------------------------------------------------------------ props (one item per hand)
PAINTING = [[T_SO, T_NEXT], [T_PAINTS, T_FINISHED]]
leo_props = [
    P("Right Arm", "Block", [0.22, 1.4, 0.22], [0, -1.6, -0.4], (150, 100, 60), [60, 0, 0], show=PAINTING),          # roller handle
    P("Right Arm", "Cylinder", [2.4, 0.8, 0.8], [0, -2.0, -1.2], (60, 120, 235), show=[[T_SO, T_NEXT]]),            # blue roller
    P("Right Arm", "Cylinder", [2.4, 0.8, 0.8], [0, -2.0, -1.2], PINK, show=[[T_PAINTS, T_FINISHED]]),               # pink roller
]
rosa_props = [P("Right Arm", "Cylinder", [1.0, 1.0, 1.0], [0, -1.55, 0], PINK, [0, 0, 90], show=[[T_TOGETHER, T_PAINTS]]),   # pink bucket
              P("Right Arm", "Block", [1.05, 0.1, 0.1], [0, -1.05, 0], (60, 60, 65), show=[[T_TOGETHER, T_PAINTS]])]
mayor_props = [P("Right Arm", "Cylinder", [0.3, 1.0, 1.0], [0, -1.2, 0], (240, 210, 60), mat="Metal", show=[[T_HOUR, T_LEAVE]]),   # pocket watch gripped in the raised hand
               P("Right Arm", "Cylinder", [0.34, 0.8, 0.8], [0, -1.2, 0], (250, 250, 245), show=[[T_HOUR, T_LEAVE]]),
               P("Right Arm", "Block", [0.08, 0.32, 0.06], [-0.18, -1.2, -0.05], (30, 30, 35), show=[[T_HOUR, T_LEAVE]])]

LEO_TOP = dict(top=hoodie((40, 90, 200), graphic=logo_star((250, 250, 250))), bottom=jeans((40, 50, 80)),
               shoes=sneakers((250, 250, 250), accent=(40, 90, 200)), hair=hair_spiky((60, 40, 25)))
CAST = {
    "leo": dressed("Leo", "c", **LEO_TOP, extras=[[*leo_props], watch((40, 40, 45), arm="Left Arm")]),
    "leo_pink": dressed("Leo", (255, 160, 205), top=hoodie((255, 120, 185), graphic=logo_star((255, 200, 225))), bottom=jeans((240, 110, 170)),
                        shoes=sneakers((255, 150, 200), accent=(240, 100, 170)), hair=hair_spiky((235, 100, 165)),
                        extras=[[P("Head", "Ball", [0.35, 0.3, 0.1], [0.45, 0.2, -0.62], (230, 90, 160)),           # paint drips
                                 P("Torso", "Ball", [0.5, 0.4, 0.1], [-0.5, -0.4, -0.55], (230, 90, 160))]]),
    "rosa": dressed("Rosa", "a", top=dress_top((240, 200, 60), belt=(250, 250, 250)), bottom=shorts((240, 200, 60), skin_legs=False),
                    shoes=dress_shoes((250, 250, 250)), hair=long_hair((40, 25, 20)), extras=[necklace(), bow((230, 60, 120)), rosa_props]),
    "mayor": dressed("Mayor", "d", top=buttoned((40, 40, 50), buttons=(230, 200, 80), collar=(250, 250, 250), tie=(230, 90, 150)),
                     bottom=slacks((40, 40, 50)), shoes=dress_shoes(), hair=top_hat((30, 30, 35), band=(230, 90, 150)),
                     extras=[mustache((230, 230, 235)), badge(), mayor_props]),
    "clerk": dressed("Clerk", "b", top=tshirt((60, 60, 70)), bottom=slacks((40, 40, 45)), shoes=sneakers((40, 40, 45)),
                     hair=cap_hat((60, 60, 70), logo=(250, 250, 250)), extras=[apron((230, 230, 225))]),
    "baker": dressed("Baker", "a", top=buttoned((250, 250, 250), collar=(250, 250, 250), pocket=False), bottom=slacks((70, 70, 80)),
                     shoes=dress_shoes(), hair=[P("Head", "Cylinder", [1.0, 1.2, 1.2], [0, 1.0, 0], (250, 250, 250), [0, 0, 90]),
                                                P("Head", "Ball", [1.5, 0.9, 1.5], [0, 1.6, 0], (250, 250, 250))],
                     extras=[apron((255, 150, 195)), beard((200, 120, 60))]),
    "kid": dressed("Kid", "e", 0.7, top=tshirt((255, 150, 195), graphic=logo_heart((250, 250, 250))), bottom=shorts((40, 40, 55)),
                   shoes=sneakers((250, 250, 250), accent=(240, 70, 60)), hair=pigtails((240, 200, 110), tie=(240, 80, 120)),
                   extras=[backpack((240, 80, 150))]),
    "cop": dressed("Officer", "b", top=buttoned((255, 150, 195), buttons=(230, 200, 80), collar=(255, 150, 195), short=True), bottom=slacks((30, 40, 80)),
                   shoes=boots((25, 25, 30)), hair=cap_hat((30, 40, 80), logo=(230, 200, 80)), extras=[badge(), sunglasses(), belt((25, 25, 30))]),
    "c1": dressed("Neighbour", "d", top=hoodie((150, 80, 200)), bottom=jeans((40, 50, 80)), shoes=sneakers((250, 250, 250)), hair=curly((30, 25, 20))),
    "c2": dressed("Neighbour", "b", top=jacket((60, 150, 90), inner=(250, 250, 250)), bottom=jeans((60, 60, 70)), shoes=boots((110, 70, 40)),
                  hair=ponytail((200, 80, 40)), extras=[scarf((240, 200, 60))]),
    "c3": dressed("Grandpa", "a", top=buttoned((170, 60, 60), collar=(240, 235, 220)), bottom=slacks((80, 80, 90)), shoes=dress_shoes((60, 40, 30)),
                  hair=bald_ring((230, 230, 235)), extras=[glasses(), mustache((230, 230, 235))]),
    "c4": dressed("Neighbour", "e", top=tshirt((250, 120, 40)), bottom=shorts((40, 40, 55)), shoes=sneakers((40, 40, 45)), hair=beanie((40, 160, 200))),
    "c5": dressed("Neighbour", "c", top=longsleeve((240, 240, 240), cuffs=(200, 60, 60)), bottom=jeans((60, 80, 140)), shoes=sneakers((200, 60, 60)),
                  hair=bun((120, 80, 50)), extras=[glasses((40, 40, 40))]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


def show(*segs):
    keys = []
    for (t0, t1, p, yaw, beats) in segs:
        if not keys and t0 > 0:
            keys.append(park(0))
        for i, (t, a, f) in enumerate(beats):
            keys.append(K(t, p, yaw, a, f, cut=(i == 0)))
        if t1 < D + 1:
            keys.append(park(t1))
    return keys


# lawn crowd (morning): two rows facing the house, 4.4+ studs apart
CROWD = {"c1": (-6.6, 1.8), "c2": (-2.2, 2.4), "c3": (2.2, 2.4), "c4": (6.6, 1.8), "baker": (-4.4, 6.6), "kid": (0.0, 6.6), "cop": (4.4, 6.6)}
TRACKS = {
    "baker": show((T_BAKERY, T_SCHOOL, (BAKERY + 3.0, -6.0), 180, [(T_BAKERY, "wave", "happy")]),
                  (T_NEXT, T_MAYOR, (CROWD["baker"]), -15, [(T_NEXT, "handsHips", "angry")])),
    "kid": show((T_SCHOOL, T_EVEN, (SCHOOL - 3.0, -5.6), 180, [(T_SCHOOL, "waveHigh", "happy")]),
                (T_NEXT, T_MAYOR, (CROWD["kid"]), 0, [(T_NEXT, "idle", "shocked")])),
    "cop": show((T_EVEN, T_BUT, (POLICE - 3.0, -5.0), 180, [(T_EVEN, "handsHips", "smug")]),
                (T_NEXT, T_MAYOR, (CROWD["cop"]), 15, [(T_NEXT, "handsHips", "angry")])),
    "leo": [park(0),
            K(T_BUT, (LEO, -1.0), 180, "handsHips", "angry", cut=True),
            K(T_SO, (LEO - 4.0, -4.3), 20, "wave", "evil", cut=True),                       # night: rolling blue paint on the wall
            K(T_NEXT, (LEO, -4.2), 180, "shockedPose", "shocked", cut=True, frz=True),                 # morning: opens the door to a crowd
            K(T_MAYOR, (LEO - 2.6, -2.0), -125, "idle", "nervous", cut=True, frz=True),
            K(T_LEAVE, (LEO - 2.6, -2.0), -125, "shockedPose", "scared"),
            K(T_STORE, (STORE - 4.8, -2.6), 225, "idle", "worried", cut=True),
            K(T_OUT, (STORE - 4.8, -2.6), 225, "shockedPose", "sad"),
            K(T_ROSA, (ROSA + 3.4, -0.6), 145, "idle", "sad", cut=True),
            K(T_TOGETHER, (ROSA + 3.4, -0.6), 145, "idle", "happy"),
            K(T_PAINTS, (LEO + 3.6, -4.3), -20, "wave", "determined", cut=True),            # painting fast (pink roller)
            K(T_FINISHED, (LEO - 2.9, -1.0), 210, "proud", "happy", cut=True),
            park(T_NOW)],
    "leo_pink": [park(0), K(T_AND, (LEO, -1.0), 180, "shockedPose", "shocked", cut=True),
                 K(T_LEO, (LEO, -1.0), 180, "proud", "awkward")],
    "mayor": show((T_MAYOR, T_STORE, (LEO + 2.6, -2.0), 125, [(T_MAYOR, "handsHips", "angry"), (T_HOUR, "raiseRight", "angry"),
                                                           (T_LEAVE, "pointLeft", "angry")]),
                  (T_FINISHED, T_NOW, (LEO + 2.9, -1.0), 150, [(T_FINISHED, "laugh", "happy")])),
    "clerk": show((T_STORE, T_ROSA, (STORE + 1.6, -10.0), 150, [(T_STORE, "idle", "bored"), (T_OUT, "handsHips", "awkward")])),
    "rosa": show((T_ROSA, T_PAINTS, (ROSA - 1.4, -1.0), 205, [(T_ROSA, "idle", "mischievous"), (T_MIXED, "holdTray", "happy"),
                                                             (T_TOGETHER, "raiseRight", "grin")])),
}
for k in ("c1", "c2", "c3", "c4"):
    TRACKS[k] = show((T_NEXT, T_MAYOR, CROWD[k], 0, [(T_NEXT, "handsHips", "angry")]))


def push(cx, ly, lz, d, h, dd=1.0, dx=0.0):
    return ((cx + dx, h, lz + d), (cx, ly, lz)), ((cx + dx, h - 0.1, lz + d - dd), (cx, ly, lz))

SHOTS = [
    S(0.0, T_BAKERY, None, None, (60, 60), "linear", 0.01, keys=[CK(0.0, (-40, 6.5, 22), (-40, 5.0, -4.0), 60),
                                                              CK(T_BAKERY, (14, 6.5, 22), (14, 5.0, -4.0), 60)],
      note="Hook: pan along a street of PINK houses"),
    S(T_BAKERY, T_SCHOOL, *push(BAKERY, 5.0, -8.0, 17.0, 4.6, 1.0), (60, 58), "out", 0.012, kick=[T_BAKERY + 0.4, 0.5],
      note="The pink bakery, the baker waves"),
    S(T_SCHOOL, T_EVEN, *push(SCHOOL, 6.0, -8.0, 20.0, 4.8, 1.0), (60, 58), "out", 0.012,
      note="The pink school, a kid waves"),
    S(T_EVEN, T_BUT, *push(POLICE + 2.0, 5.0, -6.0, 19.0, 4.6, 1.0), (60, 58), "out", 0.012, kick=[w(23), 0.6],
      note="Even the police station (and car) is pink"),
    S(T_BUT, T_SO, *push(LEO, 3.4, -1.0, 9.0, 3.8, 0.6), (50, 46), "out", 0.012, kick=[w(26), 0.6],
      note="Leo, arms on hips, hates pink"),
    S(T_SO, T_NEXT, ((LEO + 6.0, 4.2, 8.0), (LEO - 3.0, 4.0, -5.0)), ((LEO + 5.4, 4.2, 7.2), (LEO - 3.0, 4.0, -5.0)), (58, 56), "linear", 0.012,
      kick=[T_BLUE, 0.7], note="Leo rolls paint on his house; at 'blue' it turns BLUE"),
    S(T_NEXT, T_MAYOR, ((LEO + 17.0, 11.0, 22.0), (LEO, 3.0, 0.0)), ((LEO + 16.0, 10.6, 20.5), (LEO, 3.0, 0.0)), (60, 58), "out", 0.012,
      kick=[w(42), 0.5], note="Morning: the whole town on his lawn, Leo shocked at the door"),
    S(T_MAYOR, T_STORE, *push(LEO, 3.6, -2.0, 20.0, 5.0, 1.0), (62, 60), "out", 0.012, kick=[T_HOUR, 0.5],
      note="The mayor holds up a watch: ONE HOUR, then points: leave town"),
    S(T_STORE, T_ROSA, *push(STORE - 3.4, 3.8, -6.0, 19.0, 5.0, 0.8), (60, 58), "out", 0.012, kick=[T_OUT, 0.6],
      note="Paint store: PINK SOLD OUT, Leo shocked"),
    S(T_ROSA, T_PAINTS, *push(ROSA + 0.9, 3.6, -0.8, 20.0, 5.0, 0.8), (60, 58), "out", 0.012, kick=[T_TOGETHER, 0.6],
      note="Rosa: red + white buckets -> she holds up a PINK bucket"),
    S(T_PAINTS, T_FINISHED, ((LEO - 5.0, 4.4, 8.0), (LEO + 3.0, 4.0, -5.0)), ((LEO - 4.4, 4.4, 7.0), (LEO + 3.0, 4.0, -5.0)), (58, 56), "linear", 0.01,
      note="Leo paints fast, the house half pink"),
    S(T_FINISHED, T_NOW, *push(LEO, 4.0, -1.0, 20.0, 5.2, 1.0), (62, 60), "out", 0.012, kick=[w(94), 0.6],
      note="Finished just in time: pink house, the mayor laughs, Leo proud"),
    S(T_NOW, T_AND, *push(LEO, 6.0, HZ, 30.0, 6.5, 2.0), (58, 56), "out", 0.012,
      note="The house is pink again"),
    S(T_AND, D, *push(LEO, 3.2, -1.0, 9.5, 3.8, 0.8), (50, 46), "out", 0.01, kick=[T_LEO, 0.8],
      note="...and so is Leo: Leo is completely pink"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "pop": [T_BLUE, T_HOUR, T_TOGETHER, T_FINISHED, T_LEO],
    "ding": [T_HOUR, T_TOGETHER],
    "hit": [w(42), T_OUT, T_LEAVE, T_AND],
}
st.save(CAST, TRACKS, SHOTS, SFX)
