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

T_LETTER, T_ANY, T_DEAR, T_DING, T_GRANDMA, T_LLAMA, T_LOWKEY, T_BUT, T_EVERY, T_THEN, T_I, T_EVERY2, T_BRO = w(11), w(12), w(13), w(17), w(19), w(23), w(24), w(26), w(34), w(35), w(40), w(42), w(43)
T_A, T_COUCH, T_A2, T_CAR, T_A3, T_SHARK, T_AN, T_PLANE, T_LANDED, T_THEN2, T_HOUSE, T_NAH, T_HIS, T_MOUNTAIN = w(47), w(48), w(49), w(50), w(51), w(52), w(53), w(54), w(55), w(59), w(66), w(67), w(71), w(75)
T_THEN3, T_SHE, T_MOON, T_WHOOSH, T_EVERY3, T_HUGE, T_THEN4, T_FROM, T_ALIENS, T_IT, T_RETURN, T_SENDER, T_MASSIVE = w(76), w(83), w(91), w(92), w(93), w(97), w(99), w(109), w(111), w(112), w(114), w(116), w(117)
YX, YZ = YARD
SPX, SPY, SPZ = SPACE


def paper(show, big=False):
    s = 1.3 if big else 1.0
    return [P("Right Arm", "Block", [1.5 * s, 0.06, 1.1 * s], [0, -1.15, -0.75], (250, 248, 240), show=show),
            P("Right Arm", "Block", [1.1 * s, 0.03, 0.1], [0, -1.19, -0.85], (90, 110, 160), show=show),
            P("Right Arm", "Block", [0.9 * s, 0.03, 0.1], [0, -1.19, -0.6], (90, 110, 160), show=show)]


MAILBAG = [P("Torso", "Block", [1.2, 1.0, 0.5], [0.6, -0.6, 0.75], (150, 100, 60)), P("Torso", "Block", [1.25, 0.3, 0.52], [0.6, -0.15, 0.75], (120, 80, 45))]
PIZZA_M = [[T_DING, T_GRANDMA]]
PIZZA = [P("Right Arm", "Block", [2.0, 2.0, 0.35], [-0.9, -1.25, -0.6], (250, 250, 245), show=PIZZA_M),
         P("Right Arm", "Block", [1.6, 1.6, 0.06], [-0.9, -1.25, -0.8], (210, 60, 50), show=PIZZA_M)]
