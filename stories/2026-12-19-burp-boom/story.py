import os, sys, math, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARKED = (-600, -600)

T_BURP0, T_EXPL, T_GRANDPA, T_GBURP, T_BOOM1, T_A, T_BBURP, T_BANK, T_MONEY, T_EVERY, T_LOWKEY, T_BUT, T_NEVER, T_GAS = \
    w(5), w(9), w(10), w(11), w(15), w(19), w(21), w(24), w(25), w(27), w(28), w(31), w(35), w(39)
T_THEN, T_AT, T_BRO, T_BURP, T_KABOOM, T_THE, T_GONE1, T_THE2, T_GONE2, T_HIS, T_ALSO, T_NO, T_AND, T_RIGHT, T_HOUSE = \
    w(41), w(46), w(50), w(53), w(54), w(55), w(58), w(59), w(62), w(63), w(65), w(67), w(69), w(76), w(81)
T_THEN2, T_SHE, T_DENTIST, T_BURP2, T_BOOM2, T_NO2, T_HUGE, T_THEN3, T_EXCUSE, T_WRONG, T_WHOLE, T_GONE3, T_ITS = \
    w(82), w(89), w(96), w(97), w(98), w(99), w(102), w(104), w(107), w(109), w(111), w(114), w(115)
FZ = BZ + 7.0
T_DENT_FIRE = T_BOOM2
T_BANK_FIRE = T_BANK + 0.12

CAN = [P("Right Arm", "Cylinder", [0.75, 0.48, 0.48], [0, -1.2, -0.05], (220, 40, 40), rot=[0, 0, 90], show=[[T_THEN, T_BRO]])]
CAST = {
    "chad": dressed("Chad", "c", 1.0, top=tshirt((250, 140, 40), graphic=logo_number((40, 40, 45))), bottom=shorts((60, 90, 160)), shoes=sneakers((250, 250, 250), accent=(250, 140, 40)),
                    hair=cap_hat((40, 40, 45), backwards=True), extras=[watch()]),
    "walt": dressed("Grandpa Walt", "a", 0.95, top=buttoned((120, 160, 110), buttons=(250, 250, 250), collar=(240, 240, 230)), bottom=slacks((150, 130, 100)),
                    shoes=dress_shoes((80, 50, 30)), hair=bald_ring((225, 225, 225)), extras=[glasses((60, 60, 65), round_=True), mustache((230, 230, 230))]),
    "mom": dressed("Mom", "b", 1.0, top=dress_top((240, 110, 160), belt=(250, 250, 250)), bottom=slacks((240, 110, 160)), shoes=dress_shoes((250, 250, 250)),
                   hair=long_hair((120, 70, 40), bang="straight"), extras=[necklace()]),
    "baby": dressed("Baby", "a", 0.45, top=tshirt((140, 200, 250), graphic=logo_heart((250, 250, 250))), bottom=shorts((250, 250, 250)), shoes=sneakers((140, 200, 250)),
                    hair=buzz((230, 190, 110)), extras=[bow((140, 200, 250))]),
    "dex": dressed("Dex", "d", 0.75, top=hoodie((230, 60, 60), graphic=logo_star((255, 220, 60))), bottom=jeans((40, 50, 80)), shoes=sneakers((30, 30, 35), accent=(230, 60, 60)),
                   hair=hair_spiky((40, 25, 15)), extras=[CAN]),
    "zara": dressed("Zara", "c", 0.65, top=jacket((120, 80, 200), inner=(250, 250, 250)), bottom=track_pants((40, 40, 50), stripe=(250, 200, 60)),
                    shoes=sneakers((250, 200, 60)), hair=afro((30, 20, 15)), extras=[bow((250, 200, 60)), backpack((60, 200, 170))]),
    "drmolar": dressed("Dr. Molar", "a", 1.0, top=jacket((250, 250, 250), inner=(110, 210, 190)), bottom=slacks((110, 210, 190)), shoes=dress_shoes((250, 250, 250)),
                       hair=buzz((90, 60, 40)), extras=[glasses((40, 40, 45)), badge((110, 210, 190))]),
    "rose": dressed("Grandma Rose", "b", 0.95, top=longsleeve((150, 120, 220), cuffs=(250, 250, 250)), bottom=slacks((90, 80, 130)), shoes=dress_shoes((120, 60, 80)),
                    hair=bun((235, 235, 240)), extras=[glasses((200, 60, 120), round_=True), necklace((250, 250, 250))]),
}


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


