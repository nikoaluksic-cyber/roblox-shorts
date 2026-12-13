import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from storykit import *
from world import *
from wardrobe import *

st = Story(__file__)
D = st.duration
w = st.wi
PARK = (600, 600)

# ------------------------------------------------------------------ beats (word indices from words.json)
T_SNZ0, T_SWAP, T_MAYOR, T_SNZ1, T_FARMER, T_OVER = w(6), w(8), w(14), w(16), w(20), w(27)
T_BRIDE, T_SNZ2, T_FIRE, T_MAX, T_BORING = w(28), w(30), w(34), w(35), w(39)
T_SO, T_PEPPER, T_ONE, T_SNIFF, T_SKATER = w(43), w(47), w(48), w(49), w(53)
T_ASTRO0, T_ASTRO, T_POP0, T_HE, T_AMAZING = w(54), w(56), w(57), w(61), w(63)
T_POLLEN0, T_POLLEN, T_AND, T_SCHOOL, T_MASCOT = w(64), w(65), w(68), w(74), w(75)
T_END0, T_GIANT, T_DOG = w(76), w(80), w(81)

# ------------------------------------------------------------------ outfits (a sneeze swaps the OUTFIT; hair and face stay)
def chef_hat():
    return [P("Head", "Cylinder", [1.0, 1.2, 1.2], [0, 1.0, 0], WHITE, [0, 0, 90]), P("Head", "Ball", [1.5, 0.9, 1.5], [0, 1.6, 0], WHITE)]

def straw_hat():
    tan = (225, 190, 110)
    return [P("Head", "Cylinder", [0.12, 2.3, 2.3], [0, 0.55, 0], tan, [0, 0, 90]), P("Head", "Block", [1.25, 0.5, 1.25], [0, 0.82, 0], tan),
            P("Head", "Block", [1.3, 0.12, 1.3], [0, 0.66, 0], (170, 60, 50))]

def veil():
    return [P("Head", "Block", [0.9, 0.12, 0.12], [0, 0.72, -0.25], (240, 200, 80), mat="Metal"),          # tiara
            P("Head", "Ball", [0.2, 0.2, 0.2], [0, 0.86, -0.3], (150, 220, 255)),
            P("Head", "Block", [1.1, 1.3, 0.06], [0, 0.15, 0.7], (250, 250, 255), mat="Glass")]          # veil behind the head

def headset():
    return [P("Head", "Block", [0.1, 0.1, 0.7], [0.62, -0.1, -0.35], (40, 40, 45)), P("Head", "Ball", [0.18, 0.18, 0.18], [0.5, -0.12, -0.7], (40, 40, 45))]

