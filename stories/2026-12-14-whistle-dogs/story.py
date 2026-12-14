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
S_ = STREET
GIRL, GRAMPS, BEN = (S_ + 48.0, 3.2), (S_ + 22.0, 3.6), (S_ - 40.0, 3.4)
Y = STAGE_Y + 0.06

T_TINY, T_PUPPY, T_GRANDPA, T_AND, T_TACK, T_SO, T_NEVER, T_MIC_ = w(11), w(15), w(16), w(19), w(21), w(25), w(29), w(33)
T_EVERY, T_UNTIL, T_TYLER, T_AT, T_TYLER2, T_GRAB, T_WH, T_THE, T_BLAST, T_ACROSS = w(34), w(37), w(38), w(39), w(44), w(45), w(49), w(50), w(52), w(54)
T_BIG, T_LITTLE, T_A, T_THOUSAND, T_THEY, T_NOBODY, T_THEN, T_WALKED = w(58), w(60), w(62), w(63), w(65), w(70), w(73), w(76)
T_EVERYDOG, T_FROZE, T_AND2, T_CHASED, T_EVERYBODY, T_CHEER, T_TYLER3, T_HE, T_WH2 = w(78), w(80), w(81), w(82), w(88), w(89), w(90), w(94), w(95)
T_RET = T_WH2 + 0.3
MIC = [[T_GRAB + 0.15, END]]

