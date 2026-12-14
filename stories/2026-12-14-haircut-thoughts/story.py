import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
END = D + 1
PARK = (600, 600)

T_PIZZA, T_PH, T_GRAN, T_MEOW, T_SO, T_EVERY, T_UNTIL, T_OWEN = w(13), w(16), w(18), w(23), w(24), w(33), w(36), w(37)
T_SAT, T_CLOSED, T_THOUGHT, T_HIS, T_BLAST, T_TOWN, T_BARB = w(38), w(41), w(44), w(49), w(51), w(56), w(62)
T_SO2, T_SPIDER, T_EIGHT, T_SCREAM, T_THEN, T_THINK3, T_SNIP, T_SNIP2 = w(69), w(71), w(75), w(78), w(80), w(85), w(88), w(89)
T_BALDS, T_BALD, T_AND, T_LUNCH = w(90), w(93), w(94), w(101)

HAIR = (150, 85, 40)


def showing(parts, win):
    return [dict(p, show=win) for p in parts]


# ---- hair-things (Head local: face on -Z, top of head y 0.6)
def pizza_hair(win):
    n, v = (0, math.cos(math.radians(25)), -math.sin(math.radians(25))), (0, math.sin(math.radians(25)), math.cos(math.radians(25)))
    c = (0, 1.0, 0.05)
    at = lambda a, b, h: [c[0] + a, c[1] + n[1] * h + v[1] * b, c[2] + n[2] * h + v[2] * b]
    out = [P("Head", "Cylinder", [0.28, 2.5, 2.5], c, (220, 160, 80), [-25, 0, 90]),
           P("Head", "Cylinder", [0.12, 2.2, 2.2], at(0, 0, 0.17), (250, 205, 80), [-25, 0, 90])]
    for (a, b) in ((-0.55, 0.4), (0.5, 0.5), (0.0, -0.45), (-0.4, -0.5), (0.6, -0.3), (0.05, 0.75)):
        out.append(P("Head", "Cylinder", [0.08, 0.5, 0.5], at(a, b, 0.26), (200, 50, 40), [-25, 0, 90]))
    return showing(out, win)


def cat_hair(win):
    O = (240, 150, 50)
    out = [P("Head", "Block", [1.7, 0.7, 1.0], [-0.1, 0.95, 0.15], O), P("Head", "Block", [0.8, 0.72, 0.7], [0.75, 1.2, -0.25], O),
           P("Head", "Block", [0.22, 0.3, 0.18], [0.52, 1.66, -0.25], O, [0, 0, 15]), P("Head", "Block", [0.22, 0.3, 0.18], [0.98, 1.66, -0.25], O, [0, 0, -15]),
           P("Head", "Ball", [0.14, 0.14, 0.06], [0.6, 1.28, -0.61], (20, 20, 25)), P("Head", "Ball", [0.14, 0.14, 0.06], [0.9, 1.28, -0.61], (20, 20, 25)),
           P("Head", "Ball", [0.12, 0.09, 0.06], [0.75, 1.12, -0.62], (240, 120, 140)),
           P("Head", "Block", [0.22, 1.1, 0.22], [-1.05, 1.4, 0.2], O, [0, 0, 25])]
    for x in (-0.6, -0.2, 0.2):
        out.append(P("Head", "Block", [0.14, 0.72, 1.02], [x, 0.96, 0.15], (200, 110, 30)))
    return showing(out, win)


def rocket_hair(t0):
    """grows up from the head in 5 steps (each 2.6 tall) - through the ceiling"""
    out = []
    steps = [round(t0 + 0.11 * k, 3) for k in range(6)]
    for k in range(5):
        out.append(P("Head", "Block", [1.5, 2.62, 1.5], [0, 0.6 + 1.3 + 2.6 * k, 0], HAIR, show=[[steps[k], T_EIGHT]]))
        top = 0.6 + 2.6 * (k + 1)
        nose_win = [[steps[k], steps[k + 1]]] if k < 4 else [[steps[k], T_EIGHT]]
        out.append(P("Head", "Block", [1.1, 1.1, 1.1], [0, top + 0.45, 0], (220, 40, 50), [0, 45, 45], show=nose_win))
    out.append(P("Head", "Ball", [1.0, 1.0, 0.4], [0, 4.0, -0.75], (140, 200, 240), show=[[steps[2], T_EIGHT]]))       # window
    for s in (-1, 1):
        out.append(P("Head", "Block", [0.8, 1.6, 0.3], [s * 1.0, 1.4, 0], (220, 40, 50), [0, 0, s * -18], show=[[steps[0], T_EIGHT]]))
    return out


