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
T_GOLDEN, T_MAYOR, T_PART, T_OUR, T_LAW1, T_FETCH, T_EVEN, T_POLICE, T_LAW2, T_MAIL, T_BANNED, T_LAW3, T_SQ, T_JAIL = w(7), w(10), w(11), w(13), w(19), w(22), w(23), w(25), w(26), w(29), w(30), w(31), w(33), w(36)
T_BRO, T_AURA, T_SO, T_HE, T_MASSIVE, T_THEN, T_A, T_TENNIS, T_SHE, T_THREW, T_ZOOM, T_BISC, T_JUMPED, T_RUBY = w(37), w(40), w(44), w(49), w(54), w(56), w(67), w(68), w(69), w(70), w(72), w(73), w(74), w(76)
T_SAT, T_MAYORR, T_HUGE, T_THEN2, T_GMA, T_SATG, T_LAP, T_MAYORG, T_LAWB, T_BED, T_CHAT, T_YOUR = w(77), w(79), w(81), w(83), w(84), w(85), w(88), w(89), w(91), w(93), w(96), w(99)
BDX, BDZ = BOARD
JX, JZ = 15.0, -3.0
GOLD = (245, 200, 60)
HOOK = 1.25          # first cut: the cold open is <= 1.5 s


def sash(show):
    return [P("Torso", "Block", [0.42, 2.15, 1.08], [0, 0, 0], (200, 30, 40), rot=[0, 0, 40], show=show),
            P("Torso", "Block", [0.12, 2.15, 1.1], [0, 0, 0], GOLD, rot=[0, 0, 40], show=show)]


def crown(show):
    out = [P("Head", "Block", [1.12, 0.35, 1.12], [0, 0.82, 0], GOLD, mat="Metal", show=show)]
    for sx in (-0.42, 0.42):
        for sz in (-0.42, 0.42):
            out.append(P("Head", "Block", [0.2, 0.32, 0.2], [sx, 1.12, sz], GOLD, mat="Metal", show=show))
    return out


TREAT = [P("Right Arm", "Block", [0.35, 0.3, 1.3], [0, -2.15, -0.3], (240, 230, 205), show=[[T_SO, T_HE]])]
TBALL = [P("Right Arm", "Ball", [0.75, 0.75, 0.75], [0, -2.35, 0], (210, 240, 60), show=[[T_A, T_THREW + 0.15]])]
MAILBAG = [P("Torso", "Block", [0.5, 1.2, 1.3], [1.3, -0.6, 0], (150, 100, 60)), P("Torso", "Block", [2.3, 0.2, 1.1], [0, 0.4, 0], (120, 80, 50), rot=[0, 0, 40])]

