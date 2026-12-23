import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)
T_HOOK = 1.25
T_ALIVE, T_BUT, T_GPA, T_MAYORS, T_MAYOR, T_MINE, T_HES, T_THEN, T_SUNNY, T_ALL, T_CHUNK, T_FOREVER, T_TRY1, T_HE, T_ONLY, T_HEAD, T_TRY2, T_HE2, T_SANK, T_TRY3, T_IT, T_FIRST = \
    w(8), w(9), w(15), w(20), w(25), w(27), w(30), w(36), w(41), w(42), w(46), w(50), w(51), w(55), w(58), w(60), w(62), w(70), w(71), w(72), w(79), w(81)
T_MORNING, T_CHUNK2, T_DRIP, T_THEN2, T_SNOW, T_MADE, T_SNOWW, T_I, T_STUFF, T_TOUCH, T_CHUNK3, T_SNOWB, T_BOOTS, T_JULY, T_BUT2, T_RED, T_CHERRY = \
    w(82), w(87), w(89), w(90), w(97), w(99), w(101), w(102), w(108), w(113), w(116), w(119), w(121), w(122), w(128), w(132), w(138)
CX, CZ = CHUNK
RX, RY, RZ = INSIDE
SX, SY, SZ = SUMMER
TVX, TVZ = RX - 2.0, RZ - 8.9
FZX, FZZ = RX - 11.0, RZ - 7.0
TBX, TBZ = RX + 10.0, RZ - 5.5
IG = (-7.0, 2.0)
TH = (24.0, -4.0)
CONEC = [(240, 60, 80), (80, 160, 240), (250, 220, 60), (120, 220, 100), (240, 120, 200)]


def yaw_to(a, b):
    return math.degrees(math.atan2(-(b[0] - a[0]), -(b[2] - a[2])))


def cones_held(show):
    out = []
    for k, c in enumerate(CONEC[:4]):
        dx = -1.4 + k * 0.6
        out += [P("Right Arm", "Block", [0.4, 0.4, 0.6], [dx * 0.7 - 0.2, -1.2, 0.1], (225, 175, 105), show=show),
                P("Right Arm", "Ball", [0.55, 0.55, 0.55], [dx * 0.7 - 0.2, -1.2, -0.35], c, show=show)]
    return out


