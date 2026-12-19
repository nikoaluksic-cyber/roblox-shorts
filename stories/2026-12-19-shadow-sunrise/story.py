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

T_SHADOW, T_GETS, T_DAD, T_GRANDMA, T_BACKFLIPS, T_OUR, T_FRIDGE, T_BUT, T_SUNRISE, T_OR, T_FOREVER, T_THATS = \
    w(8), w(9), w(16), w(27), w(30), w(34), w(40), w(41), w(49), w(50), w(60), w(61)
T_ME, T_I, T_MENACE, T_THEN, T_FELL, T_IWOKE, T_MILOS, T_GONE, T_NAH, T_EVERY, T_MILOS2, T_AND, T_TICK, T_MINE = \
    w(73), w(76), w(89), w(90), w(93), w(96), w(103), w(106), w(107), w(111), w(120), w(125), w(135), w(143)
T_BUT2, T_SO, T_BOOM, T_THE, T_EVERY2, T_MILOS3, T_HUGE, T_AND2, T_GRIMM, T_THANKS, T_BUT3, T_AND3, T_SHAD, T_YAWNED = \
    w(144), w(150), w(158), w(159), w(165), w(171), w(178), w(180), w(184), w(190), w(192), w(199), w(201), w(203)
FZ = HZ + 7.0
SH = [18, 18, 24]


def shadow(name, scale, hat=None):
    parts = []
    if hat == "top":
        parts = top_hat(c=(16, 16, 22), band=(16, 16, 22))
    return {"name": name, "scale": scale, "skin": SH, "shirt": SH, "arms": SH, "pants": SH, "parts": parts}


