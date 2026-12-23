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
T_DRAGON, T_AND, T_PART, T_BRODY, T_MY, T_ANDB, T_ME, T_TINY, T_SNEEZE, T_I, T_THEN, T_THATS, T_SUNSETW, T_TRY1, T_OVER, T_SHE, T_ME2, T_TRY2, T_CAGE, T_POPW, T_BACK2, T_ME3 = \
    w(8), w(13), w(18), w(20), w(24), w(26), w(32), w(33), w(35), w(37), w(41), w(47), w(54), w(59), w(64), w(65), w(74), w(75), w(82), w(83), w(85), w(87)
T_TRY3, T_KABOOM, T_SUNSET, T_GRAB, T_POPG, T_GOT, T_YOU, T_BRQ, T_HE, T_DARK, T_FIZZ, T_ANDG, T_GLOW, T_EXH, T_BUT, T_RED, T_EVERY, T_PARTE = \
    w(88), w(96), w(99), w(101), w(102), w(103), w(109), w(110), w(116), w(119), w(121), w(126), w(130), w(134), w(137), w(142), w(144), w(150)
RX, RY, RZ = ROOM
KX, KY, KZ = PARK
BX, BZ = RX + 4.0, RZ - 5.2
PIL = (BX - 1.6, 2.15, BZ - 0.9)
CAGE = (KX - 4.5, KZ - 3.0)
F_PARK = (KX - 9.0, 0.1, KZ + 1.0)
B_PARK = (KX + 0.5, 0.1, KZ + 0.5)
B_SUN = (KX - 4.5, 0.1, KZ + 1.0)
POPG, POPB = (110, 210, 90), (240, 230, 150)
FIZG, FIZB = (240, 120, 150), (250, 220, 180)


def yaw_to(a, b):
    return math.degrees(math.atan2(-(b[0] - a[0]), -(b[2] - a[2])))


def held(body, belly, show, mat=None):
    """a small dragon carried on the forearms (holdTray: arm-local -Y forward, -Z up)"""
    def q(shape, pos, size, c, **kw):
        x, y, z = pos
        sx, sy, sz = size
        return P("Right Arm", shape, [sx * 0.75, sz * 0.75, sy * 0.75], [x * 0.75 - 0.8, -0.85 - z * 0.75, 0.05 - (y - 0.55) * 0.75], c, show=show, mat=mat, **kw)
    p = [q("Block", (0, 0.9, 0), (1.0, 0.8, 1.2), body), q("Block", (0, 0.85, 0.3), (0.8, 0.6, 0.8), belly), q("Block", (0, 1.6, 0.6), (0.9, 0.8, 0.8), body),
         q("Block", (0, 1.45, 1.1), (0.6, 0.45, 0.4), body)]
    for sx in (-1, 1):
        p += [q("Block", (sx * 0.24, 1.8, 1.0), (0.24, 0.26, 0.06), (250, 250, 250)), q("Block", (sx * 0.24, 1.8, 1.04), (0.12, 0.14, 0.04), (20, 20, 25)),
              q("Block", (sx * 0.65, 1.3, -0.1), (0.5, 0.08, 0.6), (250, 200, 220) if body == FIZG else (80, 170, 220))]
    return p


def backpack_on(show):
    return [P("Torso", "Block", [1.5, 1.6, 0.8], [0, -0.1, 0.9], (90, 60, 40), show=show), P("Torso", "Block", [1.3, 0.1, 0.05], [0, 0.4, 1.32], (230, 200, 80), show=show),
            P("Torso", "Block", [1.2, 0.7, 0.3], [0, -0.45, 1.4], (110, 75, 50), show=show)]