CAST = {
    "tyler": dressed("Tyler", "a", 0.8, top=buttoned((250, 250, 250), collar=(250, 250, 250), tie=(220, 30, 40)), bottom=slacks((35, 35, 42)),
                     shoes=dress_shoes(), hair=hair_side_part((90, 55, 30)),
                     extras=[watch((40, 40, 45))]),
    "ben": dressed("Ben", "d", 0.72, top=hoodie((40, 170, 170)), bottom=shorts((50, 50, 60)), shoes=sneakers((250, 250, 250), accent=(40, 170, 170)),
                   hair=cap_hat((220, 50, 50), backwards=True), extras=[backpack((250, 200, 60))]),
    "girl": dressed("Girl", "b", 0.72, top=overalls((250, 200, 60), (255, 140, 180)), bottom=jeans((250, 200, 60), cuffs=False),
                    shoes=sneakers((255, 140, 180)), hair=pigtails((60, 35, 20), tie=(255, 140, 180)), extras=[bow((255, 140, 180))]),
    "gramps": dressed("Grandpa", "c", top=longsleeve((90, 140, 90), cuffs=(70, 110, 70)), bottom=slacks((110, 100, 90)), shoes=dress_shoes((70, 45, 30)),
                      hair=bald_ring((235, 235, 240)), extras=[glasses(), mustache((235, 235, 240)), [P("Torso", "Block", [0.4, 0.4, 0.06], [-0.45, 0.5, -0.53], (230, 190, 60))]]),
    "choir1": dressed("Choir", "e", 0.72, top=buttoned((60, 80, 170), collar=(250, 250, 250)), bottom=slacks((60, 80, 170)), shoes=dress_shoes(),
                      hair=ponytail((25, 20, 15), tie=(250, 250, 250))),
    "choir2": dressed("Choir", "a", 0.72, top=buttoned((60, 80, 170), collar=(250, 250, 250)), bottom=slacks((60, 80, 170)), shoes=dress_shoes(),
                      hair=curly((210, 120, 50))),
    "mom": dressed("Mom", "d", top=dress_top((90, 170, 230), belt=(250, 250, 250)), bottom=shorts((90, 170, 230), skin_legs=False),
                   shoes=dress_shoes((250, 250, 250)), hair=bun((25, 20, 15)), extras=[necklace(), sunglasses()]),
    "dad": dressed("Dad", "b", top=jacket((200, 60, 60), inner=(40, 40, 45)), bottom=jeans((40, 50, 80)), shoes=sneakers((40, 40, 45)),
                   hair=hair_spiky((40, 30, 25)), extras=[beard((40, 30, 25)), watch()]),
    "fan": dressed("Fan", "c", 0.72, top=tshirt((240, 130, 30), graphic=logo_stripes((30, 30, 35))), bottom=shorts((30, 30, 35)),
                   shoes=sneakers((250, 250, 250)), hair=afro((30, 22, 18)),
                   extras=[[P("Right Arm", "Block", [1.2, 1.6, 0.4], [0, -1.6, 0], (255, 150, 30)), P("Right Arm", "Block", [0.4, 1.0, 0.4], [0.2, -2.7, 0], (255, 150, 30))]]),
    "mail": dressed("Mailman", "e", top=buttoned((70, 110, 180), collar=(70, 110, 180), short=True), bottom=shorts((40, 60, 110)),
                    shoes=boots((30, 30, 30)), hair=cap_hat((40, 60, 110), logo=(250, 250, 250)),
                    extras=[[P("Torso", "Block", [1.6, 1.4, 0.6], [1.0, -0.3, 0.6], (140, 100, 60)), P("Torso", "Block", [0.2, 2.4, 0.12], [-0.2, 0.2, -0.56], (140, 100, 60), [0, 0, -40])]]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


TY = (0.0, Y, -31.0)
TRACKS = {
    "ben": [K(0, BEN, 180, "idle", "whistle", cut=True), K(1.4, BEN, 180, "waveHigh", "laugh"), park(T_TINY)],
    "girl": [park(0), K(T_TINY, GIRL, 180, "idle", "whistle", cut=True), K(T_PUPPY, GIRL, 165, "idle", "love"), park(T_GRANDPA)],
    "gramps": [park(0), K(T_GRANDPA, GRAMPS, 180, "proud", "whistle", cut=True), K(T_AND, GRAMPS, 180, "shockedPose", "shocked"),
               K(T_TACK + 0.1, (GRAMPS[0], 0.09, GRAMPS[1]), 180, "sit", "laugh", cut=True, frz=True), park(T_SO)],
    "choir1": [K(0, (-5.0, Y, -32.5), 180, "talk", "happy", cut=True), K(T_WH, (-5.0, Y, -32.5), 180, "shockedPose", "shocked"),
               K(T_THEY, (-5.0, Y, -32.5), 180, "idle", "nervous"), K(T_EVERYBODY, (-5.0, Y, -32.5), 180, "waveHigh", "laugh"), K(T_WH2, (-5.0, Y, -32.5), 180, "shockedPose", "scared")],
    "choir2": [K(0, (5.0, Y, -32.5), 180, "talk", "smile", cut=True), park(T_SO), K(T_EVERY, (5.0, Y, -32.5), 180, "talk", "smile", cut=True), K(T_WH, (5.0, Y, -32.5), 180, "shockedPose", "gasp"),
               K(T_THEY, (5.0, Y, -32.5), 180, "idle", "worried"), K(T_EVERYBODY, (5.0, Y, -32.5), 180, "waveHigh", "happy"), K(T_WH2, (5.0, Y, -32.5), 180, "shockedPose", "scared")],
    "tyler": [park(0), K(T_UNTIL, TY, 180, "handsHips", "smug", cut=True), K(T_TYLER2, TY, 180, "idle", "mischievous"),
              K(T_GRAB + 0.15, TY, 180, "holdPaper", "mischievous"), K(T_WH, TY, 180, "holdPaper", "whistle"),
              K(T_BLAST, TY, 180, "holdPaper", "amazed"), K(T_THEY, TY, 180, "shockedPose", "nervous"),
              K(T_EVERYBODY, TY, 180, "proud", "happy"), K(T_TYLER3, TY, 180, "proud", "starstruck"), K(T_HE, TY, 180, "holdPaper", "happy"),
              K(T_WH2, TY, 180, "holdPaper", "whistle")],
    "mom": [K(0, AUD["mom"], 15, "idle", "smile", cut=True), K(T_WH, AUD["mom"], 15, "shockedPose", "shocked"),
            K(T_THEY, AUD["mom"], 15, "handsHips", "annoyed"), K(T_EVERYBODY, AUD["mom"], 15, "waveHigh", "laugh")],
    "dad": [K(0, AUD["dad"], -15, "idle", "happy", cut=True), K(T_WH, AUD["dad"], -15, "shockedPose", "gasp"),
            K(T_THEY, AUD["dad"], -15, "tired", "worried"), K(T_EVERYBODY, AUD["dad"], -15, "waveHigh", "happy")],
    "fan": [K(0, AUD["fan"], 0, "idle", "smile", cut=True), K(T_WH, AUD["fan"], 0, "shockedPose", "amazed"),
            K(T_THEY, AUD["fan"], 0, "lookUp", "nervous"), K(T_EVERYBODY, AUD["fan"], 0, "waveHigh", "starstruck")],
    "mail": [park(0), K(T_THEN, (0.0, 60.0), 0, "walk", "happy", cut=True), K(T_EVERYDOG - 0.02, (0.0, 49.0), 0, "walk", "smile"),
             K(T_EVERYDOG, (0.0, 49.0), 0, "shockedPose", "nervous", frz=True), K(T_FROZE + 0.3, (0.0, 49.0), 0, "shockedPose", "scared"),
             K(T_AND2, (S_ + 12.0, 9.0), 90, "walk", "yelling", cut=True), K(T_EVERYBODY - 0.02, (S_ - 10.0, 9.0), 90, "walk", "yelling"), park(T_EVERYBODY),
             K(T_RET, (0.0, 58.0), 0, "walk", "yelling", cut=True), K(END, (0.0, 45.5), 0, "walk", "yelling")],
}

SHOTS = [
    S(0.0, T_TINY, ((BEN[0], 3.6, 19.0), (BEN[0], 2.4, 3.4)), ((BEN[0], 3.4, 17.5), (BEN[0], 2.2, 3.4)), (62, 62), "out", 0.006,
      kick=[1.7, 0.7], note="Hook: Ben whistles and dogs come running from both sides"),
    S(T_TINY, T_GRANDPA, ((GIRL[0] + 1.2, 2.4, 13.5), (GIRL[0] + 1.2, 1.9, 3.6)), ((GIRL[0] + 1.2, 2.2, 12.2), (GIRL[0] + 1.2, 1.8, 3.6)), (60, 58), "out", 0.006,
      kick=[T_PUPPY, 0.7], note="A tiny whistle? One PUPPY"),
    S(T_GRANDPA, T_AND, ((GRAMPS[0], 4.0, 15.5), (GRAMPS[0], 3.6, 3.6)), ((GRAMPS[0], 3.9, 14.5), (GRAMPS[0], 3.6, 3.6)), (56, 56), "out", 0.006,
      note="Grandpa whistled once..."),
    S(T_AND, T_SO, ((GRAMPS[0] + 1.0, 4.6, 17.5), (GRAMPS[0] + 0.5, 2.0, 3.6)), ((GRAMPS[0] + 1.0, 4.4, 16.0), (GRAMPS[0] + 0.5, 2.0, 3.6)), (60, 58), "out", 0.02,
      kick=[T_TACK, 1.0], note="...and got TACKLED by ten dogs (dog on his head)"),
    S(T_SO, T_MIC_, ((9.4, 5.4, -17.4), (9.5, 5.3, -29.2)), ((9.4, 5.4, -18.4), (9.5, 5.3, -29.2)), (52, 50), "out", 0.006,
      note="The rule sign: NO WHISTLING INTO THE MIC!"),
    S(T_MIC_, T_EVERY, ((-1.2, 6.2, -24.0), (-1.2, 6.2, -29.4)), ((-1.2, 6.2, -24.7), (-1.2, 6.2, -29.4)), (46, 44), "out", 0.006,
      kick=[T_MIC_, 0.7], note="...the microphone (alone on the stage)"),
    S(T_EVERY, T_UNTIL, ((0.0, 7.5, -4.0), (0.0, 5.0, -32.0)), ((0.0, 7.2, -6.0), (0.0, 5.0, -32.0)), (62, 60), "out", 0.006,
      note="Everybody followed it: the concert (choir singing, audience)"),
    S(T_UNTIL, T_AT, ((0.0, 5.6, -21.5), (0.0, 5.0, -31.0)), ((0.0, 5.5, -22.5), (0.0, 5.0, -31.0)), (50, 48), "out", 0.006, kick=[T_TYLER, 0.8],
      note="...until TYLER"),
    S(T_AT, T_TYLER2, ((0.0, 38.0, 78.0), (0.0, 0.0, 4.0)), ((0.0, 34.0, 70.0), (0.0, 0.0, 2.0)), (58, 58), "out", 0.004,
      note="The big school concert (stadium full)"),
    S(T_TYLER2, T_WH, ((0.4, 5.4, -23.5), (-0.4, 4.9, -31.0)), ((0.4, 5.4, -24.5), (-0.4, 4.9, -31.0)), (48, 46), "out", 0.006, kick=[w(47), 0.7],
      note="Tyler grabs the mic"),
    S(T_WH, T_THE, ((-0.4, 5.7, -25.6), (-0.6, 5.5, -31.0)), ((-0.4, 5.7, -26.0), (-0.6, 5.5, -31.0)), (48, 46), "out", 0.012, kick=[T_WH, 1.0],
      note="...and WHISTLED"),
    S(T_THE, T_ACROSS, ((17.0, 4.2, -15.5), (12.5, 5.8, -32.0)), ((16.6, 4.2, -17.0), (12.5, 5.8, -32.0)), (54, 52), "out", 0.03, kick=[T_BLAST, 1.0],
      note="The speakers BLAST it"),
    S(T_ACROSS, T_BIG, ((S_ - 40.0, 36.0, 52.0), (S_ - 40.0, 0.0, -2.0)), ((S_ - 40.0, 33.0, 48.0), (S_ - 40.0, 0.0, -2.0)), (60, 60), "out", 0.006,
      kick=[w(57), 0.6], note="...across the whole town: rings + dogs running out"),
    S(T_BIG, T_LITTLE, ((0.0, 3.0, 25.0), (0.0, 3.4, 44.0)), ((0.0, 3.0, 25.5), (0.0, 3.4, 44.0)), (58, 56), "out", 0.02, kick=[w(59), 0.8],
      note="BIG dogs through the gate"),
    S(T_LITTLE, T_A, ((-2.0, 1.6, 21.5), (-1.0, 0.9, 30.0)), ((-2.0, 1.6, 22.0), (0.0, 0.9, 30.0)), (58, 56), "out", 0.015, kick=[w(61), 0.8],
      note="LITTLE dogs"),
    S(T_A, T_THEY, ((0.0, 52.0, 76.0), (0.0, 0.0, 8.0)), ((0.0, 46.0, 66.0), (0.0, 0.0, 6.0)), (60, 60), "out", 0.006, kick=[T_THOUSAND, 1.0],
      note="A THOUSAND dogs! (aerial)"),
    S(T_THEY, T_NOBODY, ((-14.0, 12.0, -24.0), (0.0, 1.0, 8.0)), ((10.0, 12.0, -24.0), (2.0, 1.0, 8.0)), (64, 64), "linear", 0.006, kick=[w(69), 0.7],
      note="They filled the whole stadium (pan from the stage)"),
    S(T_NOBODY, T_THEN, ((0.0, 9.0, -31.0), (0.0, 2.6, -15.0)), ((0.0, 8.6, -30.5), (0.0, 2.6, -15.0)), (70, 68), "out", 0.006, kick=[w(72), 0.6],
      note="Nobody could move (audience stuck in dogs)"),
    S(T_THEN, T_EVERYDOG, ((0.0, 4.6, 34.0), (0.0, 3.4, 52.0)), ((0.0, 4.4, 35.0), (0.0, 3.4, 52.0)), (56, 54), "out", 0.006, kick=[w(75), 0.6],
      note="Then the mailman walked in"),
    S(T_EVERYDOG, T_AND2, ((-8.5, 2.8, 37.5), (0.0, 3.0, 49.0)), ((-8.2, 2.8, 38.2), (0.0, 3.0, 49.0)), (56, 54), "out", 0.0, kick=[T_FROZE, 0.7],
      note="Every dog FROZE"),
    S(T_AND2, T_EVERYBODY, None, None, (58, 58), "linear", 0.02, keys=[CK(T_AND2, (S_ + 16.5, 4.6, 29.0), (S_ + 16.5, 2.4, 9.0), 64),
                                                                     CK(T_EVERYBODY, (S_ - 5.5, 4.6, 29.0), (S_ - 5.5, 2.4, 9.0), 64)],
      kick=[T_CHASED, 0.9], note="...and CHASED him right out of town (LEAVING TOWN sign)"),
    S(T_EVERYBODY, T_TYLER3, ((0.0, 9.0, -31.0), (0.0, 3.0, -12.0)), ((0.0, 8.6, -30.5), (0.0, 3.0, -12.0)), (70, 68), "out", 0.008, kick=[T_CHEER, 0.8],
      note="Everybody cheered"),
    S(T_TYLER3, T_WH2, ((0.0, 5.6, -23.5), (0.0, 5.2, -31.0)), ((0.0, 5.6, -24.5), (0.0, 5.2, -31.0)), (48, 46), "out", 0.006,
      note="Tyler was so happy..."),
    S(T_WH2, T_RET, ((-0.4, 5.7, -25.6), (-0.6, 5.5, -31.0)), ((-0.4, 5.7, -26.0), (-0.6, 5.5, -31.0)), (48, 46), "out", 0.012, kick=[T_WH2, 1.0],
      note="...he WHISTLED"),
    S(T_RET, D, ((0.0, 4.2, 37.0), (0.0, 3.2, 52.0)), ((0.0, 4.0, 37.6), (0.0, 3.2, 52.0)), (60, 58), "out", 0.03, kick=[T_RET, 1.0],
      note="The mailman runs back in with ALL the dogs behind him - THE END"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "pop": [T_PUPPY, T_TACK, T_TYLER, T_THOUSAND, T_FROZE, T_CHEER],
    "hit": [T_TACK, T_WH, T_WH2],
    "boom": [T_BLAST, T_RET],
    "rumble": [[T_BIG, T_NOBODY], [T_AND2, T_EVERYBODY], [T_RET, D]],
}
QA_OK = [("gramps", T_TACK + 0.1, T_SO, "sitting on the sidewalk, buried in dogs")]
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=QA_OK)
