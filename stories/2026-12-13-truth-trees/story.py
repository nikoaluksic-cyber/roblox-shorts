"""Shot list / cast / captions for the trial short "Truth Trees" (narration: Adam @ 1.3x).

Single source of truth -> studio/src/shared/StoryData.json and preview/story.json.
Conventions: Y up, studs, yaw degrees (0 = faces -Z, 90 = faces -X, 180 = faces +Z, -90 = faces +X).
"""
import json, os, math, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from world import *
from faces import FACES

ROOT = os.path.dirname(os.path.abspath(__file__))
DURATION = 43.7
TITLE = "In This Town, Telling The Truth Makes Your Treehouse Grow"

# ------------------------------------------------------------------ words (start, end) from the 1.3x narration
W = [("In", .03, .13), ("this", .14, .30), ("town,", .31, .62), ("everybody", .76, 1.24), ("lives", 1.25, 1.45), ("in", 1.46, 1.52),
     ("a", 1.53, 1.57), ("^TREEHOUSE,^", 1.58, 2.13), ("and", 2.44, 2.54), ("every", 2.55, 2.78), ("time", 2.79, 2.98), ("you", 2.99, 3.06),
     ("tell", 3.07, 3.24), ("the", 3.25, 3.30), ("*TRUTH,*", 3.31, 3.69), ("your", 3.89, 4.02), ("tree", 4.03, 4.35), ("*GROWS*", 4.36, 4.58),
     ("a", 4.59, 4.62), ("little", 4.63, 4.92), ("taller.", 4.93, 5.33),
     ("The", 5.74, 5.82), ("*MAYOR'S*", 5.83, 6.16), ("tree", 6.17, 6.37), ("goes", 6.38, 6.57), ("all", 6.58, 6.85), ("the", 6.86, 6.91),
     ("way", 6.92, 7.06), ("past", 7.07, 7.34), ("the", 7.35, 7.41), ("^CLOUDS.^", 7.42, 7.94),
     ("The", 8.27, 8.35), ("*BAKER'S*", 8.36, 8.67), ("tree", 8.68, 8.96), ("has", 8.97, 9.07), ("a", 9.08, 9.12), ("*SLIDE*", 9.13, 9.57),
     ("that's", 9.58, 9.76), ("three", 9.77, 10.00), ("miles", 10.01, 10.34), ("*LONG.*", 10.35, 10.75),
     ("Kids", 11.12, 11.33), ("*RACE*", 11.34, 11.64), ("to", 11.65, 11.74), ("the", 11.75, 11.82), ("top", 11.83, 12.05),
     ("every", 12.12, 12.37), ("morning", 12.38, 12.67), ("just", 12.68, 12.89), ("to", 12.90, 12.96), ("wave", 12.97, 13.15), ("at", 13.16, 13.25),
     ("^AIRPLANES.^", 13.26, 13.82),
     ("But", 14.26, 14.42), ("*MAX'S*", 14.43, 14.83), ("treehouse", 14.84, 15.27), ("was", 15.28, 15.42), ("!TINY.!", 15.43, 15.88),
     ("Like,", 16.16, 16.35), ("really", 16.58, 16.96), ("!TINY.!", 16.97, 17.30),
     ("His", 17.76, 17.92), ("tree", 17.93, 18.09), ("was", 18.10, 18.23), ("so", 18.24, 18.45), ("!SHORT,!", 18.46, 18.81),
     ("the", 18.98, 19.05), ("*SQUIRRELS*", 19.06, 19.55), ("laughed", 19.56, 19.89), ("at it.", 19.90, 20.14),
     ("Because", 20.50, 20.74), ("Max", 20.75, 21.07), ("had", 21.08, 21.16), ("told", 21.17, 21.38), ("a", 21.39, 21.41), ("lot", 21.42, 21.71),
     ("of", 21.72, 21.79), ("!LIES.!", 21.80, 22.25),
     ("He", 22.61, 22.70), ("said", 22.71, 22.85), ("he", 22.86, 22.91), ("did", 22.92, 23.02), ("his", 23.03, 23.14), ("*HOMEWORK.*", 23.15, 23.57),
     ("He", 23.84, 23.93), ("!DIDN'T.!", 23.94, 24.27),
     ("He", 24.63, 24.72), ("said", 24.73, 24.88), ("his", 24.89, 25.01), ("*DOG*", 25.02, 25.33), ("ate", 25.34, 25.43), ("the", 25.44, 25.50),
     ("*COOKIES.*", 25.51, 25.95),
     ("The", 26.26, 26.35), ("dog", 26.36, 26.67), ("was", 26.68, 26.81), ("a", 26.82, 26.85), ("!GOLDFISH.!", 26.86, 27.46),
     ("So", 28.02, 28.18), ("one", 28.19, 28.34), ("morning,", 28.35, 28.62), ("Max", 28.82, 29.10), ("climbed", 29.11, 29.41), ("down", 29.42, 29.69),
     ("and", 29.70, 29.80), ("told", 29.81, 29.98), ("the", 29.99, 30.07), ("*WHOLE*", 30.08, 30.37), ("town", 30.38, 30.67),
     ("*EVERYTHING.*", 30.68, 31.26),
     ("!EVERY.!", 31.65, 32.13), ("!SINGLE.!", 32.21, 32.72), ("!LIE.!", 32.82, 33.32),
     ("The", 33.75, 33.83), ("ground", 33.84, 34.19), ("started", 34.20, 34.46), ("to", 34.47, 34.53), ("!SHAKE.!", 34.54, 34.86),
     ("His", 35.17, 35.37), ("tree", 35.38, 35.55), ("*SHOT UP*", 35.56, 35.89), ("so", 35.90, 36.09), ("*FAST*", 36.10, 36.46), ("it", 36.47, 36.57),
     ("passed", 36.58, 36.86), ("the", 36.87, 36.93), ("*MAYOR'S.*", 36.94, 37.35),
     ("And", 37.70, 37.85), ("now", 37.86, 38.12), ("Max", 38.13, 38.43), ("has", 38.44, 38.59), ("the", 38.60, 38.68), ("^TALLEST^", 38.69, 39.12),
     ("treehouse", 39.13, 39.51), ("in", 39.52, 39.60), ("town.", 39.61, 39.94),
     ("But", 40.23, 40.35), ("he", 40.36, 40.41), ("has", 40.42, 40.54), ("to", 40.55, 40.61), ("wake", 40.62, 40.79), ("up", 40.80, 40.90),
     ("an", 40.91, 41.00), ("*HOUR*", 41.05, 41.47), ("*EARLY*", 41.48, 41.75), ("just to", 41.76, 41.83), ("climb", 41.84, 42.11),
     ("down", 42.12, 42.31), ("for", 42.32, 42.41), ("!SCHOOL.!", 42.42, 42.85)]

