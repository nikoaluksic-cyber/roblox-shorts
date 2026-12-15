import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARKED = (-600, -600)
KY = 0.1      # kitchen / bathroom floor top

T_NAME, T_BECOMES, T_THE, T_TIGER_N, T_TIGER, T_NOW, T_MY, T_LAMBO, T_DRIVE, T_IT, T_HYD = w(5), w(9), w(10), w(12), w(15), w(16), w(21), w(26), w(27), w(32), w(37)
T_GMA, T_GPA, T_FETCH, T_MOUTH, T_SO, T_EVER, T_THEN, T_BENNY0, T_HELD, T_TREXW, T_BOOM, T_TREX2 = w(38), w(42), w(43), w(49), w(50), w(55), w(62), w(66), w(70), w(76), w(77), w(78)
T_THEN2, T_ROOF, T_HE, T_SAT, T_NOW2, T_SKATE, T_CHEW, T_BONE, T_AND, T_GPA2, T_PORCH = w(82), w(85), w(86), w(87), w(92), w(95), w(96), w(102), w(103), w(105), w(109)
T_BENNY, T_RENAME, T_THINK, T_MOUNT, T_NOW3, T_MTN, T_ANDW, T_WAG, T_SMALLER, T_SMALLER_W, T_MOM, T_POOF, T_NOW4 = w(110), w(111), w(115), w(119), w(120), w(123), w(127), w(129), w(130), w(131), w(132), w(133), w(134)
T_TWO, T_ONE, T_OTHER, T_TOILET, T_WITH, T_GPA3 = w(137), w(139), w(142), w(148), w(149), w(150)
T_SITHIT = T_SAT + 0.22
CX, CZ = CHAIR
RIDE0, RIDE1 = -16.0, -27.0

PUP, PUP2 = (230, 180, 90), (200, 140, 60)


def pup_up(arm, win):
    """a puppy held up high (raiseRight: arm-local -Y is up, -Z is forward)"""
    return [P(arm, "Block", [0.8, 0.7, 1.1], [0, -1.6, 0], PUP, show=win), P(arm, "Block", [0.7, 0.7, 0.7], [0, -2.1, -0.5], PUP, show=win),
            P(arm, "Block", [0.36, 0.3, 0.3], [0, -1.98, -0.95], PUP2, show=win), P(arm, "Ball", [0.16, 0.14, 0.1], [0, -2.07, -1.12], (25, 25, 28), show=win),
            P(arm, "Ball", [0.13, 0.13, 0.06], [-0.17, -2.22, -0.87], (25, 25, 28), show=win), P(arm, "Ball", [0.13, 0.13, 0.06], [0.17, -2.22, -0.87], (25, 25, 28), show=win),
            P(arm, "Block", [0.14, 0.42, 0.28], [-0.4, -2.2, -0.45], PUP2, show=win), P(arm, "Block", [0.14, 0.42, 0.28], [0.4, -2.2, -0.45], PUP2, show=win),
            P(arm, "Block", [0.14, 0.14, 0.5], [0, -1.85, 0.7], PUP, show=win)]


def pup_tray(arm, win):
    """a puppy held forward (holdTray: arm-local -Y is forward, -Z is up)"""
    return [P(arm, "Block", [0.8, 1.1, 0.7], [0, -1.2, -0.5], PUP, show=win), P(arm, "Block", [0.7, 0.7, 0.7], [0, -1.65, -1.1], PUP, show=win),
            P(arm, "Block", [0.36, 0.3, 0.3], [0, -2.1, -1.0], PUP2, show=win), P(arm, "Ball", [0.16, 0.1, 0.14], [0, -2.27, -1.08], (25, 25, 28), show=win),
            P(arm, "Ball", [0.13, 0.06, 0.13], [-0.17, -2.01, -1.25], (25, 25, 28), show=win), P(arm, "Ball", [0.13, 0.06, 0.13], [0.17, -2.01, -1.25], (25, 25, 28), show=win),
            P(arm, "Block", [0.14, 0.28, 0.42], [-0.4, -1.65, -1.5], PUP2, show=win), P(arm, "Block", [0.14, 0.28, 0.42], [0.4, -1.65, -1.5], PUP2, show=win)]


