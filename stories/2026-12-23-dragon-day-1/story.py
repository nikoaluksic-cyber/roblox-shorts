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
T_DRAGON, T_AND, T_BUT, T_FULL, T_MOONW, T_EGG, T_FOREVER, T_MINE, T_HE, T_TRY1, T_SPLAT, T_TRY2, T_HE2, T_BRODY, T_THE, T_MASSIVE = \
    w(8), w(13), w(18), w(25), w(26), w(32), w(33), w(34), w(37), w(44), w(49), w(50), w(57), w(64), w(68), w(72)
T_TRY3, T_WHOOSH, T_STRAIGHT, T_POND, T_THU, T_THEN, T_EX2, T_POP, T_IM, T_SO, T_SHAKE, T_NO, T_STOOD, T_ANDF, T_FLEW, T_HIGHER, T_BUTB, T_ANDN, T_MY, T_ANDC, T_CRACK = \
    w(74), w(79), w(80), w(83), w(84), w(89), w(93), w(96), w(100), w(104), w(111), w(112), w(117), w(123), w(125), w(126), w(130), w(135), w(142), w(144), w(147)
RX, RY, RZ = ROOM
KX, KY, KZ = PARK
YX, YY, YZ = YARD
BX, BZ = RX + 4.0, RZ - 5.2
PIL = (BX - 1.6, 2.15, BZ - 0.9)
SLX, SLZ = KX - 10.0, KZ - 6.0
BOWL = (SLX - 7.0, SLZ + 5.0)
DGX, DGZ = SLX - 4.0, SLZ - 4.0
STUMP, POND = (YX + 4.0, YZ + 1.0), (YX - 9.0, YZ + 2.0)
LZ = 11.0 / 2 + 0.55
POPG, POPB = (110, 210, 90), (240, 230, 150)


def yaw_to(a, b):
    return math.degrees(math.atan2(-(b[0] - a[0]), -(b[2] - a[2])))


def back_pop(show):
    """Pop riding on Finn's back (torso local +Z is the back)"""
    q = lambda shape, size, pos, c: P("Torso", shape, size, pos, c, show=show)
    return [q("Block", [0.9, 0.8, 0.7], [0.0, -0.1, 0.95], POPG), q("Block", [0.75, 0.7, 0.7], [0.0, 0.75, 1.0], POPG),
            q("Block", [0.45, 0.35, 0.4], [0.0, 0.6, 1.45], POPG), q("Ball", [0.22, 0.25, 0.08], [-0.2, 0.9, 1.36], (250, 250, 250)),
            q("Ball", [0.22, 0.25, 0.08], [0.2, 0.9, 1.36], (250, 250, 250)), q("Block", [0.75, 0.08, 0.5], [-0.7, 0.2, 1.0], (80, 170, 220)),
            q("Block", [0.75, 0.08, 0.5], [0.7, 0.2, 1.0], (80, 170, 220)), q("Block", [0.5, 0.25, 0.5], [0.0, -0.75, 0.95], POPB)]


def blower(show):
    return [P("Right Arm", "Block", [0.9, 0.9, 1.0], [0, -1.15, 0.2], (240, 130, 40), show=show),
            P("Right Arm", "Block", [0.45, 1.8, 0.45], [0, -2.3, 0.1], (60, 60, 65), show=show),
            P("Right Arm", "Block", [0.6, 0.25, 0.6], [0, -3.2, 0.1], (240, 130, 40), show=show)]