CAST = {
    "dad": dressed("Dad", "b", 1.0, top=buttoned((90, 120, 170), buttons=(250, 250, 250), collar=(250, 250, 250)), bottom=track_pants((60, 60, 70)), shoes=sneakers((250, 250, 250)),
                   hair=hair_spiky((70, 45, 25)), extras=[beard((70, 45, 25))]),
    "dad_sh": shadow("Dad's Shadow", 1.0),
    "gma_sh": shadow("Grandma's Shadow", 0.95),
    "ron_sh": shadow("Ron's Shadow", 1.15),
    "steve": dressed("Steve", "a", 1.0, top=tshirt((60, 170, 120), graphic=logo_stripes((250, 250, 250))), bottom=jeans((50, 60, 90)), shoes=sneakers((40, 40, 45)),
                     hair=buzz((150, 110, 60))),
    "kai": dressed("Kai", "c", 0.75, top=hoodie((70, 80, 200), graphic=logo_circle((250, 210, 60))), bottom=track_pants((40, 40, 50), stripe=(250, 210, 60)),
                   shoes=sneakers((250, 250, 250), accent=(70, 80, 200)), hair=curly((35, 22, 15)), extras=[[P("Right Arm", "Cylinder", [1.6, 0.32, 0.32], [0, -1.15, 0], (230, 50, 50), rot=[0, 0, 90], show=[[T_SO, T_BOOM - 0.5]])]]),
    "milo": dressed("Milo", "c", 0.55, top=longsleeve((150, 220, 250), graphic=logo_star((250, 250, 250))), bottom=shorts((150, 220, 250)), shoes=sneakers((250, 250, 250)),
                    hair=hair_spiky((35, 22, 15))),
    "milo_sh": shadow("Milo's Shadow", 0.55),
    "grimm_sh": shadow("Mr. Grimm's Shadow", 1.05, hat="top"),
    "sh_a": shadow("Shadow", 1.0),
    "sh_b": shadow("Shadow", 0.9),
    "grimm": dressed("Mr. Grimm", "a", 1.0, top=jacket((90, 90, 100), inner=(250, 250, 250)), bottom=slacks((60, 60, 70)), shoes=dress_shoes(),
                     hair=top_hat(), extras=[beard((235, 235, 235)), mustache((235, 235, 235))]),
    "kai_sh": shadow("Kai's Shadow", 0.75),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


CHAIR = (KAI_X - 5.5, -12.6)
DAD = (CHAIR[0], 0.8, CHAIR[1])
DADSH0 = (CHAIR[0] + 0.4, WY, CHAIR[1] + 4.6)
GMA = (GAR[0], GAR_TOP + 0.25, GAR[1] + 1.0)
RON = (RON_X + 0.0, 0.1, -12.6)
STEVE0, STEVE1 = (RON_X - 5.0, 0.1, -12.0), (RON_X - 1.4, WY, -8.6)
KAI_C = (OX + 3.6, 1.225, OZ - 1.0)
MILO = (OX - 2.8, 1.03, OZ - 4.6)
MILOSH = (OX + 0.6, 0.1, OZ - 3.0)
KAI_W = (OX + 1.8, 0.1, OZ - 1.6)
KAI_S = (9.5, 0.1, 5.0)
GRIMM_S0, GRIMM_S1 = (34.0, 0.1, 0.0), (16.0, 0.1, 0.0)
BIKE0, BIKE1 = (40.0, 0.1, 6.4), (22.0, 0.1, 6.4)
CROWD = {"sh_a": (26.0, -4.6), "gma_sh": (30.0, 0.0), "ron_sh": (35.0, -4.6), "dad_sh": (40.0, 0.5), "sh_b": (45.0, -4.0)}
HOMES = {"sh_a": RON_X - 6, "gma_sh": GMA_X, "ron_sh": RON_X, "dad_sh": KAI_X, "sh_b": GMA_X + 6, "grimm_sh": GRIMM_X}
GRIMM_D0, GRIMM_D1 = (GRIMM_X, 0.42, -16.4), (GRIMM_X, 0.1, -13.4)
KAI_G = (GRIMM_X + 3.6, WY, -8.6)
KAI_E = (KAI_X + 2.2, WY, -6.9)
KAISH = (KAI_X + 5.4, WY, -10.0)
T_CROWD1 = T_EVERY + 2.2
T_SUCK = T_EVERY2 + 0.25


def crowd(cid, extra_before=None):
    x, z = CROWD[cid]
    ks = [K(T_EVERY, (x + 14.0, 0.1, z), 90, "walk", "shadow_grin", cut=True), K(T_CROWD1, (x, 0.1, z), 90, "walk", "shadow_grin"),
          K(T_CROWD1 + 0.05, (x, 0.1, z), 95, "idle", "shadow_grin"), K(T_BOOM + 0.05, (x, 0.1, z), 95, "shockedPose", "shadow_shock"),
          K(T_SUCK, (x, 0.1, z), 95, "dive", "shadow_shock"), K(T_SUCK + 0.45, (HOMES[cid], 3.0, FZ + 1.0), 90, "dive", "shadow_shock"), park(T_SUCK + 0.5)]
    return ks


TRACKS = {}
TRACKS["dad"] = [K(0, DAD, 180, "sit", "sleeping", cut=True), K(T_GRANDMA, DAD, 180, "sit", "sleeping"), park(T_GRANDMA)]
TRACKS["dad_sh"] = [park(0), K(T_SHADOW, DADSH0, 185, "idle", "shadow_grin", cut=True), K(T_DAD - 0.05, DADSH0, 185, "laugh", "shadow_grin"),
                    K(T_DAD, (KAI_X + 2.0, 0.1, -13.3), -90, "walk", "shadow_grin", cut=True), K(T_GRANDMA, (KAI_X + 8.0, 0.1, -13.3), -90, "walk", "shadow_grin"),
                    park(T_GRANDMA + 0.01)] + crowd("dad_sh")
TRACKS["gma_sh"] = [park(0), K(T_GRANDMA, GMA, 180, "backflip", "shadow_grin", cut=True), park(T_OUR)] + crowd("gma_sh")
TRACKS["ron_sh"] = [park(0), K(T_OUR, RON, -80, "laugh", "shadow_grin", cut=True), K(T_FRIDGE + 0.1, RON, -80, "proud", "shadow_grin"), park(T_BUT)] + crowd("ron_sh")
TRACKS["steve"] = [park(0), K(T_OR, STEVE0, 180, "idle", "evil", cut=True), K(T_OR + 0.4, STEVE0, 180, "walk", "evil"), K(T_FOREVER, STEVE1, 180, "walk", "evil"),
                   K(T_FOREVER + 0.05, STEVE1, 180, "laugh", "evil"), park(T_THATS)]
TRACKS["kai"] = [park(0), K(T_ME, KAI_C, 155, "sit", "tired", cut=True), K(T_I, KAI_C, 155, "sit", "determined"), K(T_MENACE, KAI_C, 155, "sit", "annoyed"),
                 K(T_FELL, KAI_C, 155, "sit", "sleepy"), K(T_FELL + 0.2, KAI_C, 155, "tired", "sleeping"), K(T_FELL + 0.21, KAI_C, 155, "sit", "sleeping"),
                 K(T_IWOKE + 0.15, KAI_C, 155, "sitShock", "shocked"), K(T_NAH, KAI_W, 180, "shockedPose", "scared", cut=True),
                 K(T_EVERY, KAI_S, -118, "shockedPose", "scared", cut=True), K(T_TICK, KAI_S, -118, "idle", "worried"), K(T_BUT2, KAI_S, -118, "idle", "determined"),
                 K(T_SO, (PILE[0] + 2.6, 0.1, PILE[2] + 1.2), 110, "raiseRight", "mischievous", cut=True), K(T_BOOM - 0.5, (PILE[0] + 2.6, 0.1, PILE[2] + 1.2), 110, "shockedPose", "excited" if False else "amazed"),
                 K(T_THE, KAI_S, -118, "lookUp", "amazed", cut=True), K(T_HUGE, KAI_S, -140, "dance", "laugh"),
                 K(T_AND2, KAI_G, 140, "idle", "happy", cut=True), K(T_THANKS, KAI_G, 140, "wave", "happy"),
                 K(T_BUT3, KAI_E, 180, "tired", "tired", cut=True), K(T_AND3, KAI_E, 180, "tired", "sleepy")]
TRACKS["milo"] = [park(0), K(T_ME, MILO, 180, "sit", "sleeping", cut=True), K(T_MILOS3 + 0.8, MILO, 180, "sit", "smile"), K(T_HUGE, MILO, 180, "sit", "sleeping")]
TRACKS["milo_sh"] = [park(0), K(T_I, MILOSH, 200, "dance", "shadow_grin", cut=True), park(T_THEN),
                     K(T_MILOS2, (BIKE0[0] + 0.4, 1.58, BIKE0[2]), 90, "sit", "shadow_grin", cut=True), K(T_MILOS2 + 2.6, (BIKE1[0] + 0.4, 1.58, BIKE1[2]), 90, "sit", "shadow_grin"),
                     K(T_BOOM + 0.05, (BIKE1[0] + 0.4, 1.58, BIKE1[2]), 90, "sitShock", "shadow_shock"), park(T_SUCK),
                     K(T_MILOS3, (OX + 4.2, 5.0, OZ - 5.0), 135, "dive", "shadow_shock", cut=True), K(T_MILOS3 + 0.7, (OX - 2.2, 2.0, OZ - 4.5), 120, "dive", "shadow_shock"),
                     park(T_MILOS3 + 0.75)]
TRACKS["grimm_sh"] = [park(0), K(T_EVERY, GRIMM_S0, 90, "walk", "shadow_grin", cut=True), K(T_EVERY + 4.2, GRIMM_S1, 90, "walk", "shadow_grin"),
                      K(T_EVERY + 4.25, GRIMM_S1, 100, "idle", "shadow_grin"), K(T_TICK, GRIMM_S1, 105, "talk", "shadow_grin"), K(T_MINE + 0.4, GRIMM_S1, 105, "handsHips", "shadow_grin"),
                      K(T_BOOM + 0.05, GRIMM_S1, 105, "shockedPose", "shadow_shock"), K(T_SUCK, GRIMM_S1, 105, "dive", "shadow_shock"),
                      K(T_SUCK + 0.6, (GRIMM_X, 3.0, FZ + 1.0), -90, "dive", "shadow_shock"), park(T_SUCK + 0.65)]
TRACKS["sh_a"] = [park(0)] + crowd("sh_a")
TRACKS["sh_b"] = [park(0)] + crowd("sh_b")
TRACKS["grimm"] = [park(0), K(T_AND2, GRIMM_D0, 180, "walk", "smile", cut=True), K(T_THANKS - 0.3, GRIMM_D1, 170, "walk", "happy"),
                   K(T_THANKS - 0.25, GRIMM_D1, 165, "wave", "happy"), K(T_BUT3, GRIMM_D1, 165, "idle", "happy"), park(T_BUT3 + 0.01)]
TRACKS["kai_sh"] = [park(0), K(T_SHAD, KAISH, 180, "idle", "shadow", cut=True), K(T_YAWNED - 0.1, KAISH, 180, "yawn", "shadow_yawn")]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[8, 10, 35], skyBottom=[35, 40, 95], fog=[22, 26, 65], fogStart=180, fogEnd=1200, ambient=[145, 150, 195],
                        sun=[170, 180, 255], sunPower=1.0, tint=[205, 210, 255], bright=0.0, stars=True)
