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

T_GOLDEN, T_CHAIR0, T_MAYOR, T_INST, T_GRANDPA, T_SAT0, T_MAYOR2, T_LOWKEY, T_GOATED, T_SO, T_EMPTY = w(7), w(8), w(10), w(11), w(12), w(13), w(18), w(22), w(23), w(24), w(32)
T_THEN, T_BATH, T_AND, T_BO0, T_CRAWL, T_UP, T_MAYORBO, T_LAW, T_NAP, T_THE, T_LAW2, T_POLICE, T_TRI = w(33), w(39), w(40), w(44), w(45), w(47), w(48), w(49), w(51), w(52), w(60), w(62), w(64)
T_LAW3, T_DESSERT, T_BRO, T_PACI, T_SO2, T_RUBY, T_PLAN, T_SHE0, T_HELD, T_HIGH, T_BO, T_GOLDER = w(65), w(67), w(71), w(78), w(79), w(82), w(85), w(86), w(87), w(90), w(92), w(97)
T_HE, T_SHE, T_SAT, T_MAYORR, T_RUBY2, T_EVERY, T_GONE, T_HUGE, T_THEN2, T_STOOD = w(98), w(101), w(102), w(104), w(105), w(106), w(108), w(109), w(111), w(113)
T_AND2, T_JUMPED, T_CHAIR, T_LAWF, T_FETCH = w(117), w(121), w(124), w(125), w(128)

SX_, SZ_ = STREET
CFX, CFZ = CAFE
BDX, BDZ = BOARD
RSX, RSZ = RULESIGN
RRX, RRZ = RESTROOM
HX_, HZ_ = HIGH
GOLD = (245, 200, 60)


def sash(show):
    return [P("Torso", "Block", [0.42, 2.15, 1.08], [0, 0, 0], (200, 30, 40), rot=[0, 0, 40], show=show),
            P("Torso", "Block", [0.12, 2.15, 1.1], [0, 0, 0], GOLD, rot=[0, 0, 40], show=show)]


def crown(show):
    out = [P("Head", "Block", [1.12, 0.35, 1.12], [0, 0.82, 0], GOLD, mat="Metal", show=show)]
    for sx in (-0.42, 0.42):
        for sz in (-0.42, 0.42):
            out.append(P("Head", "Block", [0.2, 0.32, 0.2], [sx, 1.12, sz], GOLD, mat="Metal", show=show))
    out.append(P("Head", "Ball", [0.22, 0.22, 0.1], [0, 0.82, -0.58], (220, 30, 60), show=show))
    return out


def show_all(parts, show):
    return [dict(p, show=show) for p in parts]


PACIFIER = [P("Torso", "Block", [0.06, 0.8, 0.04], [0, 0.45, -0.53], (250, 250, 250)), P("Torso", "Ball", [0.46, 0.46, 0.14], [0, 0.0, -0.58], (120, 200, 250)),
            P("Torso", "Ball", [0.2, 0.2, 0.2], [0, 0.0, -0.68], (250, 150, 190))]
HIGHPROP = [P("Right Arm", "Block", [1.5, 0.2, 1.5], [0, -2.0, 0], GOLD, mat="Metal", show=[[T_HELD, T_HE]]),
            P("Right Arm", "Block", [1.5, 1.2, 0.15], [0, -2.7, 0.68], GOLD, mat="Metal", show=[[T_HELD, T_HE]])]
for lx in (-0.6, 0.6):
    for lz in (-0.6, 0.6):
        HIGHPROP.append(P("Right Arm", "Block", [0.15, 0.8, 0.15], [lx, -1.5, lz], GOLD, mat="Metal", show=[[T_HELD, T_HE]]))
SLICE = lambda c: [P("Right Arm", "Cylinder", [0.08, 1.3, 1.3], [0, -1.15, -0.55], (250, 250, 250), rot=[0, 0, 90]),
                   P("Right Arm", "Block", [0.6, 0.5, 0.6], [0, -1.15, -0.85], c)]