OUT = {
    "ref": dict(top=tshirt((245, 245, 245), graphic=logo_stripes((25, 25, 30), 3)), bottom=slacks((25, 25, 30)),
                shoes=sneakers((25, 25, 30)), hat=cap_hat((25, 25, 30)),
                extras=[necklace((25, 25, 30)) + [P("Torso", "Block", [0.3, 0.16, 0.12], [0, 0.55, -0.6], (200, 200, 205), mat="Metal")]]),
    "baker": dict(top=buttoned((250, 250, 250), buttons=(200, 200, 205), collar=(250, 250, 250), pocket=False),
                  bottom=slacks((80, 80, 90)), shoes=dress_shoes(), hat=chef_hat(), extras=[apron((240, 170, 190))]),
    "suit": dict(top=buttoned((35, 40, 70), buttons=(230, 200, 80), collar=(250, 250, 250), tie=(200, 40, 50)), bottom=slacks((35, 40, 70)),
                 shoes=dress_shoes(), hat=top_hat(), extras=[[P("Torso", "Block", [0.35, 2.5, 0.08], [0, 0, -0.56], (200, 40, 50), [0, 0, 38])]]),
    "farmer": dict(top=overalls((60, 100, 170), (200, 60, 50)), bottom=jeans((60, 100, 170), cuffs=False), shoes=boots((110, 70, 40)),
                   hat=straw_hat(), extras=[[P("Torso", "Block", [0.05, 0.05, 0.7], [0.6, 0.4, -0.7], (235, 210, 120))]]),
    "dress": dict(top=dress_top((250, 250, 252), belt=(240, 200, 220)), bottom=shorts((250, 250, 252), skin_legs=False),
                  shoes=dress_shoes((250, 250, 252)), hat=None, extras=[veil(), necklace((250, 250, 255)),
                         [P("Torso", "Block", [2.5, 1.3, 1.5], [0, -1.55, 0], (250, 250, 252)),            # flared skirt
                          P("Torso", "Block", [2.56, 0.14, 1.56], [0, -1.0, 0], (240, 200, 220))]]),
    "fire": dict(top=jacket((180, 140, 70), inner=(60, 55, 50), zip_c=(250, 220, 60)), bottom=track_pants((180, 140, 70), stripe=(250, 220, 60)),
                 shoes=boots((30, 30, 30)), hat=helmet((210, 30, 35), (250, 220, 60)),
                 extras=[[P("Torso", "Block", [2.05, 0.18, 1.05], [0, -0.55, 0], (250, 220, 60), mat="Neon")] +
                         [P(a, "Block", [1.06, 0.16, 1.06], [0, -0.2, 0], (250, 220, 60), mat="Neon") for a in ("Left Arm", "Right Arm")]]),
    "gray": dict(top=tshirt((150, 150, 155)), bottom=slacks((120, 120, 125)), shoes=sneakers((150, 150, 155), sole=(150, 150, 155)),
                 hat=None, extras=[]),
    "skater": dict(top=hoodie((250, 130, 40), strings=(30, 30, 35), graphic=logo_circle((30, 30, 35), (250, 250, 250))),
                   bottom=shorts((40, 45, 60)), shoes=sneakers((30, 30, 35), accent=(250, 250, 250)),
                   hat=beanie((60, 180, 120), pom=(250, 250, 250)), extras=[watch((30, 30, 35), arm="Left Arm")]),
    "astro": dict(top=jacket((245, 245, 250), inner=(220, 220, 230), zip_c=(150, 150, 160),
                             graphic=[P("Torso", "Block", [0.45, 0.3, 0.05], [-0.5, 0.55, -0.56], (40, 80, 200))]),
                  bottom=track_pants((245, 245, 250), stripe=(150, 150, 160)), shoes=boots((235, 235, 240)),
                  hat=helmet((245, 245, 250), (40, 80, 200)), extras=[backpack((235, 235, 240), strap=(150, 150, 160))]),
    "pop": dict(top=jacket((150, 50, 200), inner=(25, 25, 30), zip_c=(250, 210, 70), graphic=logo_star((250, 210, 70))),
                bottom=slacks((25, 25, 30)), shoes=sneakers((250, 210, 70), accent=(150, 50, 200)), hat=None,
                extras=[necklace(), headset()]),
}
SAUSAGE, BUN, MUSTARD = (205, 90, 60), (230, 180, 110), (250, 215, 50)
OUT["hotdog"] = dict(
    top={"shirt": SAUSAGE, "arms": BUN, "hands": True,
         "parts": [P(a, "Block", [1.5, 3.6, 1.8], [0.25 if a == "Right Arm" else -0.25, 0.35, 0], BUN) for a in ("Left Arm", "Right Arm")] +
                  [P("Torso", "Block", [0.5, 0.2, 0.06], [-0.45 + (i % 2) * 0.9, 0.7 - i * 0.42, -0.54], MUSTARD, [0, 0, 35 if i % 2 else -35])
                   for i in range(4)]},
    bottom={"pants": BUN, "parts": []}, shoes=sneakers((250, 250, 250), accent=(250, 60, 50)),
    hat=[P("Head", "Block", [1.3, 1.5, 1.25], [0, 1.25, 0], SAUSAGE), P("Head", "Ball", [1.3, 1.1, 1.25], [0, 2.0, 0], SAUSAGE),
         P("Head", "Block", [0.5, 0.18, 0.06], [-0.2, 1.4, -0.64], MUSTARD, [0, 0, -35]),
         P("Head", "Block", [0.5, 0.18, 0.06], [0.22, 1.75, -0.64], MUSTARD, [0, 0, 35])],
    extras=[])