CHAD = (PIZZA_X + 3.0, WY, -9.5)
WALT = (DINER_X + 3.0, WY, -9.5)
MOM = (BANK_X + 3.2, WY, -9.5)
BABY = (BANK_X - 1.0, WY, -9.5)
DEX_G = (GAS_X, 0.13, PUMP_Z)
DEX_H = (HOUSE_X, WY, -9.5)
ZARA_H = (HOUSE_X + 4.2, WY, -9.5)
DEX_D = (DENT_X - 2.2, WY, -9.5)
ZARA_D = (DENT_X + 2.0, WY, -9.5)
ROSE = (DENT_X - 10.0, WY, -9.0)
DOC0 = (DENT_X + 0.5, 0.45, FZ + 0.6)

TRACKS = {}
TRACKS["chad"] = [K(0, CHAD, 195, "idle", "smug", cut=True), K(T_BURP0 - 0.1, CHAD, 195, "burp", "burp"), K(T_EXPL - 0.15, CHAD, 195, "idle", "neutral"),
                  K(T_EXPL + 0.05, CHAD, 195, "shockedPose", "shocked"), park(T_GRANDPA)]
TRACKS["walt"] = [park(0), K(T_GRANDPA, WALT, 195, "idle", "smile", cut=True), K(T_GBURP, WALT, 195, "burp", "burp"), K(T_BOOM1 - 0.1, WALT, 195, "idle", "cool"),
                  K(T_BOOM1 + 0.3, WALT, 195, "handsHips", "smug"), park(T_A)]
TRACKS["mom"] = [park(0), K(T_A, MOM, 200, "idle", "happy", cut=True), K(T_BANK_FIRE + 0.05, MOM, 200, "shockedPose", "shocked"),
                 K(T_EVERY, MOM, 200, "shockedPose", "starstruck"), park(T_BUT)]
TRACKS["baby"] = [park(0), K(T_A, BABY, 175, "idle", "cheeky", cut=True), K(T_BBURP, BABY, 175, "burp", "burp"), K(T_BANK_FIRE + 0.1, BABY, 175, "laugh", "laugh"),
                  K(T_LOWKEY, BABY, 175, "dance", "cool"), park(T_BUT)]
TRACKS["dex"] = [park(0), K(T_THEN, DEX_G, 180, "chug", "determined", cut=True), K(T_BRO, DEX_G, 180, "holdBelly", "puffed"),
                 K(T_BURP - 0.08, DEX_G, 180, "burp", "burp"), K(T_KABOOM + 0.05, DEX_G, 180, "shockedPose", "nobrows"),
                 K(T_HIS, DEX_G, 180, "idle", "nobrows"), K(T_NO, DEX_G, 180, "shockedPose", "nobrows"),
                 K(T_AND, DEX_H, 180, "holdBelly", "puffed", cut=True), K(T_SHE, DEX_H, 180, "holdBelly", "puffed"),
                 K(T_SHE + 0.12, (DEX_D[0] - 9.0, WY, -9.5), -90, "walk", "puffed", cut=True), K(T_DENTIST - 0.05, DEX_D, -90, "walk", "puffed"),
                 K(T_DENTIST, DEX_D, 180, "holdBelly", "puffed"), K(T_BURP2 - 0.08, DEX_D, 180, "burp", "burp"), K(T_BOOM2 + 0.1, DEX_D, 180, "shockedPose", "nobrows"),
                 K(T_HUGE, DEX_D, 180, "dance", "nobrows"), K(T_THEN3, DEX_D, 200, "idle", "nobrows"), K(T_WRONG + 0.05, DEX_D, 200, "shockedPose", "disgusted"),
                 K(T_GONE3, DEX_D, 180, "idle", "dizzy", cut=True)]
TRACKS["zara"] = [park(0), K(T_THEN2, ZARA_H, 150, "talk", "determined", cut=True), K(T_SHE - 0.05, ZARA_H, 150, "talk", "mischievous"),
                  K(T_SHE + 0.12, (ZARA_D[0] - 9.0, WY, -9.5), -90, "walk", "determined", cut=True), K(T_DENTIST - 0.05, ZARA_D, -90, "walk", "determined"),
                  K(T_DENTIST, ZARA_D, 160, "pointLeft", "evil"), K(T_BOOM2 + 0.1, ZARA_D, 160, "laugh", "laugh"), K(T_HUGE, ZARA_D, 170, "proud", "proud"),
                  K(T_THEN3, ZARA_D, 170, "idle", "happy"), K(T_WRONG + 0.05, ZARA_D, 170, "shockedPose", "disgusted"),
                  K(T_GONE3, ZARA_D, 180, "idle", "dead", cut=True)]
