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

T_COMES, T_DRAW1, T_CUP, T_EAT, T_DRAW2, T_SKATE, T_RIDE, T_BUT = w(8), w(11), w(13), w(14), w(16), w(18), w(19), w(22)
T_NEVER, T_BIGGER, T_EVERY, T_UNTIL, T_LEO, T_LEO2, T_ROBOT, T_A, T_GIANT, T_STOMP = w(26), w(29), w(32), w(35), w(36), w(37), w(40), w(41), w(42), w(44)
T_IT, T_KICK, T_SKY, T_IT2, T_PICK, T_BUS, T_NOBODY, T_THEN = w(45), w(46), w(53), w(54), w(55), w(59), w(60), w(64)
T_RUBY, T_GRAB, T_AND, T_ERASER, T_SHE, T_ERASED, T_POOF, T_CHEER = w(68), w(69), w(72), w(76), w(77), w(78), w(81), w(82)
T_BUT2, T_CHALK, T_SO, T_UNI, T_A2, T_REALLY2, T_BIG = w(84), w(90), w(92), w(96), w(97), w(99), w(100)
HIT = T_KICK + 0.18


def chalk(c, win, arm="Right Arm"):
    return [P(arm, "Block", [0.3, 0.9, 0.3], [0, -1.25, 0], c, show=win)]


def cupcake_in_hand(win):
    return [P("Right Arm", "Block", [0.9, 0.9, 0.6], [0, -1.15, -0.8], (240, 140, 180), show=win),
            P("Right Arm", "Ball", [1.1, 1.1, 1.1], [0, -1.15, -1.4], (250, 245, 250), show=win),
            P("Right Arm", "Ball", [0.4, 0.4, 0.4], [0, -1.15, -2.0], (230, 40, 60), show=win)]