PEOPLE = {   # name, skin, scale, hair, face extras
    "p1": ("Jess", "b", 1.0, ponytail((180, 80, 40), tie=(60, 160, 240)), []),
    "p2": ("Gus", "e", 1.0, buzz((25, 20, 20)), [mustache((25, 20, 20))]),
    "mayor": ("Mayor", "a", 1.0, bald_ring((210, 210, 215)), [mustache((210, 210, 215)), glasses()]),
    "farmer": ("Farmer", "c", 1.0, hair_side_part((110, 70, 35)), [beard((110, 70, 35))]),
    "bride": ("Bride", "d", 0.95, long_hair((30, 25, 20)), []),
    "ff": ("Firefighter", "a", 1.05, hair_spiky((230, 190, 90)), [beard((200, 160, 70))]),
    "max": ("Max", "b", 0.85, hair_side_part((100, 65, 35)), []),
    "skater": ("Skater", "c", 0.95, curly((30, 25, 20)), []),
    "astro": ("Astronaut", "e", 1.0, afro((25, 20, 20)), []),
    "pop": ("Pop Star", "a", 0.95, bun((250, 120, 180)), []),
    "mascot": ("Mascot", "d", 1.0, buzz((40, 30, 25)), []),
}


def person(pid, outfit, extra=()):
    name, skin, sc, hair, face = PEOPLE[pid]
    o = OUT[outfit]
    return dressed(name, skin, sc, top=o["top"], bottom=o["bottom"], shoes=o["shoes"],
                   hair=(o["hat"] if o["hat"] else hair), extras=list(o["extras"]) + list(face) + list(extra))


PEPPER = [[T_SO, T_SKATER]]
pepper = [P("Right Arm", "Block", [0.55, 0.8, 0.55], [0, -1.35, 0], (250, 250, 250), show=PEPPER),
          P("Right Arm", "Block", [0.6, 0.28, 0.6], [0, -1.85, 0], (150, 150, 160), mat="Metal", show=PEPPER),
          P("Right Arm", "Block", [0.4, 0.4, 0.42], [0, -1.3, 0], (40, 35, 30), show=PEPPER)]
CAST = {
    "p1a": person("p1", "ref"), "p1b": person("p1", "baker"), "p2a": person("p2", "baker"), "p2b": person("p2", "ref"),
    "mayor_a": person("mayor", "suit"), "mayor_b": person("mayor", "farmer"),
    "farmer_a": person("farmer", "farmer"), "farmer_b": person("farmer", "suit"),
    "bride_a": person("bride", "dress"), "bride_b": person("bride", "fire"), "ff_a": person("ff", "fire"), "ff_b": person("ff", "dress"),
    "max0": person("max", "gray", [pepper]), "max1": person("max", "skater"), "max2": person("max", "astro"),
    "max3": person("max", "pop"), "max4": person("max", "hotdog"),
    "skater_a": person("skater", "skater"), "skater_b": person("skater", "gray"), "astro_b": person("astro", "skater"),
    "pop_b": person("pop", "astro"), "mascot_a": person("mascot", "hotdog"), "mascot_b": person("mascot", "pop"),
    "k1": dressed("Kid", "e", 0.65, top=tshirt((60, 160, 240), graphic=logo_number((250, 250, 250), (60, 160, 240))), bottom=shorts((40, 40, 60)),
                  shoes=sneakers((250, 250, 250), accent=(240, 70, 70)), hair=afro((25, 20, 20)), extras=[backpack((240, 70, 70))]),
    "k2": dressed("Kid", "a", 0.65, top=hoodie((240, 120, 180), graphic=logo_heart((250, 250, 250))), bottom=jeans((60, 80, 140)),
                  shoes=sneakers((250, 250, 250), accent=(240, 120, 180)), hair=pigtails((230, 190, 90), tie=(240, 120, 180)), extras=[bow((240, 120, 180))]),
}


def park(t):
    return K(t, PARK, 0, "idle", "smile", cut=True)


def show(*segs):
    """segs: (t0, t1, pos, yaw, [(t, pose, face), ...]).  The character stands still (no walking) in each window."""
    keys = []
    for (t0, t1, p, yaw, beats) in segs:
        if not keys and t0 > 0:
            keys.append(park(0))
        for i, (t, a, f) in enumerate(beats):
            keys.append(K(t, p, yaw, a, f, cut=(i == 0)))
        if t1 < D + 1:
            keys.append(park(t1))
    return keys