CAST = {
    "mayor": dressed("Mayor Higgins", "a", 1.0, top=jacket((40, 40, 70), inner=(250, 250, 250)), bottom=slacks((40, 40, 70)), shoes=dress_shoes(),
                     hair=hair_side_part((110, 80, 50)), extras=[mustache((110, 80, 50)), show_all(top_hat(), [[T_MAYOR, END]]), sash([[T_MAYOR, END]])]),
    "grandpa": dressed("Grandpa", "d", 0.95, top=jacket((150, 110, 70), inner=(240, 230, 210)), bottom=slacks((90, 80, 70)), shoes=dress_shoes((90, 50, 30)),
                       hair=bald_ring((235, 235, 235)), extras=[mustache((235, 235, 235)), sash([[T_SAT0 + 0.25, T_SO]]), show_all(sunglasses(), [[T_LOWKEY, T_SO]])]),
    "bo": dressed("Bo", "a", 0.55, top=tshirt((130, 200, 250), graphic=logo_star((250, 220, 60))), bottom=shorts((250, 250, 250)), shoes=sneakers((250, 250, 250)),
                  hair=buzz((200, 150, 90)), extras=[PACIFIER, crown([[T_MAYORBO, T_HE]]), sash([[T_MAYORBO, T_HE]])]),
    "ruby": dressed("Ruby", "c", 0.8, top=overalls((90, 60, 200), (250, 200, 60)), bottom=None, shoes=sneakers((250, 250, 250), accent=(90, 60, 200)),
                    hair=ponytail((60, 35, 20), tie=(250, 90, 130)), extras=[HIGHPROP, sash([[T_SAT, END]])]),
    "c0": dressed("Mrs. Lane", "b", 1.0, top=dress_top((240, 120, 160), belt=(250, 250, 250)), bottom=None, shoes=dress_shoes((150, 40, 60)),
                  hair=long_hair((60, 40, 30)), extras=[necklace(), SLICE((250, 180, 200))]),
    "c1": dressed("Mr. Pratt", "c", 1.0, top=hoodie((60, 160, 90)), bottom=jeans((50, 60, 90)), shoes=sneakers((250, 250, 250)),
                  hair=cap_hat((240, 140, 40)), extras=[beard((40, 30, 25)), SLICE((140, 90, 60))]),
    "c2": dressed("Ms. Ito", "a", 1.0, top=longsleeve((250, 220, 80), graphic=logo_heart((230, 60, 80))), bottom=slacks((70, 80, 120)), shoes=sneakers((70, 80, 120)),
                  hair=bun((25, 25, 30)), extras=[glasses((200, 40, 60), round_=True)]),
    "c3": dressed("Mr. Boyd", "d", 1.0, top=buttoned((200, 230, 250), tie=(40, 80, 160)), bottom=slacks((60, 60, 65)), shoes=dress_shoes(),
                  hair=afro((30, 25, 20)), extras=[watch()]),
}
for nm, sk in (("p0", "b"), ("p1", "c")):
    CAST[nm] = dressed("Officer " + nm[1], sk, 1.0, top=buttoned((30, 40, 90), tie=(20, 20, 30)), bottom=slacks((30, 40, 90)), shoes=dress_shoes(),
                       hair=cap_hat((30, 40, 90)), extras=[badge(), sunglasses()])


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


def CH(s):
    return (0.0, SEAT_TOP - 0.5 * s, CHAIR_Z)


HIGHSEAT = (HX_, HIGH_TOP - 0.275, HZ_ - 0.1)
RUBYP = (6.6, 0.1, -1.6)
RUBYC = (3.3, PLAT_Y, -8.0)
SLEEP = {"grandpa": (SX_ - 7.5, -1.0), "c0": (SX_ - 2.5, 2.5), "c1": (SX_ + 2.5, -1.5), "c2": (SX_ + 7.5, 2.0), "c3": (SX_ + 12.0, -2.5)}
LANES = {"grandpa": (-6.9, -1.0), "c0": (-2.3, -1.0), "c1": (2.3, -1.0), "mayor": (6.9, -1.0), "c2": (-4.6, 4.0), "c3": (4.6, 4.0)}
TRIKES = {"p0": (SX_ - 14.0, 2.5), "p1": (SX_ - 20.0, -0.5)}


def fetch(nm, s=1.0):
    x, z = LANES[nm]
    return [K(T_LAWF, (x, 0.1, z), 180, "dogWalk", "happy", cut=True), K(END - 1, (x, 0.1, z + 6.0), 180, "dogWalk", "happy")]


def crowd(nm, t0, t1, face):
    x, z, yaw = CROWD[nm]
    return [K(t0, (x, 0.1, z), yaw, "waveHigh", face, cut=True), park(t1)]