Y, R, C = "#FFD93B", "#FF4B4B", "#5CE1FF"


def styled(word):
    for mark, col in (("*", Y), ("!", R), ("^", C)):
        if word.startswith(mark) and word.endswith(mark) and len(word) > 2:
            return word[1:-1], col
    return word, None


def build_captions():
    """1-2 words per caption (keywords alone), the way Baseplate / Gneef pace them."""
    caps = []
    i = 0
    while i < len(W):
        w, t0, t1 = W[i]
        text, col = styled(w)
        group = [[text, col]]
        end = t1
        j = i + 1
        if col is None and j < len(W):
            w2, s2, e2 = W[j]
            t2, c2 = styled(w2)
            lead = len(text) <= 4 and c2 is not None and len(t2) <= 10      # "a TREEHOUSE", "the CLOUDS"
            if (lead or (c2 is None and len(text) + len(t2) <= 11)) and s2 - t1 < 0.12 and not text.endswith((".", ",", "?")):
                group.append([t2, None])
                end = e2
                j += 1
        caps.append({"t": t0, "words": group, "end": end})
        i = j
    out = []
    for k, c in enumerate(caps):
        nxt = caps[k + 1]["t"] if k + 1 < len(caps) else DURATION
        out.append({"t": round(c["t"], 3), "words": c["words"]})
        if nxt - c["end"] > 0.45:  # blank during real pauses
            out.append({"t": round(c["end"] + 0.25, 3), "words": []})
    return out


# ------------------------------------------------------------------ cast
def P(on, shape, size, pos, color, rot=None, mat=None, show=None):
    d = {"on": on, "shape": shape, "size": size, "pos": pos, "color": color}
    if rot:
        d["rot"] = rot
    if mat:
        d["mat"] = mat
    if show:
        d["show"] = show
    return d


def hair_short(c):
    return [P("Head", "Block", [1.32, 0.34, 1.32], [0, 0.56, 0.02], c), P("Head", "Block", [1.32, 0.95, 0.30], [0, 0.17, 0.52], c),
            P("Head", "Block", [0.26, 0.6, 1.2], [-0.56, 0.28, 0.08], c), P("Head", "Block", [0.26, 0.6, 1.2], [0.56, 0.28, 0.08], c),
            P("Head", "Block", [1.32, 0.22, 0.30], [0, 0.47, -0.52], c)]


def hair_messy(c):
    return hair_short(c) + [P("Head", "Block", [0.45, 0.3, 0.45], [-0.3, 0.75, -0.2], c, [0, 25, 15]),
                            P("Head", "Block", [0.45, 0.3, 0.45], [0.25, 0.76, 0.1], c, [10, -20, -12]),
                            P("Head", "Block", [0.5, 0.22, 0.35], [-0.25, 0.4, -0.56], c, [0, 0, -12])]


def hair_long(c):
    return hair_short(c) + [P("Head", "Block", [1.4, 1.5, 0.35], [0, -0.25, 0.55], c), P("Head", "Block", [0.3, 1.3, 0.9], [-0.6, -0.15, 0.2], c),
                            P("Head", "Block", [0.3, 1.3, 0.9], [0.6, -0.15, 0.2], c)]


def hair_bun(c):
    return hair_short(c) + [P("Head", "Ball", [0.75, 0.75, 0.75], [0, 0.75, 0.45], c)]


def cap(c, brim=None):
    return [P("Head", "Block", [1.36, 0.42, 1.36], [0, 0.62, 0.0], c), P("Head", "Block", [1.2, 0.1, 0.6], [0, 0.45, -0.85], brim or c)]


