import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARKED = (-600, -600)

T_YAWN0, T_THE, T_DOWN, T_INST, T_BUS, T_NIGHT, T_GRANDMA, T_GY, T_NIGHT2, T_AGAIN, T_LOWKEY, T_BUT, T_MEGA = w(6), w(7), w(10), w(11), w(12), w(16), w(17), w(18), w(21), w(22), w(23), w(25), w(32)
T_THEN, T_BRO, T_BIGGEST, T_THE2, T_IT, T_SKY, T_CRASH, T_RIGHT, T_THEN2, T_ROLLING, T_ICE, T_MELTED = w(34), w(41), w(48), w(52), w(56), w(61), w(62), w(63), w(69), w(72), w(76), w(80)
T_THE3, T_TOAST, T_NAH, T_THEN3, T_SHE, T_DUMPED, T_HEAD, T_HE, T_THE4, T_SHOT, T_SKY2, T_HUGE = w(81), w(84), w(85), w(89), w(96), w(97), w(105), w(106), w(111), w(113), w(118), w(119)
T_THEN4, T_POP, T_AND, T_YAWNED, T_ITS = w(121), w(125), w(127), w(131), w(132)
OX, OY, OZ = ROOM
BX_, BZ_ = BINGO
SCX, SCZ = SCHOOL

CONTROLLER = [P("Right Arm", "Block", [0.9, 0.3, 0.5], [0, -1.15, -0.2], (30, 30, 35), show=[[T_THEN, T_BRO]])]
BUCKET = [P("Right Arm", "Cylinder", [1.0, 1.0, 1.0], [0, -1.25, -0.55], (90, 150, 230), rot=[0, 90, 0], show=[[T_THEN3, T_HUGE]]),
          P("Right Arm", "Cylinder", [0.06, 0.85, 0.85], [0, -1.25, -1.06], (150, 210, 255), rot=[0, 90, 0], show=[[T_THEN3, T_DUMPED]])]
WET = [P("Head", "Block", [1.3, 0.12, 1.3], [0, 0.66, 0], (90, 170, 255), show=[[T_HEAD, T_THEN4]]),
       P("Head", "Block", [0.14, 0.4, 0.14], [0.55, 0.3, -0.62], (110, 190, 255), show=[[T_HEAD, T_THEN4]])]
