import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARK = (600, 600)

# ------------------------------------------------------------------ beats
T_YOU, T_JOKE, T_GOOD, T_PIZZA, T_GREAT, T_CAR = w(7), w(11), w(12), w(18), w(19), w(25)
T_BUT, T_LEAST, T_HIS, T_NAPKIN = w(26), w(30), w(35), w(41)
T_SO, T_HE, T_MONEY, T_CASHIER, T_SIRENS = w(42), w(47), w(51), w(52), w(55)
T_BANNED_S, T_BANNED, T_EVERY = w(58), w(60), w(62)
T_THEN, T_IDEA, T_SHE, T_BANANA, T_SLIP_S, T_SLIP, T_FACE, T_CAKE = w(64), w(70), w(71), w(75), w(77), w(78), w(81), w(85)
T_TOWN, T_NOW, T_HE2, T_FALL, T_DAY = w(86), w(91), w(96), w(100), w(104)

# ------------------------------------------------------------------ props (one per hand)
def show_(a, b):
    return [[a, b]]
NAPKIN = show_(T_HIS + 0.6, T_SO)
CASH = show_(T_HE, T_CASHIER)
SLICE = show_(T_NOW, T_HE2)
CAKEFACE = show_(T_CAKE, T_NOW)
gary_props = [
    P("Right Arm", "Block", [0.9, 0.06, 0.9], [0, -1.45, 0], (250, 250, 250), [0, 45, 0], show=NAPKIN),                 # one napkin
    P("Right Arm", "Block", [0.55, 0.3, 1.0], [0, -1.35, 0], (90, 170, 90), show=CASH),                                 # wad of cash
    P("Right Arm", "Block", [0.58, 0.12, 0.6], [0, -1.35, 0], (230, 230, 230), show=CASH),
    P("Right Arm", "Block", [0.25, 0.9, 1.0], [0, -1.55, 0], (240, 190, 90), show=SLICE),                               # pizza slice
    P("Right Arm", "Block", [0.27, 0.75, 0.8], [0, -1.6, 0], (230, 90, 50), show=SLICE),
    P("Head", "Block", [1.4, 0.35, 1.4], [0, 0.72, 0], (255, 245, 235), show=CAKEFACE),                                # frosting on his head
    P("Head", "Ball", [0.55, 0.45, 0.45], [-0.55, 0.82, -0.3], (255, 190, 210), show=CAKEFACE),
    P("Head", "Ball", [0.5, 0.4, 0.4], [0.5, 0.9, 0.2], (255, 190, 210), show=CAKEFACE),
    P("Head", "Ball", [0.4, 0.4, 0.4], [0, 1.05, 0], (220, 30, 50), show=CAKEFACE),                                    # cherry
    P("Head", "Ball", [0.3, 0.25, 0.1], [-0.58, -0.3, -0.62], (255, 245, 235), show=CAKEFACE),                       # frosting on the cheeks
    P("Head", "Ball", [0.25, 0.22, 0.1], [0.55, -0.22, -0.62], (255, 190, 210), show=CAKEFACE),
    P("Torso", "Block", [1.6, 0.6, 0.08], [0.1, 0.5, -0.55], (255, 245, 235), show=CAKEFACE),
]
IDEA = show_(T_IDEA, T_SHE)
PEEL = show_(T_SHE, T_SLIP_S)
mia_props = [
    P("Head", "Ball", [0.8, 0.8, 0.8], [0, 1.9, 0], (255, 235, 90), mat="Neon", show=IDEA),                            # idea light bulb
    P("Head", "Block", [0.4, 0.3, 0.4], [0, 1.45, 0], (170, 170, 175), mat="Metal", show=IDEA),
    P("Right Arm", "Block", [0.3, 0.3, 0.9], [0, -1.35, 0], (245, 215, 60), show=PEEL),                                # banana peel
    P("Right Arm", "Block", [0.22, 0.7, 0.22], [0.25, -1.75, -0.2], (245, 215, 60), [0, 0, -25], show=PEEL),
    P("Right Arm", "Block", [0.22, 0.7, 0.22], [-0.25, -1.75, 0.2], (245, 215, 60), [0, 0, 25], show=PEEL),
]
BOX = show_(T_GOOD, T_GREAT)
KEYS = show_(T_GREAT, T_BUT)