LIGHTS2["room"] = dict(LIGHTS2["night"], ambient=[160, 160, 200], sunPower=1.2, fogStart=300, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="night", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


cx, cz = CHAIR
add(0.0, w(11), (cx + 1.6, 3.6, cz + 13.5), (cx + 0.4, 2.4, cz + 1.5), 58, push=1.2, kick=[T_SHADOW, 0.8], note="Hook: dad asleep, his shadow gets up")
add(w(11), T_DAD, (DADSH0[0] + 0.3, 4.4, DADSH0[2] + 7.2), (DADSH0[0], 4.0, DADSH0[2]), 52, push=0.5, note="it does whatever it wants (shadow grin)")
add(T_DAD, T_GRANDMA, (KAI_X + 7.0, 3.6, -1.0), (KAI_X + 6.0, 2.2, -13.3), 58, push=0.8, note="dad's shadow mows the lawn at 3am")
add(T_GRANDMA, T_OUR, (GAR[0] + 1.0, 9.0, GAR[1] + 17.0), (GAR[0], 8.4, GAR[1] + 1.0), 54, push=0.8, kick=[T_BACKFLIPS, 0.9], note="grandma's shadow does BACKFLIPS on the roof")
add(T_OUR, T_BUT, (RON_X + 1.2, 4.6, 3.0), (RON_X + 1.2, 3.4, -12.5), 62, push=0.8, kick=[T_FRIDGE, 1.0], note="the neighbor's shadow ate his whole FRIDGE")
add(T_BUT, T_OR, (KAI_X - 4.0, 17.0, 8.0), (120.0, 15.0, -180.0), 62, push=1.0, kick=[T_SUNRISE, 0.8], light="dawn", note="back before SUNRISE (sun on the horizon)")
add(T_OR, T_THATS, (RON_X - 3.6, 4.2, 4.0), (RON_X - 4.0, 3.4, -13.0), 58, push=0.8, kick=[T_FOREVER, 1.0], light="dawn", note="it takes your body; you become the shadow FOREVER")
add(T_THATS, T_ME, (GRIMM_X - 2.0, 4.0, 7.0), (GRIMM_X - 2.0, 5.5, -17.0), 58, push=1.4, note="nobody has seen the real Mr. Grimm in 20 years")
add(T_ME, T_I, (KAI_C[0] + 0.2, 3.4, KAI_C[2] + 4.0), (KAI_C[0] - 0.3, 3.1, KAI_C[2]), 48, push=0.3, light="room", note="Me? I'm Kai (tired, in the chair)")
add(T_I, T_THEN, (OX - 0.6, 4.4, OZ + 6.5), (OX - 1.0, 2.2, OZ - 4.0), 62, push=0.8, kick=[T_MENACE, 0.9], light="room", note="Milo's shadow is a MENACE")
add(T_THEN, T_IWOKE, (KAI_C[0] + 0.4, 3.0, KAI_C[2] + 3.6), (KAI_C[0] - 0.3, 2.8, KAI_C[2]), 46, push=0.3, light="room", note="then last night I fell asleep")
add(T_IWOKE, T_MILOS, (OX + 5.0, 3.2, OZ + 4.2), (OX + 5.4, 2.4, OZ - 3.6), 58, push=0.4, light="room", note="woke up at 5:58 (clock)")
add(T_MILOS, T_NAH, (OX - 1.4, 3.6, OZ + 3.0), (OX - 1.4, 2.8, OZ - 5.8), 58, push=0.6, kick=[T_GONE, 1.0], light="room", note="Milo's shadow was GONE (blank wall, open window)")
add(T_NAH, T_EVERY, (KAI_W[0] + 0.2, 3.0, KAI_W[2] + 3.6), (KAI_W[0], 2.8, KAI_W[2]), 48, push=0.4, light="room", note="Nah, this is crazy")
add(T_EVERY, T_MILOS2, (8.0, 4.5, 14.0), (30.0, 3.0, 0.0), 60, push=1.0, note="every shadow in town was out on Main Street")
SHOTS.append(S2(T_MILOS2, T_AND, ((37.0, 3.2, 15.5), (36.0, 0.6, 6.4)), ((36.0, 3.2, 15.0), (35.0, 0.6, 6.4)), (54, 52), ease="linear",
                note="Milo's shadow riding my bike"))
add(T_AND, T_TICK, (GRIMM_S1[0] - 6.0, 4.5, 9.8), (GRIMM_S1[0] + 2.0, 4.0, 0.0), 56, push=1.5, note="in front, in a top hat, Mr. Grimm's shadow")
add(T_TICK, T_BUT2, (GRIMM_S1[0] - 4.2, 4.6, 2.6), (GRIMM_S1[0], 4.4, 0.0), 48, push=0.5, kick=[T_MINE, 1.0], note="Tick tock, kid. At sunrise his body is MINE")
add(T_BUT2, T_SO, (KAI_S[0] + 3.0, 3.0, KAI_S[2] + 2.4), (KAI_S[0], 2.8, KAI_S[2]), 48, push=0.3, note="shadows hate one thing: light")
add(T_SO, T_BOOM, (PILE[0] + 0.6, 2.8, PILE[2] + 9.0), (PILE[0] + 1.6, 2.4, PILE[2] + 0.4), 58, push=0.5, note="grabbed Grandpa's fireworks, all of them")
add(T_BOOM, T_THE, (8.0, 3.0, 14.0), (10.0, 45.0, -40.0), 68, push=1.0, kick=[T_BOOM, 1.0], shake=0.04, note="BOOM (fireworks fill the sky)")
add(T_THE, T_EVERY2, (8.0, 5.0, 16.0), (26.0, 4.0, -2.0), 62, push=1.0, light="day", note="the sky lit up like noon")
add(T_EVERY2, T_MILOS3, (14.0, 7.0, 18.0), (24.0, 4.0, -12.0), 64, push=1.0, light="day", note="every shadow got sucked back home")
add(T_MILOS3, T_HUGE, (OX - 0.4, 4.0, OZ + 4.0), (OX - 0.8, 3.2, OZ - 5.0), 60, push=0.6, light="day", note="Milo's flew right back into his bed")
add(T_HUGE, T_AND2, (KAI_S[0] + 4.0, 3.4, KAI_S[2] + 6.0), (KAI_S[0], 2.6, KAI_S[2]), 54, push=0.4, light="day", note="Huge W")
add(T_AND2, T_BUT3, (GRIMM_X + 1.8, 4.6, 4.0), (GRIMM_X + 1.0, 3.8, -14.0), 58, push=1.0, light="day", note="Mr. Grimm walked outside: thanks, kid")
add(T_BUT3, T_AND3, (KAI_E[0] + 0.2, 3.3, KAI_E[2] + 4.0), (KAI_E[0], 3.0, KAI_E[2]), 48, push=0.3, light="golden", note="awake for thirty hours")
add(T_AND3, D, (KAI_E[0] - 1.6, 3.8, KAI_E[2] + 8.0), (KAI_E[0] + 1.4, 3.0, KAI_E[2] - 2.0), 56, push=0.6, kick=[T_YAWNED, 1.0], light="golden",
    note="and my shadow just YAWNED")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_BOOM, T_GONE, T_FOREVER, T_MINE, T_YAWNED, T_FRIDGE]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)] + [T_SUCK],
    "boom": [T_BOOM, T_BOOM + 0.3],
    "pop": [T_FRIDGE, T_MILOS3 + 0.7, T_SHAD],
    "hit": [T_FOREVER, T_MINE],
    "ding": [T_HUGE, T_IWOKE],
    "rise": [[T_BOOM - 0.45, T_BOOM]],
    "rumble": [[T_EVERY, T_EVERY + 2.0]],
    "alarm": [[T_IWOKE, T_IWOKE + 0.9]],
}
qa = [(c, T_SUCK - 0.05, T_SUCK + 0.75, "sucked back into their houses through the walls") for c in ("sh_a", "sh_b", "gma_sh", "ron_sh", "dad_sh", "grimm_sh")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