def squirrel_parts(fur, belly):
    return [P("Head", "Block", [0.35, 0.5, 0.2], [-0.42, 0.75, 0.1], fur, [0, 0, 12]), P("Head", "Block", [0.35, 0.5, 0.2], [0.42, 0.75, 0.1], fur, [0, 0, -12]),
            P("Head", "Block", [0.2, 0.3, 0.1], [-0.42, 0.72, 0.0], (240, 170, 170)), P("Head", "Block", [0.2, 0.3, 0.1], [0.42, 0.72, 0.0], (240, 170, 170)),
            P("Torso", "Block", [1.4, 1.5, 0.06], [0, -0.1, -0.52], belly),
            P("Torso", "Block", [1.4, 1.6, 1.2], [0, -0.4, 1.3], fur, [25, 0, 0]), P("Torso", "Block", [1.6, 1.8, 1.3], [0, 1.2, 2.0], fur, [-10, 0, 0]),
            P("Torso", "Block", [1.5, 1.3, 1.2], [0, 2.5, 1.85], fur, [-35, 0, 0])]


SKIN = {"a": [255, 204, 153], "b": [234, 184, 146], "c": [200, 150, 110], "d": [160, 110, 80], "e": [110, 75, 55]}
PAPER_SHOW = [[22.55, 24.7]]
CAST = {
    "max": {"name": "Max", "scale": 0.82, "skin": SKIN["a"], "shirt": [255, 196, 40], "arms": [255, 196, 40], "pants": [50, 80, 150],
            "parts": hair_messy([120, 70, 35]) + [
                P("Torso", "Block", [2.02, 0.28, 1.02], [0, 0.25, 0], [235, 90, 40]), P("Torso", "Block", [2.02, 0.28, 1.02], [0, -0.45, 0], [235, 90, 40]),
                P("Right Arm", "Block", [1.0, 0.05, 1.2], [0, -1.08, -0.35], [252, 252, 248], show=PAPER_SHOW),
                P("Torso", "Block", [1.6, 1.8, 0.6], [0, -0.05, 0.8], [200, 60, 60], show=[[40.2, 99]]),   # backpack for school
                P("Torso", "Block", [0.25, 1.6, 0.3], [-0.6, 0.05, -0.1], [150, 40, 40], show=[[40.2, 99]]),
                P("Torso", "Block", [0.25, 1.6, 0.3], [0.6, 0.05, -0.1], [150, 40, 40], show=[[40.2, 99]])]},
    "w1": {"name": "Neighbour", "scale": 1.0, "skin": SKIN["b"], "shirt": [236, 100, 160], "arms": SKIN["b"], "pants": [60, 60, 70],
           "parts": hair_long([200, 140, 60])},
    "w2": {"name": "Neighbour", "scale": 1.0, "skin": SKIN["d"], "shirt": [60, 170, 90], "arms": [60, 170, 90], "pants": [80, 70, 60],
           "parts": cap([240, 240, 240], [200, 40, 40])},
    "w3": {"name": "Neighbour", "scale": 1.0, "skin": SKIN["b"], "shirt": [140, 140, 150], "arms": [140, 140, 150], "pants": [70, 70, 80],
           "parts": hair_short([215, 215, 215]) + [P("Head", "Block", [0.9, 0.35, 0.1], [0, -0.38, -0.62], [225, 225, 225])]},
    "w4": {"name": "Neighbour", "scale": 0.9, "skin": SKIN["e"], "shirt": [255, 150, 40], "arms": [255, 150, 40], "pants": [40, 40, 50],
           "parts": hair_messy([25, 20, 18])},
    "mom": {"name": "Mom", "scale": 1.0, "skin": SKIN["a"], "shirt": [80, 170, 140], "arms": [80, 170, 140], "pants": [60, 70, 100],
            "parts": hair_long([110, 60, 30])},
    "teacher": {"name": "Teacher", "scale": 1.0, "skin": SKIN["c"], "shirt": [130, 80, 160], "arms": [130, 80, 160], "pants": [50, 50, 60],
                "parts": hair_bun([60, 40, 30]) + [P("Head", "Block", [0.36, 0.04, 0.03], [-0.3, 0.27, -0.655], [30, 30, 30]), P("Head", "Block", [0.36, 0.04, 0.03], [0.3, 0.27, -0.655], [30, 30, 30]), P("Head", "Block", [0.2, 0.04, 0.03], [0, 0.22, -0.655], [30, 30, 30])]},
    "mayor": {"name": "Mayor", "scale": 1.0, "skin": SKIN["b"], "shirt": [32, 32, 38], "arms": [32, 32, 38], "pants": [28, 28, 34],
              "parts": [P("Head", "Cylinder", [1.2, 1.15, 1.15], [0, 1.05, 0], [20, 20, 22], [0, 0, 90]),
                        P("Head", "Cylinder", [0.1, 1.7, 1.7], [0, 0.5, 0], [20, 20, 22], [0, 0, 90]),
                        P("Head", "Cylinder", [0.18, 1.18, 1.18], [0, 0.62, 0], [170, 30, 30], [0, 0, 90]),
                        P("Head", "Block", [0.7, 0.12, 0.08], [0, -0.24, -0.64], [70, 50, 40]),
                        P("Torso", "Block", [0.7, 1.9, 0.06], [0, 0.0, -0.52], [245, 245, 245]),
                        P("Torso", "Block", [0.22, 1.4, 0.06], [0, 0.1, -0.555], [190, 25, 30]),
                        P("Torso", "Block", [2.1, 0.5, 0.4], [0, 0.65, -0.35], [200, 160, 40], [20, 0, 0], "Metal")]},
    "baker": {"name": "Baker", "scale": 1.0, "skin": SKIN["a"], "shirt": [250, 250, 250], "arms": [250, 250, 250], "pants": [60, 60, 70],
              "parts": [P("Head", "Cylinder", [1.1, 1.2, 1.2], [0, 1.0, 0], [255, 255, 255], [0, 0, 90]),
                        P("Head", "Ball", [1.6, 1.0, 1.6], [0, 1.6, 0], [255, 255, 255]),
                        P("Head", "Block", [0.8, 0.14, 0.08], [0, -0.2, -0.64], [90, 60, 40]),
                        P("Torso", "Block", [1.6, 1.8, 0.08], [0, -0.15, -0.53], [240, 240, 235]),
                        P("Left Leg", "Block", [1.02, 0.8, 0.1], [0, 0.6, -0.53], [240, 240, 235]),
                        P("Right Leg", "Block", [1.02, 0.8, 0.1], [0, 0.6, -0.53], [240, 240, 235]),
                        P("Right Arm", "Block", [2.2, 0.12, 1.4], [0, -1.08, -0.55], [190, 190, 195], None, "Metal", [[0, 9.05]]),
                        P("Right Arm", "Ball", [0.9, 0.55, 0.9], [-0.4, -0.85, -0.5], [210, 150, 80], None, None, [[0, 9.05]]),
                        P("Right Arm", "Ball", [0.8, 0.5, 0.8], [0.45, -0.85, -0.6], [190, 120, 60], None, None, [[0, 9.05]])]},
    "k1": {"name": "Kid", "scale": 0.78, "skin": SKIN["b"], "shirt": [220, 50, 50], "arms": [220, 50, 50], "pants": [40, 40, 60], "parts": cap([30, 30, 30])},
    "k2": {"name": "Kid", "scale": 0.78, "skin": SKIN["d"], "shirt": [80, 200, 255], "arms": SKIN["d"], "pants": [230, 230, 230], "parts": hair_long([30, 25, 20])},
    "k3": {"name": "Kid", "scale": 0.76, "skin": SKIN["a"], "shirt": [130, 220, 90], "arms": [130, 220, 90], "pants": [70, 50, 40], "parts": hair_short([230, 200, 120])},
    "s1": {"name": "Squirrel", "scale": 0.36, "skin": [170, 105, 55], "shirt": [170, 105, 55], "arms": [170, 105, 55], "pants": [150, 90, 45],
           "parts": squirrel_parts([170, 105, 55], [235, 200, 160])},
    "s2": {"name": "Squirrel", "scale": 0.34, "skin": [150, 95, 60], "shirt": [150, 95, 60], "arms": [150, 95, 60], "pants": [130, 80, 45],
           "parts": squirrel_parts([150, 95, 60], [230, 195, 150])},
}