CAST = {
    "gary": dressed("Gary", "b", top=longsleeve((150, 120, 85), cuffs=(120, 95, 65)), bottom=slacks((190, 170, 130)),
                    shoes=dress_shoes((80, 55, 35)), hair=bald_ring((110, 80, 50)),
                    extras=[glasses((60, 40, 30)), mustache((110, 80, 50)), belt(), gary_props]),
    "mia": dressed("Mia", "b", 0.68, top=overalls((240, 170, 40), (60, 160, 240)), bottom=jeans((240, 170, 40), cuffs=False),
                   shoes=sneakers((250, 250, 250), accent=(60, 160, 240)), hair=pigtails((110, 80, 50), tie=(240, 80, 120)),
                   extras=[bow((240, 80, 120)), mia_props]),
    "cashier": dressed("Cashier", "e", top=tshirt((250, 250, 250), graphic=logo_circle((200, 50, 40))), bottom=slacks((40, 40, 45)),
                       shoes=sneakers((40, 40, 45)), hair=cap_hat((200, 50, 40), logo=(250, 250, 250)),
                       extras=[apron((200, 50, 40)), [P("Torso", "Block", [0.5, 0.2, 0.05], [0.5, 0.55, -0.6], (250, 250, 250))]]),
    "kid": dressed("Kid", "c", 0.7, top=hoodie((60, 120, 230), graphic=logo_number((250, 250, 250), (60, 120, 230))), bottom=shorts((40, 40, 55)),
                   shoes=sneakers((250, 250, 250), accent=(240, 70, 60)), hair=cap_hat((240, 70, 60), backwards=True),
                   extras=[[P("Right Arm", "Block", [0.35, 1.5, 1.5], [0, -1.3, 0], (240, 225, 200), show=BOX),
                            P("Right Arm", "Block", [0.37, 0.6, 0.6], [0, -1.3, 0], (200, 50, 40), show=BOX)]]),
    "lady": dressed("Winner", "a", top=dress_top((40, 180, 170), belt=(250, 250, 250)), bottom=shorts((40, 180, 170), skin_legs=False),
                    shoes=dress_shoes((250, 250, 250)), hair=long_hair((240, 200, 110)),
                    extras=[sunglasses(), necklace(), [P("Right Arm", "Block", [0.2, 0.6, 0.4], [0, -1.35, 0], (210, 210, 215), mat="Metal", show=KEYS),
                                                       P("Right Arm", "Ball", [0.4, 0.4, 0.4], [0, -1.75, 0], (220, 30, 40), show=KEYS)]]),
    "sales": dressed("Salesman", "d", top=buttoned((90, 95, 110), buttons=(230, 200, 80), collar=(250, 250, 250), tie=(220, 40, 50)),
                     bottom=slacks((90, 95, 110)), shoes=dress_shoes(), hair=hair_side_part((20, 20, 25)),
                     extras=[watch((230, 200, 80), arm="Left Arm"), mustache((20, 20, 25))]),
    "cop": dressed("Officer", "c", top=buttoned((30, 50, 110), buttons=(230, 200, 80), collar=(30, 50, 110), short=True), bottom=slacks((30, 40, 80)),
                   shoes=boots((25, 25, 30)), hair=cap_hat((30, 40, 80), logo=(230, 200, 80)), extras=[badge(), sunglasses(), belt((25, 25, 30))]),
    "c1": dressed("Baker", "a", top=buttoned((250, 250, 250), collar=(250, 250, 250), pocket=False), bottom=slacks((70, 70, 80)),
                  shoes=dress_shoes(), hair=[P("Head", "Cylinder", [1.0, 1.2, 1.2], [0, 1.0, 0], (250, 250, 250), [0, 0, 90]),
                                             P("Head", "Ball", [1.5, 0.9, 1.5], [0, 1.6, 0], (250, 250, 250))],
                  extras=[apron((240, 170, 190)), beard((200, 120, 60))]),
    "c2": dressed("Neighbour", "d", top=hoodie((150, 80, 200), graphic=logo_star((250, 220, 90))), bottom=jeans((40, 50, 80)),
                  shoes=sneakers((250, 250, 250), accent=(150, 80, 200)), hair=curly((30, 25, 20)), extras=[headphones()]),
    "c3": dressed("Neighbour", "b", top=jacket((60, 150, 90), inner=(250, 250, 250)), bottom=jeans((60, 60, 70)),
                  shoes=boots((110, 70, 40)), hair=ponytail((200, 80, 40)), extras=[scarf((240, 200, 60))]),
    "c4": dressed("Grandpa", "a", top=buttoned((170, 60, 60), collar=(240, 235, 220)), bottom=slacks((80, 80, 90)), shoes=dress_shoes((60, 40, 30)),
                  hair=bald_ring((230, 230, 235)), extras=[glasses(), mustache((230, 230, 235))]),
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


CX, CZ = CUSTOMER
KX, KZ = CASHIER
BX, BZ = TABLE
GARY_FALL = [   # the slip at the bakery: he walks (really moving) toward the table, steps on the peel and flies
    K(T_SLIP_S, (BAKERY - 7.0, -1.0), -90, "walk", "happy", cut=True),
    K(T_SLIP - 0.02, (BAKERY - 3.2, -1.0), -90, "walk", "happy"),
    K(T_SLIP, (BAKERY - 3.0, 0.4, -1.0), -90, "stumble", "shocked"), K(T_SLIP + 0.35, (BAKERY - 2.6, 1.0, -1.0), -90, "dive", "scared"),
    K(T_FACE - 0.02, (BAKERY - 1.9, 1.6, -1.0), -90, "dive", "scared"),
    K(T_FACE, (BAKERY - 0.6, 2.6, -1.0), -90, "dive", "scared", cut=True, frz=True),      # slow-motion hold, mid-air over the cake
    K(T_CAKE, (BX, BZ - 2.6), 180, "shockedPose", "crumbs", cut=True),                       # SPLAT: standing behind the table, covered in cake
    K(T_TOWN, (BX, BZ - 2.6), 180, "laugh", "crumbs"),
]
TRACKS = {
    "kid": show((0, T_GREAT, (CX, CZ), 160, [(0, "talk", "grin"), (T_YOU, "talk", "cheeky"), (T_GOOD, "holdTray", "happy")])),
    "cashier": [K(0, (KX, KZ), 200, "laugh", "laugh"), K(T_LEAST, (KX, KZ), 200, "handsHips", "bored"),
                K(T_HIS, (KX, KZ), 200, "handsHips", "smug"), K(T_HE, (KX, KZ), 200, "idle", "shocked"),
                K(T_CASHIER + 0.1, (KX, KZ), 200, "idle", "dizzy"), K(w(54), (KX, KZ), 200, "stumble", "dead"),
                K(w(54) + 0.3, (KX, -3.6, KZ - 0.6), 200, "stumble", "dead", frz=True),            # drops out of sight behind the counter
                K(T_NOW, (KX, KZ), 200, "laugh", "laugh", cut=True)],
    "lady": show((T_GREAT, T_BUT, (CARS - 2.4, 0.6), 165, [(T_GREAT, "talk", "grin"), (T_CAR, "raiseRight", "starstruck")])),
    "sales": show((T_GREAT, T_BUT, (CARS + 2.4, 0.6), 195, [(T_GREAT, "laugh", "laugh")])),
    "gary": [park(0),
             K(T_BUT, (CX, CZ), 160, "idle", "awkward", cut=True), K(T_LEAST, (CX, CZ), 160, "talk", "nervous"),
             K(T_HIS, (CX, CZ), 160, "raiseRight", "sad"),
             K(T_SO, (CX, CZ), 160, "idle", "determined", look="left"),
             K(T_HE, (CX, CZ), 160, "raiseRight", "evil"),
             K(T_CASHIER, (CX, CZ), 160, "shockedPose", "nervous"),
             K(T_SIRENS, (CX, CZ), 160, "shockedPose", "scared"),
             K(T_BANNED_S, (PIZZA + 5.0, 0.6), 195, "tired", "sad", cut=True), park(T_EVERY),
             K(T_THEN, (PIZZA - 6.4, 1.0), 180, "tired", "sad", cut=True),
             K(T_SHE, (PIZZA - 6.4, 1.0), 150, "idle", "confused"),
             ] + GARY_FALL + [
             K(T_NOW, (CX, CZ), 160, "raiseRight", "happy", cut=True),
             K(T_HE2, (PIZZA + 7.5, -0.6), 90, "walk", "smile", cut=True),
             K(T_FALL - 0.02, (PIZZA + 4.0, -0.6), 90, "walk", "smile"),
             K(T_FALL, (PIZZA + 3.6, 0.5, -0.6), 90, "stumble", "shocked"),
             K(T_DAY - 0.02, (PIZZA + 3.0, 0.3, -0.6), 90, "stumble", "dizzy"),
             K(T_DAY, (PIZZA + 3.2, 0.0, -0.4), 180, "slideSit", "dizzy", cut=True)],
    "cop": show((T_SIRENS, T_BANNED_S, (PIZZA + 7.0, 0.2), 140, [(T_SIRENS, "pointLeft", "angry")])),
    "mia": show((T_THEN, T_SLIP_S, (PIZZA - 2.0, 1.4), 210, [(T_THEN, "idle", "worried"), (T_IDEA, "idle", "mischievous"),
                                                              (T_SHE, "raiseRight", "evil")]),
                (T_CAKE, T_NOW, (BAKERY - 4.6, 1.6), 160, [(T_CAKE, "laugh", "laugh")])),
    "c1": show((T_CAKE, T_NOW, (BAKERY + 5.6, -3.4), 200, [(T_CAKE, "laugh", "laugh")]),
               (T_HE2, D + 2, (PIZZA - 6.8, 0.6), 160, [(T_HE2, "laugh", "laugh")])),
    "c2": show((T_CAKE, T_NOW, (BAKERY + 5.0, 1.6), 200, [(T_CAKE, "laugh", "grin")])),
    "c3": show((T_CAKE, T_NOW, (BAKERY - 5.4, -3.2), 160, [(T_CAKE, "laugh", "laugh")]),
               (T_HE2, D + 2, (PIZZA + 11.5, -3.0), 200, [(T_HE2, "laugh", "grin")])),
    "c4": show((T_CAKE, T_NOW, (BAKERY - 9.6, 0.4), 150, [(T_CAKE, "laugh", "laugh")])),
}


def push(cx, ly, lz, d, h, dd=1.0, dx=0.0):
    return ((cx + dx, h, lz + d), (cx, ly, lz)), ((cx + dx, h - 0.1, lz + d - dd), (cx, ly, lz))

MID = ((CX + KX) / 2, (CZ + KZ) / 2)
SHOTS = [
    S(0.0, T_YOU, ((PIZZA + 2.0, 1.2, 15.0), (PIZZA, 6.5, -10.0)), ((PIZZA + 1.6, 1.6, 13.0), (PIZZA, 6.8, -10.0)), (60, 56), "out", 0.012,
      note="Hook: low angle on the pizza window, PAY WITH JOKES ONLY sign; a kid at the counter"),
    S(T_YOU, T_GOOD, *push(CX, 3.0, CZ, 6.0, 3.4, 0.6, dx=-1.0), (46, 42), "out", 0.01, kick=[T_JOKE, 0.6],
      note="The kid tells a JOKE"),
    S(T_GOOD, T_GREAT, *push(MID[0], 3.2, MID[1], 15.0, 4.6, 0.9), (60, 58), "out", 0.012, kick=[T_PIZZA, 0.5],
      note="Cashier laughing, the kid holds a pizza box"),
    S(T_GREAT, T_BUT, *push(CARS, 3.0, -1.0, 16.0, 4.4, 1.0), (60, 58), "out", 0.012, kick=[T_CAR, 0.6],
      note="A great joke: she holds up the keys to a CAR"),
    S(T_BUT, T_LEAST, *push(CX, 3.6, CZ, 6.0, 3.8, 0.5, dx=-0.8), (44, 42), "out", 0.01,
      note="Gary"),
    S(T_LEAST, T_HIS, *push(MID[0], 3.2, MID[1], 15.0, 4.6, 0.7), (60, 58), "linear", 0.01,
      note="Gary tells his joke; the cashier is bored"),
    S(T_HIS, T_SO, *push(CX - 0.6, 4.9, CZ, 12.0, 4.6, 0.7), (54, 52), "out", 0.01, kick=[T_NAPKIN, 0.6],
      note="One NAPKIN"),
    S(T_SO, T_HE, *push(CX, 3.6, CZ, 5.6, 3.8, 0.5, dx=-0.6), (42, 40), "out", 0.01,
      note="Gary decides to break the rule"),
    S(T_HE, T_CASHIER, *push(MID[0], 3.6, MID[1], 15.0, 4.8, 0.8), (60, 58), "out", 0.012, kick=[T_MONEY, 0.6],
      note="He waves real MONEY; the cashier is shocked"),
    S(T_CASHIER, T_SIRENS, *push(KX, 3.4, KZ, 7.0, 4.6, 0.6, dx=0.6), (46, 44), "out", 0.012,
      note="The cashier goes dizzy and faints"),
    S(T_SIRENS, T_BANNED_S, ((PIZZA + 3.0, 6.4, 13.5), (PIZZA + 9.5, 3.4, 2.5)), ((PIZZA + 3.3, 6.3, 12.8), (PIZZA + 9.5, 3.4, 2.5)), (54, 52),
      "out", 0.015, note="Sirens: police lights flash, the officer points at Gary"),
    S(T_BANNED_S, T_EVERY, *push(PIZZA + 4.0, 4.2, -3.0, 16.0, 4.8, 0.8, dx=-1.0), (56, 54), "out", 0.012, kick=[T_BANNED, 0.6],
      note="BANNED: a NO GARY sign on the pizza door, Gary sad in front"),
    S(T_EVERY, T_THEN, None, None, (58, 58), "linear", 0.01, keys=[CK(T_EVERY, (PIZZA - 20, 6.0, 8.0), (PIZZA - 20, 6.0, -11.0), 58),
                                                              CK((T_EVERY + T_THEN) / 2, (PIZZA, 6.0, 8.0), (PIZZA, 6.0, -11.0), 58),
                                                              CK(T_THEN, (PIZZA + 20, 6.0, 8.0), (PIZZA + 20, 6.0, -11.0), 58)],
      note="Pan along the street: a NO GARY sign on every shop"),
    S(T_THEN, T_SHE, *push(PIZZA - 4.2, 3.4, 1.2, 14.0, 4.2, 0.8), (60, 58), "out", 0.01, kick=[T_IDEA, 0.5],
      note="Mia gets an idea (light bulb)"),
    S(T_SHE, T_SLIP_S, *push(PIZZA - 4.2, 3.6, 1.2, 12.5, 4.2, 0.7), (58, 56), "out", 0.012, kick=[T_BANANA, 0.6],
      note="She hands him a banana peel"),
    S(T_SLIP_S, T_FACE, ((BAKERY - 3.0, 3.6, 13.0), (BAKERY - 2.5, 2.6, -1.0)), ((BAKERY - 2.6, 3.6, 12.0), (BAKERY - 2.0, 2.8, -1.0)), (52, 50),
      "linear", 0.012, kick=[T_SLIP, 0.5], note="Gary slips on the peel"),
    S(T_FACE, T_CAKE, *push(BAKERY - 0.6, 4.8, -1.0, 12.0, 5.2, 0.3), (52, 50), "linear", 0.004,
      note="Slow-motion: face first toward the cake"),
    S(T_CAKE, T_TOWN, *push(BX, 3.8, BZ - 2.6, 7.0, 4.2, 0.5), (46, 42), "out", 0.012, kick=[T_CAKE, 0.8],
      note="SPLAT: Gary covered in CAKE"),
    S(T_TOWN, T_NOW, *push(BAKERY - 1.0, 3.0, -1.0, 17.0, 5.2, 1.2), (54, 52), "out", 0.012,
      note="The whole town laughing"),
    S(T_NOW, T_HE2, *push(MID[0], 3.6, MID[1], 15.0, 4.8, 0.8), (60, 58), "out", 0.012,
      note="Gary eats for free"),
    S(T_HE2, T_DAY, ((PIZZA + 3.0, 4.0, 13.0), (PIZZA + 2.0, 2.4, -1.0)), ((PIZZA + 3.0, 4.0, 12.0), (PIZZA + 2.0, 2.4, -1.0)), (54, 52),
      "linear", 0.012, kick=[T_FALL, 0.5], note="He has to fall down..."),
    S(T_DAY, D, ((PIZZA + 4.6, 3.6, 10.0), (PIZZA + 4.6, 2.2, -1.5)), ((PIZZA + 4.6, 4.4, 12.5), (PIZZA + 4.6, 2.4, -1.5)), (56, 58), "inOut", 0.01,
      kick=[T_DAY, 0.6], note="...every single DAY: GARY'S FALLS 365"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "pop": [T_JOKE, T_PIZZA, T_CAR, T_NAPKIN, T_IDEA, T_BANANA],
    "ding": [T_CAR, T_IDEA],
    "hit": [T_MONEY, T_SLIP, T_CAKE, T_FALL, T_DAY],
    "alarm": [[T_SIRENS, T_BANNED_S]],
}
QA_OK = [("cashier", w(54), T_NOW, "fainted: lying down out of sight behind the counter"), ("gary", T_FACE - 0.6, T_CAKE, "flying over the cake table after slipping")]
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=QA_OK)