CAST = {
    "earl": dressed("Earl", "a", 0.95, top=longsleeve((150, 110, 80), cuffs=(240, 230, 210)), bottom=slacks((120, 120, 130)), shoes=dress_shoes((70, 45, 30)),
                    hair=beanie((110, 120, 140), pom=(250, 250, 250)), extras=[mustache((230, 230, 230)), glasses((60, 60, 65))]),
    "driver": dressed("Gus the Bus Driver", "c", 1.0, top=buttoned((70, 110, 170), buttons=(250, 250, 250), collar=(250, 250, 250), tie=(250, 200, 40)), bottom=slacks((40, 50, 80)),
                      shoes=dress_shoes(), hair=cap_hat((40, 60, 110), brim=(250, 200, 40)), extras=[beard((30, 25, 20))]),
    "june": dressed("Grandma June", "b", 0.95, top=longsleeve((170, 120, 220), cuffs=(250, 250, 250)), bottom=slacks((90, 70, 120)), shoes=dress_shoes((90, 60, 60)),
                    hair=curly((235, 235, 240)), extras=[glasses((200, 60, 120), round_=True), necklace((250, 250, 250))]),
    "noah": dressed("Noah", "d", 0.75, top=hoodie((60, 60, 72), graphic=logo_circle((90, 220, 120))), bottom=track_pants((40, 40, 50), stripe=(90, 220, 120)),
                    shoes=sneakers((250, 250, 250), accent=(90, 220, 120)), hair=hair_spiky((30, 20, 15)), extras=[headphones((30, 30, 35), (90, 220, 120)), CONTROLLER, WET]),
    "lola": dressed("Lola", "d", 0.65, top=overalls((250, 120, 170), (250, 250, 250)), bottom=shorts((250, 120, 170)), shoes=sneakers((250, 210, 60)),
                    hair=pigtails((25, 20, 20), tie=(250, 210, 60)), extras=[BUCKET]),
    "mayor": dressed("Mayor Dale", "a", 1.0, top=buttoned((250, 250, 250), buttons=(40, 40, 45), collar=(250, 250, 250), tie=(200, 40, 50)), bottom=slacks((30, 30, 40)),
                     shoes=dress_shoes(), hair=top_hat(), extras=[mustache((80, 50, 30)), badge()]),
    "teacher": dressed("Ms. Park", "b", 1.0, top=jacket((60, 160, 150), inner=(250, 250, 250)), bottom=slacks((60, 60, 70)), shoes=dress_shoes((120, 50, 50)),
                       hair=long_hair((25, 20, 20), bang="straight"), extras=[glasses((40, 40, 45))]),
    "ava": dressed("Ava", "c", 0.72, top=tshirt((250, 210, 60), graphic=logo_star((255, 255, 255))), bottom=jeans((60, 80, 150)), shoes=sneakers((240, 80, 80)),
                   hair=afro((30, 20, 15)), extras=[bow((240, 80, 80)), backpack((90, 160, 240))]),
    "jin": dressed("Jin", "a", 0.72, top=tshirt((80, 190, 110), graphic=logo_stripes((255, 255, 255))), bottom=shorts((50, 50, 60)), shoes=sneakers((250, 250, 250)),
                   hair=buzz((30, 25, 20)), extras=[backpack((240, 150, 40))]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


EARL0 = (EARL_X, WY, -8.5)
EARL_B = (BX_ + 4.1, 1.33, BZ_ - 0.2)
DRIVER = (BUS[0] + 5.6, 0.1, 7.3)
JUNE = (BX_ - 1.0, 1.33, BZ_ - 2.5)
NOAH_R = (OX - 0.4, 1.52, OZ + 0.5)
NOAH_W = (44.0, 0.1, -12.6)
NOAH = (38.0, 0.1, -20.0)
LOLA = (41.3, 0.1, -20.0)
MAYOR = (-12.0, WY, 13.5)
TEACH = (60.0, 0.1, -28.5)
ROW = {"ava": (39.5, 0.1, -23.5), "jin": (44.0, 0.1, -23.5), "noah": (48.5, 0.1, -23.5), "lola": (52.6, 0.1, -23.5)}


def row(cid):
    p = ROW[cid]
    return [K(T_THEN4, p, 180, "idle", "neutral", cut=True), K(T_POP, p, 180, "shockedPose", "worried"), K(T_AND, p, 180, "yawn", "yawn"),
            K(T_ITS, p, 180, "shockedPose", "gasp")]


TRACKS = {}
TRACKS["earl"] = [K(0, EARL0, 175, "idle", "sleepy", cut=True), K(T_YAWN0 - 0.15, EARL0, 175, "yawn", "yawn"), K(T_DOWN + 0.1, EARL0, 175, "shockedPose", "gasp"),
                  K(T_INST, EARL0, 175, "shockedPose", "shocked"), park(T_BUS),
                  K(T_GRANDMA, EARL_B, 90, "sit", "happy", cut=True), K(T_NIGHT2, EARL_B, 120, "sit", "annoyed"), K(T_LOWKEY, EARL_B, 125, "sit", "annoyed"), park(T_BUT)]
TRACKS["driver"] = [park(0), K(T_BUS, DRIVER, 180, "idle", "tired", cut=True), K(T_BUS + 0.35, DRIVER, 180, "yawn", "yawn"), K(T_NIGHT, DRIVER, 180, "shockedPose", "awkward"),
                    park(T_GRANDMA)]
TRACKS["june"] = [park(0), K(T_GRANDMA, JUNE, 180, "sit", "happy", cut=True), K(T_GY - 0.05, JUNE, 180, "sit", "yawn"), K(T_NIGHT2, JUNE, 180, "sit", "awkward"),
                  K(T_LOWKEY, JUNE, 180, "sit", "sleepy"), park(T_BUT)]
TRACKS["noah"] = [park(0), K(T_THEN, NOAH_R, -40, "sit", "determined", cut=True), K(T_THEN + 0.8, NOAH_R, -40, "sit", "tired"),
                  K(T_BRO, NOAH_W, 200, "walk", "sleepy", cut=True), K(T_BIGGEST - 0.15, NOAH, 185, "walk", "sleepy"), K(T_BIGGEST - 0.1, NOAH, 185, "yawn", "yawn"),
                  K(T_IT, NOAH, 185, "lookUp", "sleepy"), K(T_CRASH, NOAH, 205, "shockedPose", "gasp"), K(T_RIGHT, NOAH, 200, "tired", "sleeping"),
                  K(T_HEAD, NOAH, 215, "shockedPose", "shocked"), K(T_HE, NOAH, 215, "shockedPose", "amazed"), K(T_HUGE, NOAH, 215, "laugh", "laugh")] + row("noah")
TRACKS["lola"] = [park(0), K(T_THEN3, LOLA, 135, "holdTray", "determined", cut=True), K(T_SHE, LOLA, 135, "holdTray", "mischievous"),
                  K(T_DUMPED, LOLA, 120, "raiseRight", "evil"), K(T_HE, LOLA, 135, "laugh", "laugh"), K(T_HUGE, LOLA, 145, "proud", "proud")] + row("lola")
TRACKS["mayor"] = [park(0), K(T_THE3, MAYOR, 200, "idle", "proud", cut=True), K(T_TOAST, MAYOR, 200, "shockedPose", "shocked"), K(T_NAH, MAYOR, 195, "shockedPose", "crying"),
                   park(T_THEN3)]
TRACKS["teacher"] = [park(0), K(T_THEN4, TEACH, 120, "talk", "smug", cut=True), K(T_AND, TEACH, 125, "idle", "confused"), K(T_ITS, TEACH, 125, "shockedPose", "shocked")]
TRACKS["ava"] = [park(0)] + row("ava")
TRACKS["jin"] = [park(0)] + row("jin")

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[8, 10, 35], skyBottom=[30, 36, 85], fog=[20, 24, 60], fogStart=200, fogEnd=1400, ambient=[140, 146, 190],
                        sun=[170, 180, 255], sunPower=1.0, tint=[210, 215, 255], bright=0.0, stars=True)
LIGHTS2["room"] = dict(LIGHTS["day"], ambient=[150, 150, 190], sunPower=1.2, tint=[220, 225, 255], fogStart=250, fogEnd=900)
LIGHTS2["fallen"] = dict(LIGHTS["golden"], skyTop=[70, 80, 150], skyBottom=[255, 150, 90], ambient=[165, 140, 130], sunPower=2.4)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


E = EARL0
SHOTS = [
    still(0.0, T_THE, (E[0] - 2.0, 2.2, E[2] + 7.0), (E[0] + 1.0, 4.4, -16.0), 58, push=0.8, note="Hook: every time you yawn (Earl yawns, the sun behind him)"),
    still(T_THE, T_INST, (E[0] + 2.0, 7.0, 10.0), (E[0] + 8.0, 30.0, -120.0), 62, push=1.0, kick=[T_DOWN, 1.0], note="the sun goes DOWN"),
    still(T_INST, T_BUS, (E[0] + 2.0, 7.0, 10.0), (E[0] + 8.0, 30.0, -120.0), 62, push=0.5, light="night", note="Instantly (night)"),
    still(T_BUS, T_NIGHT, (DRIVER[0] + 1.5, 4.5, DRIVER[2] + 12.0), (DRIVER[0] - 1.5, 4.4, 4.5), 60, push=0.8, note="the bus driver yawned"),
    still(T_NIGHT, T_GRANDMA, (DRIVER[0] + 1.5, 4.0, DRIVER[2] + 9.0), (DRIVER[0] - 1.0, 4.4, 4.5), 58, push=0.6, kick=[T_NIGHT, 1.0], light="night", note="NIGHT"),
    still(T_GRANDMA, T_NIGHT2, (BX_ + 1.0, 4.2, BZ_ + 10.0), (BX_ - 0.5, 8.0, -80.0), 60, push=0.8, note="Grandma yawned at bingo"),
    still(T_NIGHT2, T_LOWKEY, (BX_ + 1.0, 4.2, BZ_ + 10.0), (BX_ - 0.5, 8.0, -80.0), 60, push=0.5, kick=[T_AGAIN, 1.0], light="night", note="Night AGAIN"),
    still(T_LOWKEY, T_BUT, (EARL_B[0] - 3.8, 3.4, EARL_B[2] + 4.8), (EARL_B[0], 2.9, EARL_B[2]), 54, push=0.5, light="night", note="Lowkey annoying (Earl)"),
    still(T_BUT, T_THEN, (RULE[0], 5.2, RULE[1] - 18.0), (RULE[0], 5.2, RULE[1]), 56, push=1.0, kick=[T_MEGA, 0.9], note="rule: never do a MEGA yawn"),
    still(T_THEN, T_BRO, (OX - 2.2, 3.4, OZ + 5.2), (OX + 0.8, 2.2, OZ - 1.2), 58, push=0.6, light="room", note="Noah stayed up all night gaming"),
    S2(T_BRO, T_BIGGEST, ((NOAH[0] - 1.0, 3.6, NOAH[2] + 13.0), (NOAH_W[0] - 2.0, 2.4, NOAH_W[2] - 3.0)), ((NOAH[0] - 1.0, 3.6, NOAH[2] + 11.5), (NOAH[0] + 0.5, 2.4, NOAH[2])), (58, 56),
       note="Bro walked into school"),
    still(T_BIGGEST, T_THE2, (NOAH[0] + 0.3, 3.0, NOAH[2] + 5.0), (NOAH[0], 3.0, NOAH[2]), 52, push=0.5, kick=[T_BIGGEST, 0.8], note="the biggest yawn in history"),
    S2(T_THE2, T_CRASH, ((36.0, 3.0, -2.0), (-4.0, 54.0, -30.0)), ((36.0, 3.0, -2.0), (44.0, 6.0, -22.0)), (64, 62), kick=[T_SKY, 0.9], ease="inout",
       note="the sun fell out of the SKY"),
    still(T_CRASH, T_RIGHT, (40.0, 8.0, 4.0), (45.0, 4.0, -22.0), 62, push=1.2, kick=[T_CRASH, 1.0], shake=0.05, light="fallen", note="CRASH"),
    still(T_RIGHT, T_THEN2, (40.0, 4.5, -4.0), (43.0, 4.0, -21.0), 60, push=0.8, light="fallen", note="right in the schoolyard (Noah asleep in front)"),
    S2(T_THEN2, T_ICE, ((30.0, 6.0, 16.0), (46.0, 4.0, -12.0)), ((26.0, 6.0, 16.0), (26.0, 4.0, 0.0)), (60, 58), kick=[T_ROLLING, 0.9], light="fallen", shake=0.02,
       note="it started ROLLING down Main Street"),
    still(T_ICE, T_THE3, (4.0, 5.0, 12.0), (16.0, 3.5, -17.0), 60, push=0.8, kick=[T_MELTED, 1.0], light="fallen", note="the ice cream shop? MELTED"),
    still(T_THE3, T_NAH, (-3.0, 4.5, 23.0), (-7.0, 2.5, 6.0), 60, push=0.8, kick=[T_TOAST, 0.9], light="fallen", note="the mayor's car? Toast"),
    still(T_NAH, T_THEN3, (MAYOR[0] + 0.6, 4.6, MAYOR[2] + 5.6), (MAYOR[0], 4.3, MAYOR[2]), 52, push=0.5, light="fallen", note="Nah, this is crazy (mayor)"),
    still(T_THEN3, T_SHE, (LOLA[0] + 1.6, 3.0, LOLA[2] + 5.5), (LOLA[0], 2.4, LOLA[2]), 54, push=0.5, light="fallen", note="his sister Lola had a plan (bucket)"),
    still(T_SHE, T_HE, (39.7, 3.4, -10.5), (39.7, 2.8, -20.0), 58, push=0.6, light="fallen", note="she dumped ice water on Noah's head"),
    still(T_HE, T_THE4, (NOAH[0] + 0.2, 3.1, NOAH[2] + 4.6), (NOAH[0], 3.0, NOAH[2]), 50, push=0.4, light="fallen", note="he woke up so fast"),
    S2(T_THE4, T_HUGE, ((SUN_END_X + 8.0, 4.0, 16.0), (SUN_END_X, 5.0, 0.0)), ((SUN_END_X + 8.0, 4.0, 16.0), (SUN_END_X, 40.0, -10.0)), (62, 62), kick=[T_SKY2, 0.9],
       light="fallen", ease="inout", note="the sun shot right back into the SKY"),
    still(T_HUGE, T_THEN4, (39.7, 3.6, -9.0), (39.7, 6.0, -20.0), 60, push=0.6, note="Huge W (sun back in the sky)"),
    still(T_THEN4, T_AND, (TEACH[0] - 1.2, 4.6, TEACH[2] + 8.0), (TEACH[0], 5.0, TEACH[2]), 58, push=0.6, note="the teacher said: Pop quiz"),
    still(T_AND, T_ITS, (46.0, 4.0, -8.0), (46.0, 9.0, -40.0), 62, push=0.8, kick=[T_YAWNED, 1.0], note="the whole class YAWNED (sun drops behind the school)"),
    still(T_ITS, D, (46.0, 4.0, -8.0), (46.0, 6.0, -40.0), 62, push=0.8, light="night", note="It's over (night)"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_DOWN, T_NIGHT, T_AGAIN, T_CRASH, T_MELTED, T_TOAST, T_HEAD, T_SKY2, T_YAWNED]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)] + [T_SKY2],
    "pop": [T_MEGA, T_HEAD, T_POP],
    "hit": [T_TOAST, T_HEAD],
    "boom": [T_CRASH],
    "ding": [T_HUGE],
    "slide": [[T_DOWN, T_DOWN + 0.35], [T_NIGHT - 0.34, T_NIGHT], [T_NIGHT2 - 0.36, T_NIGHT2], [T_YAWNED, T_YAWNED + 0.4]],
    "rumble": [[T_ROLLING - 0.3, T_TOAST + 1.0]],
    "rise": [[T_SHOT, T_SKY2 + 0.3]],
    "plane": [[T_IT, T_CRASH]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