CAST = {
    "ruby": dressed("Ruby", "c", 0.8, top=overalls((90, 60, 200), (250, 200, 60)), bottom=None, shoes=sneakers((250, 250, 250), accent=(90, 60, 200)),
                    hair=ponytail((60, 35, 20), tie=(250, 90, 130)), extras=[TREAT, TBALL, sash([[T_SAT, END]])]),
    "gma": dressed("Grandma", "a", 0.95, top=dress_top((240, 120, 170)), bottom=slacks((120, 70, 110)), shoes=dress_shoes((60, 40, 60)),
                   hair=bun((225, 225, 230)), extras=[glasses((150, 80, 160), round_=True), necklace((250, 250, 250)), crown([[T_SATG + 0.2, END]])]),
    "mail": dressed("Mailman", "d", 1.0, top=buttoned((90, 130, 200), tie=(30, 50, 110)), bottom=shorts((40, 60, 120)), shoes=sneakers((250, 250, 250)),
                    hair=cap_hat((40, 60, 120)), extras=[MAILBAG]),
    "c0": dressed("Mrs. Lane", "b", 1.0, top=dress_top((240, 120, 160), belt=(250, 250, 250)), bottom=None, shoes=dress_shoes((150, 40, 60)),
                  hair=long_hair((60, 40, 30)), extras=[necklace()]),
    "c1": dressed("Mr. Pratt", "c", 1.0, top=hoodie((60, 160, 90)), bottom=jeans((50, 60, 90)), shoes=sneakers((250, 250, 250)),
                  hair=cap_hat((240, 140, 40)), extras=[beard((40, 30, 25))]),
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


def yaw_to(a, b):
    return math.degrees(math.atan2(-(b[0] - a[0]), -(b[-1] - a[-1])))


LANES = {"c0": (-7.0, -1.0), "c1": (-2.4, -1.5), "p0": (2.4, -1.0), "p1": (7.0, -1.5), "c2": (-4.7, 3.5), "c3": (4.7, 3.0)}
FACES_F = {"c0": "happy", "c1": "laugh", "p0": "determined", "p1": "shocked", "c2": "starstruck", "c3": "happy"}


def fetch(nm, t0, t1):
    x, z = LANES[nm]
    return [K(t0, (x, 0.1, z), 180, "dogWalk", FACES_F[nm], cut=True), K(t1 - 0.01, (x, 0.1, z + 6.0), 180, "dogWalk", FACES_F[nm])]


CROWD = {"c0": (-7.5, 2.0), "c1": (-3.5, 4.5), "c2": (3.5, 4.5), "c3": (7.5, 2.0), "p0": (-12.5, 6.5), "p1": (12.5, 6.5)}


def cheer(nm, t0, face):
    x, z = CROWD[nm]
    return K(t0, (x, 0.1, z), yaw_to((x, z), (0.0, -7.0)), "waveHigh", face, cut=True)


def yawn(nm, t0):
    x, z = CROWD[nm]
    return K(t0, (x, 0.1, z), yaw_to((x, z), (0.0, 16.0)), "yawn", "sleepy", cut=True)


TRACKS = {}
for nm in LANES:
    tr = [park(0)] + fetch(nm, 0.0, T_PART) + [park(T_PART)] + fetch(nm, T_FETCH, T_LAW2) + [park(T_LAW2)]
    tr += [cheer(nm, T_HUGE, "laugh" if nm != "p1" else "happy"), park(T_THEN2), yawn(nm, T_BED)]
    TRACKS[nm] = tr
M0, M1 = (-5.5, 1.5), (-13.0, 9.0)
TRACKS["mail"] = [park(0), K(T_MAIL, (M0[0], 0.1, M0[1]), yaw_to(M0, M1), "walk", "scared", cut=True),
                  K(T_LAW3 - 0.01, (M1[0], 0.1, M1[1]), yaw_to(M0, M1), "walk", "scared"), park(T_LAW3)]
RP = (3.4, PLAT_Y, -5.0)
RY = yaw_to(RP, (0.0, -8.4))
TRACKS["ruby"] = [park(0), K(T_SO, RP, RY, "raiseRight", "grin", cut=True), K(T_HE, RP, RY, "idle", "shocked"), K(T_MASSIVE, RP, yaw_to(RP, (8.0, 3.0)), "handsHips", "annoyed"),
                  K(T_THEN, RP, RY, "idle", "mischievous"), K(T_A, RP, yaw_to(RP, (8.0, 3.0)), "raiseRight", "smirk"), K(T_THREW, RP, yaw_to(RP, (3.4, 6.0)), "raiseRight", "grin"),
                  K(T_BISC, RP, RY, "laugh", "laugh"),
                  K(T_SAT, CH(0.8), 180, "sit", "proud", cut=True), K(T_MAYORR, CH(0.8), 180, "sit", "cool"), K(T_HUGE, CH(0.8), 180, "sit", "laugh"),
                  K(T_SATG + 0.2, CH(0.8), 180, "sit", "shocked"), K(T_BED, CH(0.8), 180, "sit", "annoyed"), K(T_CHAT, CH(0.8), 180, "sit", "awkward")]
G0, G1 = (-3.4, -4.6), (-1.0, -6.4)
LAPPOS = (0.0, SEAT_TOP - 0.5 * 0.95 + 1.1, CHAIR_Z + 0.55)
TRACKS["gma"] = [park(0), K(T_GMA, (G0[0], PLAT_Y, G0[1]), yaw_to(G0, G1), "walk", "happy", cut=True), K(T_SATG, (G1[0], PLAT_Y, G1[1]), yaw_to(G0, G1), "walk", "happy"),
                 K(T_SATG + 0.2, LAPPOS, 180, "sit", "proud", cut=True), K(T_MAYORG, LAPPOS, 180, "sit", "smug"), K(T_LAWB, LAPPOS, 180, "speech", "proud"),
                 K(T_BED, LAPPOS, 180, "sit", "smug"), K(T_CHAT, LAPPOS, 180, "sit", "wink")]


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


BOARDCAM = ((BDX - 0.5, 5.4, BDZ + 12.5), (BDX, 5.0, BDZ))
WIDE = ((0.0, 8.0, 24.0), (0.0, 4.0, -6.0))
DOGC = (0.0, 5.4, -7.0)
SHOTS = [
    S2(0.0, HOOK, ((0.5, 2.0, 11.5), (0.0, 3.0, -6.0)), ((0.4, 2.2, 10.0), (0.0, 3.2, -6.0)), (66, 62), shake=0.02, ease="linear", kick=[0.05, 1.2],
       note="COLD OPEN: the whole town fetching on all fours toward camera, mayor dog in the gold chair behind"),
    S2(HOOK, T_MAYOR, ((17.0, 2.2, 7.0), (3.0, 1.6, 1.5)), ((16.5, 2.2, 7.5), (3.0, 1.6, 2.5)), (40, 38), shake=0.015, ease="linear", kick=[T_GOLDEN, 1.0],
       note="even the police fetching (low)"),
    still(T_MAYOR, T_PART, (0.3, 5.2, 0.5), DOGC, 52, push=1.2, kick=[T_MAYOR, 1.2], shake=0.012, note="MAYOR: crowned Biscuit close"),
    still(T_PART, T_OUR, (0.4, 6.0, 6.0), (0.0, 5.6, -8.8), 58, push=1.0, kick=[T_PART, 0.8], note="PART 2! bubble"),
    still(T_OUR, T_LAW1, (0.2, 5.0, 1.5), DOGC, 54, push=0.8, note="our dog Biscuit is still mayor"),
    still(T_LAW1, T_FETCH, BOARDCAM[0], BOARDCAM[1], 56, push=1.2, note="Law one"),
    S2(T_FETCH, T_EVEN, ((-12.0, 4.5, 14.0), (0.0, 1.8, 0.0)), ((-10.0, 4.0, 13.0), (0.0, 1.8, 1.0)), (60, 58), kick=[T_FETCH, 1.0], ease="linear",
       note="everybody FETCH"),
    S2(T_EVEN, T_LAW2, ((16.0, 2.0, 12.0), (4.0, 1.4, 3.0)), ((15.5, 2.0, 12.5), (4.0, 1.4, 4.5)), (42, 40), kick=[T_POLICE, 1.0], ease="linear", note="even the POLICE"),
    still(T_LAW2, T_MAIL, BOARDCAM[0], BOARDCAM[1], 56, push=1.0, note="Law two"),
    S2(T_MAIL, T_LAW3, ((-2.0, 4.0, 15.0), (-6.5, 2.6, 2.5)), ((-3.0, 4.0, 16.0), (-10.0, 2.6, 6.0)), (56, 54), kick=[T_BANNED, 1.0], ease="linear",
       note="the mailman? BANNED (runs, letters fly)"),
    still(T_LAW3, T_SQ, BOARDCAM[0], BOARDCAM[1], 56, push=1.0, note="Law three"),
    still(T_SQ, T_BRO, (JX + 0.3, 2.2, JZ + 7.5), (JX, 1.6, JZ), 50, push=1.0, kick=[T_JAIL, 1.0], note="squirrels go to JAIL"),
    still(T_BRO, T_SO, (0.5, 5.4, -1.2), (0.0, 5.8, -6.5), 50, push=0.8, kick=[T_AURA, 0.8], note="more aura than the president (shades, low angle)"),
    still(T_SO, T_HE, (-7.0, 5.0, -1.0), (1.8, 3.8, -6.6), 56, push=0.8, note="Ruby tried a treat"),
    still(T_HE, T_MASSIVE, (0.2, 5.0, 0.5), DOGC, 52, push=0.6, note="He ate it. Didn't move."),
    still(T_MASSIVE, T_THEN, (7.5, 4.4, 1.0), (3.4, 3.4, -5.0), 50, push=0.6, kick=[T_MASSIVE, 0.6], note="Massive L (Ruby annoyed)"),
    still(T_THEN, T_A, (-7.0, 5.0, -1.0), (1.8, 3.8, -6.6), 56, push=0.8, note="the one thing no dog can resist"),
    still(T_A, T_SHE, (8.5, 5.2, 1.5), (3.4, 5.0, -5.0), 54, push=0.8, kick=[T_TENNIS, 1.0], note="A TENNIS BALL"),
    S2(T_SHE, T_ZOOM, ((10.0, 5.0, 4.0), (1.0, 4.0, -5.0)), ((10.0, 5.0, 5.0), (0.0, 4.0, -2.0)), (60, 58), note="She threw it"),
    S2(T_ZOOM, T_BISC, ((-8.0, 4.0, 6.0), (0.0, 3.6, -6.0)), ((-8.0, 4.0, 7.0), (0.0, 2.6, -1.0)), (60, 58), ease="linear", kick=[T_ZOOM, 1.2], shake=0.015,
       note="ZOOM: Biscuit leaps off"),
    S2(T_BISC, T_RUBY, ((4.0, 2.4, 24.0), (0.0, 1.6, 0.0)), ((4.0, 2.4, 25.0), (0.0, 1.4, 10.0)), (58, 56), ease="linear", note="Biscuit chasing the ball"),
    still(T_RUBY, T_MAYORR, (0.3, 4.2, 2.6), (0.0, 3.6, -9.0), 54, push=0.8, kick=[T_SAT, 0.7], note="Ruby sat down (poof)"),
    still(T_MAYORR, T_HUGE, (0.0, 5.4, 1.5), (0.0, 5.0, -9.0), 58, push=0.8, kick=[T_MAYORR, 0.8], note="Mayor Ruby"),
    still(T_HUGE, T_THEN2, WIDE[0], WIDE[1], 64, push=1.2, kick=[T_HUGE, 0.7], note="Huge W (crowd cheers)"),
    still(T_THEN2, T_LAP, (6.5, 5.0, 0.5), (-0.5, 3.8, -7.5), 58, push=0.8, note="Grandma walks up and sits on Ruby's lap"),
    still(T_LAP, T_MAYORG, (0.3, 4.8, 1.0), (0.0, 4.4, -8.6), 54, push=0.8, kick=[T_LAP, 1.0], note="on Ruby's LAP (poof)"),
    still(T_MAYORG, T_LAWB, (0.2, 6.4, 3.5), (0.0, 6.2, -8.6), 56, push=0.8, kick=[T_MAYORG + 0.2, 1.0], note="Mayor GRANDMA"),
    still(T_LAWB, T_BED, BOARDCAM[0], BOARDCAM[1], 56, push=1.0, kick=[T_BED, 1.0], light="golden", note="Law one: BEDTIME at six"),
    still(T_BED, T_CHAT, WIDE[0], WIDE[1], 64, push=1.2, light="golden", note="the whole town yawning (Z z z)"),
    still(T_CHAT, D, (0.3, 6.2, 2.5), (0.0, 6.0, -8.6), 54, push=1.4, kick=[T_YOUR, 0.8], light="golden", note="Chat, what would YOUR law one be?"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
POPS = [T_SAT, T_SATG + 0.2]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in POPS)] + [T_THREW + 0.15, T_ZOOM],
    "pop": POPS,
    "ding": [T_LAW1, T_LAW2, T_LAW3, T_LAWB],
    "hit": [T_BANNED, T_JAIL, T_MASSIVE],
    "boom": [T_HUGE, 0.05],
}
qa = [("camera", T_SQ, T_BRO, "looking through the squirrel jail bars"), ("ruby", T_SAT, END, "seated on the golden chair"), ("gma", T_SATG, END, "sitting on Ruby's lap on the golden chair")]
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=qa)