CAST = {
    "mail": dressed("Mailman Joe", "d", 1.0, top=buttoned((90, 130, 200), buttons=(250, 250, 250), collar=(60, 90, 150), pocket=True), bottom=shorts((40, 60, 110)), shoes=boots((40, 40, 45)),
                    hair=cap_hat((40, 60, 110), logo=(250, 250, 250)), extras=[beard((40, 30, 25)), MAILBAG, paper([[0, T_DEAR]], big=True), PIZZA]),
    "jay": dressed("Jay", "a", 0.72, top=hoodie((250, 150, 40), graphic=logo_number((255, 255, 255), (250, 150, 40))), bottom=shorts((40, 50, 80)), shoes=sneakers((250, 250, 250)),
                   hair=hair_spiky((40, 30, 20)), extras=[paper([[T_DEAR, T_DING]])]),
    "grandma": dressed("Grandma Rose", "b", 0.95, top=longsleeve((240, 140, 170), cuffs=(250, 250, 250)), bottom=slacks((120, 70, 100)), shoes=dress_shoes((90, 50, 60)),
                       hair=curly((230, 230, 235)), extras=[sunglasses(), necklace((250, 250, 250))]),
    "benny": dressed("Benny", "c", 0.75, top=tshirt((60, 120, 220), graphic=logo_star((255, 230, 80))), bottom=jeans((40, 45, 70)), shoes=sneakers((230, 60, 60), accent=(250, 250, 250)),
                     hair=beanie((230, 60, 60), pom=(250, 250, 250)), extras=[backpack((250, 200, 60)), paper([[T_THEN, T_BRO]])]),
    "nia": dressed("Nia", "d", 0.65, top=overalls((250, 200, 60), (250, 250, 250)), bottom=shorts((250, 200, 60)), shoes=sneakers((150, 90, 220)),
                   hair=pigtails((25, 20, 20), tie=(150, 90, 220)), extras=[glasses((150, 90, 220), round_=True), paper([[T_SHE, T_WHOOSH]])]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


MAIL0 = (-31.0, WY, -8.5)
JAY = (JAY_X, WY, -8.5)
MAIL1 = (JAY_X + 4.2, WY, -8.5)
GRAN = (GRAN_X - 1.5, WY, -8.5)
BEN = (6.0, 0.0, -22.0)
NIA = (1.5, 0.0, -22.0)
BEN2, NIA2 = (13.8, 0.0, -11.5), (7.0, 0.0, -11.5)
MAIL2 = (36.0, WY, -8.5)

TRACKS = {}
TRACKS["mail"] = [K(0, MAIL0, 180, "holdPaper", "proud", cut=True), K(T_ANY, MAIL0, 180, "holdPaper", "wink"),
                  K(T_DING, MAIL1, 145, "holdTray", "happy", cut=True), park(T_GRANDMA),
                  K(T_NAH, MAIL2, 195, "shockedPose", "shocked", cut=True), park(T_HIS)]
TRACKS["jay"] = [park(0), K(T_DEAR, JAY, 180, "holdPaper", "happy", cut=True), K(T_DING, JAY, 215, "shockedPose", "starstruck"), park(T_GRANDMA)]
TRACKS["grandma"] = [park(0), K(T_GRANDMA, GRAN, 165, "idle", "happy", cut=True), K(T_LLAMA, GRAN, 150, "shockedPose", "love"), K(T_LOWKEY, GRAN, 170, "proud", "cool"), park(T_BUT)]
TRACKS["benny"] = [park(0), K(T_THEN, BEN, 180, "holdPaper", "mischievous", cut=True), K(T_I, BEN, 180, "holdPaper", "evil"), K(T_BRO, BEN, 180, "handsHips", "smug"),
                   K(T_COUCH, BEN, 160, "shockedPose", "shocked"), K(T_PLANE, BEN, 160, "lookUp", "amazed"), K(T_HOUSE, BEN, 165, "shockedPose", "scared"),
                   K(T_HIS, BEN, 165, "idle", "dizzy"), K(T_THEN3, BEN, 145, "idle", "worried"), K(T_WHOOSH, BEN, 160, "lookUp", "amazed"),
                   K(T_HUGE, BEN, 165, "waveHigh", "happy"),
                   K(T_THEN4, BEN2, 165, "idle", "sleepy", cut=True), K(T_FROM, BEN2, 150, "shockedPose", "confused"), K(T_RETURN, BEN2, 160, "lookUp", "scared"),
                   K(T_MASSIVE, BEN2, 170, "shockedPose", "sobbing")]
TRACKS["nia"] = [park(0), K(T_THEN3, NIA, 215, "idle", "nerd", cut=True), K(T_SHE, NIA, 190, "holdPaper", "mischievous"), K(T_WHOOSH, NIA, 190, "lookUp", "amazed"),
                 K(T_HUGE, NIA, 200, "laugh", "laugh"),
                 K(T_THEN4, NIA2, 190, "idle", "tired", cut=True), K(T_FROM, NIA2, 200, "shockedPose", "shocked"), K(T_MASSIVE, NIA2, 200, "idle", "awkward")]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["space"] = dict(LIGHTS["dawn"], skyTop=[6, 8, 22], skyBottom=[18, 20, 45], fog=[10, 12, 30], fogStart=900, fogEnd=4000, ambient=[175, 175, 190], sunPower=2.2,
                        tint=[255, 255, 255], bright=0.0, stars=True)
LIGHTS2["morning"] = dict(LIGHTS["golden"], ambient=[165, 150, 145], sunPower=2.5)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = [
    still(0.0, T_DEAR, (MAIL0[0] + 0.6, 4.2, 0.0), (MAIL0[0], 3.6, -8.5), 56, push=0.8, kick=[T_LETTER, 0.9], note="Hook: the mailman delivers whatever you write in a LETTER"),
    still(T_DEAR, T_DING, (JAY[0] + 0.3, 4.4, 4.0), (JAY[0], 4.2, -8.5), 58, push=0.6, note="Dear mailman, one pizza (Jay)"),
    still(T_DING, T_GRANDMA, (JAY[0] + 2.1, 4.2, 3.0), (JAY[0] + 2.1, 2.8, -8.5), 60, push=0.8, kick=[T_DING, 0.9], note="DING DONG. Pizza."),
    still(T_GRANDMA, T_LOWKEY, (GRAN_X + 2.2, 4.4, 4.5), (GRAN_X + 2.2, 3.4, -8.5), 62, push=0.8, kick=[T_LLAMA, 1.0], note="Grandma: a pet LLAMA"),
    still(T_LOWKEY, T_BUT, (GRAN[0] + 0.4, 4.0, -3.4), (GRAN[0], 3.9, -8.5), 50, push=0.5, note="Lowkey goated"),
    still(T_BUT, T_THEN, (RULE[0], 5.2, RULE[1] - 18.0), (RULE[0], 5.2, RULE[1]), 56, push=1.0, kick=[T_EVERY, 0.9], note="rule: never write EVERYTHING"),
    still(T_THEN, T_I, (BEN[0] + 0.3, 3.6, BEN[2] + 6.0), (BEN[0], 3.0, BEN[2]), 54, push=0.6, note="Benny wrote one letter"),
    still(T_I, T_BRO, (BEN[0] + 0.4, 4.6, BEN[2] + 13.0), (BEN[0] + 0.2, 4.2, BEN[2]), 58, push=0.8, kick=[T_EVERY2, 1.0], note="I want EVERYTHING"),
    still(T_BRO, T_A, (BEN[0] + 0.2, 3.5, BEN[2] + 4.2), (BEN[0], 3.1, BEN[2]), 50, push=0.5, note="Bro really said that"),
    still(T_A, T_A2, (YX - 7.0, 5.0, YZ + 17.0), (YX - 9.0, 1.6, YZ + 3.0), 56, push=0.8, kick=[T_COUCH, 0.8], note="a couch"),
    still(T_A2, T_A3, (YX + 9.5, 4.8, YZ + 13.5), (YX + 9.0, 1.8, YZ + 4.0), 56, push=0.8, kick=[T_CAR, 0.9], note="a CAR"),
    still(T_A3, T_AN, (YX - 1.0, 4.0, YZ + 20.0), (YX - 0.8, 0.6, YZ + 7.5), 60, push=0.8, kick=[T_SHARK, 1.0], note="a SHARK"),
    still(T_AN, T_THEN2, (YX, 9.0, YZ + 26.0), (YX, 15.0, BENNY_HOUSE[1]), 62, push=1.0, kick=[T_PLANE, 1.0], note="an AIRPLANE landed on his roof"),
    still(T_THEN2, T_NAH, (YX, 6.5, YZ + 34.0), (YX, 6.0, YZ - 4.0), 64, push=1.0, kick=[T_HOUSE, 1.0], shake=0.03, note="the mail truck dropped a whole HOUSE"),
    still(T_NAH, T_HIS, (MAIL2[0] - 0.6, 4.0, -2.6), (MAIL2[0], 3.4, -8.5), 50, push=0.5, note="Nah, this is crazy (mailman)"),
    still(T_HIS, T_THEN3, (YX, 15.0, YZ + 36.0), (YX, 10.0, YZ - 2.0), 64, push=1.2, kick=[T_MOUNTAIN, 1.0], shake=0.02, note="his yard was a MOUNTAIN"),
    still(T_THEN3, T_SHE, (3.75, 3.6, -9.0), (3.75, 2.8, -22.0), 58, push=0.6, note="his sister Nia had an idea"),
    still(T_SHE, T_WHOOSH, (NIA[0] + 0.4, 4.4, NIA[2] + 11.0), (NIA[0] + 0.2, 4.0, NIA[2]), 58, push=0.8, kick=[T_MOON, 1.0], note="send all of it to the MOON"),
    still(T_WHOOSH, T_EVERY3, (YX, 6.0, YZ + 36.0), (YX, 14.0, YZ), 66, push=1.0, kick=[T_WHOOSH, 0.8], shake=0.03, note="WHOOSH"),
    S2(T_EVERY3, T_HUGE, ((SPX, SPY + 2, SPZ + 14), (SPX + 6, SPY + 2, SPZ - 150)), ((SPX, SPY + 2, SPZ + 6), (SPX + 6, SPY + 2, SPZ - 150)), (60, 56), light="space",
       note="everything flew to space"),
    still(T_HUGE, T_THEN4, (3.75, 3.8, -9.0), (3.75, 2.8, -22.0), 60, push=0.6, note="Huge W (clean yard)"),
    S2(T_THEN4, T_FROM, ((10.0, 3.0, 2.0), (10.0, 30.0, -14.0)), ((10.0, 3.0, 2.0), (10.0, 4.0, -12.0)), (64, 60), light="morning", note="next morning a letter fell from the sky (UFO)"),
    still(T_FROM, T_IT, (10.0, 2.6, 0.5), (10.0, 2.0, -8.0), 54, push=0.6, kick=[T_ALIENS, 0.9], light="morning", note="from the ALIENS"),
    still(T_IT, T_SENDER, (10.0, 3.0, 1.5), (10.0, 2.4, -8.0), 56, push=0.8, kick=[T_RETURN, 1.0], light="morning", note="RETURN to sender"),
    S2(T_SENDER, D, ((14.5, 4.6, 2.0), (15.5, 7.0, -16.0)), ((14.5, 4.2, 0.5), (15.0, 5.5, -16.0)), (62, 60), shake=0.03, kick=[T_MASSIVE, 1.0], light="morning",
       note="it all falls back: Massive L"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_LETTER, T_DING, T_LLAMA, T_COUCH, T_CAR, T_SHARK, T_LANDED, T_HOUSE, T_MOUNTAIN, T_WHOOSH, T_MASSIVE]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)] + [T_WHOOSH],
    "pop": [T_LETTER, T_LLAMA, T_EVERY2, T_MOON],
    "hit": [T_COUCH, T_CAR, T_SHARK, T_LANDED],
    "boom": [T_HOUSE, T_MOUNTAIN, T_MASSIVE],
    "ding": [T_DING, T_DING + 0.28, T_RETURN],
    "rise": [[T_WHOOSH, T_HUGE]],
    "plane": [[T_AN - 0.2, T_LANDED]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