TRACKS["drmolar"] = [park(0), K(T_BOOM2, DOC0, 180, "shockedPose", "scared", cut=True), K(T_BOOM2 + 0.95, (DENT_X + 9.0, 46.0, FZ - 3.0), 180, "shockedPose", "scared"),
                     park(T_BOOM2 + 1.0)]
TRACKS["rose"] = [park(0), K(T_THEN3, ROSE, 150, "idle", "smile", cut=True), K(T_EXCUSE, ROSE, 150, "idle", "blush"), K(T_WRONG, ROSE, 150, "idle", "whistle"),
                  K(T_GONE3, ROSE, 165, "idle", "whistle", cut=True)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["boom"] = dict(LIGHTS["golden"], skyTop=[90, 60, 60], skyBottom=[255, 130, 60], fog=[200, 120, 80], fogStart=150, fogEnd=900, ambient=[170, 140, 130], sunPower=2.2)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


def face(p, sc, dist=5.0, dx=0.0, fov=50, h=None):
    """a close shot of someone standing at p facing +Z"""
    y = p[1] + (h if h is not None else 4.0 * sc)
    return (p[0] + dx, y + 0.2, p[2] + dist + 1.2 * sc), (p[0], y - 0.15, p[2])


SHOTS = []
def add(t0, t1, pos, look, fov, **kw):
    SHOTS.append(still(t0, t1, pos, look, fov, **kw))


add(0.0, T_EXPL, *face(CHAD, 1.0, 7.5, -1.2), 54, push=1.4, kick=[T_BURP0, 0.6], note="Hook: if you burp (Chad burps at the pizza place)")
add(T_EXPL, T_GRANDPA, (CHAD[0] - 1.0, 5.0, 14.0), (PIZZA_X, 6.0, FZ + 1.0), 62, push=1.0, kick=[T_EXPL, 1.0], shake=0.05, note="the closest building EXPLODES")
add(T_GRANDPA, T_BOOM1, *face(WALT, 0.95, 7.0, -1.0), 54, push=0.8, kick=[T_GBURP, 0.7], note="Grandpa burped at the diner")
add(T_BOOM1, T_A, (WALT[0] - 1.0, 5.0, 14.0), (DINER_X, 6.0, FZ + 1.0), 62, push=1.0, kick=[T_BOOM1, 1.0], shake=0.05, note="BOOM. No more diner")
add(T_A, T_MONEY, (BANK_X - 0.4, 2.2, -3.0), (BANK_X - 0.7, 3.0, -14.0), 58, push=0.8, kick=[T_BANK_FIRE, 0.9], note="a baby burped at the bank")
add(T_MONEY, T_LOWKEY, (BANK_X + 1.0, 5.0, 12.0), (BANK_X, 7.0, -10.0), 62, push=1.0, kick=[T_EVERY, 0.9], note="money raining EVERYWHERE")
add(T_LOWKEY, T_BUT, (BABY[0] + 0.3, 2.4, BABY[2] + 3.6), (BABY[0], 1.9, BABY[2]), 52, push=0.4, note="lowkey goated baby")
add(T_BUT, T_NEVER, (GAS_X - 3.0, 6.0, 16.0), (GAS_X, 5.0, -14.0), 62, push=1.0, note="one rule (the gas station)")
add(T_NEVER, T_THEN, (GAS_X - 9.5, 4.9, -3.0), (GAS_X - 10.6, 4.8, -10.6), 56, push=1.2, kick=[T_GAS, 0.9], note="never burp at the GAS station (NO BURPING sign)")
add(T_THEN, T_AT, (GAS_X + 1.2, 3.0, -6.4), (GAS_X + 0.4, 2.6, PUMP_Z), 54, push=0.5, note="Dex chugged twelve sodas (can pile)")
add(T_AT, T_BRO, (GAS_X - 5.0, 5.0, 9.0), (GAS_X, 4.0, PUMP_Z), 60, push=0.8, note="at the gas station")
add(T_BRO, T_BURP, (GAS_X + 0.5, 3.3, -8.6), (GAS_X, 3.0, PUMP_Z), 50, push=0.4, note="bro was cooked (puffed cheeks)")
add(T_BURP, T_KABOOM, (GAS_X + 0.2, 3.3, -8.9), (GAS_X, 3.1, PUMP_Z), 48, push=0.7, kick=[T_BURP, 1.0], shake=0.02, note="BURP")
add(T_KABOOM, T_THE, (GAS_X - 2.0, 9.0, 13.0), (GAS_X, 8.0, -16.0), 66, push=1.5, kick=[T_KABOOM, 1.0], shake=0.07, note="KABOOM")
add(T_THE, T_THE2, (GAS_X + 3.0, 5.0, 4.0), (GAS_X, 3.0, -16.0), 60, push=0.8, kick=[T_GONE1, 0.9], note="the gas station? GONE (rubble, Dex)")
add(T_THE2, T_HIS, (WASH_X - 2.0, 5.0, 8.0), (WASH_X, 3.0, -18.0), 60, push=0.8, kick=[T_GONE2, 0.9], note="the car wash? GONE")
add(T_HIS, T_AND, *face(DEX_G, 0.75, 4.2, 0.3), 46, push=0.5, kick=[T_ALSO, 0.6], note="his eyebrows? also gone. No cap")
add(T_AND, T_RIGHT, *face(DEX_H, 0.75, 4.6, -0.4), 48, push=0.4, note="one more burp loading")
add(T_RIGHT, T_THEN2, (HOUSE_X - 1.0, 4.0, 9.0), (HOUSE_X, 5.0, -14.0), 60, push=1.0, kick=[T_HOUSE, 1.0], note="right next to his own HOUSE")
add(T_THEN2, T_SHE, (HOUSE_X + 2.0, 3.2, 3.2), (HOUSE_X + 2.0, 2.6, -9.5), 56, push=0.5, note="his sister Zara had a plan")
SHOTS.append(S2(T_SHE, T_DENTIST, ((DENT_X - 8.0, 3.6, 4.5), (DENT_X - 10.0, 2.6, -9.5)), ((DENT_X - 3.0, 3.6, 4.5), (DENT_X - 1.0, 2.6, -9.5)), (56, 56),
                ease="linear", note="she dragged him next door"))
add(T_DENTIST, T_BOOM2, (DENT_X - 1.0, 4.2, 6.5), (DENT_X, 4.6, -14.0), 58, push=1.0, kick=[T_DENTIST, 0.8], note="to the DENTIST; BURP")
add(T_BOOM2, T_HUGE, (DENT_X + 1.0, 8.0, 14.5), (DENT_X + 2.0, 10.0, -14.0), 64, push=1.0, kick=[T_BOOM2, 1.0], shake=0.06, note="BOOM. No more checkups (Dr. Molar flies)")
add(T_HUGE, T_THEN3, (DENT_X, 3.4, 4.0), (DENT_X, 2.8, -9.5), 56, push=0.5, note="Huge W")
add(T_THEN3, T_WRONG, *face(ROSE, 0.95, 5.5, -0.6), 50, push=0.4, note="Grandma: excuse me")
add(T_WRONG, T_WHOLE, (ROSE[0] + 1.6, 4.2, 10.5), (ROSE[0] + 1.6, 3.0, -9.5), 62, push=0.5, kick=[T_WRONG, 0.6], note="wrong end (green cloud)")
add(T_WHOLE, T_GONE3, (ROSE[0], 30.0, 70.0), (ROSE[0] - 20.0, 6.0, -20.0), 66, push=2.0, kick=[T_WHOLE, 1.0], shake=0.08, light="boom", note="the whole town? (mega blast)")
SHOTS.append(S2(T_GONE3, D, ((ROSE[0] + 6.0, 9.0, 18.0), (ROSE[0] + 4.0, 10.0, -40.0)), ((ROSE[0] + 6.0, 8.0, 14.0), (ROSE[0] + 4.0, 12.0, -40.0)), (66, 62),
                kick=[T_GONE3, 1.0], shake=0.01, light="boom", note="GONE. It's over (flattened town, mushroom cloud)"))

cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_EXPL, T_BOOM1, T_BANK_FIRE, T_KABOOM, T_BOOM2, T_WHOLE, T_BURP, T_BURP2]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "boom": [T_EXPL, T_BOOM1, T_BANK_FIRE, T_KABOOM, T_BOOM2, T_WHOLE],
    "pop": [T_WRONG, T_GONE1, T_GONE2],
    "hit": [T_BOOM2 + 0.5],
    "ding": [T_HUGE, T_MONEY],
    "rumble": [[T_KABOOM, T_KABOOM + 1.4], [T_WHOLE, D]],
    "rise": [[T_BOOM2, T_BOOM2 + 0.9]],
}
qa = []
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