def spider_hair(win):
    K_ = (30, 30, 35)
    out = [P("Head", "Ball", [1.6, 1.1, 1.6], [0, 1.05, 0.15], K_), P("Head", "Ball", [0.85, 0.75, 0.8], [0, 1.0, -0.75], K_),
           P("Head", "Ball", [0.18, 0.18, 0.1], [-0.18, 1.12, -1.13], (240, 40, 40), "Neon"), P("Head", "Ball", [0.18, 0.18, 0.1], [0.18, 1.12, -1.13], (240, 40, 40), "Neon")]
    for k in range(4):
        z = -0.55 + 0.42 * k
        for s in (-1, 1):
            out.append(P("Head", "Block", [1.2, 0.16, 0.16], [s * 0.9, 1.35, z], K_, [0, 0, s * 25]))
            out.append(P("Head", "Block", [1.0, 0.16, 0.16], [s * 1.76, 1.22, z], K_, [0, 0, s * -50]))
    return showing(out, win)


def burger_hair(win):
    return showing([P("Head", "Cylinder", [0.35, 1.45, 1.45], [0, 0.78, 0], (225, 160, 80), [0, 0, 90]),
                    P("Head", "Cylinder", [0.3, 1.55, 1.55], [0, 1.08, 0], (110, 60, 35), [0, 0, 90]),
                    P("Head", "Block", [1.35, 0.08, 1.35], [0, 1.27, 0], (250, 200, 50), [0, 45, 0]),
                    P("Head", "Cylinder", [0.12, 1.7, 1.7], [0, 1.36, 0], (90, 190, 70), [0, 0, 90]),
                    P("Head", "Cylinder", [0.12, 1.35, 1.35], [0, 1.47, 0], (220, 60, 50), [0, 0, 90]),
                    P("Head", "Ball", [1.55, 0.95, 1.55], [0, 1.82, 0], (230, 165, 80)),
                    P("Head", "Block", [0.14, 0.06, 0.08], [-0.3, 2.2, -0.45], (250, 245, 220), [20, 0, 0]),
                    P("Head", "Block", [0.14, 0.06, 0.08], [0.25, 2.25, -0.4], (250, 245, 220), [20, 0, 0]),
                    P("Head", "Block", [0.14, 0.06, 0.08], [0.0, 2.32, -0.2], (250, 245, 220), [20, 0, 0])], win)


def icecream_hair():
    return [P("Head", "Block", [1.1, 0.5, 1.1], [0, 0.82, 0], (220, 170, 100)), P("Head", "Ball", [1.25, 1.1, 1.25], [0, 1.45, 0], (255, 150, 190)),
            P("Head", "Ball", [1.1, 1.0, 1.1], [0, 2.2, 0], (160, 230, 200)), P("Head", "Ball", [0.95, 0.85, 0.95], [0, 2.85, 0], (120, 70, 40)),
            P("Head", "Ball", [0.35, 0.35, 0.35], [0, 3.35, 0], (220, 30, 50))]


def palm_hair():
    out = [P("Head", "Block", [0.35, 1.5, 0.35], [0, 1.35, 0], (130, 90, 50))]
    for k in range(6):
        a = math.radians(k * 60)
        out.append(P("Head", "Block", [1.7, 0.14, 0.5], [math.cos(a) * 0.8, 2.0, math.sin(a) * 0.8], (60, 160, 60), [0, -k * 60, -22]))
    out += [P("Head", "Ball", [0.4, 0.4, 0.4], [0.2, 1.9, -0.2], (110, 70, 35)), P("Head", "Ball", [0.4, 0.4, 0.4], [-0.2, 1.9, 0.15], (110, 70, 35))]
    return out


