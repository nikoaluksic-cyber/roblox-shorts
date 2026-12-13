"""Cast lineup: render every character of a story side by side (front, back, 3/4 and close-ups) on a plain baseplate,
so clothing/hair/accessory detail can be checked before the video is made.

    python3 scripts/lineup.py stories/<id> [time_for_prop_visibility]

Writes <story>/lineup/lineup.jpg (front + back rows) and per-character close-ups lineup/<cid>.jpg.
"""
import json, os, subprocess, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.path.abspath(sys.argv[1])
tprop = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
s = json.load(open(os.path.join(d, "story.json")))
ids = [c for c in s["cast"]]
gap = 4.0
xs = {cid: (i - (len(ids) - 1) / 2) * gap for i, cid in enumerate(ids)}
work = os.path.join(d, "lineup")
os.makedirs(work, exist_ok=True)
tmp = os.path.join(work, "_story")
os.makedirs(tmp, exist_ok=True)

# each still is its own 1-second shot so we can cut between angles; times = i + 0.5
shots, labels = [], []
span = gap * len(ids)
def add(label, pos, look, fov):
    i = len(shots)
    shots.append({"t0": float(i), "t1": float(i + 1), "fov": [fov, fov], "ease": "inOut", "shake": 0, "light": "day",
                  "from": {"pos": pos, "look": look}, "to": {"pos": pos, "look": look}})
    labels.append(label)
add("front", [0, 3.2, -span * 0.9], [0, 2.6, 0], 60)
add("back", [0, 3.2, span * 0.9], [0, 2.6, 0], 60)
for cid in ids:
    x = xs[cid]
    sc = s["cast"][cid].get("scale", 1)
    add(cid + "_front", [x + 3.0 * sc, 3.4 * sc, -10 * sc], [x, 2.5 * sc, 0], 40)
    add(cid + "_back", [x - 3.4 * sc, 3.8 * sc, 10 * sc], [x, 2.5 * sc, 0], 40)
    add(cid + "_face", [x + 1.2 * sc, 4.6 * sc, -4.6 * sc], [x, 4.3 * sc, 0], 40)
n = len(shots)
tracks = {}
for cid in ids:
    # stand still; props whose show-window includes tprop are visible because the clock is offset below
    tracks[cid] = [{"t": 0, "p": [xs[cid], 0, 0], "yaw": 0, "a": "idle", "f": "smile"},
                   {"t": n, "p": [xs[cid], 0, 0], "yaw": 0, "a": "idle", "f": "smile"}]
# props with show windows: strip them to "always visible" if they are visible at tprop, else hide
cast = json.loads(json.dumps(s["cast"]))
for c in cast.values():
    keep = []
    for p in c.get("parts", []):
        sh = p.pop("show", None)
        if sh and not any(a <= tprop < b for a, b in sh):
            continue
        keep.append(p)
    c["parts"] = keep
story = dict(s, duration=float(n), captions=[], cast=cast, tracks=tracks, shots=shots, sfx={}, qa_ok=[])
json.dump(story, open(os.path.join(tmp, "story.json"), "w"))
json.dump({"parts": [{"s": "Block", "p": [0, -0.5, 0], "z": [400, 1, 400], "c": [98, 165, 72], "m": "Grass"}], "groups": {}},
          open(os.path.join(tmp, "map.json"), "w"))
times = ",".join(f"{i + 0.5}" for i in range(n))
subprocess.run(["node", os.path.join(ROOT, "preview", "render.mjs"), "--story", os.path.relpath(tmp, ROOT), "--stills", times, work],
               check=True, cwd=ROOT)
from PIL import Image
ims = [Image.open(os.path.join(work, f"t{i + 0.5:.2f}.jpg")) for i in range(n)]
w, h = 540, 960
sheet = Image.new("RGB", (w * 2, h), (0, 0, 0))
sheet.paste(ims[0].resize((w, h)), (0, 0)); sheet.paste(ims[1].resize((w, h)), (w, 0))
sheet.save(os.path.join(work, "lineup.jpg"), quality=88)
cw, chh = 360, 640
per = Image.new("RGB", (cw * 3, chh * len(ids)), (0, 0, 0))
for k, cid in enumerate(ids):
    for j in range(3):
        per.paste(ims[2 + k * 3 + j].resize((cw, chh)), (j * cw, k * chh))
per.save(os.path.join(work, "closeups.jpg"), quality=85)
for f in os.listdir(work):
    if f.startswith("t") and f.endswith(".jpg"):
        os.remove(os.path.join(work, f))
shutil.rmtree(tmp)
print("lineup:", os.path.join(work, "lineup.jpg"), os.path.join(work, "closeups.jpg"))