TRACKS = {}
TRACKS["mayor"] = [park(0), K(T_CHAIR0, CH(1.0), 180, "sit", "smile", cut=True), K(T_MAYOR, CH(1.0), 180, "sit", "proud"), park(T_GRANDPA),
                   K(T_SO, CH(1.0), 180, "sit", "smug", cut=True), K(T_THEN, (1.6, PLAT_Y, -6.0), 160, "idle", "nervous", cut=True),
                   K(T_BATH, (RRX + 0.3, 0.1, RRZ + 5.2), 0, "walk", "nervous", cut=True), K(T_AND, (RRX + 0.3, 0.1, RRZ + 3.2), 0, "walk", "nervous"), park(T_AND + 0.01)] + fetch("mayor")
TRACKS["grandpa"] = [park(0), K(T_GRANDPA, CH(0.95), 180, "sit", "confused", cut=True), K(T_SAT0 + 0.25, CH(0.95), 180, "sit", "shocked"),
                     K(T_MAYOR2, CH(0.95), 180, "sit", "proud"), K(T_LOWKEY, CH(0.95), 180, "sit", "cool"), park(T_SO),
                     K(T_THE, (SLEEP["grandpa"][0], 0.1 - 0.475, SLEEP["grandpa"][1]), 180, "sit", "sleeping", cut=True, frz=True), park(T_LAW2)] + fetch("grandpa")
TRACKS["bo"] = [park(0), K(T_AND, (6.0, 0.1, 6.0), 27, "dogWalk", "mischievous", cut=True), K(T_CRAWL, (4.6, 0.1, 3.4), 27, "dogWalk", "mischievous"),
                K(T_CRAWL + 0.01, (1.6, 0.3, -3.2), 15, "dogWalk", "happy", cut=True), K(T_UP, (0.5, PLAT_Y, -6.4), 15, "dogWalk", "happy"),
                K(T_UP + 0.01, (0.5, PLAT_Y, -6.4), 15, "dogStand", "happy"),
                K(T_MAYORBO, CH(0.55), 180, "sit", "starstruck", cut=True), K(T_LAW, CH(0.55), 180, "sit", "smug"), K(T_NAP, CH(0.55), 180, "sit", "sleepy"),
                K(T_BRO, CH(0.55), 180, "sit", "cool"), K(T_PACI, CH(0.55), 180, "sit", "smug"), K(T_BO, CH(0.55), 180, "sit", "starstruck"),
                K(T_HE, HIGHSEAT, 180, "sit", "happy", cut=True), K(T_EVERY, HIGHSEAT, 180, "sit", "laugh"), K(T_LAWF, HIGHSEAT, 180, "sit", "laugh")]
TRACKS["ruby"] = [park(0), K(T_SO2, RUBYP, 140, "idle", "mischievous", cut=True), K(T_PLAN, RUBYP, 140, "handsHips", "determined"),
                  K(T_HELD, RUBYP, 140, "raiseRight", "grin"), K(T_HE, RUBYP, 140, "idle", "smirk"),
                  K(T_SAT, CH(0.8), 180, "sit", "proud", cut=True), K(T_EVERY, CH(0.8), 180, "sit", "happy"), K(T_HUGE, CH(0.8), 180, "sit", "laugh"),
                  K(T_STOOD, RUBYC, 200, "waveHigh", "laugh", cut=True), K(T_JUMPED + 0.15, RUBYC, 200, "shockedPose", "shocked"),
                  K(T_LAWF, RUBYC, 200, "handsHips", "annoyed")]
for i, nm in enumerate(("c0", "c1", "c2", "c3")):
    tr = [park(0)] + crowd(nm, T_INST, T_GRANDPA, ["happy", "starstruck", "laugh", "amazed"][i])
    if nm in SLEEP:
        x, z = SLEEP[nm]
        tr += [K(T_THE, (x, 0.1 - 0.5, z), 180, "sit", "sleeping", cut=True, frz=True), park(T_LAW2)]
    if nm in ("c0", "c1"):
        tr += [K(T_DESSERT, (CFX + (-2.0 if nm == "c0" else 2.0), 0.1, CFZ - 2.6), 180, "holdTray", "crumbs" if nm == "c0" else "love", cut=True), park(T_BRO)]
    tr += crowd(nm, T_EVERY, T_THEN2, ["laugh", "happy", "starstruck", "laugh"][i])
    tr += fetch(nm)
    TRACKS[nm] = tr