SCISSORS = [P("Right Arm", "Block", [0.12, 0.9, 0.12], [-0.08, -1.55, -0.05], (200, 205, 215), [0, 0, 10], mat="Metal"),
            P("Right Arm", "Block", [0.12, 0.9, 0.12], [0.08, -1.55, -0.05], (200, 205, 215), [0, 0, -10], mat="Metal"),
            P("Right Arm", "Block", [0.5, 0.28, 0.5], [0, -1.12, 0], (30, 30, 35))]

OWEN_HAIR = showing(hair_spiky(HAIR), [[0, T_HIS]])
CAST = {
    "owen": dressed("Owen", "b", 0.8, top=hoodie((60, 170, 90), graphic=logo_star((250, 250, 250))), bottom=jeans((50, 70, 120)),
                    shoes=sneakers((250, 250, 250), accent=(60, 170, 90)), hair=OWEN_HAIR,
                    extras=[rocket_hair(T_HIS), spider_hair([[T_EIGHT, T_SNIP2]]), watch((40, 40, 45))]),
    "barber": dressed("Barber", "c", top=buttoned((250, 250, 250), tie=(30, 30, 35)), bottom=slacks((40, 40, 48)), shoes=dress_shoes(),
                      hair=bald_ring((50, 35, 30)), extras=[apron((40, 40, 48), pocket=(220, 40, 50)), mustache((50, 35, 30)), SCISSORS,
                                                            burger_hair([[T_LUNCH, END]])]),
    "pizza": dressed("Customer", "a", top=tshirt((220, 60, 60), graphic=logo_number((250, 250, 250), (220, 60, 60))), bottom=jeans((60, 80, 140)),
                     shoes=sneakers((40, 40, 45)), hair=showing(buzz((230, 190, 100)), [[0, T_PH]]), extras=[pizza_hair([[T_PH, END]])]),
    "gran": dressed("Grandma", "a", 0.95, top=dress_top((150, 90, 200), belt=(250, 250, 250)), bottom=shorts((150, 90, 200), skin_legs=False),
                    shoes=dress_shoes((120, 60, 140)), hair=showing(bun((225, 225, 230)), [[0, T_MEOW]]),
                    extras=[glasses((120, 60, 140)), necklace((250, 250, 250)), cat_hair([[T_MEOW, END]])]),
    "mom": dressed("Mom", "b", top=jacket((250, 190, 60), inner=(250, 250, 250)), bottom=jeans((40, 50, 80)), shoes=sneakers((250, 250, 250)),
                   hair=long_hair(HAIR), extras=[necklace(), [P("Left Arm", "Block", [0.9, 1.0, 0.5], [0, -1.6, 0.3], (200, 60, 90))]]),
    "icegirl": dressed("Girl", "e", 0.75, top=dress_top((255, 160, 200), belt=(250, 250, 250)), bottom=shorts((255, 160, 200), skin_legs=False),
                       shoes=sneakers((250, 250, 250), accent=(255, 120, 170)), hair=icecream_hair(), extras=[sunglasses()]),
    "palm": dressed("Guy", "d", top=buttoned((60, 180, 200), collar=(250, 250, 250), short=True), bottom=shorts((240, 220, 160)),
                    shoes=sneakers((250, 250, 250)), hair=palm_hair(), extras=[sunglasses(), watch()]),
    "baker": dressed("Baker", "b", top=buttoned((250, 250, 250), collar=(250, 250, 250)), bottom=slacks((60, 60, 70)), shoes=dress_shoes(),
                     hair=[P("Head", "Cylinder", [0.9, 1.3, 1.3], [0, 1.0, 0], (250, 250, 250), [0, 0, 90]), P("Head", "Ball", [1.6, 0.8, 1.6], [0, 1.55, 0], (250, 250, 250))],
                     extras=[apron((250, 250, 250)), mustache((90, 60, 40))]),
    "mail": dressed("Mailman", "e", top=buttoned((70, 110, 180), collar=(70, 110, 180), short=True), bottom=shorts((40, 60, 110)),
                    shoes=boots((30, 30, 30)), hair=cap_hat((40, 60, 110), logo=(250, 250, 250)), extras=[[P("Torso", "Block", [1.6, 1.4, 0.6], [1.0, -0.3, 0.6], (140, 100, 60))]]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


OS = (CHAIRS[1], SEAT, CHAIR_Z)
GS = (CHAIRS[0], SEAT, CHAIR_Z)
PS = (CHAIRS[2], SEAT, CHAIR_Z)
BR = (3.6, -0.8)          # barber in front-right of Owen's chair (+X)
BL = (-3.6, -0.8)         # barber under the sign (rule)
X = STREET
TRACKS = {
    "pizza": [K(0, PS, 180, "sit", "smile", cut=True), K(T_PIZZA, PS, 180, "sit", "hungry"), K(T_PH, PS, 180, "sit", "starstruck"),
              K(T_SO, PS, 180, "sit", "happy"), K(T_SCREAM, PS, 180, "sitShock", "scared"), K(T_THEN, PS, 180, "sit", "worried"),
              K(T_BALDS, PS, 180, "sit", "laugh")],
    "gran": [K(0, GS, 180, "sit", "smile", cut=True), K(T_GRAN, GS, 180, "sit", "sleepy"), K(T_MEOW, GS, 180, "sit", "love"),
             K(T_SO, GS, 180, "sit", "happy"), K(T_SCREAM, GS, 180, "sitShock", "scared"), K(T_THEN, GS, 180, "sit", "worried"),
             K(T_BALDS, GS, 180, "sit", "smirk")],
    "barber": [K(0, BR, 225, "snip", "happy", cut=True), K(T_GRAN, BR, 225, "snip", "smile"),
               K(T_SO, BL, 180, "talk", "proud", cut=True), K(w(28), BL, 180, "raiseRight", "determined"),
               K(T_EVERY, BL, 180, "proud", "happy"),
               K(T_SAT, BR, 140, "snip", "happy", cut=True), K(T_HIS, BR, 140, "shockedPose", "shocked"), K(T_TOWN, BR, 140, "shockedPose", "shocked"),
               K(T_BARB, BR, 135, "speech", "yelling"), K(T_SO2, BR, 140, "idle", "worried"), K(T_SCREAM, BR, 150, "shockedPose", "scared"),
               K(T_THEN, BR, 140, "idle", "nervous"), K(T_SNIP, BR, 140, "snip", "determined"), K(T_BALDS, BR, 150, "handsHips", "proud"),
               K(T_AND, BR, 180, "proud", "smile", cut=True), K(T_LUNCH, BR, 180, "handsHips", "hungry")],
    "owen": [park(0), K(T_UNTIL, (0.0, 7.0), 0, "walk", "smug", cut=True), K(T_SAT - 0.02, (0.0, 2.0), 0, "walk", "smug"),
             K(T_SAT, OS, 180, "sit", "smug", cut=True), K(T_CLOSED, OS, 180, "sit", "sleeping"), K(T_HIS, OS, 180, "sit", "amazed"),
             K(T_BARB, OS, 180, "sit", "nervous"), K(T_SO2, OS, 180, "sit", "sleeping"), K(T_EIGHT, OS, 180, "sit", "awkward"),
             K(T_SCREAM, OS, 180, "sitShock", "scared"), K(T_THEN, OS, 180, "sit", "worried"), K(T_THINK3, OS, 180, "sit", "sleeping"),
             K(T_BALDS, OS, 180, "sit", "shocked"), K(T_BALD, OS, 180, "sit", "awkward"), K(T_AND, OS, 180, "sit", "annoyed")],
    "mom": [park(0), K(T_THEN, (-3.6, -0.8), 215, "talk", "worried", cut=True), K(T_THINK3, (-3.6, -0.8), 215, "idle", "smile"),
            K(T_BALDS, (-3.6, -0.8), 215, "shockedPose", "gasp"), K(T_BALD, (-3.6, -0.8), 215, "laugh", "laugh")],
    # outside: walking out of the shop with ice-cream hair / palm-tree hair, then watching the rocket hair
    "icegirl": [K(0, (X - 1.8, 0.1), 135, "walk", "happy", cut=True), K(T_PIZZA - 0.02, (X - 4.2, 2.2), 135, "walk", "happy"), park(T_PIZZA),
                K(T_TOWN, (X - 7.0, 3.6), 165, "lookUp", "amazed", cut=True), park(T_BARB)],
    "palm": [K(0, (X + 2.4, 0.1), 225, "walk", "cool", cut=True), K(T_PIZZA - 0.02, (X + 4.6, 2.2), 225, "walk", "cool"), park(T_PIZZA),
             K(T_TOWN, (X + 2.6, 3.4), 195, "raiseRight", "shocked", cut=True), park(T_BARB)],
    "baker": [park(0), K(T_TOWN, (X - 2.4, 3.8), 175, "shockedPose", "gasp", cut=True), park(T_BARB)],
    "mail": [park(0), K(T_TOWN, (X + 7.4, 3.8), 190, "lookUp", "starstruck", cut=True), park(T_BARB)],
}


def two(cx, cy, cz, d, h=None, fov=56, lx=None):
    return ((cx, h if h is not None else cy, cz + d), (lx if lx is not None else cx, cy, cz))


def push(a, b, k=0.9):
    (p, l) = a
    return a, ((p[0], p[1], l[2] + (p[2] - l[2]) * k), l)


SHOTS = [
    S(0.0, T_PIZZA, None, None, (60, 58), "out", 0.006, keys=[CK(0.0, (X, 4.2, 22.0), (X, 6.6, -2.0), 60), CK(T_PIZZA, (X, 3.8, 17.5), (X, 6.0, -2.0), 58)],
      kick=[w(11), 0.6], note="Hook: people walk out of the BARBER shop with ice-cream hair and palm-tree hair"),
    S(T_PIZZA, T_PH, *push(two(6.2, 6.6, -4.0, 12.0, 5.8), 0.93), (54, 52), "out", 0.006, note="Think about pizza? (pizza thought bubble)"),
    S(T_PH, T_GRAN, *push(two(6.8, 6.0, -4.0, 9.0, 5.6), 0.9), (52, 50), "out", 0.008, kick=[w(17), 0.7], note="PIZZA hair"),
    S(T_GRAN, T_MEOW, *push(two(-5.9, 6.8, -4.0, 12.5, 5.8), 0.93), (54, 52), "out", 0.006, note="Grandma thinks about her cat (bubble)"),
    S(T_MEOW, T_SO, *push(two(-6.9, 6.1, -4.0, 8.0, 6.0), 0.9), (50, 48), "out", 0.008, kick=[T_MEOW, 0.7], note="Meow: cat hair"),
    S(T_SO, T_EVERY, ((-3.6, 5.6, 10.5), (-2.5, 6.3, -9.0)), ((-3.6, 5.7, 9.5), (-2.5, 6.5, -9.0)), (60, 58), "out", 0.006,
      kick=[w(32), 0.7], note="The rule: barber points at the NO BIG THOUGHTS! sign"),
    S(T_EVERY, T_UNTIL, ((0.0, 6.6, 15.5), (0.0, 4.4, -4.0)), ((0.0, 6.4, 14.5), (0.0, 4.4, -4.0)), (66, 64), "out", 0.006,
      note="Everybody followed it: the shop, customers with small hair-things"),
    S(T_UNTIL, T_SAT, ((4.5, 5.0, -7.2), (0.0, 3.4, 3.0)), ((4.3, 4.9, -7.0), (0.0, 3.3, 2.0)), (56, 54), "out", 0.006,
      kick=[T_OWEN, 0.8], note="...until OWEN (walks in, seen from inside)"),
    S(T_SAT, T_CLOSED, *push(two(1.8, 4.4, -4.0, 13.0, 4.8), 0.92), (56, 54), "out", 0.006, note="Owen sat down, barber with scissors"),
    S(T_CLOSED, T_THOUGHT, *push(two(0.0, 4.6, -4.0, 7.0, 4.7), 0.9), (46, 44), "out", 0.005, note="closed his eyes"),
    S(T_THOUGHT, T_HIS, *push(two(1.8, 6.4, -4.0, 12.5, 5.6), 0.94), (54, 52), "out", 0.006, kick=[w(48), 0.7], note="thought about a ROCKET (bubble)"),
    S(T_HIS, T_TOWN, None, None, (58, 62), "out", 0.012, keys=[CK(T_HIS, (1.0, 4.8, 7.5), (0.4, 5.6, -4.0), 58), CK(T_BLAST, (1.0, 4.8, 7.5), (0.3, 8.0, -4.0), 60),
                                                             CK(T_BLAST + 0.5, (1.0, 4.4, 7.0), (0.2, 11.5, -4.2), 62), CK(T_TOWN, (1.0, 4.0, 6.6), (0.2, 12.8, -4.4), 62)],
      kick=[T_BLAST, 1.0], note="His hair BLASTS through the roof (tilt up to the hole)"),
    S(T_TOWN, T_BARB, None, None, (62, 64), "out", 0.008, keys=[CK(T_TOWN, (X, 2.4, 24.0), (X, 14.5, -1.6), 62), CK(T_BARB, (X, 2.6, 22.5), (X, 17.0, -1.6), 64)],
      kick=[w(58), 0.7], note="The whole TOWN sees the rocket hair sticking out of the roof"),
    S(T_BARB, T_SO2, *push(two(2.4, 5.4, -4.0, 13.5, 5.6), 0.93), (56, 54), "out", 0.008, kick=[w(68), 0.8], note="Barber yells: think of something small!"),
    S(T_SO2, T_EIGHT, *push(two(1.8, 6.4, -4.0, 12.5, 5.6), 0.94), (54, 52), "out", 0.006, kick=[w(74), 0.7], note="Owen thinks of a SPIDER (bubble)"),
    S(T_EIGHT, T_SCREAM, *push(two(0.2, 5.8, -4.0, 8.5, 5.8), 0.9), (50, 48), "out", 0.01, kick=[w(76), 0.9], note="Eight HAIRY legs: spider hair"),
    S(T_SCREAM, T_THEN, ((0.0, 6.6, 15.5), (0.0, 4.6, -4.0)), ((0.0, 6.4, 14.0), (0.0, 4.6, -4.0)), (66, 64), "out", 0.014, kick=[w(79), 0.9],
      note="Everybody SCREAMS"),
    S(T_THEN, T_THINK3, *push(two(-1.8, 5.0, -2.4, 13.0, 5.4), 0.93), (56, 54), "out", 0.006, note="Mom whispers: Owen..."),
    S(T_THINK3, T_SNIP, *push(two(1.8, 6.4, -4.0, 12.5, 5.6), 0.94), (54, 52), "out", 0.006, kick=[w(87), 0.7], note="think about NOTHING (empty bubble)"),
    S(T_SNIP, T_BALDS, *push(two(1.8, 4.6, -4.0, 12.5, 5.0), 0.92), (56, 54), "out", 0.008, kick=[T_SNIP2, 0.8], note="Snip, snip"),
    S(T_BALDS, T_AND, *push(two(0.0, 4.7, -4.0, 7.2, 4.8), 0.88), (48, 46), "out", 0.008, kick=[T_BALD, 0.9], note="Owen is totally BALD"),
    S(T_AND, D, None, None, (56, 50), "out", 0.006, keys=[CK(T_AND, (2.4, 5.2, 9.0), (2.4, 5.2, -3.5), 56), CK(T_LUNCH - 0.05, (3.4, 5.5, 7.0), (4.0, 6.0, -3.5), 52),
                                                       CK(D, (4.0, 5.8, 5.6), (4.4, 6.5, -3.5), 50)],
      kick=[T_LUNCH, 1.0], note="And the barber? ...he was thinking about LUNCH (burger hair) - THE END"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "pop": [T_PH, T_MEOW, w(48), w(74), T_EIGHT, T_SNIP, T_SNIP2, T_BALD, T_LUNCH],
    "hit": [T_BLAST + 0.35, T_SCREAM],
    "boom": [T_BLAST],
}
QA_OK = []
st.save(CAST, TRACKS, SHOTS, SFX, qa_ok=QA_OK)
