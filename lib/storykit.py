"""Story toolkit for stories/<id>/story.py.

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'lib'))
    from storykit import *
    st = Story(__file__)            # loads words.json (made by `python3 lib/build.py voice <dir>`)
    t = st.at("TRUTH")              # start time (s, at 1.3x) of the first word containing TRUTH
    ... CAST, TRACKS, SHOTS, SFX ...
    st.save(CAST, TRACKS, SHOTS, SFX)

Caption markup in script.txt: *WORD* yellow, !WORD! red, ^WORD^ cyan (several words: *SHOT UP*).
"""
import json, os, math, re, sys
from geom import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faces import FACES

Y, R, C = "#FFD93B", "#FF4B4B", "#5CE1FF"
POSES = ["idle", "raiseRight", "dive", "walk", "talk", "proud", "speech", "handsHips", "holdTray", "slideSit", "climb", "climbDown", "wave", "waveHigh",
         "laugh", "holdPaper", "sit", "sitShock", "snip", "pointLeft", "stumble", "shockedPose", "lookUp", "tired", "dogStand", "dogDrink", "dogWalk", "clap", "kick", "dance", "worm", "hipBump", "yawn", "chug", "burp", "holdBelly", "backflip"]


def styled(word):
    for mark, col in (("*", Y), ("!", R), ("^", C)):
        if word.startswith(mark) and word.endswith(mark) and len(word) > 2:
            return word[1:-1], col
    return word, None


def build_captions(W, duration):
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
            lead = len(text) <= 4 and c2 is not None and len(t2) <= 10
            if (lead or (c2 is None and len(text) + len(t2) <= 11)) and s2 - t1 < 0.12 and not text.endswith((".", ",", "?", "!")):
                group.append([t2, None])
                end = e2
                j += 1
        # owner's rule: captions are ALWAYS white with a black outline - markup only decides the pacing (keywords alone)
        group = [[g[0], None] for g in group]
        caps.append({"t": t0, "words": group, "end": end})
        i = j
    out = []
    for k, c in enumerate(caps):
        nxt = caps[k + 1]["t"] if k + 1 < len(caps) else duration
        out.append({"t": round(c["t"], 3), "words": c["words"]})
        if nxt - c["end"] > 0.45:
            out.append({"t": round(c["end"] + 0.25, 3), "words": []})
    return out


# ------------------------------------------------------------------ cast helpers (accessories are R6-relative, scaled by the character)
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


def person(name, skin="a", shirt=(200, 60, 60), arms=None, pants=(50, 60, 90), scale=1.0, parts=()):
    sk = SKIN[skin] if isinstance(skin, str) else list(skin)
    return {"name": name, "scale": scale, "skin": sk, "shirt": list(shirt), "arms": list(arms) if arms else list(shirt),
            "pants": list(pants), "parts": list(parts)}


# ------------------------------------------------------------------ tracks: K(t, (x,z) or (x,y,z), yaw, pose, face, cut, look)
def K(t, p, yaw, a=None, f=None, cut=False, look=None, frz=False):
    """frz=True: hold this pose perfectly still (frozen people, statues) until the next key - no cycling, no blinking"""
    d = {"t": t, "p": [round(v, 3) for v in p], "yaw": round(yaw, 2)}
    if frz:
        d["frz"] = True
    if a:
        d["a"] = a
    if f:
        d["f"] = f
    if cut:
        d["cut"] = True
    if look:
        d["look"] = look  # eye direction: "left" / "right" / "up"
    return d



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




LIMB_SIZE = {"Torso": (2, 2, 1), "Left Arm": (1, 2, 1), "Right Arm": (1, 2, 1), "Left Leg": (1, 2, 1), "Right Leg": (1, 2, 1),
             "Head": (1.2, 1.2, 1.2)}


def unfight(parts):
    """No flickering clothes: when a clothing block shares a surface (within 0.012 studs) with the body part or an
    earlier piece on the same limb (a watch on a cuff, skin hands on a sleeve), the later piece grows by 0.03 on that
    axis so it always draws cleanly on top.  Rotated parts and non-blocks are left alone."""
    placed = {}
    for p in parts:
        if p.get("shape") != "Block" or p.get("rot"):
            continue
        on = p["on"]
        prev = placed.setdefault(on, [((0, 0, 0), LIMB_SIZE.get(on, (1, 2, 1)))] if on in LIMB_SIZE and on != "Head" else [])
        for _ in range(4):
            grown = False
            for (q, qs) in prev:
                lo = [p["pos"][i] - p["size"][i] / 2 for i in range(3)]
                hi = [p["pos"][i] + p["size"][i] / 2 for i in range(3)]
                qlo = [q[i] - qs[i] / 2 for i in range(3)]
                qhi = [q[i] + qs[i] / 2 for i in range(3)]
                if any(hi[i] <= qlo[i] or qhi[i] <= lo[i] for i in range(3)):
                    continue
                for i in range(3):
                    if abs(lo[i] - qlo[i]) < 0.012 or abs(hi[i] - qhi[i]) < 0.012:
                        p["size"][i] = round(p["size"][i] + 0.03, 4)
                        grown = True
            if not grown:
                break
        prev.append((tuple(p["pos"]), tuple(p["size"])))
    return parts


