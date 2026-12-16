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

T_GET, T_MARCUS, T_COUGH, T_DING, T_THE1, T_DOOR, T_SO, T_EVER = w(11), w(13), w(16), w(18), w(20), w(25), w(26), w(29)
T_THEN, T_SAID, T_FLU, T_AND, T_WENT, T_WPARK, T_AUD, T_THE4, T_STOOD = w(30), w(32), w(36), w(37), w(38), w(41), w(42), w(44), w(46)
T_STOMP, T_STOMP2, T_IT, T_HWY, T_IT2, T_RED, T_RESP, T_THEN2, T_SLIDE, T_SPLASH = w(48), w(49), w(50), w(53), w(54), w(58), w(60), w(61), w(67), w(68)
T_THE5, T_RECESS, T_JADEN3, T_THE6, T_FASTER, T_BRO, T_COOKED, T_SO3 = w(69), w(73), w(74), w(76), w(79), w(80), w(82), w(83)
T_HE, T_AND4, T_DESK, T_THE7, T_PLUS, T_AURA, T_BUT, T_AND5, T_BEACH = w(91), w(94), w(98), w(99), w(106), w(109), w(110), w(115), w(122)
T_SIT = 21.6

CX_, CZ_ = CLASS
MRX, MRZ = MROOM
MHX, MHZ = MHOUSE
JRX, JRZ = JROOM
WX, WZ = WP
HX, HZ = HWY
BX, BZ = BEACH

SHADES = [dict(p, show=[[T_AND, END]]) for p in sunglasses((20, 20, 25))]
THERMO = [P("Right Arm", "Cylinder", [0.9, 0.14, 0.14], [0, -1.35, 0], (250, 250, 250), rot=[0, 0, 90], show=[[T_THEN, T_AND]]),
          P("Right Arm", "Ball", [0.22, 0.22, 0.22], [0, -1.85, 0], (230, 40, 40), show=[[T_THEN, T_AND]])]
CAST = {
    "jaden": dressed("Jaden", "a", 0.75, top=tshirt((30, 190, 170), graphic=logo_circle((250, 250, 250))), bottom=shorts((250, 140, 40)), shoes=sneakers((250, 250, 250), accent=(30, 190, 170)),
                     hair=hair_spiky((30, 25, 20)), extras=[SHADES, THERMO]),
    "marcus": dressed("Marcus", "d", 0.75, top=longsleeve((120, 170, 230), graphic=logo_stripes((250, 250, 250))), bottom=track_pants((120, 170, 230)), shoes=sneakers((150, 150, 160)),
                      hair=curly((35, 25, 20))),
    "teacher": dressed("Ms. Grant", "b", 1.0, top=buttoned((250, 245, 235), tie=None), bottom=slacks((60, 60, 80)), shoes=dress_shoes((90, 40, 40)),
                       hair=bun((120, 70, 40)), extras=[glasses((40, 40, 40)), necklace()]),
    "lifeguard": dressed("Lifeguard", "c", 1.0, top=tshirt((220, 40, 40), graphic=logo_circle((250, 250, 250))), bottom=shorts((220, 40, 40)), shoes=sneakers((250, 250, 250)),
                         hair=cap_hat((250, 250, 250)), extras=[sunglasses(), necklace((250, 250, 250))]),
    "w0": dressed("Pia", "c", 0.75, top=tshirt((250, 90, 160), graphic=logo_heart((250, 250, 250))), bottom=shorts((90, 60, 200)), shoes=sneakers((250, 250, 250)),
                  hair=ponytail((60, 35, 20), tie=(250, 220, 60))),
    "w1": dressed("Dev", "b", 0.75, top=tshirt((250, 220, 60), graphic=logo_star((250, 120, 40))), bottom=shorts((40, 140, 230)), shoes=sneakers((40, 40, 45)),
                  hair=buzz((30, 25, 20))),
}
KIDS = [("k0", "c", tshirt((240, 90, 90), graphic=logo_number((250, 250, 250), (240, 90, 90))), jeans((50, 70, 130)), pigtails((50, 30, 20), tie=(250, 250, 250))),
        ("k1", "a", hoodie((90, 160, 90)), jeans((60, 60, 70)), cap_hat((40, 80, 200))),
        ("k2", "d", longsleeve((200, 120, 230), graphic=logo_star((250, 250, 250))), slacks((70, 70, 90)), afro((25, 20, 15))),
        ("k3", "b", tshirt((250, 200, 60), graphic=logo_stripes((250, 250, 250))), shorts((60, 90, 160)), long_hair((200, 150, 60)))]