for nm, (x, z) in TRIKES.items():
    TRACKS[nm] = [park(0), K(T_POLICE, (x - 0.5, 0.9, z), -90, "sit", "determined" if nm == "p0" else "proud", cut=True),
                  K(T_LAW3 - 0.01, (x - 0.5 + 9.0 * (T_LAW3 - 0.01 - T_POLICE) / (T_LAW3 - T_POLICE), 0.9, z), -90, "sit", "determined" if nm == "p0" else "proud"), park(T_LAW3)]

LIGHTS2 = dict(LIGHTS)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


BOARDCAM = ((BDX - 0.5, 5.4, BDZ + 12.5), (BDX, 5.0, BDZ))
WIDE = ((0.0, 8.0, 22.0), (0.0, 4.0, -6.0))
SHOTS = [
    still(0.0, T_CHAIR0, (0.4, 4.8, 6.0), (0.0, 4.6, -9.5), 56, push=3.0, kick=[T_GOLDEN, 1.0], note="Hook: the GOLDEN chair"),
    still(T_CHAIR0, T_INST, (0.3, 4.2, 4.0), (0.0, 4.0, -9.2), 54, push=1.0, kick=[T_MAYOR, 1.0], note="...becomes MAYOR (poof: sash + top hat)"),
    still(T_INST, T_GRANDPA, WIDE[0], WIDE[1], 64, push=1.0, kick=[T_INST, 0.5], note="Instantly (crowd cheers)"),
    still(T_GRANDPA, T_MAYOR2, (1.0, 4.4, 5.0), (0.0, 3.8, -9.2), 56, push=1.0, kick=[T_SAT0 + 0.25, 0.7], note="Grandpa sat on it by accident (poof)"),
    still(T_MAYOR2, T_LOWKEY, (0.0, 6.6, 6.0), (0.0, 6.2, -9.0), 60, push=0.8, note="MAYOR GRANDPA for six minutes"),
    still(T_LOWKEY, T_SO, (0.5, 4.4, -3.0), (0.0, 4.4, -9.2), 50, push=0.8, kick=[T_GOATED, 0.6], note="Lowkey goated (shades)"),
    S2(T_SO, T_THEN, ((-3.0, 6.0, 12.0), (-5.0, 4.6, -6.0)), ((RSX, 3.6, RSZ + 8.5), (RSX, 2.4, RSZ)), (58, 54), kick=[T_EMPTY, 1.0],
       note="Rule: never leave that chair EMPTY"),
    still(T_THEN, T_BATH, (0.8, 4.6, 6.0), (0.4, 5.2, -6.5), 58, push=0.6, note="The mayor needs the bathroom: BRB!"),
    still(T_BATH, T_AND, (RRX + 3.5, 4.0, RRZ + 14.0), (RRX, 3.8, RRZ + 2.6), 56, push=1.0, kick=[T_BATH, 0.6], note="...went to the bathroom"),
    still(T_AND, T_CRAWL, (2.0, 2.6, -2.0), (5.4, 0.8, 5.0), 52, push=0.3, kick=[T_BO0, 0.7], note="...and baby Bo (crawling)"),
    still(T_CRAWL, T_MAYORBO, (5.5, 3.6, 2.0), (0.6, 1.8, -6.0), 58, push=0.6, note="...crawled right up"),
    still(T_MAYORBO, T_LAW, (0.3, 4.4, 1.0), (0.0, 4.6, -9.2), 54, push=1.0, kick=[T_MAYORBO, 1.0], shake=0.012, note="MAYOR BO (crown)"),
    still(T_LAW, T_THE, BOARDCAM[0], BOARDCAM[1], 56, push=1.2, kick=[T_NAP, 1.0], note="Law one: NAP TIME"),
    still(T_THE, T_LAW2, (SX_ + 2.25, 8.0, 26.0), (SX_ + 2.25, 1.5, -2.0), 62, push=1.5, shake=0.0, note="The whole town asleep in the street (frozen)"),
    still(T_LAW2, T_POLICE, BOARDCAM[0], BOARDCAM[1], 56, push=1.0, note="Law two"),
    S2(T_POLICE, T_LAW3, ((SX_ + 6.0, 2.8, 10.0), (SX_ - 14.0, 1.8, 1.0)), ((SX_ + 6.0, 2.8, 10.0), (SX_ - 9.0, 1.8, 1.0)), (58, 56), ease="linear",
       kick=[T_TRI, 1.0], note="police ride TRICYCLES"),
    still(T_LAW3, T_DESSERT, BOARDCAM[0], BOARDCAM[1], 56, push=1.0, note="Law three"),
    still(T_DESSERT, T_BRO, (CFX, 5.6, CFZ + 10.0), (CFX, 5.0, CFZ - 2.6), 58, push=1.0, kick=[T_DESSERT, 1.0], note="DESSERT for every meal"),
    still(T_BRO, T_SO2, (0.4, 3.6, -4.6), (0.0, 3.4, -9.2), 50, push=1.0, kick=[T_PACI, 0.8], note="Bro running the city with a pacifier"),
    still(T_SO2, T_SHE0, (6.0, 4.0, 5.5), (6.6, 3.4, -1.6), 54, push=0.8, kick=[T_RUBY, 0.7], note="So my sister Ruby had a plan"),
    still(T_SHE0, T_BO, (5.6, 4.6, 7.5), (6.4, 4.6, -1.6), 56, push=0.8, kick=[T_HIGH, 0.9], note="She held up a (gold) high chair"),
    still(T_BO, T_HE, (4.2, 6.0, 14.0), (3.8, 4.6, -5.0), 60, push=1.0, kick=[T_GOLDER, 1.0], note="Bo! Look! This one's even GOLDER!"),
    still(T_HE, T_SHE, (-1.0, 4.4, 4.0), (-1.6, 3.4, -8.0), 58, push=0.6, note="He climbed off (into the high chair)"),
    still(T_SHE, T_MAYORR, (0.3, 4.2, 3.0), (0.0, 3.8, -9.2), 54, push=0.8, kick=[T_SAT, 0.7], note="She sat down (poof)"),
    still(T_MAYORR, T_EVERY, (0.0, 5.6, 2.0), (0.0, 5.6, -9.0), 58, push=0.8, kick=[T_RUBY2, 0.8], note="Mayor Ruby"),
    still(T_EVERY, T_HUGE, (11.0, 6.8, 4.6), (8.5, 5.2, -6.0), 54, push=1.0, kick=[T_GONE, 0.9], note="Every law: gone"),
    still(T_HUGE, T_THEN2, WIDE[0], WIDE[1], 64, push=1.2, kick=[T_HUGE, 0.7], note="Huge W (crowd cheers)"),
    still(T_THEN2, T_AND2, (2.6, 4.4, 5.0), (2.4, 3.8, -8.0), 58, push=0.6, note="Ruby stood up to celebrate (chair empty)"),
    S2(T_AND2, T_JUMPED, ((-2.0, 4.5, 14.0), (-4.0, 2.0, -1.0)), ((-2.0, 4.5, 14.0), (-1.5, 2.4, -6.0)), (58, 56), ease="linear", kick=[T_AND2 + 0.4, 0.6],
       note="...and our dog Biscuit (running)"),
    still(T_JUMPED, T_LAWF, (0.4, 4.4, 2.0), (0.0, 4.2, -9.0), 56, push=0.8, kick=[T_CHAIR, 1.0], shake=0.012, note="jumped in the chair (poof, crown)"),
    still(T_LAWF, D, (0.0, 5.5, 19.0), (0.0, 3.4, -3.0), 64, push=1.6, kick=[T_FETCH, 1.2], note="Law one: everybody FETCH"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
POPS = [T_MAYOR, T_SAT0 + 0.25, T_MAYORBO, T_SAT, T_CHAIR]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in POPS)],
    "pop": POPS,
    "ding": [T_NAP, T_LAW2, T_LAW3, T_LAWF + 0.2],
    "hit": [T_EMPTY, T_GOLDER],
    "boom": [T_HUGE],
}
qa = [("mayor", T_CHAIR0, T_GRANDPA, "seated on the golden chair"), ("mayor", T_SO, T_THEN, "seated on the golden chair"),
      ("grandpa", T_GRANDPA, T_SO, "seated on the golden chair"), ("bo", T_MAYORBO, T_HE, "seated on the golden chair"),
      ("bo", T_HE, END, "seated in the high chair"), ("ruby", T_SAT, T_THEN2, "seated on the golden chair"),
      ("bo", T_CRAWL, T_MAYORBO, "crawling up the platform step"),
      ("p0", T_POLICE, T_LAW3, "riding a tricycle"), ("p1", T_POLICE, T_LAW3, "riding a tricycle"),
      ("c0", T_DESSERT, T_BRO, "standing behind the cafe table"), ("c1", T_DESSERT, T_BRO, "standing behind the cafe table")]
qa += [(nm, T_THE, T_LAW2, "asleep sitting on the street") for nm in SLEEP]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