PINK, BLUE, YEL = (250, 150, 190), (120, 190, 250), (250, 225, 90)
CAST = {
    "ava": dressed("Ava", "b", 0.75, top=overalls((240, 130, 170), (250, 250, 250)), bottom=jeans((240, 130, 170), cuffs=False), shoes=sneakers((250, 250, 250), accent=(240, 130, 170)),
                   hair=long_hair((240, 200, 90), bang="straight"), extras=[bow((80, 170, 240)), chalk(YEL, [[0, T_EAT]]), cupcake_in_hand([[T_EAT, T_DRAW2]])]),
    "max": dressed("Max", "d", 0.8, top=hoodie((40, 40, 48), graphic=logo_star((250, 210, 60))), bottom=shorts((90, 120, 160)),
                   shoes=sneakers((250, 250, 250), accent=(240, 80, 60)), hair=helmet((240, 90, 40)), extras=[chalk((120, 230, 150), [[T_DRAW2, T_RIDE]])]),
    "leo": dressed("Leo", "a", 0.8, top=longsleeve((220, 50, 50), graphic=logo_stripes((250, 250, 250))), bottom=jeans((50, 70, 120)), shoes=sneakers((40, 40, 45)),
                   hair=beanie((60, 170, 220), pom=(250, 250, 250)), extras=[backpack((250, 190, 60)), chalk(BLUE, [[0, T_STOMP]])]),
    "ruby": dressed("Ruby", "c", 0.65, top=dress_top((250, 200, 60), belt=(240, 90, 120)), bottom=shorts((250, 200, 60), skin_legs=False),
                    shoes=sneakers((240, 90, 120)), hair=pigtails((190, 70, 40)), extras=[chalk(PINK, [[T_GRAB, END]])]),
    "principal": dressed("Principal", "e", top=jacket((120, 40, 90), inner=(250, 250, 250)), bottom=slacks((40, 40, 50)), shoes=dress_shoes(),
                         hair=long_hair((60, 40, 30)), extras=[glasses((40, 30, 30), round_=True), necklace()]),
    "cop": dressed("Officer", "c", top=buttoned((40, 60, 120), collar=(40, 60, 120), tie=(20, 20, 25)), bottom=slacks((30, 40, 80)), shoes=boots((25, 25, 28)),
                   hair=cap_hat((30, 40, 80), logo=(230, 200, 80)), extras=[badge(), sunglasses()]),
    "jogger": dressed("Jogger", "b", top=tshirt((60, 200, 120), graphic=logo_number((250, 250, 250), (60, 200, 120))), bottom=track_pants((60, 60, 70)),
                      shoes=sneakers((250, 90, 60)), hair=curly((30, 25, 20)), extras=[headphones()]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


LINE_Z = 8.0
LINE = {"cop": -19.0, "leo": -14.6, "jogger": -10.6, "ava": -6.6, "principal": -2.6, "max": 1.6}


def line_keys(cid, scale_top=TOP):
    x = LINE[cid]
    return [K(T_CHEER, (x, scale_top, LINE_Z), -30, "waveHigh", "happy", cut=True), K(T_BUT2, (x, scale_top, LINE_Z), -30, "idle", "smile"),
            K(T_A2 - 0.01, (x, scale_top, LINE_Z), -30, "idle", "smile"), K(T_A2, (x, scale_top, LINE_Z), 0, "lookUp", "shocked", cut=True),
            K(T_REALLY2, (x, scale_top, LINE_Z), 0, "lookUp", "amazed")]


AV = (AVA[0], TOP, AVA[1])
TRACKS = {
    "ava": [K(0, (AVA[0], 0.5, AVA[1]), 0, "sit", "happy", cut=True), K(T_COMES, (AVA[0], 0.5, AVA[1]), 0, "sit", "amazed"),
            K(T_DRAW1, (AVA[0], 0.5, AVA[1]), 0, "sit", "hungry"),
            K(T_EAT, AV, 180, "holdTray", "crumbs", cut=True), K(T_DRAW2, AV, 180, "idle", "happy"), park(T_RIDE), K(T_EVERY, (18.5, TOP, 5.0), 180, "laugh", "laugh", cut=True), park(T_UNTIL),
            *line_keys("ava")],
    "max": [park(0), K(T_DRAW2, (MAXP[0], TOP, MAXP[1]), 145, "proud", "proud", cut=True), K(T_SKATE + 0.3, (MAXP[0], TOP, MAXP[1]), 145, "proud", "amazed"),
            K(T_RIDE, (BOARD[0], 0.62, BOARD[1]), 90, "handsHips", "cool", cut=True), K(T_BUT - 0.02, (BOARD[0] + RIDE_DX, 0.62, BOARD[1]), 90, "handsHips", "cool"),
            K(T_EVERY, (22.4, TOP, 3.0), 160, "proud", "happy", cut=True), park(T_UNTIL), *line_keys("max")],
    "principal": [park(0), K(T_BUT, (PRINC[0], TOP, PRINC[1]), 180, "pointLeft", "proud", cut=True),
                  K(T_NEVER, (PRINC[0], TOP, PRINC[1]), 180, "handsHips", "suspicious"), K(T_BIGGER, (PRINC[0], TOP, PRINC[1]), 180, "handsHips", "annoyed"), park(T_EVERY),
                  K(T_NOBODY, (9.5, TOP, 9.0), 180, "walk", "yelling", cut=True), K(T_THEN, (11.0, TOP, 18.0), 180, "walk", "yelling"), park(T_THEN + 0.001),
                  *line_keys("principal")],
    "leo": [park(0), K(T_UNTIL, (LEO[0], TOP, LEO[1]), 180, "raiseRight", "mischievous", cut=True),
            K(T_LEO2, (LEO[0], TOP, LEO[1]), -45, "proud", "grin"), K(T_GIANT, (LEO[0], TOP, LEO[1]), -45, "proud", "smug"),
            K(T_STOMP, (LEO[0], TOP, LEO[1]), -63, "shockedPose", "shocked"), K(T_IT2, (LEO[0], TOP, LEO[1]), -63, "shockedPose", "scared"),
            park(T_THEN), *line_keys("leo")],
    "ruby": [park(0), K(T_EVERY, (14.6, TOP, 4.2), 200, "wave", "happy", cut=True), park(T_UNTIL),
             K(T_THEN, (RUBY[0], TOP, RUBY[1]), 165, "idle", "determined", cut=True),
             K(T_GRAB, (RUBY[0], TOP, RUBY[1]), 165, "raiseRight", "determined"),
             K(T_AND - 0.01, (RUBY[0], TOP, RUBY[1]), 165, "raiseRight", "determined"), K(T_AND, (RUBY[0], TOP, RUBY[1]), 0, "proud", "smirk", cut=True), K(T_ERASED, (RUBY[0], TOP, RUBY[1]), 0, "handsHips", "determined"),
             K(T_POOF, (RUBY[0], TOP, RUBY[1]), 0, "handsHips", "laugh"), K(T_CHEER, (RUBY[0], TOP, RUBY[1]), 180, "waveHigh", "happy"),
             K(T_BUT2, (RUBY[0], TOP, RUBY[1]), 165, "raiseRight", "mischievous"), K(T_SO - 0.01, (RUBY[0], TOP, RUBY[1]), 165, "raiseRight", "mischievous"),
             K(T_SO, (RUBY[0], TOP, RUBY[1]), 0, "proud", "mischievous", cut=True),
             K(T_A2, (RUBY[0], TOP, RUBY[1]), 180, "proud", "smirk"), K(T_REALLY2, (RUBY[0], TOP, RUBY[1]), 180, "proud", "proud")],
    "cop": [park(0), K(T_NOBODY, (-6.0, TOP, 10.0), 180, "walk", "scared", cut=True), K(T_THEN, (-4.0, TOP, 19.0), 180, "walk", "scared"), park(T_THEN + 0.001),
            *line_keys("cop")],
    "jogger": [park(0), K(T_NOBODY, (2.5, TOP, 11.0), 180, "walk", "shocked", cut=True), K(T_THEN, (4.0, TOP, 20.0), 180, "walk", "shocked"), park(T_THEN + 0.001),
               *line_keys("jogger")],
}


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", keys=None):
    return S(t0, t1, frm, to, fov, "out", shake, kick=kick, note=note, keys=keys)


AX, AZ = AVA
SHOTS = [
    S2(0.0, T_DRAW1, ((AX, 2.6, -3.5), (AX, 1.5, 4.5)), ((AX, 2.6, -3.0), (AX, 1.5, 4.5)), (56, 54), kick=[T_COMES, 0.8],
       note="Hook: Ava's chalk dog drawing pops up and comes to life"),
    S2(T_DRAW1, T_EAT, ((AX, 4.4, -4.0), (AX, 1.2, 4.0)), ((AX, 4.3, -3.4), (AX, 1.2, 4.0)), (54, 52), kick=[T_CUP + 0.25, 0.7], note="Draw a cupcake? (it pops up)"),
    S2(T_EAT, T_DRAW2, ((AX, 3.2, AZ + 9.5), (AX, 2.7, AZ)), ((AX, 3.2, AZ + 8.9), (AX, 2.7, AZ)), (52, 50), kick=[T_EAT, 0.7], note="Eat it (crumbs)"),
    S2(T_DRAW2, T_RIDE, ((29.6, 4.6, 10.5), (29.6, 1.4, -2.3)), ((29.6, 4.4, 9.8), (29.6, 1.4, -2.3)), (58, 56), kick=[T_SKATE + 0.3, 0.7], note="Draw a skateboard? (pops up)"),
    S2(T_RIDE, T_BUT, None, None, (56, 56), keys=[CK(T_RIDE, (23.0, 3.2, 7.0), (27.0, 2.0, -2.5), 56), CK(T_BUT, (14.4, 3.2, 7.0), (18.4, 2.0, -2.5), 56)], kick=[T_RIDE, 0.5], note="Ride it home (tracking)"),
    S2(T_BUT, T_NEVER, ((15.4, 5.2, -31.5), (15.4, 4.4, -52.6)), ((15.4, 5.2, -32.5), (15.4, 4.4, -52.6)), (58, 56), kick=[w(25), 0.6], note="One rule: NO CHALK BIGGER THAN YOU! (principal points at the sign)"),
    S2(T_NEVER, T_EVERY, ((PRINC[0], 5.4, -40.0), (PRINC[0], 5.0, PRINC[1])), ((PRINC[0], 5.4, -40.8), (PRINC[0], 5.0, PRINC[1])), (50, 48), kick=[T_BIGGER, 0.8], note="never draw anything BIGGER than you (stern principal)"),
    S2(T_EVERY, T_UNTIL, ((18.4, 5.0, 20.0), (18.4, 2.4, 3.0)), ((18.4, 4.8, 19.0), (18.4, 2.4, 3.0)), (62, 60), note="Everybody followed it: small drawings, a balloon, happy kids"),
    S2(T_UNTIL, T_LEO2, ((LEO[0], 4.0, 9.5), (LEO[0], 3.5, LEO[1])), ((LEO[0], 4.0, 8.8), (LEO[0], 3.5, LEO[1])), (46, 44), kick=[T_LEO, 0.8], note="...until LEO (raises his chalk)"),
    S2(T_LEO2, T_A, ((-25.0, 16.0, 14.0), (-6.0, 0.0, -16.0)), ((-24.5, 16.8, 14.0), (-6.0, 0.0, -17.0)), (60, 60), kick=[T_ROBOT, 0.7],
       note="Leo drew a ROBOT (the outline on the blacktop)"),
    S2(T_A, T_STOMP, None, None, (62, 62), keys=[CK(T_A, (-10.0, 20.0, 16.0), (-5.0, 0.0, -22.0), 62), CK(T_STOMP, (-9.0, 42.0, 24.0), (-4.0, 0.0, -24.0), 62)], kick=[T_GIANT, 0.6], note="A GIANT one (crane up: Leo is tiny next to it)"),
    S2(T_STOMP, T_IT, ((-2.0, 3.0, 22.0), (0.0, 18.0, -8.0)), ((-2.0, 3.0, 23.0), (0.0, 18.5, -8.0)), (66, 66), shake=0.03, kick=[T_STOMP, 1.0],
       note="STOMP! the robot rises out of the drawing"),
    S2(T_IT, T_IT2, None, None, (60, 66), shake=0.012, kick=[HIT, 0.9],
       keys=[CK(T_IT, (-24.0, 5.0, 16.0), (-4.0, 6.0, 2.0), 60), CK(HIT + 0.3, (-24.0, 5.0, 16.0), (-5.0, 10.0, 4.0), 62), CK(T_IT2, (-24.0, 4.0, 16.0), (-10.0, 40.0, -10.0), 66)],
       note="It KICKED the ice cream truck into the SKY"),
    S2(T_IT2, T_NOBODY, None, None, (62, 64), shake=0.01, kick=[T_BUS, 0.8],
       keys=[CK(T_IT2, (24.0, 5.0, 14.0), (9.0, 11.0, -8.0), 62), CK(T_NOBODY, (24.0, 5.0, 15.0), (9.0, 20.0, -8.0), 64)],
       note="It picked up the school BUS"),
    S2(T_NOBODY, T_THEN, ((1.0, 6.0, 36.0), (2.0, 14.0, -6.0)), ((1.0, 6.2, 35.0), (2.0, 14.0, -6.0)), (62, 62), shake=0.015, kick=[w(62), 0.7],
       note="Nobody could stop it (people running away)"),
    S2(T_THEN, T_GRAB, ((-24.8, 3.0, 11.0), (-25.6, 1.8, 2.5)), ((-24.8, 3.0, 10.4), (-25.6, 1.8, 2.5)), (50, 48), kick=[T_RUBY, 0.7], note="Then his little sister RUBY (chalk at her feet)"),
    S2(T_GRAB, T_AND, ((-25.4, 2.6, 9.6), (-26.0, 2.3, 2.5)), ((-25.4, 2.6, 9.0), (-26.0, 2.3, 2.5)), (48, 46), kick=[T_GRAB, 0.7], note="grabbed the chalk"),
    S2(T_AND, T_ERASER, ((-31.0, 12.0, 10.0), (-20.0, 0.0, -8.0)), ((-30.5, 12.5, 10.0), (-20.0, 0.0, -8.0)), (58, 58),
       note="and drew a giant eraser (outline next to the robot's feet)"),
    S2(T_ERASER, T_SHE, ((-31.0, 7.0, 24.0), (-24.0, 4.0, -8.0)), ((-31.0, 7.0, 23.0), (-24.0, 4.0, -8.0)), (64, 64), kick=[T_ERASER, 0.9], note="a giant ERASER pops up (Ruby watching)"),
    S2(T_SHE, T_POOF, ((-7.0, 12.0, 37.0), (-7.0, 15.0, -8.0)), ((-7.0, 12.0, 36.0), (-7.0, 15.0, -8.0)), (70, 70), shake=0.008, kick=[T_ERASED, 0.6], note="She ERASED the robot (eraser rubs its foot)"),
    S2(T_POOF, T_CHEER, ((-7.0, 12.0, 36.0), (-7.0, 15.0, -8.0)), ((-7.0, 12.0, 35.0), (-7.0, 15.0, -8.0)), (70, 70), shake=0.03, kick=[T_POOF, 1.0], note="POOF! the robot is gone, the bus drops back down"),
    S2(T_CHEER, T_BUT2, ((6.0, 5.4, -6.0), (-10.0, 2.8, 8.0)), ((5.4, 5.3, -5.4), (-10.0, 2.8, 8.0)), (60, 58), kick=[w(83), 0.6], note="Everybody cheered"),
    S2(T_BUT2, T_SO, ((-24.8, 2.8, 10.6), (-25.8, 2.4, 2.5)), ((-24.8, 2.8, 9.8), (-25.8, 2.4, 2.5)), (50, 48), kick=[T_CHALK, 0.7], note="But Ruby had one piece of chalk left (mischievous)"),
    S2(T_SO, T_A2, ((-16.0, 26.0, 14.0), (-15.0, 0.0, -26.0)), ((-16.0, 27.0, 14.5), (-15.0, 0.0, -26.0)), (62, 62), kick=[T_UNI, 0.8], note="so she drew a UNICORN (huge outline, Ruby tiny)"),
    S2(T_A2, T_REALLY2, ((-28.0, 3.4, 13.0), (-20.0, 9.0, -12.0)), ((-28.0, 3.3, 13.5), (-20.0, 10.0, -12.0)), (64, 64), shake=0.02, kick=[T_A2 + 0.3, 0.9], note="A really... (the unicorn rises behind Ruby)"),
    S2(T_REALLY2, D, ((-6.0, 5.0, 34.0), (-9.0, 19.0, -12.0)), ((-6.0, 5.2, 37.0), (-9.0, 19.0, -12.0)), (62, 62), kick=[T_BIG, 0.9],
       note="really BIG one: the giant unicorn over the whole town"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": [c for c in cuts if c not in (T_STOMP, T_POOF)],
    "pop": [T_COMES, T_CUP + 0.25, T_SKATE + 0.3, T_GRAB, T_ERASER - 0.1],
    "boom": [T_STOMP, T_POOF],
    "hit": [HIT, T_POOF + 0.45],
    "rise": [[T_STOMP - 0.36, T_STOMP], [T_A2, T_A2 + 0.45]],
    "rumble": [[T_STOMP, T_THEN]],
    "slide": [[T_ERASED, T_POOF]],
    "ding": [T_CHEER],
}
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=[])