CAST = {
    "finn": dressed("Finn", "c", 0.75, top=hoodie((90, 190, 80)), bottom=jeans((50, 60, 100)), shoes=sneakers((250, 250, 250), accent=(90, 190, 80)),
                    hair=hair_spiky((60, 40, 25)), extras=[back_pop([[T_SO, T_STOOD]])]),
    "brody": dressed("Brody", "a", 0.85, top=jacket((200, 40, 40), inner=(30, 30, 35)), bottom=track_pants((30, 30, 35), stripe=(200, 40, 40)),
                     shoes=sneakers((30, 30, 35), accent=(240, 60, 40)), hair=cap_hat((30, 30, 35), backwards=True), extras=[sunglasses(), watch()]),
    "gma": dressed("Grandma", "b", 0.95, top=dress_top((150, 100, 200)), bottom=slacks((90, 70, 110)), shoes=dress_shoes((60, 40, 60)),
                   hair=bun((225, 225, 230)), extras=[glasses((150, 80, 160), round_=True), necklace((250, 250, 250)), blower([[T_TRY3, T_THU]])]),
    "c1": dressed("Maya", "e", 0.75, top=tshirt((250, 200, 60), graphic=logo_star((250, 250, 250))), bottom=shorts((60, 90, 160)), shoes=sneakers((240, 100, 160)),
                  hair=pigtails((30, 20, 15))),
    "c2": dressed("Leo", "d", 0.75, top=longsleeve((80, 160, 230), graphic=logo_stripes((250, 250, 250))), bottom=jeans((40, 50, 80)), shoes=sneakers((240, 240, 240)),
                  hair=afro((30, 20, 15)), extras=[glasses()]),
    "c3": dressed("Ava", "a", 0.75, top=hoodie((240, 120, 170)), bottom=track_pants((80, 60, 120)), shoes=sneakers((250, 250, 250)), hair=ponytail((220, 170, 80))),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


TOP = (-1.0, ROOF_Y, 3.0)
F_ROOM = (RX + 0.4, 0.1, RZ - 1.6)
F_BED = (BX - 2.4, 0.1, BZ + 4.0)
F_SLIDE = (SLX + 6.0, 0.1, SLZ + 6.0)
BRODY_P = (SLX - 2.5, 0.1, SLZ + 8.0)
KIDS = {"c1": (BOWL[0] - 6.0, 0.1, BOWL[1] + 5.0), "c2": (BOWL[0] - 2.5, 0.1, BOWL[1] + 6.0), "c3": (BOWL[0] + 9.0, 0.1, BOWL[1] + 7.5)}
G_Y, F_Y = (YX + 7.0, 0.1, YZ + 1.4), (YX + 0.5, 0.1, YZ + 4.5)
F_THU = (BX - 2.6, 0.1, BZ + 3.6)
F_END = (RX - 1.0, 0.1, RZ - 2.5)
B_NIGHT = (DGX + 2.5, 0.1, DGZ + 5.5)
C_Y = lambda y: (0.0, y, LZ + 0.75)

TRACKS = {}
TRACKS["finn"] = [K(0, TOP, 190, "waveHigh", "amazed", cut=True), park(T_HOOK),
                  K(T_AND, F_ROOM, 200, "idle", "nervous", cut=True), K(T_BUT, F_ROOM, 200, "idle", "nervous"), park(T_BUT),
                  K(T_HE, F_BED, 160, "idle", "worried", cut=True), K(T_TRY1, F_BED, 150, "lookUp", "nervous"), K(T_SPLAT, F_BED, 150, "shockedPose", "shocked"), park(T_TRY2),
                  K(T_TRY2, F_SLIDE, 200, "idle", "nervous", cut=True), K(T_HE2, F_SLIDE, 215, "shockedPose", "scared"), K(T_THE, F_SLIDE, 200, "idle", "sad"),
                  K(T_MASSIVE, F_SLIDE, 190, "tired", "crying"), park(T_TRY3),
                  K(T_TRY3, F_Y, 160, "idle", "worried", cut=True), K(T_WHOOSH, F_Y, 170, "shockedPose", "shocked"), K(T_POND, F_Y, 190, "shockedPose", "gasp"), park(T_THU),
                  K(T_THU, F_THU, 190, "tired", "sad", cut=True), K(T_THEN, F_THU, 190, "idle", "shocked"), K(T_EX2, F_THU, 215, "idle", "amazed"),
                  K(T_IM, F_THU, 185, "idle", "scared"), park(T_SO),
                  K(T_SO, C_Y(1.4), 0, "climb", "scared", cut=True), K(T_SHAKE - 0.01, C_Y(6.0), 0, "climb", "scared"),
                  K(T_SHAKE, C_Y(17.0), 0, "climb", "scared", cut=True), K(T_NO - 0.01, C_Y(18.2), 0, "climb", "worried"),
                  K(T_NO, C_Y(22.0), 0, "climb", "crying", cut=True), K(T_STOOD - 0.01, C_Y(24.5), 0, "climb", "crying"),
                  K(T_STOOD, TOP, 190, "idle", "scared", cut=True), K(T_ANDF, TOP, 190, "idle", "determined"), K(T_FLEW, TOP, 190, "waveHigh", "starstruck"),
                  K(T_HIGHER, TOP, 190, "lookUp", "amazed"), park(T_BUTB),
                  K(T_ANDN, F_END, yaw_to(F_END, PIL), "shockedPose", "shocked", cut=True), K(T_MY, F_END, yaw_to(F_END, PIL), "shockedPose", "scared")]
TRACKS["brody"] = [park(0), K(T_BRODY, BRODY_P, 200, "handsHips", "smug", cut=True), K(T_THE, BRODY_P, 190, "laugh", "laugh"), park(T_MASSIVE),
                   K(T_BUTB, B_NIGHT, 150, "tired", "sobbing", cut=True), park(T_ANDN)]
for cid, p in KIDS.items():
    TRACKS[cid] = [park(0), K(T_HE2, p, 180, "idle", "shocked", cut=True), K(T_THE, p, yaw_to(p, (BOWL[0], 0, BOWL[1])) if cid != "c2" else 190, "laugh", "laugh"), park(T_MASSIVE)]
TRACKS["gma"] = [park(0), K(T_TRY3, G_Y, 95, "holdTray", "mischievous", cut=True), K(T_WHOOSH, G_Y, 95, "holdTray", "cool"), K(T_POND, G_Y, 120, "holdTray", "awkward"), park(T_THU)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[10, 12, 40], skyBottom=[40, 45, 100], fog=[26, 30, 70], fogStart=250, fogEnd=1400, ambient=[168, 170, 210],
                        sun=[190, 200, 255], sunPower=1.2, tint=[210, 215, 255], bright=0.0, stars=True)
LIGHTS2["room_night"] = dict(LIGHTS2["night"], ambient=[175, 170, 205], sunPower=1.0, fogStart=300, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


SHOTS = []
def add(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    SHOTS.append(S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw))


E_ = PIL
add(0.0, T_HOOK, (5.0, 28.0, 13.0), (-2.0, 32.5, -1.0), 58, push=1.0, kick=[0.25, 1.0], light="night", note="HOOK: Finn on top of the water tower, Pop flying to the full moon")
add(T_HOOK, T_AND, (E_[0], 3.4, E_[2] + 7.0), (E_[0], 2.8, E_[2]), 46, push=0.4, kick=[T_DRAGON, 1.0], note="a DRAGON hatches on your pillow")
add(T_AND, T_BUT, (RX + 3.0, 3.4, RZ + 7.0), (RX + 1.8, 2.4, RZ - 4.0), 54, push=0.5, kick=[w(15), 0.8], note="EXACTLY like you (Finn + Pop, same nervous face)")
add(T_BUT, T_MOONW, (RX + 0.9, 8.8, RZ + 2.5), (RX + 0.9, 8.8, RZ - 7.95), 44, push=0.4, note="calendar: FRI FULL MOON")
add(T_MOONW, T_EGG, (40.0, 6.0, 30.0), MOON, 34, push=2.0, light="night", note="Friday's full moon over town")
add(T_EGG, T_MINE, (RX - 2.0, 2.6, RZ + 7.0), (RX - 2.0, 1.4, RZ + 1.0), 46, push=0.4, kick=[T_FOREVER, 1.0], note="back in the egg FOREVER")
add(T_MINE, T_HE, (E_[0] + 0.4, 3.0, E_[2] + 5.2), (E_[0] + 0.1, 2.6, E_[2] + 0.2), 44, push=0.3, note="Mine is Pop (tiny)")
add(T_HE, T_TRY1, (BX + 0.6, 3.2, BZ + 9.5), (BX + 0.6, 2.4, BZ + 0.6), 54, push=0.5, note="can't even get off the bed (flapping at the edge)")
add(T_TRY1, T_SPLAT, (BX + 0.2, 4.4, BZ + 12.0), (BX + 0.8, 3.8, BZ + 1.0), 58, push=0.6, note="Try one: the bunk bed")
add(T_SPLAT, T_TRY2, (BX + 1.8, 2.4, BZ + 9.2), (BX + 1.8, 0.4, BZ + 4.7), 44, push=0.4, kick=[T_SPLAT, 1.0], shake=0.014, note="SPLAT")
add(T_TRY2, T_HE2, (SLX - 1.0, 4.6, SLZ + 20.0), (SLX - 1.0, 3.0, SLZ), 60, push=0.8, note="Try two: the slide")
add(T_HE2, T_BRODY, (BOWL[0] + 1.0, 3.4, BOWL[1] + 7.5), (BOWL[0], 1.4, BOWL[1]), 50, push=0.5, shake=0.012, note="landed in the water bowl")
add(T_BRODY, T_THE, (BOWL[0] + 1.0, 1.8, BOWL[1] + 18.0), (DGX - 1.0, 6.0, DGZ), 62, push=0.8, kick=[w(65), 1.0], note="Brody's GIANT fire dragon (low angle)")
add(T_THE, T_MASSIVE, (BOWL[0] + 2.5, 4.4, BOWL[1] + 24.0), (BOWL[0] + 2.5, 2.4, BOWL[1] + 3.0), 60, push=0.6, note="the whole class laughed")
add(T_MASSIVE, T_TRY3, (F_SLIDE[0] - 0.6, 2.9, F_SLIDE[2] + 5.2), (F_SLIDE[0], 2.7, F_SLIDE[2]), 44, push=0.3, note="Massive L (Finn sad)")
add(T_TRY3, T_WHOOSH, (YX + 3.5, 4.2, YZ + 17.0), (YX + 3.5, 2.2, YZ + 1.0), 60, push=0.6, light="golden", note="Try three: Grandma's leaf blower")
add(T_WHOOSH, T_STRAIGHT, (YX - 1.0, 3.4, YZ + 13.0), (YX - 1.0, 3.0, YZ + 1.0), 56, push=0.8, kick=[T_WHOOSH, 1.0], light="golden", note="WHOOSH")
add(T_STRAIGHT, T_THU, (POND[0] + 1.0, 6.5, POND[1] + 12.0), (POND[0] + 0.5, 0.8, POND[1]), 52, push=0.6, kick=[T_POND, 1.0], light="golden", note="straight into the POND")
add(T_THU, T_THEN, (F_THU[0] + 0.8, 3.4, F_THU[2] + 9.0), (F_THU[0] + 1.2, 2.4, F_THU[2] - 3.0), 56, push=0.5, light="room_night", note="Thursday night, one day left")
add(T_THEN, T_EX2, (F_THU[0], 2.9, F_THU[2] + 4.2), (F_THU[0], 2.8, F_THU[2]), 42, push=0.3, light="room_night", note="Then I got it")
add(T_EX2, T_POP, (F_THU[0] + 1.4, 3.2, F_THU[2] + 7.0), (F_THU[0] + 1.6, 2.4, F_THU[2] - 2.0), 56, push=0.4, kick=[T_EX2, 0.8], light="room_night", note="EXACTLY like you")
add(T_POP, T_IM, (BX + 0.9, 2.9, BZ + 3.8), (BX + 0.9, 2.4, BZ + 0.6), 42, push=0.3, light="room_night", note="Pop can't fly because")
add(T_IM, T_SO, (F_THU[0] + 0.2, 2.9, F_THU[2] + 3.8), (F_THU[0], 2.8, F_THU[2]), 40, push=0.3, kick=[T_IM, 1.0], light="room_night", note="I'M scared of heights")
add(T_SO, T_SHAKE, (3.0, 3.0, 20.0), (0.0, 6.0, 6.0), 56, push=0.8, light="night", note="Friday I climbed the water tower")
add(T_SHAKE, T_NO, (1.5, 20.4, 15.0), (0.0, 19.8, 6.8), 50, push=0.3, shake=0.02, light="night", note="Shaking")
add(T_NO, T_STOOD, (-6.5, 25.6, 11.0), (0.0, 25.4, 6.8), 46, push=0.3, light="night", note="No cap, I almost cried")
add(T_STOOD, T_FLEW, (3.0, 27.6, 13.0), (-0.6, 30.0, 2.6), 54, push=0.5, light="night", note="I stood up at the top")
add(T_FLEW, T_HIGHER, (4.0, 30.4, 10.0), (1.0, 30.6, 1.0), 54, push=0.5, kick=[T_FLEW, 1.0], light="night", note="And Pop FLEW")
add(T_HIGHER, T_BUTB, (3.0, 30.0, 8.0), MOON, 40, push=2.0, light="night", note="higher than the moon")
add(T_BUTB, T_ANDN, (DGX + 3.5, 4.0, DGZ + 23.0), (DGX - 0.5, 2.6, DGZ + 5.0), 56, push=0.5, light="night", note="Brody's dragon never flew (big red egg)")
add(T_ANDN, T_MY, (RX + 1.5, 5.0, RZ + 5.0), (RX + 1.0, 2.8, RZ - 4.0), 60, push=0.6, light="room_night", note="his egg was on MY pillow")
add(T_MY, D, (E_[0], 3.4, E_[2] + 6.5), (E_[0], 3.0, E_[2]), 44, push=0.8, kick=[T_MY, 0.8], shake=0.01, light="room_night", note="CRACKING. Part two?")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_DRAGON, T_FOREVER, T_SPLAT, T_HE2, T_WHOOSH, T_POND, T_FLEW, T_CRACK, T_IM]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)] + [T_WHOOSH],
    "boom": [T_SPLAT, T_POND, T_FLEW],
    "pop": [T_DRAGON + 0.15, T_HE2],
    "hit": [T_FOREVER, T_IM, T_MY],
    "ding": [T_EX2],
    "rise": [[T_FLEW, T_BUTB]],
}
qa = [("finn", T_SO, T_STOOD, "climbing the tower ladder"), ("camera", T_SO, T_STOOD, "beside the ladder")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
