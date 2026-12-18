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

T_PLAYS, T_DANCE, T_NO, T_THE, T_DANCING, T_GRANDPA, T_WORM, T_FOR, T_BUT, T_MAX = w(8), w(14), w(15), w(17), w(19), w(20), w(23), w(24), w(26), w(36)
T_THEN, T_BRO, T_UP, T_BOOM, T_WHOLE, T_CRABS, T_DANCED, T_A, T_SHARK, T_NOCAP, T_LH, T_ROBOT = w(37), w(43), w(49), w(50), w(51), w(56), w(58), w(59), w(60), w(64), w(66), w(70)
T_THENK, T_OFF, T_CHAT, T_IT, T_THEN2, T_OTIS, T_HE, T_BIG, T_HIP, T_PLUG, T_SILENCE, T_HUGE = w(71), w(75), w(76), w(80), w(84), w(88), w(92), w(101), w(102), w(106), w(107), w(108)
T_EVERY, T_EXCEPT, T_THREE, T_WORM2 = w(110), w(112), w(114), w(121)
PX, PY, PZ = PANEL
TX, TZ = TRUCK
LX, LZ = LOU

CAST = {
    "scoops": dressed("Mr. Scoops", "b", 1.0, top=buttoned((250, 250, 250), buttons=(250, 130, 175), collar=(250, 130, 175), short=True), bottom=slacks((250, 150, 190)),
                      shoes=dress_shoes((250, 250, 250)), hair=cap_hat((250, 130, 175), brim=(250, 250, 250)), extras=[apron((250, 200, 220)), mustache((70, 45, 30))]),
    "max": dressed("Lifeguard Max", "c", 1.0, top=tshirt((230, 50, 45), graphic=logo_circle((255, 255, 255))), bottom=shorts((230, 50, 45)), shoes=sneakers((250, 250, 250)),
                   hair=cap_hat((250, 250, 250), brim=(230, 50, 45)), extras=[necklace((250, 250, 250)), watch()]),
    "lou": dressed("Grandpa Lou", "a", 0.95, top=buttoned((60, 190, 180), buttons=(250, 250, 250), collar=(250, 220, 90), short=True), bottom=shorts((210, 190, 140)),
                   shoes=dress_shoes((120, 80, 50)), hair=bald_ring((235, 235, 235)), extras=[mustache((235, 235, 235))]),
    "riley": dressed("Riley", "a", 0.75, top=tshirt((250, 130, 40), graphic=logo_stripes((255, 255, 255))), bottom=shorts((50, 90, 190)), shoes=sneakers((40, 40, 45), accent=(250, 130, 40)),
                     hair=cap_hat((60, 170, 90), backwards=True), extras=[watch((60, 170, 90))]),
    "otis": dressed("Otis", "a", 0.6, top=tshirt((250, 220, 70), graphic=logo_heart((240, 80, 80))), bottom=shorts((90, 200, 220)), shoes=sneakers((240, 80, 80)),
                    hair=curly((120, 75, 40)), extras=[glasses((60, 120, 230), round_=True)]),
    "mia": dressed("Mia", "b", 0.85, top=dress_top((90, 200, 230), belt=(250, 250, 250)), bottom=shorts((90, 200, 230)), shoes=sneakers((250, 250, 250), accent=(90, 200, 230)),
                   hair=long_hair((245, 215, 120), bang="straight"), extras=[necklace((240, 110, 150))]),
    "tyler": dressed("Tyler", "d", 0.9, top=tshirt((150, 90, 220), graphic=logo_number((255, 255, 255), (150, 90, 220))), bottom=shorts((40, 40, 50)), shoes=sneakers((250, 250, 250)),
                     hair=hair_spiky((25, 20, 20)), extras=[headphones((40, 40, 45), (150, 90, 220))]),
    "jo": dressed("Jo", "c", 0.85, top=tshirt((250, 170, 60), graphic=logo_star((255, 255, 255))), bottom=shorts((250, 250, 250)), shoes=sneakers((60, 160, 90)),
                  hair=long_hair((180, 70, 40), bang="straight"), extras=[bow((250, 250, 250))]),
    "sam": dressed("Sam", "d", 0.9, top=tshirt((250, 250, 250), graphic=logo_stripes((60, 160, 230), 3)), bottom=shorts((60, 160, 90)), shoes=sneakers((60, 160, 230)),
                   hair=buzz((25, 20, 20)), extras=[backpack((240, 80, 80))]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


SCOOPS = (13.8, 0.0, 4.5)
MAX = (-16.0, 0.0, 2.0)
LOUP = (LX, 0.0, LZ)
RIL = (4.0, 0.0, 3.4)
OT0 = (-1.0, 0.0, 10.5)
OT1 = (1.9, 0.0, 0.9)
OT2 = (1.45, 0.0, 0.9)
MIA = (-4.5, 0.0, 6.5)
TYL = (-9.5, 0.0, 8.0)
JO = (-22.0, 0.0, 10.0)
SAM = (17.0, 0.0, 9.0)

TRACKS = {}
TRACKS["scoops"] = [K(0, SCOOPS, 160, "dance", "happy", cut=True), K(T_UP, SCOOPS, 165, "dance", "starstruck"), K(T_IT, SCOOPS, 165, "dance", "tired"),
                    K(T_PLUG, SCOOPS, 165, "idle", "relieved"), park(T_THREE)]
TRACKS["max"] = [K(0, MAX, 175, "dance", "grin", cut=True), K(T_UP, MAX, 175, "dance", "laugh"), K(T_IT, MAX, 175, "dance", "tired"),
                 K(T_PLUG, MAX, 175, "idle", "relieved"), park(T_THREE)]
TRACKS["lou"] = [K(0, LOUP, -90, "worm", "cool", cut=True), K(T_FOR, LOUP, -90, "worm", "happy"), K(T_IT, LOUP, -90, "worm", "laugh"), K(T_EXCEPT, LOUP, -90, "worm", "cool"),
                 K(T_THREE, LOUP, -90, "worm", "tired"), K(T_WORM2, LOUP, -90, "worm", "proud")]
TRACKS["riley"] = [park(0), K(T_THEN, RIL, 200, "idle", "mischievous", cut=True), K(T_BRO, RIL, -35, "holdPaper", "evil"), K(T_UP, RIL, -35, "holdPaper", "shocked"),
                   K(T_WHOLE, RIL, 150, "dance", "starstruck"), K(T_THENK, RIL, -35, "holdPaper", "nervous"), K(T_OFF, RIL, -20, "shockedPose", "shocked"),
                   K(T_CHAT, RIL, 165, "dance", "scared"), K(T_PLUG, RIL, 150, "idle", "awkward"), park(T_THREE)]
TRACKS["otis"] = [K(0, OT0, 180, "dance", "happy", cut=True), K(T_UP, OT0, 180, "dance", "dizzy"), K(T_THEN2, OT0, 180, "dance", "determined"),
                  K(T_HE, OT0, 180, "dance", "determined"), K(T_HE + (T_BIG - T_HE) * 0.62, (-1.0, 0.0, 3.6), 165, "dance", "determined"), K(T_BIG, OT1, 180, "dance", "mischievous"), K(T_HIP, OT1, 180, "hipBump", "determined"),
                  K(T_PLUG, OT2, 180, "hipBump", "yelling"), K(T_SILENCE, OT2, 180, "idle", "smug"), K(T_HUGE, OT2, 175, "proud", "proud"), park(T_THREE)]
TRACKS["mia"] = [K(0, MIA, 185, "dance", "laugh", cut=True), K(T_UP, MIA, 185, "dance", "shocked"), K(T_IT, MIA, 185, "dance", "tired"),
                 K(T_PLUG, MIA, 185, "idle", "relieved"), park(T_THREE)]
TRACKS["tyler"] = [K(0, TYL, 170, "dance", "annoyed", cut=True), K(T_THE, TYL, 170, "dance", "bored"), K(T_UP, TYL, 170, "dance", "amazed"), K(T_IT, TYL, 170, "dance", "sleepy"),
                   K(T_PLUG, TYL, 170, "idle", "tired"), park(T_THREE)]
TRACKS["jo"] = [K(0, JO, 165, "dance", "grin", cut=True), K(T_IT, JO, 165, "dance", "tired"), K(T_PLUG, JO, 165, "idle", "relieved"), park(T_THREE)]
TRACKS["sam"] = [K(0, SAM, 195, "dance", "cool", cut=True), K(T_IT, SAM, 195, "dance", "sick"), K(T_PLUG, SAM, 195, "idle", "dizzy"), park(T_THREE)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["later"] = dict(LIGHTS["golden"], ambient=[170, 156, 150], sunPower=2.4)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = [
    still(0.0, T_PLAYS, (TX + 0.6, 4.6, TZ + 13.0), (TX + 0.4, 4.6, TZ), 58, push=1.0, note="Hook: the ice cream truck plays its song"),
    still(T_PLAYS, T_NO, (-1.0, 5.5, 22.0), (-4.0, 2.2, 5.0), 60, push=1.2, kick=[T_DANCE, 1.0], note="everybody has to DANCE"),
    still(T_NO, T_THE, (TYL[0] + 0.3, 3.9, TYL[2] + 6.0), (TYL[0], 3.4, TYL[2]), 54, push=0.5, note="No choice (Tyler, annoyed)"),
    still(T_THE, T_GRANDPA, (MAX[0] + 1.5, 5.0, MAX[2] + 12.0), (MAX[0] - 1.0, 4.5, MAX[2] - 4.0), 58, push=0.8, kick=[T_DANCING, 1.0], note="the lifeguard DANCING"),
    still(T_GRANDPA, T_FOR, (LX + 5.0, 3.0, LZ + 7.0), (LX + 0.4, 0.4, LZ), 56, push=0.6, kick=[T_WORM, 1.0], note="Grandpa doing the WORM"),
    still(T_FOR, T_BUT, (LX + 4.6, 1.7, LZ + 2.4), (LX + 1.6, 0.9, LZ), 52, push=0.4, note="For real (grandpa close)"),
    still(T_BUT, T_THEN, (RULE[0], 5.2, RULE[1] + 18.0), (RULE[0], 5.2, RULE[1]), 56, push=1.0, kick=[T_MAX, 0.9], note="rule: never turn it up to MAX"),
    still(T_THEN, T_BRO, (RIL[0] + 2.4, 3.4, RIL[2] + 6.5), (RIL[0], 2.6, RIL[2]), 54, push=0.5, note="Riley thought it'd be funny"),
    still(T_BRO, T_UP, (PX + 3.4, 3.0, PZ + 2.6), (PX - 0.9, 2.6, PZ + 1.2), 52, push=0.6, note="Bro cranked it all the way"),
    still(T_UP, T_BOOM, (PX + 1.4, 3.1, PZ + 3.0), (PX, 3.0, PZ), 46, push=0.3, kick=[T_UP, 1.0], note="UP: the meter hits MAX"),
    still(T_BOOM, T_WHOLE, (TX + 1.0, 5.0, TZ + 14.0), (TX + 1.0, 4.6, TZ), 60, push=1.2, kick=[T_BOOM, 1.0], shake=0.04, note="BOOM"),
    still(T_WHOLE, T_CRABS, (-2.0, 12.0, 28.0), (-4.0, 1.0, 2.0), 62, push=1.5, shake=0.015, note="the whole beach started dancing"),
    still(T_CRABS, T_A, (-1.5, 1.8, 2.0), (-1.5, 0.6, -9.5), 58, push=0.8, kick=[T_DANCED, 1.0], note="the crabs DANCED"),
    still(T_A, T_NOCAP, (SHARK0[0] - 1.5, 4.5, SHARK0[1] + 13.0), (SHARK0[0] - 1.5, 4.0, SHARK0[1]), 58, push=0.8, kick=[T_SHARK, 1.0], note="a SHARK did the moonwalk"),
    still(T_NOCAP, T_LH, (MIA[0] + 0.3, 3.7, MIA[2] + 5.6), (MIA[0], 3.2, MIA[2]), 52, push=0.4, note="No cap (Mia)"),
    still(T_LH, T_THENK, (24.0, 10.0, -2.0), (LIGHT[0], 20.0, LIGHT[1]), 58, push=2.0, kick=[T_ROBOT, 1.0], note="the lighthouse did the ROBOT"),
    still(T_THENK, T_CHAT, (PX + 3.0, 3.4, PZ + 7.5), (PX - 0.4, 2.6, PZ + 0.8), 50, push=0.5, kick=[T_OFF, 1.0], note="the knob snapped OFF"),
    still(T_CHAT, T_IT, (RIL[0] + 1.0, 3.1, RIL[2] + 4.8), (RIL[0], 2.6, RIL[2]), 52, push=0.4, note="Chat, is this real?"),
    still(T_IT, T_THEN2, (-3.0, 5.0, 21.0), (-6.0, 2.2, 6.0), 60, push=0.8, note="it would not stop (everyone tired)"),
    still(T_THEN2, T_OTIS, (OT0[0] + 0.8, 3.0, OT0[2] + 7.5), (OT0[0], 2.0, OT0[2]), 56, push=0.6, note="Riley's little brother"),
    still(T_OTIS, T_HE, (OT0[0] + 0.2, 2.2, OT0[2] + 4.2), (OT0[0], 1.9, OT0[2]), 50, push=0.4, note="Otis had a plan"),
    S2(T_HE, T_BIG, ((8.0, 4.5, 14.0), (-0.5, 1.6, 8.0)), ((7.0, 4.0, 11.0), (1.6, 1.4, 2.0)), (60, 58), note="he danced straight to the truck"),
    still(T_BIG, T_SILENCE, (2.4, 2.4, 7.0), (1.0, 1.3, 0.6), 56, push=0.5, kick=[T_PLUG, 1.0], note="one big hip bump into the PLUG"),
    still(T_SILENCE, T_HUGE, (-1.0, 5.5, 22.0), (-4.0, 2.2, 5.0), 60, push=0.3, shake=0.0, note="Silence."),
    still(T_HUGE, T_EVERY, (2.7, 2.2, 5.6), (1.5, 1.7, 0.9), 50, push=0.4, note="Huge W (Otis proud)"),
    still(T_EVERY, T_EXCEPT, (-6.8, 4.2, 18.5), (-6.8, 3.0, 6.5), 60, push=0.5, note="everybody stopped"),
    still(T_EXCEPT, T_THREE, (LX + 5.0, 3.0, LZ + 7.0), (LX + 0.4, 0.4, LZ), 56, push=0.6, note="except Grandpa"),
    S2(T_THREE, D, ((LX + 6.5, 3.6, LZ + 8.0), (LX + 0.3, 1.0, LZ)), ((LX + 6.0, 3.3, LZ + 7.4), (LX + 0.3, 0.9, LZ)), (60, 58), kick=[T_WORM2, 0.9],
       light="later", note="3 days later he's still doing the WORM. Goated."),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_DANCE, T_UP, T_BOOM, T_SHARK, T_ROBOT, T_OFF, T_PLUG]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "pop": [T_DANCE, T_WORM, T_MAX, T_DANCED, T_HUGE],
    "hit": [T_OFF, T_PLUG, T_ROBOT],
    "boom": [T_BOOM],
    "ding": [T_SHARK],
    "rise": [[T_BRO, T_UP]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