B = lambda x, z, y=0.0: (BUS + x, y, z)
G = lambda x, z, y=0.0: (SCHOOL + x, y, z)
SY = STAGE_Y
TRACKS = {
    # hook: Jess (referee) sneezes next to Gus (baker) -> they swap
    "p1a": show((0, T_SWAP, B(2.2, -1.0), 180, [(0, "idle", "neutral"), (T_SNZ0 - 0.35, "idle", "sick"), (T_SNZ0, "stumble", "sneeze")])),
    "p2a": show((0, T_SWAP, B(5.8, -1.0), 180, [(0, "idle", "bored"), (T_SNZ0 + 0.1, "idle", "disgusted")])),
    "p1b": show((T_SWAP, T_MAYOR, B(2.2, -1.0), 180, [(T_SWAP, "shockedPose", "shocked")]),
                (T_MAX, T_SO, B(0.4, -1.0), 165, [(T_MAX, "idle", "happy")])),
    "p2b": show((T_SWAP, T_MAYOR, B(5.8, -1.0), 180, [(T_SWAP, "handsHips", "annoyed")]),
                (T_MAX, T_SO, B(7.6, -1.0), 195, [(T_MAX, "idle", "cool")])),
    # the mayor sneezes next to the farmer
    "mayor_a": show((T_MAYOR, T_FARMER, (STAGE - 3.1, SY, -2.4), 180, [(T_MAYOR, "speech", "proud"), (T_SNZ1, "stumble", "sneeze")])),
    "farmer_a": show((T_MAYOR, T_FARMER, (STAGE + 3.1, SY, -2.4), 180, [(T_MAYOR, "idle", "smile")])),
    "mayor_b": show((T_FARMER, T_BRIDE, (STAGE - 3.1, SY, -2.4), 180, [(T_FARMER, "speech", "awkward"), (T_OVER, "speech", "nervous")])),
    "farmer_b": show((T_FARMER, T_BRIDE, (STAGE + 3.1, SY, -2.4), 180, [(T_FARMER, "handsHips", "smug")])),
    # (no audience: they blocked the stage)
    # "_a1": show((T_FARMER, T_OVER, (STAGE - 2.3, 0, 3.0), 0, [(T_FARMER, "laugh", "laugh")])),
    # "_a2": show((T_FARMER, T_OVER, (STAGE + 2.3, 0, 3.3), 0, [(T_FARMER, "laugh", "grin")])),
    # the bride sneezes next to a firefighter
    "bride_a": show((T_BRIDE, T_FIRE, (WEDDING - 1.8, 0, -0.6), 180, [(T_BRIDE, "idle", "love"), (T_SNZ2 - 0.3, "idle", "sick"), (T_SNZ2, "stumble", "sneeze")])),
    "ff_a": show((T_BRIDE, T_FIRE, (WEDDING + 1.8, 0, -0.6), 180, [(T_BRIDE, "idle", "smile")])),
    "bride_b": show((T_FIRE, T_MAX, (WEDDING - 1.8, 0, -0.6), 180, [(T_FIRE, "handsHips", "proud")])),
    "ff_b": show((T_FIRE, T_MAX, (WEDDING + 1.8, 0, -0.6), 180, [(T_FIRE, "shockedPose", "blush")])),
    # Max: boring at the bus stop, pepper, skater, astronaut, pop star, pollen, hot dog
    "max0": show((T_MAX, T_ONE, B(4.0, -1.0), 180, [(T_MAX, "idle", "bored"), (T_BORING, "idle", "sad"), (T_SO, "raiseRight", "mischievous")]),
                 (T_ONE, T_SKATER, (SKATE - 1.9, 0, 0.0), 180, [(T_ONE, "raiseRight", "mischievous"), (T_SNIFF + 0.15, "raiseRight", "sneeze")])),
    "skater_a": show((T_ONE, T_SKATER, (SKATE + 1.9, 0, 0.0), 180, [(T_ONE, "handsHips", "cool")])),
    "max1": show((T_SKATER, T_ASTRO0, (SKATE - 1.9, 0, 0.0), 180, [(T_SKATER, "proud", "cool")])),
    "skater_b": show((T_SKATER, T_ASTRO0, (SKATE + 1.9, 0, 0.0), 180, [(T_SKATER, "shockedPose", "shocked")])),
    "max2": show((T_ASTRO0, T_POP0, (SPACE - 1.9, 0, 0.0), 180, [(T_ASTRO0, "proud", "starstruck")])),
    "astro_b": show((T_ASTRO0, T_POP0, (SPACE + 1.9, 0, 0.0), 180, [(T_ASTRO0, "shockedPose", "confused")])),
    "max3": show((T_POP0, T_HE, (CONCERT - 0.6, 1.5, -3.6), 180, [(T_POP0, "waveHigh", "cool")]),
                 (T_HE, T_POLLEN0, (CONCERT, 0, 2.6), 180, [(T_HE, "proud", "cool")]),
                 (T_POLLEN0, T_END0, G(-1.9, 0.5), 180, [(T_POLLEN0, "idle", "nervous"), (T_POLLEN + 0.5, "idle", "worried"),
                                                              (T_AND, "idle", "sick"), (T_SCHOOL, "stumble", "sneeze")])),
    "pop_b": show((T_POP0, T_HE, (CONCERT + 2.8, 1.5, -3.6), 180, [(T_POP0, "shockedPose", "furious")])),
    "k1": show((T_HE, T_POLLEN0, (CONCERT - 2.5, 0, 0.8), -130, [(T_HE, "waveHigh", "starstruck")]),
               (T_GIANT, D + 2, G(-5.0, 2.6), 160, [(T_GIANT, "laugh", "laugh")])),
    "k2": show((T_HE, T_POLLEN0, (CONCERT + 2.5, 0, 0.8), 130, [(T_HE, "idle", "love")]),
               (T_GIANT, D + 2, G(5.0, 2.6), 200, [(T_GIANT, "laugh", "grin")])),
    "mascot_a": show((T_SCHOOL, T_END0, G(1.9, 0.5), 180, [(T_SCHOOL, "wave", "happy")])),
    "max4": show((T_END0, D + 2, G(-1.9, 0.5), 180, [(T_END0, "tired", "sad"), (T_DOG, "tired", "crying")])),
    "mascot_b": show((T_END0, D + 2, G(1.9, 0.5), 180, [(T_END0, "proud", "cool")])),
}

