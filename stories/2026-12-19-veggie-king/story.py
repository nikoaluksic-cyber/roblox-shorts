import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)
OX, OY, OZ = ROOM
BX, BY, BZ = BED

T_ALIVE, T_MY, T_LEFT, T_IT, T_NOCAP, T_GMA, T_ATTIC, T_AND, T_ME, T_HATE, T_SO, T_THREE, T_THEN, T_SHAKING, T_NAH = \
    w(11), w(16), w(18), w(24), w(33), w(35), w(48), w(49), w(63), w(69), w(71), w(84), w(89), w(95), w(96)
T_CBED, T_CSHOE, T_AND2, T_MOVED, T_OUT, T_SPROUT, T_FIFTY, T_FINISH, T_PLATE, T_WE, T_BUT, T_IT2, T_HOW = \
    w(100), w(104), w(108), w(112), w(113), w(116), w(117), w(123), w(125), w(126), w(129), w(138), w(141)
T_SO2, T_BLENDER, T_ONE, T_THE, T_HUGE, T_THE2, T_FINISHED, T_THEN2, T_CAKE, T_I, T_AND3, T_BLINKED = \
    w(142), w(151), w(152), w(155), w(160), w(162), w(165), w(166), w(171), w(172), w(180), w(184)
ORANGE = (245, 130, 30)
GREEN_CUP = (120, 200, 60)
CUPS = [[T_THE - 0.1, T_HUGE + 0.7]]


def cup():
    return [P("Right Arm", "Cylinder", [0.9, 0.75, 0.75], [0, -1.2, 0], GREEN_CUP, rot=[0, 0, 90], show=CUPS),
            P("Right Arm", "Cylinder", [0.7, 0.1, 0.1], [0, -1.85, 0.15], (250, 250, 250), rot=[0, 0, 90], show=CUPS)]