# ------------------------------------------------------------------ tracks
def K(t, p, yaw, a=None, f=None, cut=False, look=None):
    d = {"t": t, "p": [round(v, 3) for v in p], "yaw": round(yaw, 2)}
    if a:
        d["a"] = a
    if f:
        d["f"] = f
    if cut:
        d["cut"] = True
    if look:
        d["look"] = look  # eye direction: "left" / "right" / "up"
    return d


CROWD = {  # x, z on the plaza, all facing the soapbox (-Z)
    "w1": (-2.4, 6.0), "mayor": (0.4, 6.0), "baker": (3.0, 6.1),
    "w4": (-3.9, 8.3), "w3": (-1.2, 8.2), "w2": (1.6, 8.2), "mom": (4.1, 8.3),
    "k1": (-2.0, 10.3), "teacher": (0.4, 10.4), "k2": (2.6, 10.3), "k3": (5.0, 10.2),
}
T_CROWD = 29.70


def crowd(cid, extra=()):
    x, z = CROWD[cid]
    return [K(T_CROWD, (x, z), 0, "idle", "neutral", cut=True), K(31.65, (x, z), 0, "shockedPose", "shocked"),
            K(33.75, (x, z), 0, "stumble", "shocked"), K(35.17, (x + 0.01, z), 0, "lookUp", "shocked"),
            K(37.0, (x, z), 0, "lookUp", "happy" if cid not in ("mayor",) else "shocked")] + list(extra)


mx, mz = MAX_TREE
H1, k1 = MAX_H1, MAX_K1
porch_y = H1 + k1 * TINY["platform_t"]
bx, bz, bh, bd = BAKER_TREE
kx, kz, kh, kd = KIDS_TREE
x2, z2, h2 = T2
X1, Z1, H1t = T1
MX, MZ, MH, MD = MAYOR_TREE
px, pz = PICNIC