# ------------------------------------------------------------------ shots (cameras look north, -Z; screen-right is +X)
def two(x, y, z, look, near=0.9):
    return ((x, y, z), look), ((x, y - 0.1, z - near), look)

def push(cx, ly, lz, d, h, dd=1.0, dx=0.0):
    """a camera d studs in front of (cx, ly, lz) at height h, pushing in by dd"""
    return ((cx + dx, h, lz + d), (cx, ly, lz)), ((cx + dx, h - 0.1, lz + d - dd), (cx, ly, lz))

SHOTS = [
    S(0.0, T_SWAP, *push(BUS + 4.0, 3.0, -1.0, 14.0, 4.4, 1.6), (50, 47), "out", 0.012,
      kick=[T_SNZ0, 0.6], note="Hook: Jess (referee) and Gus (baker) at the bus stop; Jess SNEEZES"),
    S(T_SWAP, T_MAYOR, *push(BUS + 4.0, 3.2, -1.0, 12.5, 4.0, 0.8), (50, 48), "out", 0.012,
      kick=[T_SWAP, 0.6], note="SWAP: now Jess is the baker and Gus the referee"),
    S(T_MAYOR, T_FARMER, *push(STAGE, 3.8, -2.4, 15.0, 5.0, 1.2), (50, 48), "out", 0.012,
      kick=[T_SNZ1, 0.5], note="The mayor sneezes next to the farmer"),
    S(T_FARMER, T_OVER, ((STAGE + 1.5, 5.4, 13.0), (STAGE, 3.8, -2.4)), ((STAGE + 1.2, 5.2, 12.0), (STAGE, 3.8, -2.4)), (50, 48), "linear", 0.012,
      note="He gives the speech in the farmer's clothes; the crowd laughs (backs to us)"),
    S(T_OVER, T_BRIDE, *push(STAGE - 3.1, 4.0, -2.4, 7.0, 4.5, 0.6), (46, 42), "out", 0.012,
      kick=[T_OVER, 0.6], note="OVERALLS close-up"),
    S(T_BRIDE, T_FIRE, *push(WEDDING, 3.0, -0.6, 14.0, 4.2, 1.2), (50, 48), "out", 0.012,
      kick=[T_SNZ2, 0.5], note="The bride sneezes next to a firefighter"),
    S(T_FIRE, T_MAX, *push(WEDDING, 3.2, -0.6, 12.5, 4.0, 0.8), (50, 48), "out", 0.012,
      kick=[T_FIRE, 0.6], note="FIREFIGHTER bride, firefighter in the wedding dress"),
    S(T_MAX, T_BORING, *push(BUS + 4.0, 2.8, -1.0, 14.0, 4.2, 1.0), (52, 50), "linear", 0.012,
      note="Max in plain gray between colourful people"),
    S(T_BORING, T_SO, *push(BUS + 4.0, 3.2, -1.0, 6.5, 3.6, 0.6), (44, 42), "out", 0.01,
      kick=[T_BORING, 0.5], note="BORING close-up"),
    S(T_SO, T_ONE, *push(BUS + 3.2, 4.6, -1.0, 10.5, 4.8, 0.8), (46, 44), "out", 0.012,
      kick=[T_PEPPER, 0.6], note="He holds up the PEPPER"),
    S(T_ONE, T_SKATER, *push(SKATE, 3.0, 0.0, 14.0, 4.0, 1.2), (50, 48), "out", 0.012,
      kick=[T_SNIFF + 0.15, 0.5], note="One sniff next to a skater"),
    S(T_SKATER, T_ASTRO0, *push(SKATE, 3.0, 0.0, 12.5, 3.8, 0.8), (50, 48), "out", 0.012,
      kick=[T_SKATER, 0.6], note="Max is the SKATER now; the skater is gray"),
    S(T_ASTRO0, T_POP0, *push(SPACE, 3.4, 0.0, 13.0, 4.0, 0.9), (50, 48), "out", 0.012,
      kick=[T_ASTRO, 0.6], note="ASTRONAUT Max"),
    S(T_POP0, T_HE, *push(CONCERT + 1.1, 4.4, -3.6, 14.0, 5.2, 1.0), (50, 48), "out", 0.012,
      kick=[T_POP0 + 0.25, 0.5], note="Pop star Max on stage; the pop star in the space suit"),
    S(T_HE, T_POLLEN0, *push(CONCERT, 3.6, 1.6, 11.5, 2.0, 0.9), (52, 50), "out", 0.012,
      kick=[T_AMAZING, 0.6], note="Low angle: he looked AMAZING, kids starstruck"),
    S(T_POLLEN0, T_AND, ((SCHOOL, 6.5, 17.0), (SCHOOL, 4.0, -4.0)), ((SCHOOL, 6.0, 15.0), (SCHOOL, 4.0, -4.0)), (56, 54), "linear", 0.012,
      kick=[T_POLLEN, 0.5], note="POLLEN season at the school"),
    S(T_AND, T_SCHOOL, *push(SCHOOL - 1.9, 3.5, 0.5, 6.5, 3.7, 0.6), (44, 42), "out", 0.01,
      note="Max's nose itches"),
    S(T_SCHOOL, T_END0, *push(SCHOOL, 3.4, 0.5, 13.5, 4.4, 0.9), (50, 48), "out", 0.012,
      kick=[T_MASCOT, 0.6], note="...the school MASCOT is right next to him: sneeze"),
    S(T_END0, T_DOG, *push(SCHOOL - 1.9, 4.0, 0.5, 8.5, 4.2, 0.6), (46, 44), "out", 0.01,
      note="Max in the hot dog suit"),
    S(T_DOG, D, ((SCHOOL, 4.4, 13.0), (SCHOOL, 3.6, 0.5)), ((SCHOOL, 6.4, 18.5), (SCHOOL, 3.8, 0.5)), (50, 54), "inOut", 0.01,
      kick=[T_DOG, 0.6], note="Giant HOT DOG forever; the mascot is the pop star now"),
]
cuts = [s["t0"] for s in SHOTS[1:]]
SFX = {
    "whoosh": cuts,
    "pop": [T_SWAP, T_FARMER, T_FIRE, T_SKATER, T_ASTRO, T_POP0, T_END0],
    "ding": [T_PEPPER, T_AMAZING],
    "hit": [T_SNZ0, T_SNZ1, T_SNZ2, T_SNIFF + 0.15, T_SCHOOL, T_DOG],
}
st.save(CAST, TRACKS, SHOTS, SFX)