CAST = {
    "finn": dressed("Finn", "c", 0.75, top=hoodie((90, 190, 80)), bottom=jeans((50, 60, 100)), shoes=sneakers((250, 250, 250), accent=(90, 190, 80)),
                    hair=hair_spiky((60, 40, 25)), extras=[held(FIZG, FIZB, [[T_TRY1, T_OVER], [T_ME2, T_TRY2], [T_ME3 + 0.2, T_TRY3]])]),
    "brody": dressed("Brody", "a", 0.85, top=jacket((200, 40, 40), inner=(30, 30, 35)), bottom=track_pants((30, 30, 35), stripe=(200, 40, 40)),
                     shoes=sneakers((30, 30, 35), accent=(240, 60, 40)), hair=cap_hat((30, 30, 35), backwards=True), extras=[sunglasses(), watch(),
                     held(FIZG, FIZB, [[T_OVER, T_SHE + 0.2], [T_FIZZ + 0.3, T_GLOW]]), held((255, 190, 140), (255, 240, 170), [[T_GLOW, 99]], mat="Neon"), held(POPG, POPB, [[T_POPG, T_FIZZ]]),
                     backpack_on([[T_TRY3, T_KABOOM]])]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


F_ROOM = (RX + 0.4, 0.1, RZ - 1.6)
F_R2 = (RX + 2.0, 0.1, RZ + 1.0)
B_DOOR = (RX + 9.5, 0.1, RZ + 3.0)
B_R2 = (RX + 6.0, 0.1, RZ + 1.0)
yFB, yBF = yaw_to(F_R2, B_R2), yaw_to(B_R2, F_R2)
yPF, yPB = yaw_to(F_PARK, B_PARK), yaw_to(B_PARK, F_PARK)
ySF, ySB = yaw_to(F_PARK, B_SUN), yaw_to(B_SUN, F_PARK)
TRACKS = {}
TRACKS["finn"] = [park(0), K(T_AND, F_ROOM, 200, "idle", "nervous", cut=True), K(T_PART, F_ROOM, 190, "wave", "happy"), K(T_BRODY, F_ROOM, 215, "idle", "shocked"),
                  K(T_ANDB, F_ROOM, 215, "idle", "nervous"), K(T_I, F_ROOM, 200, "idle", "happy"), K(T_THEN, F_ROOM, 230, "shockedPose", "scared"),
                  K(T_SUNSETW, F_ROOM, 230, "idle", "scared"), park(T_TRY1),
                  K(T_TRY1, F_R2, yFB, "holdTray", "sad", cut=True), K(T_OVER, F_R2, yFB, "idle", "sad"), K(T_ME2, F_R2, yFB, "holdTray", "amazed"), park(T_TRY2),
                  K(T_TRY2, F_PARK, yPF, "idle", "worried", cut=True), K(T_POPW, F_PARK, yPF, "shockedPose", "amazed"), K(T_ME3 + 0.2, F_PARK, 180, "holdTray", "happy"),
                  K(T_TRY3, F_PARK, yPF, "idle", "worried"), K(T_KABOOM, F_PARK, yPF, "shockedPose", "shocked"), K(T_SUNSET, F_PARK, ySF, "idle", "worried"),
                  K(T_POPG, F_PARK, ySF, "shockedPose", "scared"), K(T_GOT, F_PARK, 180, "idle", "amazed"), K(T_BRQ, F_PARK, ySF, "talk", "determined"),
                  K(T_HE, F_PARK, ySF, "idle", "neutral"), K(T_FIZZ, F_PARK, ySF, "idle", "amazed"), K(T_EXH, F_PARK, ySF, "idle", "happy"), park(T_BUT)]
TRACKS["brody"] = [park(0), K(T_THEN + 0.25, B_DOOR, 90, "kick", "angry", cut=True), K(T_THATS, B_DOOR, 100, "speech", "furious"), K(T_SUNSETW, B_DOOR, 100, "speech", "yelling"), park(T_TRY1),
                   K(T_TRY1, B_R2, yBF, "idle", "smug", cut=True), K(T_OVER, B_R2, yBF, "holdTray", "smug"), K(T_SHE + 0.2, B_R2, yBF, "shockedPose", "shocked"), park(T_TRY2),
                   K(T_TRY2, B_PARK, yPB, "handsHips", "smug", cut=True), K(T_POPW, B_PARK, yPB, "shockedPose", "shocked"), K(T_ME3, B_PARK, yPB, "handsHips", "annoyed"),
                   K(T_TRY3, B_PARK, 100, "handsHips", "smug"), K(T_KABOOM, B_PARK, 200, "shockedPose", "shocked"), K(T_SUNSET, B_SUN, ySB, "handsHips", "smug", cut=True),
                   K(T_POPG, B_SUN, ySB, "holdTray", "evil"), K(T_GOT, B_SUN, ySB, "holdTray", "smug"), K(T_HE, B_SUN, 170, "holdTray", "sad"),
                   K(T_DARK, B_SUN, 170, "holdTray", "shy"), K(T_FIZZ + 0.3, B_SUN, 170, "holdTray", "amazed"), K(T_GLOW, B_SUN, 170, "holdTray", "happy"),
                   K(T_EXH, B_SUN, ySB, "holdTray", "smile"), park(T_BUT)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["night"] = dict(LIGHTS["dawn"], skyTop=[10, 12, 40], skyBottom=[40, 45, 100], fog=[26, 30, 70], fogStart=250, fogEnd=1400, ambient=[168, 170, 210],
                        sun=[190, 200, 255], sunPower=1.2, tint=[210, 215, 255], bright=0.0, stars=True)
LIGHTS2["night_red"] = dict(LIGHTS2["night"], skyTop=[40, 8, 20], skyBottom=[110, 30, 40], fog=[70, 20, 30], ambient=[190, 150, 160], tint=[255, 200, 200])
LIGHTS2["sunset"] = dict(LIGHTS["golden"], clock=18.2, ambient=[175, 140, 140])


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


SHOTS = []
def add(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    SHOTS.append(S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw))


E_ = PIL
BP = B_PARK
BS = B_SUN
add(0.0, T_HOOK, (20.0, 14.0, 30.0), (0.0, 30.0, -40.0), 62, push=1.5, kick=[0.25, 1.0], light="night_red", note="HOOK: red moon, every dragon flies away")
add(T_HOOK, T_AND, (BX + 1.5, 3.2, BZ + 6.5), (BX + 1.0, 2.4, BZ + 0.4), 50, push=0.4, note="recap: a dragon on your pillow (Pop)")
add(T_AND, T_PART, (RX + 3.0, 3.4, RZ + 8.0), (RX + 1.8, 2.4, RZ - 4.0), 56, push=0.5, note="exactly like you (Finn + Pop)")
add(T_PART, T_BRODY, (RX + 1.0, 4.6, RZ + 8.0), (RX + 1.0, 4.4, RZ - 2.0), 54, push=0.5, kick=[T_PART, 0.8], note="PART 2!")
add(T_BRODY, T_ANDB, (E_[0], 3.4, E_[2] + 6.5), (E_[0], 2.9, E_[2]), 46, push=0.6, kick=[T_MY, 1.0], shake=0.01, note="Brody's egg hatched on MY pillow")
add(T_ANDB, T_TINY, (RX + 2.2, 3.4, RZ + 6.5), (BX - 1.6, 2.4, BZ - 0.4), 54, push=0.5, kick=[T_ME, 1.0], note="exactly like ME (Finn + Fizz)")
add(T_TINY, T_SNEEZE, (E_[0] + 0.2, 3.0, E_[2] + 4.6), (E_[0] + 0.1, 2.7, E_[2] + 0.2), 44, push=0.3, note="Tiny. Scared. (shivering)")
add(T_SNEEZE, T_I, (E_[0] + 0.2, 3.8, E_[2] + 6.2), (E_[0] + 0.1, 3.4, E_[2] + 0.4), 50, push=0.4, note="Sneezing bubbles")
add(T_I, T_THEN, (E_[0] - 1.0, 3.6, E_[2] + 6.8), (E_[0], 3.0, E_[2]), 52, push=0.4, note="I named her Fizz")
add(T_THEN, T_THATS, (RX + 4.0, 3.6, RZ + 9.0), (RX + 11.0, 3.0, RZ + 3.0), 56, push=0.6, kick=[T_THEN + 0.25, 1.0], shake=0.012, note="Brody kicked my door open")
add(T_THATS, T_SUNSETW, (B_DOOR[0] - 4.6, 3.6, B_DOOR[2] + 1.0), (B_DOOR[0], 3.4, B_DOOR[2]), 46, push=0.4, kick=[w(48), 1.0], note="That's MY dragon")
add(T_SUNSETW, T_TRY1, (B_DOOR[0] - 6.0, 4.2, B_DOOR[2] + 6.0), (B_DOOR[0] - 1.0, 4.2, B_DOOR[2]), 58, push=0.5, kick=[T_SUNSETW, 1.0], note="give her back by SUNSET or I take Pop")
add(T_TRY1, T_SHE, (RX + 4.0, 3.6, RZ + 12.0), (RX + 4.0, 2.6, RZ + 1.0), 58, push=0.5, note="Try one: I handed her over")
add(T_SHE, T_TRY2, (RX + 4.0, 3.8, RZ + 8.0), (RX + 4.0, 3.4, RZ + 1.0), 52, push=0.4, note="bubble floats back to me")
add(T_TRY2, T_POPW, ((CAGE[0] + BP[0]) / 2 + 1.0, 3.4, CAGE[1] + 12.0), ((CAGE[0] + BP[0]) / 2, 2.0, CAGE[1]), 56, push=0.6, kick=[T_CAGE, 0.8], note="Try two: a CAGE")
add(T_POPW, T_TRY3, (CAGE[0] - 2.0, 4.2, CAGE[1] + 11.0), (CAGE[0] - 2.0, 3.4, CAGE[1] + 1.0), 56, push=0.5, kick=[T_POPW, 1.0], note="POP. Bubble. Back to me")
add(T_TRY3, T_KABOOM, (BP[0] + 7.0, 3.6, BP[2] + 3.0), (BP[0], 2.8, BP[2]), 50, push=0.4, note="Try three: zipped in his backpack")
add(T_KABOOM, T_SUNSET, (BP[0] + 1.0, 4.4, BP[2] + 14.0), (BP[0], 3.2, BP[2]), 58, push=0.8, kick=[T_KABOOM, 1.0], shake=0.016, note="KABOOM. Bubbles everywhere")
add(T_SUNSET, T_GRAB, (-509.0 + 4.5, 4.0, 18.0), (-504.0, 4.0, -20.0), 60, push=0.8, light="sunset", note="Sunset")
add(T_GRAB, T_GOT, (BS[0] - 1.0, 3.4, BS[2] + 9.0), (BS[0], 2.6, BS[2]), 52, push=0.4, kick=[T_POPG, 1.0], light="sunset", note="Brody grabbed POP")
add(T_GOT, T_BRQ, (F_PARK[0], 2.9, F_PARK[2] + 4.4), (F_PARK[0], 2.8, F_PARK[2]), 42, push=0.3, kick=[T_YOU, 1.0], light="sunset", note="Then I got it. Exactly like YOU")
add(T_BRQ, T_HE, ((F_PARK[0] + BS[0]) / 2, 3.6, F_PARK[2] + 13.0), ((F_PARK[0] + BS[0]) / 2, 2.6, F_PARK[2]), 58, push=0.5, light="sunset", note="Brody, what are you scared of?")
add(T_HE, T_FIZZ, (BS[0] - 0.6, 3.2, BS[2] + 5.2), (BS[0], 3.0, BS[2]), 44, push=0.3, light="sunset", note="He went quiet. The dark.")
add(T_FIZZ, T_ANDG, ((F_PARK[0] + BS[0]) / 2 + 1.0, 3.6, F_PARK[2] + 12.0), ((F_PARK[0] + BS[0]) / 2 + 1.0, 2.6, F_PARK[2]), 56, push=0.5, light="sunset", note="Fizz jumped into his arms")
add(T_ANDG, T_EXH, (BS[0] - 1.8, 3.4, BS[2] + 7.5), (BS[0] - 1.2, 3.1, BS[2]), 50, push=0.4, kick=[T_GLOW, 1.0], light="sunset", note="she started to GLOW: a night-light dragon")
add(T_EXH, T_BUT, ((F_PARK[0] + BS[0]) / 2, 3.4, F_PARK[2] + 12.0), ((F_PARK[0] + BS[0]) / 2, 2.6, F_PARK[2]), 56, push=0.5, light="sunset", note="exactly like him")
add(T_BUT, T_EVERY, (24.0, 10.0, 40.0), MOON, 36, push=2.0, kick=[T_RED, 1.0], light="night_red", note="the moon turned RED")
add(T_EVERY, D, (22.0, 8.0, 30.0), (6.0, 24.0, -10.0), 64, push=1.5, light="night_red", note="every dragon flew away. Part three?")

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_MY, T_ME, T_THEN + 0.25, T_SUNSETW, T_POPW, T_KABOOM, T_POPG, T_GLOW, T_RED]
SFX = {
    "whoosh": [c_ for c_ in cuts if all(abs(c_ - z) > 0.2 for z in BIG)],
    "boom": [T_THEN + 0.25, T_KABOOM],
    "pop": [T_MY + 0.1, T_SNEEZE + 0.1, T_SHE + 0.2, T_POPW],
    "hit": [T_SUNSETW, T_POPG, T_RED],
    "ding": [T_GLOW],
    "rise": [[T_EVERY, D]],
}
qa = [("brody", T_KABOOM, T_SUNSET, "inside the bubble burst")]
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