for nm, sk, top, bot, hair in KIDS:
    CAST[nm] = dressed(nm.upper(), sk, 0.75, top=top, bottom=bot, shoes=sneakers((250, 250, 250)), hair=hair)


def park(t):
    return K(t, PARKED, 0, "idle", "smile", cut=True)


def desk(nm):
    dx, dz = DESKS[nm]
    return (CX_ + dx, SEAT_TOP - 0.375, CZ_ + dz + 0.3)


COUCH = (MRX, 1.6 - 0.375, MRZ - 4.6)
MDOOR = (MHX, 0.0, -11.2)
JRP = (JRX + 1.2, 0.0, JRZ - 3.4)
DECKP = (WX + 4.0, 0.1, WZ + 27.0)
LOUNGE = (WX + 20.0, 1.2 - 0.375, WZ + 24.6)
PY = 0.16
TOWEL = (BX, 0.18 - 0.375, BZ + 0.9)

TRACKS = {}
TRACKS["marcus"] = [park(0), K(T_MARCUS, COUCH, 180, "laugh", "sick", cut=True), park(T_DING), K(T_THE1, MDOOR, 200, "lookUp", "scared", cut=True),
                    K(T_SO, desk("marcus"), 0, "sit", "nervous", cut=True), K(T_AND4, desk("marcus"), 345, "sit", "shocked"),
                    K(T_PLUS, desk("marcus"), 340, "sit", "starstruck"), park(T_BUT)]
TRACKS["jaden"] = [park(0), K(T_SO, desk("jaden"), 0, "sit", "bored", cut=True), K(T_THEN, JRP, 200, "raiseRight", "sick", cut=True), K(T_FLU + 0.1, JRP, 200, "raiseRight", "wink"),
                   K(T_AND, DECKP, 180, "waveHigh", "happy", cut=True), K(T_AUD, LOUNGE, 180, "sit", "cool", cut=True), park(T_THE4),
                   K(T_JADEN3, (PX, PY, -4.0), 180, "walk", "scared", cut=True), K(T_SO3, (PX, PY, 26.0), 180, "walk", "scared"),
                   K(T_SO3 + 0.01, (PX, PY, 26.0), 0, "idle", "determined", cut=True), K(T_HE, (PX, PY, 26.0), 0, "walk", "determined"),
                   K(T_HE + 0.8, (PX, PY, 23.0), 0, "walk", "determined"), K(T_HE + 0.81, (PX, PY, 23.0), 0, "idle", "determined"), park(T_AND4),
                   K(T_AND4, desk("jaden"), 0, "sit", "cool", cut=True), K(T_PLUS, desk("jaden"), 0, "sit", "proud"),
                   K(T_BUT, TOWEL, 180, "sit", "cool", cut=True), K(T_AND5 + 0.25, TOWEL, 180, "sit", "shocked")]
for i, (nm, *_r) in enumerate(KIDS):
    f0 = ["nervous", "scared", "worried", "nervous"][i]
    f1 = ["shocked", "gasp", "amazed", "confused"][i]
    f2 = ["starstruck", "love", "amazed", "starstruck"][i]
    TRACKS[nm] = [park(0), K(T_SO, desk(nm), 0, "sit", f0, cut=True), K(T_AND4, desk(nm), [20, 0, 340, 15][i], "sit", f1),
                  K(T_PLUS, desk(nm), [25, 10, 345, 20][i], "sit", f2), park(T_BUT)]
TRACKS["teacher"] = [park(0), K(T_SO, (CX_ + 10.5, 0, CZ_ - 2.5), 115, "handsHips", "suspicious", cut=True), K(T_AND4, (CX_ + 10.5, 0, CZ_ - 2.5), 115, "shockedPose", "shocked"),
                     K(T_PLUS, (CX_ + 10.5, 0, CZ_ - 2.5), 115, "idle", "amazed"), park(T_BUT)]
TRACKS["lifeguard"] = [park(0), K(T_AND, (WX + 10.0, 0.1, WZ + 22.0), 180, "handsHips", "cool", cut=True), K(T_SPLASH, (WX + 10.0, 0.1, WZ + 22.0), 165, "shockedPose", "shocked"),
                       K(T_THE5, (WX + 10.0, 0.1, WZ + 22.0), 170, "laugh", "laugh"), park(T_JADEN3)]
TRACKS["w0"] = [park(0), K(T_AND, (WX - 10.0, 0.1, WZ + 24.0), 160, "idle", "happy", cut=True), K(T_SPLASH, (WX - 10.0, 0.1, WZ + 24.0), 160, "shockedPose", "gasp"),
                K(T_THE5, (WX - 10.0, 0.1, WZ + 24.0), 150, "waveHigh", "laugh"), park(T_JADEN3)]