CAST = {
    "mia": dressed("Mia", "d", 0.75, top=jacket((150, 90, 200), inner=WHITE if False else (250, 250, 250)), bottom=jeans((50, 60, 100)), shoes=boots((120, 80, 50)),
                   hair=beanie((240, 80, 120)), extras=[scarf((250, 200, 60)), cones_held([[T_I, T_TOUCH]])]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


M_Y = (-1.6, 0.1, 0.6)
M_HUG = (0.25, 0.1, -0.6)
M_TV = (RX + 3.0, 0.1, RZ - 1.0)
M_FZ = (FZX + 3.8, 0.1, FZZ + 4.2)
M_TB = (TBX - 4.8, 0.1, TBZ + 2.4)
M_IG = (IG[0] - 4.2, 0.1, IG[1] + 2.6)
M_JU = (SX - 0.9, 0.1, SZ + 0.9)
M_DOOR = (-1.5, 0.1, -7.7)
yMC = yaw_to(M_Y, (CX, 0, CZ))
TRACKS = {}
TRACKS["mia"] = [K(0, M_Y, 190, "waveHigh", "laugh", cut=True), park(T_HOOK),
                 K(T_HOOK, M_Y, 215, "idle", "amazed", cut=True), K(T_ALIVE, M_Y, 215, "shockedPose", "starstruck"), park(T_BUT),
                 K(T_MINE, M_Y, 200, "proud", "proud", cut=True), K(T_HES, M_HUG, yaw_to(M_HUG, (CX, 0, CZ)), "holdTray", "love", cut=True), park(T_THEN),
                 K(T_THEN, M_TV, 0, "idle", "happy", cut=True), K(T_ALL, M_TV, 180, "shockedPose", "shocked"), K(T_CHUNK, M_TV, 180, "idle", "sad"), park(T_FOREVER),
                 K(T_TRY1, M_FZ, yaw_to(M_FZ, (FZX + 0.2, 0, FZZ + 3.6)), "holdTray", "determined", cut=True), K(T_ONLY, M_FZ, 200, "shockedPose", "awkward"), park(T_TRY2),
                 K(T_TRY2, M_TB, -125, "holdTray", "determined", cut=True), K(T_SANK, M_TB, -140, "shockedPose", "shocked"), park(T_TRY3),
                 K(T_TRY3, M_IG, 160, "proud", "proud", cut=True), K(T_IT, M_IG, 140, "shockedPose", "sad"), park(T_MORNING),
                 K(T_CHUNK2, M_Y, yMC, "idle", "worried", cut=True), K(T_DRIP, M_Y, yMC, "idle", "crying"), K(T_THEN2, M_Y, 180, "lookUp", "amazed"),
                 K(T_I, M_Y, yMC, "holdTray", "determined"), K(T_TOUCH, M_Y, 180, "idle", "smug"), K(T_CHUNK3, M_Y, yMC, "shockedPose", "amazed"),
                 K(T_BOOTS, M_Y, 190, "waveHigh", "laugh"), park(T_JULY),
                 K(T_JULY, M_JU, 170, "dance", "happy", cut=True), park(T_BUT2),
                 K(T_BUT2, M_DOOR, -150, "idle", "sleepy", cut=True), K(T_RED, M_DOOR, -150, "shockedPose", "scared"), K(T_CHERRY, M_DOOR, -150, "shockedPose", "shocked")]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["snow"] = dict(LIGHTS["day"], ambient=[165, 170, 185])
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[10, 12, 40], skyBottom=[40, 45, 100], fog=[26, 30, 70], fogStart=250, fogEnd=1400, ambient=[168, 170, 210],
                        sun=[190, 200, 255], sunPower=1.2, tint=[210, 215, 255], bright=0.0, stars=True)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="snow", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


SHOTS = []
def add(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    SHOTS.append(S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw))


add(0.0, T_HOOK, (0.2, 3.4, 13.0), (0.2, 3.0, -1.0), 58, push=1.0, kick=[0.25, 1.0], note="HOOK: Chunk in snow cone boots, Mia cheering, the truck")
add(T_HOOK, T_BUT, (0.2, 3.4, CZ + 11.0), (0.2, 2.8, CZ), 54, push=0.5, kick=[T_ALIVE, 1.0], note="every snowman comes ALIVE")
add(T_BUT, T_GPA, (CX, 2.2, CZ + 5.6), (CX, 1.6, CZ), 48, push=0.4, kick=[w(14), 0.8], note="only while touching SNOW")
add(T_GPA, T_MAYORS, (-21.0, 3.6, 9.0), (-24.0, 2.6, -1.0), 54, push=0.6, note="grandpa's snowman shovels the driveway")
add(T_MAYORS, T_MINE, (TH[0], 4.6, TH[1] + 10.0), (TH[0], 4.6, TH[1]), 52, push=0.6, kick=[T_MAYOR, 1.0], note="the mayor's snowman is the MAYOR now")
add(T_MINE, T_HES, (0.2, 3.2, CZ + 11.5), (0.2, 2.6, CZ), 54, push=0.5, note="Mine is Chunk")
add(T_HES, T_THEN, (CX + 6.5, 3.6, CZ + 6.5), (CX - 0.6, 3.0, CZ + 0.2), 54, push=0.4, note="short, loves hugs")
add(T_THEN, T_ALL, (TVX + 0.3, 5.4, TVZ + 15.0), (TVX, 5.0, TVZ), 54, push=0.5, kick=[T_SUNNY, 1.0], note="weatherman: tomorrow SUNNY")
add(T_ALL, T_CHUNK, (M_TV[0], 3.0, M_TV[2] + 4.6), (M_TV[0], 2.8, M_TV[2]), 44, push=0.3, note="all the snow melts (Mia shocked)")
add(T_CHUNK, T_TRY1, (CX, 3.4, CZ + 5.4), (CX, 3.2, CZ), 46, push=0.4, kick=[T_FOREVER, 1.0], note="gone FOREVER (Chunk close)")
add(T_TRY1, T_HEAD, (FZX + 2.6, 4.0, FZZ + 12.0), (FZX + 1.2, 3.0, FZZ + 1.0), 56, push=0.5, note="Try one: the freezer. He didn't fit")
add(T_HEAD, T_TRY2, (FZX + 6.0, 4.2, FZZ + 6.0), (FZX + 0.2, 3.4, FZZ + 1.6), 52, push=0.4, kick=[T_HEAD, 1.0], note="only his HEAD did")
add(T_TRY2, T_SANK, (TBX - 2.4, 4.6, TBZ + 11.0), (TBX - 2.6, 2.6, TBZ), 58, push=0.5, light="snow", note="Try two: bathtub full of ice")
add(T_SANK, T_TRY3, (TBX, 5.0, TBZ + 6.5), (TBX, 2.0, TBZ), 50, push=0.5, kick=[T_SANK, 1.0], shake=0.012, note="He SANK")
add(T_TRY3, T_IT, (IG[0] - 0.3, 3.8, IG[1] + 19.0), (IG[0] - 0.3, 2.6, IG[1]), 58, push=0.6, note="Try three: an igloo")
add(T_IT, T_MORNING, (IG[0] + 0.5, 3.0, IG[1] + 10.0), (IG[0] + 1.0, 1.4, IG[1]), 54, push=0.5, kick=[T_FIRST, 1.0], note="it melted FIRST")
add(T_MORNING, T_CHUNK2, (-18.0, 3.0, 16.0), (-50.0, 22.0, -120.0), 54, push=1.0, note="Morning. The sun came up")
add(T_CHUNK2, T_THEN2, (CX - 0.4, 3.0, CZ + 6.2), (CX, 2.2, CZ), 48, push=0.4, kick=[T_DRIP, 1.0], note="Chunk started DRIPPING")
add(T_THEN2, T_SNOW, (-6.0, 3.6, 24.0), (6.0, 3.0, 15.0), 58, push=0.6, note="then I heard the ice cream truck")
add(T_SNOW, T_I, (7.4, 3.6, 25.0), (7.4, 3.4, 16.0), 50, push=0.4, kick=[T_SNOWW, 1.0], note="Snow cones. Made of SNOW")
add(T_I, T_TOUCH, (CX - 1.6, 3.4, CZ + 9.5), (CX - 1.6, 2.2, CZ), 54, push=0.5, note="bought every one, stuffed them in his boots")
add(T_TOUCH, T_CHUNK3, (M_Y[0] + 0.3, 2.7, M_Y[2] + 6.5), (M_Y[0], 3.0, M_Y[2]), 46, push=0.3, note="touching snow, right?")
add(T_CHUNK3, T_JULY, (CX - 0.5, 2.6, CZ + 9.0), (CX - 0.8, 3.2, CZ), 54, push=0.6, kick=[T_BOOTS, 1.0], note="Chunk stood up. Snow cone BOOTS")
add(T_JULY, T_BUT2, (SX + 0.6, 3.6, SZ + 11.0), (SX + 0.4, 2.6, SZ - 0.5), 58, push=0.6, light="day", note="It's July now. He's still here")
add(T_BUT2, T_CHERRY, (7.0, 3.8, -4.4), (-1.5, 3.0, -6.2), 56, push=0.5, kick=[T_RED, 1.0], light="night", note="a RED snowman knocked on our door")
add(T_CHERRY, D, (3.8, 4.8, -5.6), (-1.5, 3.4, -4.6), 48, push=0.6, kick=[T_CHERRY, 0.8], light="night", note="Cherry flavor. Part two?")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_ALIVE, T_MAYOR, T_SUNNY, T_FOREVER, T_HEAD, T_SANK, T_FIRST, T_DRIP, T_SNOWW, T_BOOTS, T_RED]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_SANK],
    "pop": [T_ALIVE, T_HEAD, T_CHUNK3 + 0.2],
    "hit": [T_FOREVER, T_FIRST, T_RED],
    "ding": [T_SNOWW, T_BOOTS, T_MAYOR],
}
qa = [("mia", T_HES, T_THEN, "hugging Chunk")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