# baker slide keyframes
def slide_s(t):
    u = max(0.0, min(1.0, (t - 9.05) / (11.2 - 9.05)))
    return 0.30 * u ** 1.45


baker = [K(0, (bx + 5.0, bh + 0.35, bz + 2.2), yaw_towards((bx + 5.0, bz + 2.2), (bx + 10.5, bz + 6.5)), "holdTray", "happy")]
for i in range(13):
    t = 9.05 + i * (11.2 - 9.05) / 12
    s = slide_s(t)
    x, y, z = slide_point(s)
    x2_, _, z2_ = slide_point(min(1, s + 0.01))
    baker.append(K(round(t, 3), (x, y + 0.05, z), yaw_towards((x, z), (x2_, z2_)), "slideSit", "laugh", cut=(i == 0)))
baker += crowd("baker")

TRACKS = {
    "max": [
        K(0, (12.7, -12.6), 180, "idle", "nervous", look="right"),
        K(16.16, (12.7, -12.6), 180, "idle", "nervous"),
        K(20.5, (12.7, -12.6), 180, "idle", "nervous", look="left"),
        K(22.61, (4.0, 27.6), 180, "holdPaper", "smug", cut=True),
        K(24.63, (-15.2, -10.3), 180, "pointLeft", "crumbs", cut=True, look="right"),
        K(28.02, (12.0, -7.0), yaw_towards((12, -7), (5.5, -2)), "walk", "determined", cut=True),
        K(29.65, (5.6, -2.1), yaw_towards((12, -7), (5.5, -2)), "walk", "determined"),
        K(T_CROWD, (0, SOAPBOX_TOP, 0), 180, "speech", "determined", cut=True),
        K(31.65, (0, SOAPBOX_TOP, 0), 180, "speech", "sad"),
        K(33.75, (0, SOAPBOX_TOP, 0), 180, "stumble", "shocked"),
        K(35.17, (0, SOAPBOX_TOP, 0), 180, "lookUp", "shocked"),
        K(36.6, (0, SOAPBOX_TOP, 0), 180, "lookUp", "happy"),
        K(37.70, (mx, porch_y, mz + 1.25 * k1), 180, "proud", "happy", cut=True),
        K(40.23, (mx + 0.2, porch_y, mz + 1.25 * k1), 200, "tired", "tired", cut=True),
        K(41.48, (mx, porch_y - 6.5, mz + MAX_TRUNK_D0 * k1 / 2 + 1.2), 0, "climbDown", "tired", cut=True),
        K(DURATION, (mx, porch_y - 9.0, mz + MAX_TRUNK_D0 * k1 / 2 + 1.2), 0, "climbDown", "tired"),
    ],
    "w1": [K(0, (x2 - 1.25, z2 + 5.0), -90, "talk", "smile"), K(3.69, (x2 - 1.25, z2 + 5.0), -90, "proud", "happy")] + crowd("w1"),
    "w3": [K(0, (x2 + 1.25, z2 + 5.0), 90, "idle", "smile"), K(4.36, (x2 + 1.25, z2 + 5.0), 90, "lookUp", "shocked")] + crowd("w3"),
    "w2": [K(0, (X1 + 1.0, H1t + 0.35, Z1 + 5.6), 180, "wave", "happy")] + crowd("w2"),
    "w4": [K(0, (7, 6), 120, "walk", "smile"), K(14, (7 - 14 * 3.2 * 0.866, 6 + 14 * 3.2 * 0.5), 120, "walk", "smile")] + crowd("w4"),
    "mom": [K(0, (-6, 13), -100, "walk", "neutral"), K(14, (-6 + 14 * 3.0 * 0.985, 13 - 14 * 3.0 * 0.17), -100, "walk", "neutral"),
            K(24.63, (-17.4, -10.1), -90, "handsHips", "angry", cut=True)] + crowd("mom"),
    "teacher": [K(0, (4.0, 30.4), 0, "idle", "neutral"), K(23.84, (4.0, 30.4), 0, "handsHips", "angry")] + crowd("teacher"),
    "mayor": [K(0, (MX, MZ + MD / 2 + 6.5), 180, "proud", "smug")] + crowd("mayor"),
    "baker": baker,
    "k1": [K(11.12 - 0.01, (kx, 13.5, kz + kd / 2 + 1.2), 0, "climb", "determined"), K(12.12, (kx, 16.5, kz + kd / 2 + 1.2), 0, "climb", "determined"),
           K(12.13, (kx - 2.2, kh + 0.35, kz + 6.6), 180, "waveHigh", "happy", cut=True)] + crowd("k1"),
    "k2": [K(11.12 - 0.01, (kx, 8.5, kz + kd / 2 + 1.2), 0, "climb", "happy"), K(12.12, (kx, 11.3, kz + kd / 2 + 1.2), 0, "climb", "happy"),
           K(12.13, (kx, kh + 0.35, kz + 6.9), 180, "waveHigh", "laugh", cut=True)] + crowd("k2"),
    "k3": [K(11.12 - 0.01, (kx, 3.2, kz + kd / 2 + 1.2), 0, "climb", "determined"), K(12.12, (kx, 5.9, kz + kd / 2 + 1.2), 0, "climb", "determined"),
           K(12.13, (kx + 2.2, kh + 0.35, kz + 6.6), 180, "waveHigh", "happy", cut=True)] + crowd("k3"),
    "s1": [K(0, (mx + 2.2, 1.21, mz + 0.6), 180, "idle", "smile"), K(18.98, (mx + 2.2, 1.21, mz + 0.6), 180, "laugh", "laugh"),
           K(T_CROWD, (-5.0, 1.2, 4.6), 0, "idle", "neutral", cut=True), K(31.65, (-5.0, 1.2, 4.6), 0, "shockedPose", "shocked"),
           K(33.75, (-5.0, 1.2, 4.6), 0, "stumble", "shocked"), K(35.17, (-5.0, 1.2, 4.6), 0, "lookUp", "shocked")],
    "s2": [K(0, (mx + 3.0, 1.21, mz + 0.6), 180, "idle", "smile"), K(18.98, (mx + 3.0, 1.21, mz + 0.6), 180, "laugh", "laugh"),
           K(T_CROWD, (-4.2, 1.2, 4.6), 0, "idle", "neutral", cut=True), K(31.65, (-4.2, 1.2, 4.6), 0, "shockedPose", "shocked"),
           K(33.75, (-4.2, 1.2, 4.6), 0, "stumble", "shocked"), K(35.17, (-4.2, 1.2, 4.6), 0, "lookUp", "shocked")],
}


