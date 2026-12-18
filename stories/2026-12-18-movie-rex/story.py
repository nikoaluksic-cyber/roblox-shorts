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

T_FOR, T_PUPPYQ, T_PUPPY, T_HUGE, T_PIZZA_AD, T_PIZZA, T_BUT, T_DINO, T_THEN, T_PLAY, T_BRO = w(10), w(11), w(17), w(18), w(20), w(23), w(24), w(31), w(33), w(39), w(40)
T_STOMP, T_A, T_IT, T_POPCORN, T_THEN2, T_SNACK, T_NAH, T_STOMPED, T_MALL, T_CHAT = w(44), w(45), w(53), w(57), w(58), w(62), w(63), w(67), w(76), w(77)
T_THEN3, T_GRABBED, T_REWIND, T_THE3, T_RIGHT, T_SCREEN2, T_RUBY2, T_BUT2, T_REW2, T_TOO = w(80), w(84), w(89), w(90), w(94), w(97), w(98), w(102), w(108), w(112)
T_NOW, T_OF, T_DINO2, T_HES = w(113), w(118), w(120), w(122)
SX, SZ = STREET
MX = SX + MALL_DX
LY = 0.1      # lot top
WY = 0.3      # sidewalk top

REMOTE_M = [[0, T_GRABBED]]
REMOTE_R = [[T_GRABBED, END]]
PIZZA_P = [[T_PIZZA, END]]
CAST = {
    "milo": dressed("Milo", "c", 0.75, top=hoodie((40, 160, 120), graphic=logo_star((255, 230, 80))), bottom=jeans((40, 50, 90)), shoes=sneakers((250, 250, 250), accent=(40, 160, 120)),
                    hair=cap_hat((230, 120, 40), logo=(255, 255, 255)), extras=[watch((30, 30, 30)), [P("Right Arm", "Block", [0.42, 0.95, 0.3], [0, -1.2, 0], (30, 30, 35), show=REMOTE_M),
                           P("Right Arm", "Block", [0.2, 0.2, 0.06], [0, -1.45, -0.17], (220, 40, 40), show=REMOTE_M)]]),
    "ruby": dressed("Ruby", "b", 0.7, top=tshirt((240, 120, 170), graphic=logo_heart((255, 255, 255))), bottom=shorts((60, 60, 120)), shoes=sneakers((250, 210, 60)),
                    hair=pigtails((30, 20, 15), tie=(250, 210, 60)), extras=[glasses((200, 40, 120), round_=True), [P("Right Arm", "Block", [0.42, 0.95, 0.3], [0, -1.2, 0], (30, 30, 35), show=REMOTE_R),
                           P("Right Arm", "Block", [0.2, 0.2, 0.06], [0, -1.45, -0.17], (220, 40, 40), show=REMOTE_R)]]),
    "lily": dressed("Lily", "a", 0.7, top=dress_top((150, 110, 230), belt=(255, 255, 255)), bottom=slacks((120, 80, 200)), shoes=sneakers((250, 250, 250)),
                    hair=long_hair((240, 200, 110), bang="straight"), extras=[bow((240, 90, 130))]),
    "dev": dressed("Dev", "d", 0.72, top=tshirt((250, 170, 40), graphic=logo_stripes((255, 255, 255))), bottom=shorts((50, 60, 70)), shoes=sneakers((40, 40, 40), accent=(250, 170, 40)),
                   hair=curly((30, 20, 15)), extras=[headphones((40, 40, 40), cups=(250, 170, 40)), [P("Right Arm", "Block", [2.0, 2.0, 0.35], [-0.9, -1.25, -0.55], (250, 250, 245), show=PIZZA_P),
                          P("Right Arm", "Block", [1.7, 1.7, 0.08], [-0.9, -1.25, -0.75], (250, 200, 80), show=PIZZA_P)]]),
    "guard": dressed("Officer Pat", "d", 1.0, top=buttoned((60, 80, 150), buttons=(230, 200, 80), collar=(50, 70, 130), pocket=True), bottom=slacks((40, 45, 70)), shoes=boots((30, 30, 30)),
                     hair=cap_hat((40, 50, 90), logo=(230, 200, 80)), extras=[badge(), mustache((40, 30, 25))]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


LILY = (-7.5, LY, -20.5)
DEV = (6.5, LY, -20.5)
MILO = (-8.0, LY, -14.0)
RUBY = (-11.8, LY, -15.0)
CLOSE = (-9.5, LY, -26.0)
GUARD = (SX + 10, WY, SZ + 9.5)
IN0, IN1 = (3.0, JUNGLE_Y, -41.0), (-9.5, JUNGLE_Y, -41.0)

TRACKS = {}
TRACKS["lily"] = [K(0, LILY, 180, "idle", "amazed", cut=True), K(T_FOR, LILY, 180, "shockedPose", "starstruck"), K(T_PUPPY, LILY, 160, "waveHigh", "love"),
                  K(T_HUGE, LILY, 175, "laugh", "laugh"), park(T_BUT),
                  K(T_HES, (-14.0, HOOD_Y - 0.35, -10.4), 0, "sit", "laugh", cut=True)]
TRACKS["dev"] = [K(0, DEV, 180, "idle", "happy", cut=True), K(T_PIZZA_AD, DEV, 185, "talk", "hungry"), K(T_PIZZA, DEV, 180, "holdTray", "starstruck"), park(T_BUT),
                 K(T_HES, (14.0, HOOD_Y - 0.36, -10.4), 0, "sit", "shocked", cut=True)]
TRACKS["milo"] = [park(0), K(T_THEN, (MILO[0], LY, -8.5), 0, "walk", "mischievous", cut=True), K(T_PLAY - 0.12, MILO, 0, "walk", "mischievous"),
                  K(T_PLAY - 0.1, MILO, 0, "raiseRight", "smirk"), K(T_BRO, MILO, 0, "raiseRight", "smug"),
                  K(T_STOMP, MILO, 0, "shockedPose", "shocked"), K(T_A, MILO, 10, "shockedPose", "scared"), park(T_IT),
                  K(T_THEN3, MILO, 140, "idle", "nervous", cut=True), K(T_GRABBED, MILO, 140, "shockedPose", "shocked"), K(T_REWIND, MILO, 20, "lookUp", "amazed"), park(T_THE3),
                  K(T_BUT2, CLOSE, 160, "idle", "nervous", cut=True), K(T_REW2, CLOSE, 160, "shockedPose", "scared"),
                  K(T_REW2 + 0.15, (CLOSE[0], 0.6, CLOSE[2] - 0.8), 170, "stumble", "scared"), K(T_TOO, (-7.0, 1.8, -37.0), 175, "stumble", "scared"),
                  K(T_NOW, IN0, 90, "walk", "scared", cut=True), K(D + 0.3, IN1, 90, "walk", "scared")]
TRACKS["ruby"] = [park(0), K(T_NAH, RUBY, 175, "shockedPose", "shocked", cut=True), park(T_STOMPED),
                  K(T_THEN3, RUBY, 220, "idle", "determined", cut=True), K(T_GRABBED, RUBY, 220, "raiseRight", "smirk"),
                  K(T_REWIND - 0.15, RUBY, -40, "raiseRight", "determined"), K(T_RUBY2, RUBY, 180, "raiseRight", "cool"), K(T_BUT2, RUBY, 180, "proud", "smug"), park(T_REW2),
                  K(T_HES, (-6.0, LY, -16.0), 170, "laugh", "laugh", cut=True)]
TRACKS["guard"] = [park(0), K(T_CHAT, GUARD, 180, "shockedPose", "scared", cut=True), park(T_THEN3)]

LIGHTS2 = dict(LIGHTS)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = [
    still(0.0, T_PUPPYQ, (0.0, 4.5, 0.0), (0.0, 6.5, -29.0), 64, push=1.5, kick=[T_FOR, 0.8], note="Hook: the movie screen; a puppy jumps out FOR REAL"),
    still(T_PUPPYQ, T_HUGE, (-5.8, 3.8, -10.5), (-6.1, 2.4, -21.5), 58, push=0.8, kick=[T_PUPPY, 1.0], note="Puppy movie? now you've got a PUPPY"),
    still(T_HUGE, T_PIZZA_AD, (-7.3, 3.5, -16.0), (-7.5, 3.0, -20.5), 48, push=0.5, note="Huge W (Lily)"),
    still(T_PIZZA_AD, T_BUT, (6.2, 3.8, -13.5), (6.5, 3.4, -24.0), 56, push=0.8, kick=[T_PIZZA, 1.0], note="Pizza commercial? Free PIZZA"),
    still(T_BUT, T_THEN, (RULE[0], 5.2, RULE[1] + 21.0), (RULE[0], 5.2, RULE[1]), 56, push=1.0, kick=[T_DINO, 0.9], note="rule: never watch the DINOSAUR movie"),
    still(T_THEN, T_PLAY - 0.1, (-6.5, 3.6, -21.0), (-8.0, 2.8, -10.0), 56, push=0.6, note="Milo snuck in"),
    still(T_PLAY - 0.1, T_BRO, (-9.5, 4.0, -7.5), (-3.0, 10.0, -30.0), 62, push=0.8, kick=[T_PLAY, 0.9], note="and hit PLAY: the jungle"),
    still(T_BRO, T_STOMP, (-7.7, 3.6, -20.5), (-8.0, 3.0, -14.0), 50, push=0.5, note="Bro was not thinking"),
    still(T_STOMP, T_A, (0.0, 6.0, -12.0), (0.0, 9.0, -46.0), 62, push=1.0, kick=[T_STOMP, 1.0], shake=0.04, note="STOMP (the T-rex in the movie)"),
    S2(T_A, T_IT, ((7.0, 4.0, -1.0), (0.0, 11.0, -30.0)), ((7.5, 4.6, 1.5), (0.0, 12.0, -24.0)), (62, 64), kick=[T_A + 0.9, 0.6], shake=0.02,
       note="a T-rex walked right out of the SCREEN"),
    still(T_IT, T_THEN2, (17.0, 10.0, 18.0), (17.0, 11.0, -18.0), 64, push=1.0, kick=[T_POPCORN, 1.0], note="it ate all the POPCORN"),
    still(T_THEN2, T_NAH, (36.0, 7.0, 8.0), (22.0, 7.0, -18.0), 60, push=1.0, kick=[T_SNACK, 1.0], shake=0.02, note="then it ate the SNACK BAR"),
    still(T_NAH, T_STOMPED, (-10.2, 3.4, -10.2), (-11.8, 3.0, -15.0), 48, push=0.5, note="Nah, this is crazy (Ruby)"),
    S2(T_STOMPED, T_MALL - 0.1, ((SX - 22, 5.0, SZ + 17), (SX - 30, 9.0, SZ)), ((SX - 18, 5.0, SZ + 17), (SX + 6, 9.0, SZ)), (62, 62), shake=0.02,
       note="it stomped down Main Street"),
    still(T_MALL - 0.1, T_CHAT, (MX - 4, 8.0, SZ + 26), (MX, 17.0, SZ - 22), 62, push=1.0, kick=[T_MALL, 1.0], shake=0.03, note="and sat on the MALL"),
    still(T_CHAT, T_THEN3, (GUARD[0] - 0.5, 4.2, SZ + 16.0), (GUARD[0] + 3.0, 8.5, SZ - 14.0), 60, push=0.5, note="Chat, we're cooked (guard)"),
    still(T_THEN3, T_REWIND - 0.1, (-9.8, 4.0, -5.0), (-9.9, 2.8, -14.5), 60, push=0.6, note="Ruby grabbed the remote"),
    still(T_REWIND - 0.1, T_THE3, (-18.0, 3.8, -6.0), (-6.0, 9.0, -30.0), 62, push=0.8, kick=[T_REWIND, 1.0], note="and hit REWIND"),
    S2(T_THE3, T_RIGHT, ((SX - 2, 26.0, SZ + 26), (SX + 4, 7.0, SZ)), ((SX - 8, 26.0, SZ + 26), (SX - 22, 7.0, SZ)), (62, 62), shake=0.02,
       note="the T-rex walked backwards"),
    still(T_RIGHT, T_RUBY2, (9.0, 7.0, 1.0), (0.0, 10.0, -32.0), 62, push=0.8, kick=[T_SCREEN2, 0.9], note="right into the SCREEN"),
    still(T_RUBY2, T_BUT2, (-10.0, 3.4, -10.2), (-11.8, 3.2, -15.0), 48, push=0.5, note="Ruby ate. No crumbs"),
    still(T_BUT2, T_REW2, (-7.6, 4.0, -17.5), (-9.5, 4.6, -28.0), 56, push=0.6, note="Milo was standing too close"),
    still(T_REW2, T_NOW, (-4.0, 4.5, -18.0), (-7.5, 3.5, -32.0), 58, push=1.0, kick=[T_TOO, 1.0], note="rewind sucked him in TOO"),
    still(T_NOW, T_OF, (0.0, 10.0, -2.0), (0.0, 10.0, -40.0), 60, push=1.2, note="now Milo's the main character (STARRING: MILO)"),
    still(T_OF, T_HES, (-4.0, 10.0, -20.0), (-4.0, 11.5, -44.0), 64, push=0.8, kick=[T_DINO2, 1.0], note="of a DINOSAUR movie"),
    S2(T_HES, D, ((-2.0, 7.0, 10.0), (-2.0, 9.0, -32.0)), ((-2.0, 9.0, 14.0), (-2.0, 9.0, -32.0)), (60, 62), note="He's cooked"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_FOR, T_PUPPY, T_PIZZA, T_PLAY, T_STOMP, T_POPCORN, T_SNACK, T_MALL, T_REWIND, T_SCREEN2, T_TOO]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)] + [T_TOO - 0.3],
    "pop": [T_FOR, T_PUPPY, T_PIZZA, T_PLAY],
    "hit": [T_STOMP, T_A + 0.3, T_A + 0.8, T_POPCORN, T_SCREEN2],
    "boom": [T_SNACK, T_MALL],
    "ding": [T_DINO],
    "rumble": [[T_STOMPED, T_MALL]],
    "slide": [[T_THE3, T_RIGHT + 0.6]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
