import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARK = (600, 600)
SPY = 700.0
S_ = SCHOOL

# ------------------------------------------------------------------ beats
T_LITTLE, T_TEETH, T_UP, T_COOK, T_UP2, T_ROOF = w(10), w(18), w(22), w(25), w(30), w(33)
T_BUT, T_UNTIL, T_MAX, T_BILL, T_AND, T_SHOT = w(34), w(41), w(43), w(51), w(52), w(54)
T_BIRDS, T_PLANES, T_ALL, T_SPACE, T_ONLY = w(59), w(62), w(65), w(69), w(70)
T_SO, T_YELL, T_AND2, T_IM, T_BILL2, T_HE, T_SPLASH = w(77), w(81), w(85), w(88), w(91), w(92), w(99)
T_OUT, T_THAT, T_AND3, T_FLOATED = w(105), w(110), w(114), w(116)
T_SO4, T_LILY, T_LIKE, T_BALLOON = w(120), w(122), w(127), w(129)
END = D + 1

# ------------------------------------------------------------------ props (one item per hand, held IN the hand)
TOOTH = [[T_TEETH, T_COOK]]
CASH = [[T_BILL - 0.1, T_AND]]
BOWL = [[T_COOK, T_BUT]]

CAST = {
    "max": dressed("Max", "d", 0.8, top=hoodie((230, 50, 50), graphic=logo_number((255, 255, 255), (230, 50, 50))), bottom=track_pants((30, 30, 40)),
                   shoes=sneakers((250, 250, 250), accent=(230, 50, 50)), hair=cap_hat((30, 30, 40), backwards=True),
                   extras=[necklace(), [P("Right Leg", "Block", [0.08, 5.0, 0.08], [0, -3.4, 0], (250, 250, 250), show=[[T_SO4, END]]),      # balloon string
                                        P("Head", "Ball", [0.35, 0.45, 0.35], [0.5, 0.9, -0.3], (120, 190, 255), show=[[T_OUT, T_SO4]]),   # pond water dripping
                                        P("Head", "Ball", [0.3, 0.4, 0.3], [-0.45, 0.7, -0.55], (120, 190, 255), show=[[T_OUT, T_SO4]]),
                                        P("Right Arm", "Block", [0.55, 0.3, 1.0], [0, -1.15, 0], (90, 170, 90), show=CASH),
                                        P("Right Arm", "Block", [0.58, 0.12, 0.6], [0, -1.15, 0], (230, 230, 230), show=CASH)]]),
    "lily": dressed("Lily", "d", 0.72, top=dress_top((160, 90, 220), belt=(250, 250, 250)), bottom=shorts((160, 90, 220), skin_legs=False),
                    shoes=sneakers((250, 250, 250), accent=(160, 90, 220)), hair=ponytail((40, 25, 20)), extras=[bow((255, 120, 180)), glasses((40, 40, 45))]),
    "k1": dressed("Classmate", "a", 0.72, top=tshirt((60, 160, 230), graphic=logo_star((250, 250, 250))), bottom=shorts((40, 40, 55)),
                  shoes=sneakers((250, 250, 250)), hair=curly((200, 120, 50)), extras=[backpack((240, 180, 40))]),
    "k2": dressed("Classmate", "e", 0.72, top=hoodie((80, 190, 110)), bottom=jeans((50, 60, 90)), shoes=sneakers((40, 40, 45)),
                  hair=pigtails((20, 20, 25), tie=(255, 220, 60)), extras=[backpack((230, 80, 140))]),
    "k3": dressed("Classmate", "b", 0.72, top=overalls((60, 90, 170), (250, 200, 60)), bottom=jeans((60, 90, 170), cuffs=False),
                  shoes=sneakers((200, 60, 60)), hair=buzz((60, 40, 25)), extras=[headphones()]),
    "girl": dressed("Girl", "e", 0.75, top=tshirt((255, 160, 60), graphic=logo_heart((255, 255, 255))), bottom=shorts((60, 120, 200)),
                    shoes=sneakers((250, 250, 250), accent=(255, 160, 60)), hair=bun((30, 20, 15)), extras=[bow((60, 200, 220))]),
    "teeth": dressed("Kid", "b", 0.7, top=longsleeve((90, 140, 230), cuffs=(250, 250, 250)), bottom=track_pants((90, 140, 230)),
                     shoes=sneakers((250, 250, 250)), hair=hair_spiky((240, 200, 100)),
                     extras=[[P("Right Arm", "Block", [0.2, 1.1, 0.2], [0, -1.4, 0], (60, 200, 220), show=TOOTH),                 # toothbrush
                              P("Right Arm", "Block", [0.26, 0.35, 0.4], [0, -1.95, -0.12], (250, 250, 250), show=TOOTH)]]),
    "dad": dressed("Dad", "c", top=buttoned((240, 240, 235), collar=(250, 250, 250), tie=(60, 90, 170)), bottom=slacks((70, 70, 80)),
                   shoes=dress_shoes(), hair=hair_side_part((40, 30, 25)), extras=[glasses(), mustache((40, 30, 25)),
                   [P("Left Arm", "Cylinder", [0.9, 1.1, 1.1], [0, -1.15, 0], (250, 250, 250), [0, 0, 90], show=BOWL),          # bowl of green mush
                    P("Left Arm", "Ball", [1.0, 0.5, 1.0], [0, -0.65, 0], (120, 190, 60), show=BOWL)]]),
    "mom": dressed("Mom", "a", top=dress_top((240, 90, 90), belt=(250, 250, 250)), bottom=shorts((240, 90, 90), skin_legs=False),
                   shoes=dress_shoes((250, 250, 250)), hair=long_hair((200, 120, 50)), extras=[apron((250, 250, 250)), necklace()]),
    "f1": dressed("Mailman", "b", top=buttoned((70, 110, 180), collar=(70, 110, 180), short=True), bottom=shorts((40, 60, 110)),
                  shoes=boots((30, 30, 30)), hair=cap_hat((40, 60, 110), logo=(250, 250, 250)), extras=[[P("Torso", "Block", [1.6, 1.4, 0.6], [1.0, -0.3, 0.6], (140, 100, 60))]]),
    "f2": dressed("Grandpa", "a", top=longsleeve((150, 60, 60), cuffs=(120, 40, 40)), bottom=slacks((80, 80, 90)), shoes=dress_shoes((60, 40, 30)),
                  hair=bald_ring((230, 230, 235)), extras=[glasses(), mustache((230, 230, 235))]),
    "f3": dressed("Neighbour", "e", top=jacket((250, 200, 50), inner=(40, 40, 45)), bottom=jeans((40, 50, 80)), shoes=sneakers((40, 40, 45)),
                  hair=afro((25, 20, 15)), extras=[sunglasses()]),
    "f4": dressed("Lady", "c", top=hoodie((240, 120, 200), graphic=logo_heart((250, 250, 250))), bottom=track_pants((60, 60, 70)),
                  shoes=sneakers((250, 250, 250)), hair=long_hair((240, 220, 130)), extras=[headphones((40, 40, 45))]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


def show(*segs):
    keys = []
    for (t0, t1, p, yaw, beats) in segs:
        if not keys and t0 > 0:
            keys.append(park(0))
        for i, b in enumerate(beats):
            t, a, f = b[0], b[1], b[2]
            pp = b[3] if len(b) > 3 else p
            keys.append(K(t, pp, yaw, a, f, cut=(i == 0)))
        if t1 < D + 1:
            keys.append(park(t1))
    return keys


H = {x: x for x in (-150, -124, -98, -72, -46)}
FLOAT_TO = T_UNTIL          # the street floaters stay up until Max's part
TRACKS = {
    # hook: the street full of floating liars (they stay up through the aerial)
    "f1": show((0, FLOAT_TO, None, 175, [(0, "shockedPose", "nervous", (-141, 3.2, 0.8))])),
    "f2": show((0, FLOAT_TO, None, 190, [(0, "lookUp", "awkward", (-136, 10.5, 0.2))])),
    "f3": show((0, FLOAT_TO, None, 170, [(0, "handsHips", "smirk", (-131, 6.0, 0.8))])),
    "f4": show((0, FLOAT_TO, None, 185, [(0, "waveHigh", "blush", (-126, 13.0, 0.2))])),
    "girl": show((T_LITTLE, FLOAT_TO, None, 180, [(T_LITTLE, "idle", "awkward", (-95.5, 0.0, -0.5)), (T_LITTLE + 0.25, "handsHips", "blush", (-95.5, 1.6, -0.5))])),
    "teeth": [park(0), K(T_TEETH, (-74.5, -0.5), 180, "talk", "grin", cut=True),
              K(T_UP, (-74.5, 0.0, -0.5), 180, "talk", "cheeky"), K(T_UP + 0.6, (-74.5, 4.8, -0.5), 180, "shockedPose", "shocked"),
              K(T_COOK - 0.01, (-74.5, 5.2, -0.5), 180, "shockedPose", "nervous"), K(FLOAT_TO, (-74.5, 5.2, -0.5), 180, "shockedPose", "nervous"), park(FLOAT_TO)],
    "dad": [park(0), K(T_COOK, (-49.0, -1.0), 215, "talk", "happy", cut=True),
            K(T_UP2, (-49.0, 0.0, -1.0), 215, "talk", "nervous"), K(T_UP2 + 0.7, (-49.0, 11.0, -1.0), 200, "shockedPose", "scared"),
            K(FLOAT_TO, (-49.0, 11.4, -1.0), 200, "shockedPose", "scared"), park(FLOAT_TO)],
    "mom": show((T_COOK, T_BUT, (-43.5, -1.0), 145, [(T_COOK, "handsHips", "suspicious"), (T_UP2 + 0.3, "lookUp", "annoyed")])),
    # Max
    "max": [park(0),
            K(T_UNTIL, (S_, -2.0), 180, "proud", "smirk", cut=True),
            K(T_MAX, (S_, -1.5), 180, "talk", "cool", cut=True),
            K(T_BILL - 0.1, (S_, -1.5), 180, "raiseRight", "cool"),
            K(T_AND, (S_, -1.5), 180, "idle", "smug", cut=True),
            K(T_SHOT, (S_, 0.0, -1.5), 180, "shockedPose", "shocked"),
            K(T_BIRDS - 0.02, (S_, 72.0, -1.5), 180, "shockedPose", "scared"),
            K(T_BIRDS, (S_, 86.0, -1.5), 180, "waveHigh", "scared", cut=True),
            K(T_PLANES - 0.02, (S_, 104.0, -1.5), 180, "waveHigh", "scared"),
            K(T_PLANES, (S_, 152.0, -1.5), 180, "shockedPose", "yelling", cut=True),
            K(T_ALL - 0.02, (S_, 168.0, -1.5), 180, "shockedPose", "yelling"),
            K(T_ALL, (S_, SPY - 1.0, 0.0), 180, "shockedPose", "amazed", cut=True),
            K(T_ONLY, (S_, SPY - 0.6, 0.0), 180, "tired", "crying"),
            K(T_SO, (S_, SPY - 0.4, 0.0), 180, "tired", "crying"),
            K(T_AND2, (S_, SPY - 0.4, 0.0), 180, "tired", "worried", cut=True),
            K(T_IM, (S_, SPY - 0.3, 0.0), 180, "shockedPose", "yelling"),
            K(T_HE, (1.0, 230.0, -8.0), 180, "dive", "scared", cut=True),
            K(T_SPLASH - 0.02, (1.0, 1.0, -8.0), 180, "dive", "scared"),
            K(T_SPLASH, (1.0, -1.9, -8.0), 180, "shockedPose", "dizzy", cut=True),
            K(T_OUT, (1.0, -1.0), 180, "handsHips", "smug", cut=True),
            K(T_THAT, (1.0, -1.0), 180, "talk", "cool"),
            K(T_FLOATED, (1.0, 0.0, -1.0), 180, "talk", "cool"),
            K(T_FLOATED + 0.5, (1.0, 2.5, -1.0), 180, "shockedPose", "shocked"),
            K(T_SO4 - 0.01, (1.0, 6.5, -1.0), 180, "shockedPose", "scared"),
            K(T_SO4, (S_ - 15.0, 6.4, 0.1), -140, "handsHips", "annoyed", cut=True),          # floating on a string behind Lily
            K(END, (S_ - 5.5, 6.4, 0.1), -140, "handsHips", "annoyed")],
    "k1": show((T_MAX, T_SO, (S_ - 3.8, 0.4), 225, [(T_MAX, "idle", "bored"), (T_BILL, "shockedPose", "starstruck"), (T_SHOT, "lookUp", "shocked")]),
               (T_SO4, END, (S_ + 2.2, -6.4), 150, [(T_SO4, "laugh", "laugh")])),
    "k2": show((T_MAX, T_SO, (S_ + 3.8, 0.4), 135, [(T_MAX, "handsHips", "skeptical"), (T_BILL, "shockedPose", "amazed"), (T_SHOT, "lookUp", "gasp")]),
               (T_SO4, END, (S_ - 2.2, -6.6), 165, [(T_SO4, "laugh", "laugh")])),
    "k3": show((T_MAX, T_SO, (S_ - 4.0, -4.6), 215, [(T_MAX, "idle", "smile"), (T_BILL, "laugh", "starstruck"), (T_SHOT, "lookUp", "shocked")])),
    "lily": show((T_SO, T_AND2, (S_ + 1.0, 0.5), 180, [(T_SO, "lookUp", "worried"), (T_YELL, "lookUp", "yelling")]),
                 (T_OUT, T_SO4, (6.6, -1.0), 145, [(T_OUT, "handsHips", "skeptical"), (T_FLOATED, "laugh", "laugh")]))[:-1] + [
                 K(T_SO4, (S_ - 15.0, -1.0), -90, "walk", "happy", cut=True), K(END, (S_ - 5.5, -1.0), -90, "walk", "happy")],
}


def push(cx, ly, lz, d, h, dd=1.0, dx=0.0):
    return ((cx + dx, h, lz + d), (cx, ly, lz)), ((cx + dx, h - 0.1, lz + d - dd), (cx, ly, lz))

SHOTS = [
    S(0.0, T_LITTLE, None, None, (60, 60), "out", 0.01, keys=[CK(0.0, (-133.5, 4.0, 27.0), (-133.5, 7.0, -4.0), 60),
                                                           CK(T_LITTLE, (-133.5, 5.0, 24.0), (-133.5, 7.5, -4.0), 60)], kick=[w(9), 0.6],
      note="Hook: a street of people FLOATING (liars) at different heights"),
    S(T_LITTLE, T_TEETH, *push(-95.5, 2.8, -0.5, 13.0, 2.4, 0.8), (54, 52), "out", 0.01, kick=[w(17), 0.6],
      note="A little lie: the girl floats a little, blushing"),
    S(T_TEETH, T_COOK, None, None, (52, 52), "out", 0.01, keys=[CK(T_TEETH, (-74.5, 3.4, 9.0), (-74.5, 2.6, -0.5), 52),
                                                             CK(T_UP, (-74.5, 3.4, 9.0), (-74.5, 2.6, -0.5), 52),
                                                             CK(T_UP + 0.6, (-74.5, 6.0, 10.5), (-74.5, 6.6, -0.5), 54),
                                                             CK(T_COOK, (-74.5, 6.2, 10.5), (-74.5, 6.8, -0.5), 54)], kick=[T_UP, 0.7],
      note="'I brushed my teeth!' (toothbrush) - UP he goes"),
    S(T_COOK, T_BUT, None, None, (60, 60), "out", 0.01, keys=[CK(T_COOK, (-46.2, 4.6, 15.0), (-46.2, 4.0, -1.0), 60),
                                                           CK(T_UP2, (-46.2, 4.6, 15.0), (-46.2, 4.0, -1.0), 60),
                                                           CK(T_UP2 + 0.7, (-46.2, 9.0, 20.0), (-46.2, 9.5, -3.0), 62),
                                                           CK(T_BUT, (-46.2, 9.2, 19.5), (-46.2, 9.6, -3.0), 62)], kick=[T_ROOF, 0.7],
      note="'I love your cooking, honey!' - dad shoots UP to the roof, mom unimpressed"),
    S(T_BUT, T_UNTIL, None, None, (60, 60), "linear", 0.008, keys=[CK(T_BUT, (-136, 11, 26), (-133, 7, -2), 60),
                                                                CK(T_UNTIL, (-60, 11, 26), (-63, 6, -2), 60)],
      note="Aerial along the street: liars floating everywhere"),
    S(T_UNTIL, T_MAX, *push(S_, 2.9, -2.0, 10.0, 3.4, 0.8), (48, 44), "out", 0.01, kick=[w(42), 0.8],
      note="...until MAX"),
    S(T_MAX, T_AND, *push(S_, 3.4, -1.6, 21.0, 4.6, 1.2), (60, 58), "out", 0.012, kick=[T_BILL, 0.8],
      note="Max tells his class he's a BILLIONAIRE (cash up); classmates amazed"),
    S(T_AND, T_BIRDS, None, None, (60, 64), "linear", 0.02, keys=[CK(T_AND, (S_, 2.5, 15.0), (S_, 4.0, -1.5), 60),
                                                               CK(T_SHOT, (S_, 2.5, 15.0), (S_, 5.0, -1.5), 60),
                                                               CK(T_SHOT + 0.6, (S_, 2.5, 15.0), (S_, 28.0, -1.5), 64),
                                                               CK(T_BIRDS, (S_, 2.5, 15.0), (S_, 80.0, -1.5), 64)], kick=[T_SHOT, 1.0],
      note="He SHOOTS straight into the sky; classmates look up"),
    S(T_BIRDS, T_PLANES, ((S_, 95.0, 12.0), (S_, 95.0, -2.0)), ((S_, 97.0, 11.0), (S_, 97.0, -2.0)), (60, 60), "linear", 0.02,
      note="Past the BIRDS"),
    S(T_PLANES, T_ALL, ((S_ + 4.0, 160.0, 20.0), (S_, 160.0, -6.0)), ((S_ + 4.0, 162.0, 19.0), (S_, 162.0, -6.0)), (62, 62), "linear", 0.02,
      note="Past the PLANES (a jet flies through)"),
    S(T_ALL, T_ONLY, ((S_, SPY + 3.0, 26.0), (S_, SPY - 4.0, -20.0)), ((S_, SPY + 1.5, 18.0), (S_, SPY - 2.0, -20.0)), (60, 58), "out", 0.006,
      kick=[T_SPACE, 0.8], note="All the way to SPACE: stars, Earth, moon"),
    S(T_ONLY, T_SO, *push(S_, SPY + 1.6, 0.0, 11.0, SPY + 2.0, 0.8), (50, 48), "out", 0.006,
      note="The only way down was the truth: Max crying in space"),
    S(T_SO, T_AND2, ((S_ + 2.4, 1.6, 8.5), (S_ + 1.0, 3.6, 0.0)), ((S_ + 2.2, 1.6, 7.6), (S_ + 1.0, 3.8, 0.0)), (56, 54), "out", 0.012,
      kick=[T_YELL, 0.8], note="Lily yells up at the sky"),
    S(T_AND2, T_HE, *push(S_, SPY + 1.7, 0.0, 9.5, SPY + 2.0, 0.6), (50, 46), "out", 0.012, kick=[T_BILL2, 1.0],
      note="Max SCREAMS 'I'm not a billionaire!'"),
    S(T_HE, T_SPLASH, None, None, (60, 60), "linear", 0.015, keys=[CK(T_HE, (1.0, 226.0, 1.0), (1.0, 231.5, -8.0), 58),
                                                                CK(T_SPLASH - 0.02, (1.0, 3.0, 4.0), (1.0, 2.5, -8.0), 58)],
      note="He falls all the way back down (through the clouds)"),
    S(T_SPLASH, T_OUT, *push(1.0, 1.4, -8.0, 16.0, 5.0, 1.0), (60, 56), "out", 0.02, kick=[T_SPLASH, 1.0],
      note="SPLASH into the duck pond, the ducks jump"),
    S(T_OUT, T_AND3, *push(3.8, 3.2, -1.0, 15.0, 4.2, 0.8), (60, 58), "out", 0.01, kick=[w(113), 0.6],
      note="Max climbs out: 'That didn't even hurt.' Lily skeptical"),
    S(T_AND3, T_SO4, None, None, (60, 62), "out", 0.012, keys=[CK(T_AND3, (3.8, 4.2, 14.0), (3.8, 3.2, -1.0), 60),
                                                              CK(T_SO4, (3.8, 7.5, 18.0), (2.5, 6.0, -1.0), 62)], kick=[T_FLOATED, 0.8],
      note="...and he floats right back UP"),
    S(T_SO4, T_LIKE, None, None, (58, 58), "linear", 0.008, keys=[CK(T_SO4, (S_ - 13.0, 5.2, 16.0), (S_ - 14.0, 5.6, -1.0), 60),
                                                               CK(T_LIKE, (S_ - 8.5, 5.4, 16.5), (S_ - 8.5, 5.8, -2.0), 60)],
      note="Now Lily walks Max to school on a string"),
    S(T_LIKE, D, None, None, (60, 62), "out", 0.01, keys=[CK(T_LIKE, (S_ - 4.2, 5.6, 17.0), (S_ - 4.2, 5.6, -3.0), 60),
                                                       CK(D, (S_ - 3.8, 6.4, 20.0), (S_ - 3.8, 5.8, -3.0), 62)], kick=[T_BALLOON, 1.0],
      note="...like a BALLOON (classmates laughing on the school steps) - THE END"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts + [T_SHOT, T_UP, T_UP2, T_FLOATED],
    "pop": [w(9), w(17), T_BILL, T_SPACE, T_BALLOON],
    "ding": [T_BILL, T_SPACE],
    "hit": [T_SPLASH, T_BILL2],
}
QA_OK = [("max", T_SPLASH, T_OUT, "landed in the duck pond, standing waist-deep in the water"),
         ("max", T_SO4, END + 1, "floating above Lily like a balloon on a string"), ("lily", T_SO4, END + 1, "holding Max like a balloon")]
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=QA_OK)