# ------------------------------------------------------------------ shots
def S(t0, t1, frm, to, fov=(70, 70), ease="inOut", shake=0.025, light="day", kick=None, note="", keys=None):
    d = {"t0": t0, "t1": t1, "fov": list(fov), "ease": ease, "shake": shake, "light": light, "note": note}
    if keys:
        d["keys"] = keys
    else:
        d["from"] = {"pos": [round(v, 3) for v in frm[0]], "look": [round(v, 3) for v in frm[1]]}
        d["to"] = {"pos": [round(v, 3) for v in to[0]], "look": [round(v, 3) for v in to[1]]}
    if kick:
        d["kick"] = kick
    return d


def CK(t, pos, look, fov):
    return {"t": round(t, 3), "pos": [round(v, 3) for v in pos], "look": [round(v, 3) for v in look], "fov": fov}


# mayor tilt-up (5.74 -> 8.27)
mayor_z = MZ + MD / 2 + 6.5
tilt = [CK(5.74, (MX + 1.5, 3.0, mayor_z + 9.5), (MX, 5.2, mayor_z), 60), CK(6.25, (MX + 1.6, 3.6, mayor_z + 9.3), (MX, 12, mayor_z - 2), 62),
        CK(6.9, (MX + 3, 40, mayor_z + 16), (MX, 95, MZ), 68), CK(7.55, (MX + 4, 125, mayor_z + 26), (MX, 165, MZ), 70),
        CK(8.27, (MX + 6, 198, mayor_z + 36), (MX, 182, MZ), 70)]

# baker slide follow (9.13 -> 11.12)
slide_keys = []
for i in range(11):
    t = 9.13 + i * (11.12 - 9.13) / 10
    s = slide_s(t)
    bp = slide_point(s)
    back = slide_point(max(0.0, s - 0.028))
    slide_keys.append(CK(t, (back[0] + 1.5, back[1] + 4.8, back[2] + 2.0), (bp[0], bp[1] + 2.0, bp[2]), 72))

# Max's tree growth follow (35.17 -> 37.70)
grow_keys = []
for i in range(26):
    t = 35.17 + i * (37.70 - 35.17) / 25
    H, k = max_tree_state(t)
    top = H + k * 2.4
    off = 9 + 4.4 * k
    lag = 0 if t < GROW_T1 else 0
    grow_keys.append(CK(t, (mx + off, top + 1.5 + 0.8 * k, mz + off), (mx, top - 0.4 * k, mz), 62 if k < 2 else 66))