TRACKS["w1"] = [park(0), K(T_AND, (WX - 3.0, 0.1, WZ + 24.0), 200, "idle", "smile", cut=True), K(T_SPLASH, (WX - 3.0, 0.1, WZ + 24.0), 200, "shockedPose", "shocked"),
                K(T_THE5, (WX - 3.0, 0.1, WZ + 24.0), 210, "laugh", "happy"), park(T_JADEN3)]

LIGHTS2 = dict(LIGHTS)
LIGHTS2["indoor"] = dict(LIGHTS["day"], ambient=[180, 178, 182], sunPower=1.9, fogStart=250, fogEnd=900)


def S2(t0, t1, frm, to, fov, shake=0.006, kick=None, note="", light="day", ease="out"):
    return S(t0, t1, frm, to, fov, ease, shake, light=light, kick=kick, note=note)


def still(t0, t1, pos, look, fov, push=0.6, **kw):
    d = [look[i] - pos[i] for i in range(3)]
    n = math.sqrt(sum(v * v for v in d))
    to = tuple(pos[i] + d[i] / n * push for i in range(3))
    return S2(t0, t1, (pos, look), (to, look), (fov, fov - 2), **kw)


SHOTS = [
    still(0.0, T_MARCUS, (0.0, 4.0, 30.0), (0.0, 10.0, -6.0), 64, push=3.0, kick=[T_GET, 1.0], note="Hook: the school walks at you (angry eyes)"),
    still(T_MARCUS, T_DING, (MRX + 1.8, 4.2, MRZ + 7.4), (MRX + 1.8, 3.6, MRZ - 4.4), 56, light="indoor", note="Marcus fakes a cough on the couch"),
    still(T_DING, T_THE1, (MHX - 2.2, 6.0, 0.0), (MHX - 2.2, 6.6, -13.0), 56, push=1.0, kick=[T_DING, 0.7], note="Ding dong (his front door)"),
    still(T_THE1, T_DOOR - 0.12, (MHX + 2.2, 3.4, -4.6), (MHX, 3.2, -11.2), 58, push=0.8, note="Marcus at the door, looking up (scared)"),
    still(T_DOOR - 0.12, T_SO, (MHX + 3.5, 3.4, -12.0), (MHX, 12.5, -2.0), 74, push=0.8, kick=[T_DOOR, 1.0], shake=0.012, note="The school was at his DOOR (POV)"),
    still(T_SO, T_THEN, (CX_, 9.0, CZ_ - 9.4), (CX_, 3.6, CZ_ + 4.6), 72, push=1.0, kick=[T_EVER, 0.5], light="indoor", note="So nobody skips. Ever. (class)"),
    still(T_THEN, T_AND, (JRX - 1.4, 4.4, JRZ + 10.3), (JRX - 1.4, 4.2, JRZ - 3.4), 58, light="indoor", note="Jaden: I have the flu... (wink)"),
    still(T_AND, T_AUD, (WX + 4.5, 4.4, WZ + 37.0), (WX + 2.0, 4.0, WZ + 18.0), 62, push=1.2, kick=[T_WPARK, 1.0], note="...and went to the WATERPARK"),
    still(T_AUD, T_THE4, (WX + 19.0, 3.4, WZ + 32.0), (WX + 20.0, 2.0, WZ + 24.5), 54, push=0.8, kick=[T_AUD + 0.15, 0.5], note="The audacity (lounging)"),
    still(T_THE4, T_STOMP, (2.0, 3.5, 28.0), (0.0, 9.0, -8.0), 64, push=1.0, kick=[T_STOOD, 0.6], note="The school stood up"),
    still(T_STOMP, T_IT, (1.5, 2.5, 22.0), (0.0, 10.0, -4.0), 68, push=0.8, kick=[T_STOMP, 1.0], shake=0.02, note="STOMP STOMP"),
    S2(T_IT, T_IT2, ((HX + 26.0, 7.0, 30.0), (HX + 2.0, 7.0, -4.0)), ((HX + 26.0, 7.0, 32.0), (HX + 2.0, 7.0, 8.0)), (64, 62), ease="linear",
       kick=[T_HWY, 0.6], note="It crossed the highway (over the cars)"),
    still(T_IT2, T_THEN2, (HX + 26.0, 8.5, 62.0), (HX + 6.0, 9.0, 32.0), 60, push=1.0, kick=[T_RED, 0.7], shake=0.004, note="Stopped at a red light. Respectfully."),
    S2(T_THEN2, T_SPLASH, ((WX + 1.0, 5.0, WZ + 21.0), (WX, 15.0, WZ - 38.0)), ((WX + 1.0, 4.4, WZ + 21.0), (WX, 4.0, WZ - 10.0)), (64, 64), ease="linear",
       kick=[T_SLIDE, 1.0], note="Down the biggest WATERSLIDE"),
    still(T_SPLASH, T_THE5, (WX + 3.0, 9.0, WZ + 40.0), (WX, 5.0, WZ + 3.0), 66, push=1.0, kick=[T_SPLASH, 1.2], shake=0.035, note="SPLASH"),
    still(T_THE5, T_JADEN3, (WX - 4.0, 5.0, WZ + 36.0), (WX - 3.0, 4.0, WZ + 16.0), 62, push=1.0, kick=[T_RECESS, 0.7], note="The whole waterpark had recess"),
    S2(T_JADEN3, T_THE6, ((PX + 1.5, 3.6, 6.0), (PX, 3.0, -4.0)), ((PX + 1.5, 3.6, 14.0), (PX, 3.0, 4.0)), (60, 60), ease="linear", note="Jaden ran"),
    S2(T_THE6, T_BRO, ((PX + 22.0, 8.0, 26.0), (PX, 7.0, -8.0)), ((PX + 22.0, 8.0, 26.0), (PX, 7.0, 10.0)), (64, 62), ease="linear", kick=[T_FASTER, 0.6],
       shake=0.012, note="The school ran faster"),
    S2(T_BRO, T_SO3, ((PX + 1.2, 1.8, 22.0), (PX, 4.0, 14.0)), ((PX + 1.2, 1.8, 31.5), (PX, 4.0, 22.0)), (66, 66), ease="linear", kick=[T_COOKED, 1.0],
       shake=0.015, note="Bro was COOKED"),
    still(T_SO3, T_SIT, (PX + 1.5, 3.4, 22.6), (PX, 3.0, 26.0), 56, push=0.4, kick=[T_SO3 + 0.3, 0.5], note="Jaden turns around (determined)"),
    still(T_SIT, T_AND4, (PX + 18.0, 7.0, 36.0), (PX, 6.0, 20.0), 62, push=1.0, note="The school sits; he walks inside"),
    still(T_AND4, T_THE7, (CX_ + 2.3, 5.4, CZ_ - 0.8), (CX_, 3.0, CZ_ + 4.3), 66, push=0.6, kick=[T_DESK, 1.0], light="indoor", note="...and sat at his DESK"),
    still(T_THE7, T_PLUS, (2.0, 5.0, 18.0), (0.0, 10.0, -14.0), 64, push=1.0, note="The school calmed down and walked home (happy)"),
    still(T_PLUS, T_BUT, (CX_ + 0.4, 5.6, CZ_ - 6.5), (CX_, 4.4, CZ_ + 4.0), 58, push=0.8, kick=[T_AURA, 0.8], light="indoor", note="Plus a thousand aura"),
    still(T_BUT, T_AND5, (BX + 0.6, 3.2, BZ + 9.0), (BX, 1.6, BZ), 56, push=0.8, note="But now it's summer break..."),
    still(T_AND5, D, (BX + 1.5, 4.0, BZ + 16.0), (BX, 9.5, BZ - 10.0), 66, push=2.0, kick=[T_BEACH, 1.2], shake=0.01, note="...the school follows him to the BEACH"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
BIG = [T_STOMP, T_SPLASH, T_AND5]
SFX = {
    "whoosh": [c for c in cuts if all(abs(c - z) > 0.2 for z in BIG)],
    "boom": [T_STOMP, T_STOMP2, T_SPLASH, T_AND5 + 0.05],
    "hit": [T_DOOR, T_DESK],
    "ding": [T_DING, T_RECESS],
    "pop": [T_PLUS + 0.1, T_BEACH],
    "slide": [[T_THEN2 + 0.35, T_SPLASH]],
    "rumble": [[T_THE6, T_SO3]],
}
qa = [("marcus", T_MARCUS, T_DING, "seated on the couch"), ("jaden", T_AUD, T_THE4, "lounging on the lounge chair"),
      ("jaden", T_BUT, END, "seated on the beach towel")]
for nm in ("k0", "k1", "k2", "k3", "jaden", "marcus"):
    qa.append((nm, T_SO, T_THEN, "seated at a school desk"))
    qa.append((nm, T_AND4, T_BUT, "seated at a school desk"))
st.save(CAST, TRACKS, SHOTS, SFX, lights=LIGHTS2, qa_ok=qa)