def collar():
    return [P("Torso", "Block", [2.08, 0.26, 1.08], [0, 0.86, 0], (220, 40, 45)), P("Torso", "Ball", [0.32, 0.32, 0.08], [0, 0.6, -0.58], (240, 200, 60))]


SLIPPER = [P("Head", "Block", [0.62, 0.22, 1.3], [0, -0.56, -0.78], (240, 120, 160), show=[[T_FETCH, T_SO]]),
           P("Head", "Ball", [0.5, 0.2, 0.5], [0, -0.42, -1.2], (255, 255, 255), show=[[T_FETCH, T_SO]])]

CAST = {
    "lily": dressed("Lily", "b", 0.75, top=dress_top((250, 130, 180)), bottom=None, shoes=sneakers((250, 250, 250), accent=(250, 130, 180)),
                    hair=pigtails((90, 50, 30)), extras=[pup_up("Right Arm", [[0, T_BECOMES]])]),
    "mayor": dressed("Mayor", "c", 1.0, top=jacket((40, 40, 70), inner=(250, 250, 250)), bottom=slacks((40, 40, 70)), shoes=dress_shoes(),
                     hair=top_hat((25, 25, 28), band=(200, 40, 40)), extras=[mustache((60, 40, 30)), badge()]),
    "jayden": dressed("Jayden", "d", 0.85, top=tshirt((250, 200, 30), graphic=logo_number((30, 30, 30), (250, 200, 30))), bottom=shorts((40, 40, 50)),
                      shoes=sneakers((30, 30, 30), accent=(250, 200, 30)), hair=cap_hat((30, 30, 35), backwards=True), extras=[headphones((30, 30, 35), (250, 200, 30))]),
    "grandma": dressed("Grandma", "a", 0.95, top=longsleeve((150, 110, 190)), bottom=slacks((110, 110, 120)), shoes=dress_shoes((90, 60, 50)),
                       hair=bun((205, 205, 210)), extras=[glasses((120, 60, 140), round_=True), necklace((240, 240, 245))]),
    "grandpa": dressed("Grandpa", "c", 1.0, top=buttoned((120, 170, 120), tie=None), bottom=slacks((120, 90, 60)), shoes=dress_shoes((70, 45, 30)),
                       hair=bald_ring((220, 220, 225)), extras=[mustache((240, 240, 240)), collar(), SLIPPER]),
    "benny": dressed("Benny", "a", 0.6, top=overalls((70, 110, 200), (240, 90, 60)), bottom=jeans((70, 110, 200)), shoes=sneakers((240, 90, 60)),
                     hair=curly((235, 190, 90)), extras=[pup_tray("Right Arm", [[T_THEN, T_HELD]]), pup_up("Right Arm", [[T_HELD, T_BOOM]])]),
    "me": dressed("Me", "b", 0.85, top=hoodie((40, 170, 120), graphic=logo_star((250, 250, 250))), bottom=jeans((50, 60, 90)), shoes=sneakers((250, 250, 250), accent=(40, 170, 120)),
                  hair=hair_spiky((40, 30, 25))),
    "mom": dressed("Mom", "b", 1.0, top=tshirt((230, 90, 110)), bottom=jeans((60, 80, 130)), shoes=sneakers((250, 250, 250)),
                   hair=ponytail((60, 35, 25), tie=(250, 220, 60)), extras=[apron((250, 250, 250))]),
    "mom2": dressed("Mom 2", "b", 1.0, top=tshirt((230, 90, 110)), bottom=jeans((60, 80, 130)), shoes=sneakers((250, 250, 250)),
                    hair=ponytail((60, 35, 25), tie=(250, 220, 60)), extras=[apron((250, 250, 250)), collar()]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


LX, LZ_ = LILY
MX0, MZ0 = MAYOR0
ME_S = (0.4, SW, -1.2)
BEN_S = (-4.6, SW, -0.9)
SEAT_Y = ROAD + 2.5 - 0.5 * 0.85
TRACKS = {
    "lily": [K(0, (LX, SW, LZ_), 195, "raiseRight", "happy", cut=True), K(T_BECOMES, (LX, SW, LZ_), 195, "shockedPose", "starstruck"),
             K(T_BECOMES + 0.25, (LX, SW, LZ_), 160, "laugh", "laugh"), park(T_THE)],
    "mayor": [park(0), K(T_THE, (MX0, SW, MZ0), -125, "idle", "proud", cut=True), K(T_TIGER_N, (MX0, SW, MZ0), -125, "talk", "happy"),
              K(T_TIGER, (MX0, SW, MZ0), -125, "shockedPose", "shocked"), K(T_TIGER + 0.25, (MX0, SW, MZ0), -125, "proud", "starstruck"),
              K(T_NOW, (WALK0, SW, 2.2), -90, "walk", "proud", cut=True), K(T_MY - 0.01, (WALK1, SW, 2.2), -90, "walk", "proud"), park(T_MY),
              K(T_SO, (-81.2, SW, -0.6), 200, "pointLeft", "determined", cut=True), K(T_THEN - 0.01, (-81.2, SW, -0.6), 200, "pointLeft", "serious" if False else "angry"), park(T_THEN),
              K(T_HE, (51.5, SW, 1.6), -125, "idle", "smug", cut=True), K(T_SITHIT - 0.05, (51.5, SW, 1.6), -125, "idle", "smug"),
              K(T_SITHIT, (51.5, SW, 1.6), -125, "shockedPose", "shocked"),
              K(T_NOW2, (LIMO[0] + RIDE0, ROAD + 1.18, LIMO[1] + 2.6), 125, "handsHips", "cool", cut=True),
              K(T_CHEW - 0.01, (LIMO[0] + RIDE1, ROAD + 1.18, LIMO[1] + 2.6), 125, "handsHips", "cool"), park(T_CHEW)],
    "jayden": [park(0), K(T_MY, (LAMBO_P - 0.6, SEAT_Y, 6.05), -90, "sit", "cool", cut=True), K(T_LAMBO, (LAMBO_P - 0.6, SEAT_Y, 6.05), -90, "sit", "starstruck"),
               K(T_DRIVE, (DRIVE0 - 0.6, SEAT_Y, 6.05), -90, "sit", "happy", cut=True), K(T_IT - 0.01, (DRIVE1 - 0.6, SEAT_Y, 6.05), -90, "sit", "happy"),
               K(T_IT, (38.5, SW, -1.6), 200, "idle", "awkward", cut=True), K(T_HYD, (38.5, SW, -1.6), 200, "idle", "disgusted"), park(T_GMA),
               K(T_CHEW, (50.0, SW, 1.5), 160, "idle", "sobbing", cut=True), K(T_AND - 0.01, (50.0, SW, 1.5), 160, "idle", "crying"), park(T_AND)],
    "grandma": [park(0), K(T_GMA, (CX, PORCH_Y + 1.475 - 0.475, CZ + 0.1), 165, "sit", "happy", cut=True),
                K(T_GMA + 0.3, (CX, PORCH_Y + 1.0, CZ + 0.1), 165, "sit", "yelling"), K(T_GPA, (CX, PORCH_Y + 1.0, CZ + 0.1), 150, "sit", "smile"),
                K(T_FETCH, (CX, PORCH_Y + 1.0, CZ + 0.1), 140, "sit", "love"), park(T_SO),
                K(T_AND, (CX, PORCH_Y + 1.0, CZ + 0.1), 180, "sit", "worried", cut=True), K(T_AND + 0.3, (CX, PORCH_Y + 1.0, CZ + 0.1), 150, "sit", "confused"), park(T_GPA2)],
    "grandpa": [park(0), K(T_GPA, (-44.5, PORCH_Y, -5.6), 90, "dogStand", "happy", cut=True), K(T_FETCH, (-44.5, PORCH_Y, -5.6), 90, "dogWalk", "happy"),
                K(T_SO - 0.45, (-46.6, PORCH_Y, -5.6), 90, "dogWalk", "happy"), K(T_SO - 0.44, (-46.6, PORCH_Y, -5.6), 90, "dogStand", "proud"), park(T_SO),
                K(T_GPA2, (-45.0, -0.3, -6.0), 180, "dogStand", "scared", cut=True), K(T_PORCH, (-45.0, -0.3, -6.0), 180, "dogStand", "worried"), park(T_BENNY),
                K(T_WITH, (706.2, KY, 0.0), -30, "dogDrink", "happy", cut=True)],
    "benny": [park(0), K(T_THEN, (597.5, KY, 3.0), 200, "holdTray", "happy", cut=True), K(T_HELD, (597.5, KY, 3.0), 200, "raiseRight", "grin"),
              K(T_TREXW, (597.5, KY, 3.0), 200, "raiseRight", "yelling"), K(T_BOOM, (594.5, KY, 3.4), 200, "shockedPose", "shocked", cut=True),
              K(T_TREX2, (594.5, KY, 3.4), 210, "shockedPose", "starstruck"), park(T_THEN2),
              K(T_BENNY, BEN_S, 215, "idle", "cheeky", cut=True), K(T_THINK, BEN_S, 215, "lookUp", "confused"), K(T_MOUNT, BEN_S, 215, "speech", "yelling"),
              K(T_NOW3, BEN_S, 215, "idle", "proud"), K(T_SMALLER, BEN_S, 215, "idle", "nervous"), K(T_MOM, BEN_S, 215, "speech", "cheeky"), park(T_POOF)],
    "me": [park(0), K(T_THEN, (602.6, KY, 3.2), 145, "idle", "happy", cut=True), K(T_TREXW, (602.6, KY, 3.2), 145, "idle", "worried"),
           K(T_BOOM, (606.0, KY, 3.4), 145, "shockedPose", "scared", cut=True), park(T_THEN2),
           K(T_BENNY, ME_S, 140, "handsHips", "furious", cut=True), K(T_THINK, ME_S, 140, "handsHips", "worried"), K(T_NOW3, ME_S, 140, "shockedPose", "shocked"),
           K(T_SMALLER, ME_S, 140, "handsHips", "yelling"), K(T_MOM, ME_S, 140, "idle", "nervous"), park(T_POOF)],
    "mom": [park(0), K(T_NOW4, (-2.4, 0.0, -6.0), 180, "idle", "happy", cut=True), K(T_TWO, (-2.4, 0.0, -6.0), 195, "wave", "smile"),
            K(T_ONE, (604.0, KY, -5.4), 200, "talk", "happy", cut=True), park(T_OTHER)],
    "mom2": [park(0), K(T_NOW4, (2.4, 0.0, -5.6), 180, "dogStand", "happy", cut=True), park(T_ONE),
             K(T_OTHER, (704.9, KY, -3.0), -90, "dogDrink", "happy", cut=True)],
}

LIGHTS2 = dict(LIGHTS)
LIGHTS2["far"] = dict(LIGHTS["day"], fogStart=200, fogEnd=700)
LIGHTS2["indoor"] = dict(LIGHTS["day"], ambient=[178, 176, 182], sunPower=1.7, fogStart=300, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="far", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    dx, dy, dz = (look[i] - pos[i] for i in range(3))
    n = math.sqrt(dx * dx + dy * dy + dz * dz)
    to = tuple(pos[i] + (dx, dy, dz)[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


TX, TZ = TREX
SHOTS = [
    still(0.0, T_BECOMES, (LX + 1.3, 3.8, 14.0), (LX + 1.3, 3.8, 0.0), 58, kick=[T_NAME, 0.7], note="Hook: Lily holds up her puppy: CUPCAKE!"),
    still(T_BECOMES, T_THE, (CUP[0] - 0.8, 2.6, 7.5), (CUP[0] - 0.8, 2.0, 0.5), 54, kick=[T_BECOMES, 1.0], shake=0.012, note="POOF: the puppy BECOMES a cupcake-dog"),
    still(T_THE, T_NOW, (MX0 + 1.0, 4.2, 13.0), (MX0 + 1.0, 3.0, 0.0), 56, kick=[T_TIGER, 1.0], note="The mayor named his dog TIGER (poof)"),
    S2(T_NOW, T_MY, ((WALK0 + 3.0, 4.6, 17.5), (WALK0 + 3.0, 3.0, 0.5)), ((WALK1 + 3.0, 4.6, 17.5), (WALK1 + 3.0, 3.0, 0.5)), (62, 62), ease="linear",
       note="Now he walks a tiger (tracking)"),
    still(T_MY, T_DRIVE, (LAMBO_P + 10.0, 4.2, 18.0), (LAMBO_P + 2.5, 2.4, 6.5), 56, kick=[T_LAMBO, 1.0], note="My best friend named his LAMBORGHINI"),
    S2(T_DRIVE, T_IT, ((104.0, 5.5, 17.0), (DRIVE0, 2.5, 6.0)), ((106.0, 5.5, 17.0), (DRIVE1 + 2.0, 4.0, 2.0)), (60, 60), ease="linear", note="He drives it to school"),
    still(T_IT, T_GMA, (HYD[0] - 2.0, 4.0, 13.5), (HYD[0] + 1.6, 1.6, 3.2), 58, kick=[T_HYD, 0.8], note="It still pees on the HYDRANT"),
    still(T_GMA, T_GPA, (-50.2, 5.8, 7.5), (-50.2, 5.0, -6.4), 58, kick=[T_GMA + 0.3, 0.6], note="Grandma calls GRANDPA!"),
    still(T_GPA, T_FETCH, (-44.0, 5.0, 6.5), (-46.0, 3.6, -5.6), 58, kick=[T_GPA, 1.0], note="Grandpa on all fours"),
    S2(T_FETCH, T_SO, ((-48.4, 5.0, 7.5), (-48.4, 3.8, -5.6)), ((-48.4, 4.8, 6.8), (-48.4, 3.8, -5.6)), (58, 56), kick=[T_MOUTH, 0.9],
       note="He fetches her slippers. With his MOUTH"),
    still(T_SO, T_EVER, (-78.6, 5.4, 18.0), (-78.6, 4.4, -2.0), 62, kick=[T_SO + 0.3, 0.6], note="So there's one rule (mayor points at the sign)"),
    still(T_EVER, T_THEN, (RULE_X, 5.2, 10.5), (RULE_X, 5.0, -3.0), 60, kick=[T_EVER, 0.9], note="never EVER let a five-year-old name the dog"),
    still(T_THEN, T_HELD, (600.0, 4.6, 15.0), (600.0, 2.8, 0.0), 56, kick=[T_BENNY0, 0.8], light="indoor", note="Kitchen: Benny got a puppy"),
    still(T_HELD, T_TREXW, (598.2, 3.6, 10.5), (597.8, 3.0, 3.0), 54, kick=[T_HELD + 0.2, 0.6], light="indoor", note="He held it up"),
    still(T_TREXW, T_BOOM, (597.6, 3.4, 11.0), (597.4, 3.4, 3.0), 56, kick=[T_TREXW, 1.0], light="indoor", note="T-REX!"),
    still(T_BOOM, T_TREX2, (600.0, 5.5, 22.0), (600.0, 4.6, -2.0), 62, kick=[T_BOOM, 1.0], shake=0.03, light="indoor", note="BOOM (a T-Rex fills the kitchen)"),
    still(T_TREX2, T_THEN2, (601.5, 1.4, 13.0), (600.0, 6.5, -2.0), 60, kick=[T_TREX2, 0.7], light="indoor", note="T-Rex. In our kitchen. (low angle)"),
    still(T_THEN2, T_HE, (0.0, 6.5, 30.0), (0.0, 12.0, -16.0), 60, kick=[T_ROOF, 1.0], shake=0.02, note="Then through our ROOF"),
    still(T_HE, T_NOW2, (48.0, 7.0, 30.0), (58.0, 6.0, 8.0), 62, kick=[T_SITHIT, 1.0], shake=0.012, note="He sat on the mayor's limo"),
    S2(T_NOW2, T_CHEW, ((44.0, 4.0, 21.5), (LIMO[0] + RIDE0, 4.0, LIMO[1] + 2.6)), ((33.0, 4.0, 21.5), (LIMO[0] + RIDE1, 4.0, LIMO[1] + 2.6)), (56, 56), ease="linear",
       kick=[T_SKATE, 0.9], note="Now it's a SKATEBOARD (the mayor rides it)"),
    still(T_CHEW, T_AND, (54.0, 8.0, 40.0), (59.0, 13.0, 12.0), 60, kick=[T_BONE, 0.9], note="He chewed the Lamborghini like a BONE"),
    still(T_AND, T_GPA2, (CX + 0.6, 5.6, 4.5), (CX + 0.2, 4.8, CZ), 50, kick=[T_AND + 0.2, 0.5], note="And Grandpa?"),
    still(T_GPA2, T_BENNY, (-45.0, 1.8, 5.0), (-45.0, 1.4, -4.0), 54, kick=[T_PORCH, 0.9], note="Grandpa hid under the PORCH"),
    still(T_BENNY, T_THINK, (-1.8, 4.4, 16.0), (-1.8, 3.4, -1.0), 60, kick=[T_RENAME, 0.9], note="Benny! RENAME him! Something SMALL!"),
    still(T_THINK, T_MOUNT, (-4.2, 3.0, 8.5), (-4.4, 3.0, -0.9), 54, note="Benny thought really hard..."),
    still(T_MOUNT, T_NOW3, (-4.4, 3.0, 8.0), (-4.4, 3.2, -0.9), 54, kick=[T_MOUNT, 1.0], note="MOUNTAIN!"),
    still(T_NOW3, T_ANDW, (36.0, 10.0, 62.0), (60.0, 16.0, 8.0), 52, kick=[T_MTN, 0.7], note="Now there's a mountain on Main Street"),
    still(T_ANDW, T_SMALLER, (78.0, 9.0, 46.0), (70.0, 18.0, 2.0), 58, kick=[T_WAG, 1.0], shake=0.02, note="And it's WAGGING"),
    still(T_SMALLER, T_MOM, (0.8, 3.8, 9.5), (0.6, 3.8, -1.2), 54, kick=[T_SMALLER_W, 1.0], note="Benny! SMALLER!"),
    still(T_MOM, T_POOF, (-4.4, 3.0, 8.0), (-4.4, 3.2, -0.9), 54, kick=[T_MOM, 0.8], note="...MOM?"),
    still(T_POOF, T_NOW4, (36.0, 10.0, 62.0), (60.0, 16.0, 8.0), 52, kick=[T_POOF, 1.0], shake=0.03, note="POOF"),
    still(T_NOW4, T_ONE, (0.0, 4.6, 12.0), (0.0, 2.8, -5.0), 58, kick=[T_TWO, 0.9], note="Now we have two moms"),
    still(T_ONE, T_OTHER, (602.0, 4.8, 7.0), (604.0, 3.6, -6.0), 56, light="indoor", note="One makes dinner"),
    still(T_OTHER, T_WITH, (709.4, 5.4, 4.5), (705.8, 2.2, -3.0), 58, kick=[T_TOILET, 0.9], light="indoor", note="The other drinks out of the TOILET"),
    S2(T_WITH, D, ((709.4, 5.4, 4.5), (706.2, 2.2, -2.4)), ((709.4, 5.8, 5.6), (706.2, 2.2, -2.4)), (58, 58), kick=[T_GPA3, 1.0], light="indoor",
       note="...with GRANDPA"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
POPS = [T_BECOMES, T_TIGER, T_POOF]
BOOMS = [T_BOOM, T_ROOF, T_MOUNT + 0.05]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in POPS + BOOMS + [T_SITHIT])],
    "pop": POPS,
    "boom": BOOMS,
    "hit": [T_SITHIT, T_BONE],
    "ding": [T_NAME, T_LAMBO],
    "rumble": [[T_BOOM + 0.1, T_THEN2], [T_ANDW, T_SMALLER]],
    "slide": [[T_NOW2, T_CHEW]],
}
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=[
    ("grandpa", T_WITH, END, "drinks from the toilet beside Mom 2 (they don't touch)"),
    ("mom2", T_WITH, END, "drinks from the toilet beside Grandpa"),
    ("grandpa", T_GPA2, T_BENNY, "peeks out of the gap under the porch"),
    ("grandma", T_GMA, T_SO, "sits on the rocking-chair seat (QA has no sitting model)"),
    ("grandma", T_AND, T_GPA2, "sits on the rocking-chair seat"),
    ("grandpa", T_GPA, T_SO, "on all fours: his back is ~5.4 high, the door awning is at 7.45"),
])