cxk, cyk, czk = mx + 0.55 * k1, H1 + k1 * (TINY["platform_t"] + 0.25) + 0.55, mz + 1.15 * k1
porch_z = mz + 1.25 * k1
lad_z = mz + MAX_TRUNK_D0 * k1 / 2 + 1.2
SHOTS = [
    S(0.0, 1.25, ((12, 1.3, 17), (-20, 22, -30)), ((10.5, 2.6, 15), (-22, 31, -33)), (78, 76), "out", 0.02,
      note="Hook: low angle across the plaza, the giant treehouse town towering"),
    S(1.25, 2.44, ((X1 + 7, H1t + 3.3, Z1 + 15), (X1 + 1, H1t + 2.6, Z1 + 5.6)), ((X1 + 6, H1t + 3.2, Z1 + 13.4), (X1 + 1, H1t + 2.7, Z1 + 5.6)),
      (50, 46), "out", 0.03, note="Neighbour waves from their treehouse porch"),
    S(2.44, 3.89, ((x2 + 0.8, 4.6, z2 + 17.5), (x2, 4.3, z2 + 5)), ((x2 + 0.5, 4.6, z2 + 16.3), (x2, 4.3, z2 + 5)), (50, 48), "inOut", 0.02,
      note="Two neighbours chatting: 'every time you tell the truth'"),
    S(3.89, 5.74, ((x2 + 2.5, 3.0, z2 + 19), (x2, 13, z2)), ((x2 + 2.3, 3.4, z2 + 18), (x2, 20.5, z2)), (68, 66), "inOut", 0.02, kick=[4.4, 0.35],
      note="Her tree grows a little taller (+5 studs, pop)"),
    S(5.74, 8.27, None, None, (60, 70), "linear", 0.02, keys=tilt, note="Tilt up the mayor's giant tree, through the clouds"),
    S(8.27, 9.13, ((bx + 11.5, bh + 5.3, bz + 7.4), (bx + 5.0, bh + 4.0, bz + 2.2)), ((bx + 11.0, bh + 5.2, bz + 7.0), (bx + 5.0, bh + 4.1, bz + 2.2)), (50, 46), "out", 0.03,
      note="The baker on his porch with fresh bread"),
    S(9.13, 11.12, None, None, (72, 72), "linear", 0.05, keys=slide_keys, note="Follow cam down the 3-mile slide"),
    S(11.12, 12.12, ((kx + 1.6, 1.2, kz + 9.5), (kx, 22, kz + 2.5)), ((kx + 1.6, 1.6, kz + 9.0), (kx, 24, kz + 2.5)), (72, 70), "linear", 0.03,
      note="Kids racing up the ladder, looking up"),
    S(12.12, 14.26, ((kx + 1.5, kh + 2.6, kz + 17.5), (kx, kh + 6.8, kz + 2)), ((kx + 1.3, kh + 2.8, kz + 16.5), (kx, kh + 7.2, kz + 2)), (62, 62),
      "linear", 0.03, note="Over the kids' shoulders: an airplane roars past, they wave"),
    S(14.26, 16.16, ((mx + 0.9, 3.4, mz + 13.5), (mx + 0.9, 2.6, mz + 0.4)), ((mx + 0.9, 3.3, mz + 12.0), (mx + 0.9, 2.6, mz + 0.4)), (55, 52), "inOut", 0.02,
      note="Reveal: Max next to his tiny treehouse"),
    S(16.16, 17.76, ((mx - 0.1, 3.7, mz + 9.0), (mx - 0.2, 3.4, mz + 0.8)), ((mx - 0.15, 3.6, mz + 8.0), (mx - 0.2, 3.4, mz + 0.8)), (44, 40), "out", 0.02, kick=[16.97, 0.5],
      note="'Like, really tiny' punch-in"),
    S(17.76, 18.98, ((mx - 9.5, 2.3, mz + 1.8), (mx - 0.2, 2.6, mz + 0.4)), ((mx - 8.8, 2.3, mz + 1.7), (mx - 0.2, 2.6, mz + 0.4)), (46, 44), "inOut", 0.02,
      note="Mock-heroic low angle: still tiny"),
    S(18.98, 20.50, ((mx + 2.6, 3.1, mz + 5.6), (mx + 2.6, 2.8, mz + 0.6)), ((mx + 2.6, 3.05, mz + 5.0), (mx + 2.6, 2.8, mz + 0.6)), (46, 42), "out", 0.025,
      note="The squirrels laugh at it"),
    S(20.50, 22.61, ((13.15, 3.62, -10.0), (12.7, 3.7, -12.6)), ((13.0, 3.64, -10.5), (12.7, 3.7, -12.6)), (45, 38), "inOut", 0.015,
      note="Max close-up, guilty side-eye"),
    S(22.61, 23.84, ((5.6, 4.7, 24.6), (3.8, 4.0, 30.4)), ((5.4, 4.65, 25.0), (3.8, 4.0, 30.4)), (50, 46), "out", 0.02,
      note="'He said he did his homework' - Max hands over a paper, smug"),
    S(23.84, 24.63, ((5.6, 3.7, 26.4), (4.0, 4.4, 30.4)), ((5.5, 3.7, 26.6), (4.0, 4.4, 30.4)), (42, 36), "out", 0.03, kick=[23.94, 0.5],
      note="'He didn't' - the paper is blank, teacher glares"),
    S(24.63, 26.26, ((px - 1.0, 4.4, pz + 15.0), (px - 1.0, 3.4, pz + 3.5)), ((px - 1.0, 4.35, pz + 14.0), (px - 1.0, 3.4, pz + 3.5)), (50, 48), "inOut", 0.02,
      note="Cookies: crumbs on his face, mom unimpressed"),
    S(26.26, 28.02, ((px + 1.5, 3.75, pz + 4.6), (px + 1.4, 3.4, pz + 0.1)), ((px + 1.48, 3.7, pz + 4.0), (px + 1.4, 3.4, pz + 0.1)), (40, 32), "out", 0.02,
      kick=[26.86, 0.6], note="Whip to the goldfish bowl"),
    S(28.02, 29.70, ((8.4, 1.3, -1.6), (12.0, 3.2, -7.0)), ((3.6, 1.4, 1.3), (5.5, 3.3, -2.1)), (55, 55), "linear", 0.03,
      note="Max marches to the plaza, determined"),
    S(29.70, 31.65, ((6.0, 10.5, 16.5), (0, 4.0, 1.5)), ((5.0, 9.8, 14.5), (0, 4.4, 1.5)), (52, 50), "inOut", 0.02,
      note="Wide over the crowd: Max tells the whole town everything"),
    S(31.65, 32.21, ((-1.3, 5.0, 2.2), (-1.3, 4.3, 8.0)), ((-1.3, 5.0, 2.4), (-1.3, 4.3, 8.0)), (56, 54), "out", 0.03, kick=[31.66, 0.4],
      note="EVERY - crowd shocked"),
    S(32.21, 32.82, ((0.6, 4.7, 2.9), (0.4, 4.8, 6.0)), ((0.6, 4.7, 3.1), (0.4, 4.8, 6.0)), (44, 42), "out", 0.03, kick=[32.22, 0.4],
      note="SINGLE - mayor shocked"),
    S(32.82, 33.75, ((-4.6, 2.75, 2.2), (-4.6, 2.75, 4.6)), ((-4.6, 2.75, 2.35), (-4.6, 2.75, 4.6)), (52, 50), "out", 0.03, kick=[32.83, 0.4],
      note="LIE - squirrels shocked"),
    S(33.75, 35.17, ((-6.5, 7.5, 15.5), (5, 2.5, -8)), ((-6.2, 7.6, 15.0), (5, 2.6, -8)), (62, 62), "linear", 0.45, kick=[33.84, 1.5],
      note="The ground shakes"),
    S(35.17, 37.70, None, None, (62, 66), "linear", 0.12, keys=grow_keys, kick=[35.56, 1.2], note="Max's tree SHOOTS up past the mayor's"),
    S(37.70, 40.23, ((mx + 7.5, porch_y + 3.2, porch_z + 9), (mx, porch_y + 2.6, porch_z - 1)),
      ((mx - 7.5, porch_y + 3.6, porch_z + 9), (mx, porch_y + 2.6, porch_z - 1)), (55, 55), "inOut", 0.02, light="golden",
      note="Golden hour orbit: Max on the tallest treehouse, clouds below"),
    S(40.23, 41.48, ((cxk + 0.2, cyk + 0.55, czk + 3.6), (cxk - 0.15, cyk, czk)), ((cxk + 0.15, cyk + 0.5, czk + 3.0), (cxk - 0.15, cyk, czk)), (46, 42), "out", 0.03,
      light="dawn", note="Dawn: the alarm clock rings"),
    S(41.48, DURATION, ((mx + 4.4, porch_y - 0.4, lad_z + 6.8), (mx, porch_y - 8.8, lad_z - 0.3)),
      ((mx + 4.2, porch_y - 1.0, lad_z + 6.4), (mx, porch_y - 10.5, lad_z - 0.3)), (68, 66), "linear", 0.02, light="dawn",
      note="Max climbs down the endless ladder for school"),
]