CAST = {
    "jay": dressed("Jay", "d", 0.75, top=hoodie((60, 170, 90), graphic=logo_number((250, 250, 250), bg=(60, 170, 90))), bottom=jeans((50, 60, 100)),
                   shoes=sneakers((240, 60, 60)), hair=cap_hat((240, 60, 60), backwards=True),
                   extras=[[P("Right Arm", "Cylinder", [1.3, 0.38, 0.38], [0, -1.15, 0], ORANGE, rot=[0, 0, 90], show=[[T_SO, T_THREE]])]]),
    "dad": dressed("Dad", "b", 1.0, top=buttoned((200, 60, 50), buttons=(250, 250, 250), collar=(250, 250, 250)), bottom=jeans((40, 50, 80)), shoes=boots((90, 60, 40)),
                   hair=hair_side_part((60, 40, 25)), extras=[glasses(), mustache((60, 40, 25)), cup()]),
    "gma": dressed("Grandma", "a", 0.95, top=dress_top((150, 90, 180)), bottom=slacks((90, 60, 110)), shoes=dress_shoes((60, 40, 60)),
                   hair=bun((215, 215, 220)), extras=[glasses((120, 80, 160), round_=True), necklace((250, 250, 250)), cup()]),
    "dale": dressed("Mr. Dale", "e", 1.1, top=overalls((60, 90, 160), (240, 230, 200)), bottom=jeans((60, 90, 160)), shoes=boots((80, 55, 35)),
                    hair=cap_hat((250, 200, 50)), extras=[beard((40, 30, 25)), cup()]),
    "mom": dressed("Mom", "c", 1.0, top=longsleeve((60, 170, 180)), bottom=jeans((70, 80, 110)), shoes=sneakers((250, 250, 250)),
                   hair=ponytail((50, 30, 20)), extras=[apron((250, 220, 120)), cup()]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


SEAT_Y = 1.55
SEAT_L = (OX - 1.6, SEAT_Y - 0.5, OZ - 4.0)
DAD0, DAD1 = (-10.0, WY, 8.6), (12.0, WY, 8.6)
GMA_Y = (GMA_X + 2.6, 0.1, -12.2)
# the scared line (looking up at the King): facing (+0.86, -0.51), people spread across it
FX, FZ_ = 0.86, -0.51
PX_, PZ_ = 0.51, 0.86
LC = (18.0, 1.5)
LYAW = -59
def line_pos(k):
    x, z = LC[0] + k * 4.8 * PX_, LC[1] + k * 4.8 * PZ_
    return (x, WY if abs(z) > 6.2 else 0.1, z)
DRINK = {"mom": (26.0, WY, 9.0), "dad": (30.6, WY, 9.0), "gma": (35.2, WY, 9.0)}
JAY_S = (2.0, 0.1, 2.5)
JAY_POT = (OX - 4.3, 0.1, OZ - 2.6)
JAY_BED = (BX + 0.6, 0.1, BZ + 0.6)
MOM_K = (OX + 5.0, 0.1, OZ - 1.2)
JAY_FULL = (OX - 4.4, 0.1, OZ - 0.2)

TRACKS = {}
TRACKS["dad"] = [park(0), K(T_MY, (SEAT_L[0], SEAT_L[1], SEAT_L[2]), 180, "sit", "smug", cut=True), K(T_LEFT + 0.3, SEAT_L, 180, "sit", "cheeky"),
                 K(T_IT, DAD0, -90, "walk", "scared", cut=True), K(T_GMA, DAD1, -90, "walk", "yelling"), park(T_GMA + 0.01),
                 K(T_WE, line_pos(-1), LYAW, "lookUp", "scared", cut=True), park(T_BUT),
                 K(T_THE, DRINK["dad"], 180, "chug", "happy", cut=True), park(T_HUGE)]
TRACKS["gma"] = [park(0), K(T_GMA, GMA_Y, 165, "handsHips", "smug", cut=True), K(T_ATTIC - 0.2, GMA_Y, 165, "lookUp", "nervous"), park(T_AND),
                 K(T_WE, line_pos(0), LYAW, "shockedPose", "shocked", cut=True), park(T_BUT),
                 K(T_THE, DRINK["gma"], 180, "chug", "love", cut=True), park(T_HUGE)]
TRACKS["dale"] = [park(0), K(T_WE, line_pos(1), LYAW, "lookUp", "crying", cut=True), park(T_BUT)]
TRACKS["mom"] = [park(0), K(T_THE, DRINK["mom"], 180, "chug", "happy", cut=True), park(T_HUGE),
                 K(T_THEN2, MOM_K, 125, "talk", "happy", cut=True), park(T_I)]
TRACKS["jay"] = [park(0), K(T_ME, SEAT_L, 180, "sit", "smile", cut=True), K(T_HATE, SEAT_L, 180, "sit", "disgusted"),
                 K(T_SO, JAY_POT, 160, "raiseRight", "mischievous", cut=True), K(T_THREE, JAY_POT, 160, "proud", "smug"), park(T_THREE + 0.01),
                 K(T_NAH, JAY_BED, 180, "shockedPose", "scared", cut=True), park(T_AND2),
                 K(T_BUT, JAY_S, 155, "idle", "determined", cut=True), K(T_HOW, JAY_S, 155, "handsHips", "mischievous"), park(T_SO2),
                 K(T_HUGE, JAY_S, 155, "dance", "laugh", cut=True), park(T_THE2),
                 K(T_I, JAY_FULL, 150, "holdBelly", "sick", cut=True)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[10, 12, 40], skyBottom=[40, 45, 100], fog=[26, 30, 70], fogStart=200, fogEnd=1300, ambient=[165, 168, 205],
                        sun=[190, 200, 255], sunPower=1.2, tint=[210, 215, 255], bright=0.0, stars=True)
LIGHTS2["dusk"] = dict(LIGHTS["golden"], ambient=[150, 135, 150], tint=[255, 215, 200], sunPower=1.6)
LIGHTS2["room"] = dict(LIGHTS["day"], ambient=[165, 160, 160], fogStart=300, fogEnd=900)
LIGHTS2["room_night"] = dict(LIGHTS2["night"], ambient=[172, 170, 205], sunPower=1.0, fogStart=300, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


HP = (OX + 1.6, OZ - 0.5)
add(0.0, T_MY, (HP[0], TOP + 3.0, HP[1] + 6.6), (HP[0], TOP + 0.6, HP[1]), 46, push=1.4, kick=[T_ALIVE, 0.9], light="room", note="Hook: veggies on the plate come ALIVE and hop at you")
add(T_MY, T_IT, (OX - 1.4, 4.6, OZ + 4.6), (OX - 1.6, 3.0, OZ - 2.6), 52, push=0.6, light="room", note="dad left one pea on his plate")
SHOTS.append(S2(T_IT, T_GMA, ((-11.4, 4.0, 26.0), (-11.4, 2.2, 8.6)), ((10.6, 4.0, 26.0), (10.6, 2.2, 8.6)), (52, 50), ease="linear", kick=[w(32), 0.7],
                note="the pea chases dad around the block (3 HOURS, no cap)"))
add(T_GMA, T_AND, (GMA_X - 0.6, 6.0, 7.0), (GMA_X - 0.8, 8.6, -17.0), 54, push=1.0, kick=[T_ATTIC, 1.0], note="grandma's 1985 broccoli still lives in her ATTIC")
add(T_AND, T_ME, (79.0, 4.0, 4.0), (84.0, 4.0, -14.0), 54, push=2.4, light="dusk", note="nobody goes near the cornfield (glowing eyes in the corn)")
add(T_ME, T_SO, (OX - 1.4, 4.0, OZ + 3.4), (OX - 1.6, 3.2, OZ - 3.0), 48, push=0.4, light="room", note="Me? I'm Jay. I hate carrots")
add(T_SO, T_THREE, (OX - 4.0, 4.0, OZ + 5.2), (OX - 4.8, 3.0, OZ - 2.8), 54, push=0.6, light="room", note="hid every carrot in mom's flower pot")
add(T_THREE, T_THEN, (OX - 7.0, 4.6, OZ + 3.8), (OX - 7.6, 4.4, OZ - 5.0), 56, push=0.6, kick=[T_THREE, 0.7], light="room", note="365 carrots (calendar DAY 365)")
add(T_THEN, T_NAH, (OX - 5.2, 4.2, OZ + 3.8), (OX - 6.0, 2.8, OZ - 3.0), 50, push=0.6, kick=[T_SHAKING, 1.0], light="room_night", shake=0.01, note="the pot started SHAKING")
add(T_NAH, T_CBED, (BX + 0.6, 3.8, BZ + 7.0), (BX - 0.6, 2.6, BZ - 2.0), 58, push=0.6, light="room_night", note="Nah, this is crazy")
add(T_CBED, T_CSHOE, (BX - 3.0, 4.8, BZ + 3.0), (BX - 3.5, 1.8, BZ - 4.0), 52, push=0.5, light="room_night", note="carrots in my bed")
add(T_CSHOE, T_AND2, (BX + 3.0, 2.2, BZ + 1.6), (BX + 3.0, 1.0, BZ - 2.4), 46, push=0.4, light="room_night", note="carrots in my shoes")
add(T_AND2, T_OUT, (77.0, 9.0, 1.0), (84.0, 3.0, -30.0), 60, push=1.0, kick=[T_MOVED, 1.0], shake=0.03, light="night", note="the cornfield MOVED")
add(T_OUT, T_FIFTY, (76.0, 2.6, 8.0), (84.0, 18.0, -38.0), 70, push=1.0, kick=[T_SPROUT, 1.0], shake=0.03, light="night", note="out came the SPROUT KING")
add(T_FIFTY, T_FINISH, (94.0, 5.0, 2.0), (84.0, 26.0, -40.0), 66, push=1.5, light="night", note="fifty feet tall, with a crown")
add(T_FINISH, T_WE, (84.0, 20.0, -6.0), (84.0, 19.0, -26.0), 56, push=1.5, kick=[T_PLATE, 1.0], shake=0.02, light="night", note="Finish. Your. PLATE.")
c = line_pos(0)
add(T_WE, T_BUT, (c[0] + 17 * FX, 3.8, c[2] + 17 * FZ_), (c[0], 3.8, c[2]), 68, push=0.4, light="night", note="we were cooked")
add(T_BUT, T_SO2, (JAY_S[0] - 1.8, 3.3, JAY_S[2] + 5.4), (JAY_S[0], 2.9, JAY_S[2]), 50, push=0.3, light="night", note="the rule says finish them, never says how")
add(T_SO2, T_ONE, (44.0, 9.0, -9.0), (42.0, 34.0, -64.0), 56, push=1.5, kick=[T_BLENDER, 1.0], light="dawn", note="water tower into a giant BLENDER")
add(T_ONE, T_THE, (62.0, 14.0, 14.0), (62.0, 30.0, -52.0), 72, push=1.5, shake=0.02, light="dawn", note="one giant smoothie (King sucked in)")
add(T_THE, T_HUGE, (30.6, 3.8, 27.0), (30.6, 3.6, 9.0), 62, push=0.6, note="the whole town drank it")
add(T_HUGE, T_THE2, (JAY_S[0] - 1.6, 3.4, JAY_S[2] + 6.0), (JAY_S[0], 2.8, JAY_S[2]), 54, push=0.5, note="Huge W")
add(T_THE2, T_THEN2, (KING[0] - 2.0, 6.0, 10.0), (KING[0] - 3.0, 2.4, -10.0), 58, push=1.2, kick=[T_FINISHED, 1.0], note="The Sprout King? FINISHED (crown in the dirt)")
add(T_THEN2, T_I, (OX + 4.0, 4.6, OZ + 8.0), (OX + 4.1, 3.4, OZ - 1.2), 56, push=0.5, light="room", note="Mom: who wants cake?")
add(T_I, T_AND3, (OX - 3.4, 4.4, OZ + 8.0), (OX - 3.7, 3.0, OZ - 0.6), 56, push=0.4, light="room", note="so full, I left one bite")
add(T_AND3, D, (OX - 1.6, TOP + 1.6, OZ - 0.9 + 4.4), (OX - 1.6, TOP + 0.5, OZ - 0.9), 42, push=1.0, kick=[T_BLINKED, 1.0], light="room", note="and the cake just BLINKED")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_ALIVE, T_SPROUT, T_PLATE, T_BLENDER, T_FINISHED, T_BLINKED, T_MOVED]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_SPROUT, T_BLENDER - 0.35],
    "pop": [T_ALIVE, T_FINISHED, T_BLINKED + 0.1],
    "hit": [T_PLATE, T_ATTIC],
    "ding": [T_HUGE],
    "rumble": [[T_THEN + 0.6, T_NAH], [T_MOVED - 0.4, T_FIFTY + 0.4]],
    "rise": [[T_OUT, T_SPROUT]],
}
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2)