class Story:
    def __init__(self, story_file):
        self.dir = os.path.dirname(os.path.abspath(story_file))
        self.meta = json.load(open(os.path.join(self.dir, "meta.json")))
        wj = json.load(open(os.path.join(self.dir, "words.json")))
        self.W = [tuple(w) for w in wj["words"]]
        self.audio_duration = wj["duration"]
        self.duration = round(self.audio_duration + 0.6, 2)

    def _find(self, word, n=1):
        k = 0
        for i, (w, t0, t1) in enumerate(self.W):
            if word.lower() in styled(w)[0].lower():
                k += 1
                if k == n:
                    return i
        raise KeyError(f"word {word!r} #{n} not in narration")

    def t(self, word, n=1):
        """start time of the n-th word that IS `word` (case/punctuation ignored).  Prefer this over at():
        at("so") also matches "someone", at("and") matches "Grandma"."""
        norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
        k = 0
        for w, t0, t1 in self.W:
            for part in styled(w)[0].split():
                if norm(part) == norm(word):
                    k += 1
                    if k == n:
                        return t0
        raise KeyError(f"exact word {word!r} #{n} not in narration")

    def wi(self, i):
        """start time of word number i (0-based, as listed by `python3 -c` on words.json)"""
        return self.W[i][1]

    def at(self, word, n=1):
        """start time of the n-th word CONTAINING `word` (substring!  see t())"""
        return self.W[self._find(word, n)][1]

    def end(self, word, n=1):
        return self.W[self._find(word, n)][2]

    def sentences(self):
        """[(start, end, text)] split at . ! ? - handy for planning one shot per beat"""
        out, cur, t0 = [], [], None
        for w, a, b in self.W:
            t0 = a if t0 is None else t0
            cur.append(styled(w)[0])
            if cur[-1].endswith((".", "!", "?")):
                out.append((t0, b, " ".join(cur)))
                cur, t0 = [], None
        if cur:
            out.append((t0, self.W[-1][2], " ".join(cur)))
        return out

    def save(self, cast, tracks, shots, sfx, lights=None, qa_ok=()):
        """qa_ok: [(who, t0, t1, why)] windows where lib/qa.py may ignore overlaps for that character ("camera" for
        the camera) - e.g. a hug, climbing a ladder, sitting in a car.  Keep it rare."""
        for cid, keys in tracks.items():
            keys.sort(key=lambda k: k["t"])
            # leaving or entering the stage (park position far away) is always a cut, never a walk across the map
            far = lambda k: math.hypot(k["p"][0], k["p"][-1]) > 250
            for prev, k in zip(keys, keys[1:]):
                if far(prev) != far(k):
                    k["cut"] = True
            assert cid in cast, f"track for unknown cast member {cid}"
            for k in keys:
                assert k.get("a") in (None, *POSES), f"unknown pose {k.get('a')} for {cid}"
                assert k.get("f") in (None, *FACES), f"unknown face {k.get('f')} for {cid}"
        for c in cast.values():
            c["parts"] = unfight([dict(p, size=list(p["size"]), pos=list(p["pos"])) for p in c.get("parts", [])])
        shots = sorted(shots, key=lambda s: s["t0"])
        assert shots[0]["t0"] == 0, "first shot must start at 0"
        for a, b in zip(shots, shots[1:]):
            assert abs(a["t1"] - b["t0"]) < 1e-6, f"gap/overlap between shots at {a['t1']} / {b['t0']}"
        assert abs(shots[-1]["t1"] - self.duration) < 0.05, f"last shot must end at duration {self.duration}"
        story = {"title": self.meta["title"], "duration": self.duration, "voice": "Adam (ElevenLabs)",
                 "captions": build_captions(self.W, self.duration), "faces": FACES, "cast": cast, "tracks": tracks,
                 "shots": shots, "lights": lights or LIGHTS, "sfx": sfx, "qa_ok": [list(q) for q in qa_ok]}
        with open(os.path.join(self.dir, "story.json"), "w") as f:
            json.dump(story, f, indent=1)
        print("shots", len(shots), "captions", len(story["captions"]), "duration", self.duration)