LIGHTS = {
    "day": {"clock": 13.6, "sun": [255, 247, 230], "sunPower": 2.7, "ambient": [150, 158, 175], "outdoor": [128, 128, 140],
            "skyTop": [72, 145, 238], "skyBottom": [196, 228, 255], "fog": [200, 226, 255], "fogStart": 260, "fogEnd": 1100,
            "sunDir": [-0.42, 0.82, 0.38], "tint": [255, 255, 255], "saturation": 0.14, "contrast": 0.06, "bright": 0.0},
    "golden": {"clock": 17.4, "sun": [255, 190, 120], "sunPower": 2.6, "ambient": [150, 125, 125], "outdoor": [150, 120, 110],
               "skyTop": [90, 120, 210], "skyBottom": [255, 185, 120], "fog": [255, 200, 150], "fogStart": 300, "fogEnd": 1300,
               "sunDir": [-0.8, 0.3, 0.52], "tint": [255, 238, 215], "saturation": 0.18, "contrast": 0.08, "bright": 0.0},
    "dawn": {"clock": 5.9, "sun": [190, 190, 255], "sunPower": 1.1, "ambient": [105, 110, 165], "outdoor": [80, 90, 140],
             "skyTop": [20, 25, 70], "skyBottom": [120, 100, 170], "fog": [90, 90, 150], "fogStart": 120, "fogEnd": 700,
             "sunDir": [0.6, 0.15, -0.5], "tint": [205, 210, 255], "saturation": -0.05, "contrast": 0.08, "bright": -0.02},
}

SFX = {
    "whoosh": [s["t0"] for s in SHOTS[1:] if s["t0"] not in (32.21, 32.82)],
    "pop": [4.40, 16.97, 26.86],
    "hit": [31.66, 32.22, 32.83],
    "boom": [33.75],
    "rumble": [[33.75, 37.3]],
    "rise": [[35.17, 37.3]],
    "plane": [[11.9, 14.4]],
    "alarm": [[40.25, 41.45]],
    "slide": [[9.1, 11.1]],
}

story = {"title": TITLE, "duration": DURATION, "voice": "Adam (ElevenLabs) at 1.3x", "captions": build_captions(),
         "faces": FACES, "cast": CAST, "tracks": TRACKS, "shots": SHOTS, "lights": LIGHTS, "sfx": SFX}
for path in ("story.json",):
    with open(os.path.join(ROOT, path), "w") as f:
        json.dump(story, f, indent=1)
print("shots", len(SHOTS), "captions", len(story["captions"]))
