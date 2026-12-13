"""Automatic physical-sanity checks for a story (run by `build.py story` and `build.py check`).

  python3 lib/qa.py stories/<id>

Finds the things that look broken on screen:
  - two characters overlapping (walking into / through each other)
  - a character's body inside a solid part (walking through a mailbox, lamp, wall, tree trunk...)
  - a sign or prop poking into another part (sign through a pole)
  - the camera inside a part or a character
  - a solid part or character blocking the line from the camera to what the shot looks at
Each problem is printed with its time and what is involved. Exit code 1 if there are problems.

Allowed exceptions go in story.py:  st.save(..., qa_ok=[("leo", 16.4, 17.9, "climbing the ladder"), ("camera", 3.0, 3.5, "")])
A who of "camera" silences camera problems in that window.  Parts in animated groups are ignored (they move).
"""
import json, math, os, sys

LIB = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LIB)
from geom import euler_matrix

STEP = 0.1
PARKED = 250          # characters further than this from the origin are parked off-stage
BODY_R = 0.8          # torso half-width (studs, scale 1); two characters need 2*BODY_R*avg(scale) between centres
BODY_H = 5.0


def aabb(p):
    """world axis-aligned box of a part (rotation included)"""
    hx, hy, hz = (v / 2 for v in p["z"])
    if p["s"] == "Cylinder":          # Roblox cylinders: axis along X, size (h, d, d)
        pass
    R = euler_matrix(p.get("r", (0, 0, 0)))
    ext = [abs(R[i][0]) * hx + abs(R[i][1]) * hy + abs(R[i][2]) * hz for i in range(3)]
    c = p["p"]
    return [c[i] - ext[i] for i in range(3)], [c[i] + ext[i] for i in range(3)]


def eval_track(keys, t):
    i = 0
    while i + 1 < len(keys) and keys[i + 1]["t"] <= t:
        i += 1
    k = keys[i]
    p3 = lambda p: list(p) if len(p) == 3 else [p[0], 0.0, p[1]]
    pos = p3(k["p"])
    if i + 1 < len(keys) and not keys[i + 1].get("cut") and t > k["t"]:
        n = keys[i + 1]
        u = min(1, (t - k["t"]) / max(1e-6, n["t"] - k["t"]))
        q = p3(n["p"])
        pos = [a + (b - a) * u for a, b in zip(pos, q)]
    if t < keys[0]["t"]:
        pos = p3(keys[0]["p"])
    return pos


def key_state(keys, t):
    """yaw (interpolated like the engine) and the pose name in effect at t"""
    i = 0
    while i + 1 < len(keys) and keys[i + 1]["t"] <= t:
        i += 1
    k = keys[i]
    yaw = k["yaw"]
    if i + 1 < len(keys) and not keys[i + 1].get("cut") and t > k["t"]:
        n = keys[i + 1]
        u = min(1, (t - k["t"]) / max(1e-6, n["t"] - k["t"]))
        yaw = k["yaw"] + (((n["yaw"] - k["yaw"] + 540) % 360) - 180) * u
    a = None
    for j in range(i + 1):
        a = keys[j].get("a", a)
    return yaw, a or "idle"


def ease(u, kind):
    if kind == "linear":
        return u
    if kind == "out":
        return 1 - (1 - u) ** 2
    if kind == "in":
        return u * u
    return u * u * (3 - 2 * u)


def cam_at(shot, t):
    if shot.get("keys"):
        ks = shot["keys"]
        i = 0
        while i + 1 < len(ks) and ks[i + 1]["t"] <= t:
            i += 1
        a = ks[i]
        b = ks[min(i + 1, len(ks) - 1)]
        u = 0 if b["t"] == a["t"] else min(1, max(0, (t - a["t"]) / (b["t"] - a["t"])))
        return ([x + (y - x) * u for x, y in zip(a["pos"], b["pos"])], [x + (y - x) * u for x, y in zip(a["look"], b["look"])])
    u = ease(min(1, max(0, (t - shot["t0"]) / max(1e-6, shot["t1"] - shot["t0"]))), shot.get("ease", "inOut"))
    f, to = shot["from"], shot["to"]
    return ([x + (y - x) * u for x, y in zip(f["pos"], to["pos"])], [x + (y - x) * u for x, y in zip(f["look"], to["look"])])


def seg_hits_box(a, b, lo, hi):
    """does segment a->b pass through box lo..hi?  returns entry fraction or None"""
    t0, t1 = 0.0, 1.0
    for i in range(3):
        d = b[i] - a[i]
        if abs(d) < 1e-9:
            if a[i] < lo[i] or a[i] > hi[i]:
                return None
        else:
            u0, u1 = (lo[i] - a[i]) / d, (hi[i] - a[i]) / d
            if u0 > u1:
                u0, u1 = u1, u0
            t0, t1 = max(t0, u0), min(t1, u1)
            if t0 > t1:
                return None
    return t0


def inside(pt, lo, hi, pad=0.0):
    return all(lo[i] - pad <= pt[i] <= hi[i] + pad for i in range(3))


def run(d):
    story = json.load(open(os.path.join(d, "story.json")))
    mp = json.load(open(os.path.join(d, "map.json")))
    ok = story.get("qa_ok", [])

    def allowed(who, t):
        return any((w == who or w == "*") and a - 1e-6 <= t <= b + 1e-6 for w, a, b, *_ in ok)

    statics = []
    for p in mp["parts"]:
        if p.get("g") or p.get("cloud") or p["z"][0] > 300 or p["z"][2] > 300:
            continue
        lo, hi = aabb(p)
        if hi[1] < 0.45:          # ground cover, roads, sidewalks, low steps: walkable
            continue
        if p["m"] in ("Glass",) and min(p["z"]) < 0.3:   # window panes sit on walls
            continue
        statics.append((p, lo, hi))
    solid = [(p, lo, hi) for p, lo, hi in statics if p["s"] != "Ball" or p["z"][0] < 6]   # big leaf balls are see-through-ish canopy
    probs = []

    # ---- signs / text boards poking into other parts
    for p, lo, hi in statics:
        if "txt" not in p:
            continue
        for q, lo2, hi2 in statics:
            if q is p or "txt" in q:
                continue
            pen = [min(hi[i], hi2[i]) - max(lo[i], lo2[i]) for i in range(3)]
            if min(pen) > 0.06:
                probs.append(f"map: sign '{p['txt']['text']}' at {p['p']} cuts into a {q['s']} at {q['p']} (size {q['z']})")
                break

    cast = story["cast"]
    tracks = story["tracks"]
    D = story["duration"]
    n = int(D / STEP) + 1
    last = {}

    def report(key, t, msg):
        # merge repeated reports into one line per problem
        if key in last and t - last[key][1] <= STEP * 1.5:
            last[key][1] = t
        else:
            if key in last:
                probs.append(last[key][2].format(t0=last[key][0], t1=last[key][1]))
            last[key] = [t, t, msg]

    for i in range(n):
        t = round(i * STEP, 3)
        pos = {}
        for cid, keys in tracks.items():
            p = eval_track(keys, t)
            if math.hypot(p[0], p[2]) < PARKED:
                pos[cid] = p
        ids = list(pos)
        # character vs character
        for a in range(len(ids)):
            for b in range(a + 1, len(ids)):
                ca, cb = ids[a], ids[b]
                pa, pb = pos[ca], pos[cb]
                sa, sb = cast[ca].get("scale", 1), cast[cb].get("scale", 1)
                if abs(pa[1] - pb[1]) > BODY_H * min(sa, sb) * 0.8:
                    continue
                need = 2.2 * (sa + sb)   # owner: arms must never touch -> 4.4 studs between two adults (R6 arms stick out 2 studs)
                dist = math.hypot(pa[0] - pb[0], pa[2] - pb[2])
                if dist < need and not (allowed(ca, t) or allowed(cb, t)):
                    report(("cc", ca, cb), t, f"{{t0:.1f}}-{{t1:.1f}}s: {ca} and {cb} overlap ({dist:.2f} apart, need {need:.2f})")
        # character vs map: the real R6 footprint, facing-aware (arms reach 2 studs to each side, body 0.5 deep)
        for cid, p in pos.items():
            s = cast[cid].get("scale", 1)
            yaw, anim = key_state(tracks[cid], t)
            yr = math.radians(yaw)
            fwd = (-math.sin(yr), -math.cos(yr))
            right = (-fwd[1], fwd[0])
            pts = [(0.0, 0.0)] + [(sx * 1.85 * s, 0.0) for sx in (-1, 1)] + [(0.0, sz * 0.45 * s) for sz in (-1, 1)]
            y0, y1 = p[1] + 0.5 * s, p[1] + BODY_H * s * 0.9
            hit = None
            for q, lo, hi in solid:
                if hi[1] <= y0 or lo[1] >= y1:
                    continue
                for ox, oz in pts:
                    x = p[0] + right[0] * ox + fwd[0] * oz
                    z = p[2] + right[1] * ox + fwd[1] * oz
                    pen = min(x - lo[0], hi[0] - x, z - lo[2], hi[2] - z)
                    if pen > 0.12:
                        hit = q
                        break
                if hit:
                    break
            if hit and not allowed(cid, t):
                report(("cm", cid, id(hit)), t, f"{{t0:.1f}}-{{t1:.1f}}s: {cid} at ({p[0]:.1f},{p[1]:.1f},{p[2]:.1f}) (body or arms) is inside a {hit['s']} {hit['m']} part at {hit['p']} size {hit['z']}")
            # climbing must face the ladder / wall (owner: "why is she climbing it backwards?")
            if anim in ("climb", "climbDown"):
                fx, fz = p[0] + fwd[0] * 1.2 * s, p[2] + fwd[1] * 1.2 * s
                ym = p[1] + BODY_H * s * 0.5
                near = any(lo[0] - 0.5 < fx < hi[0] + 0.5 and lo[2] - 0.5 < fz < hi[2] + 0.5 and lo[1] - 2 < ym < hi[1] + 2
                           for q, lo, hi in statics)
                if not near:
                    report(("climb", cid), t, f"{{t0:.1f}}-{{t1:.1f}}s: {cid} is climbing but faces AWAY from the ladder/wall (yaw {yaw:.0f}) - turn them to face it")
        # camera
        shot = next((s for s in story["shots"] if s["t0"] <= t < s["t1"]), story["shots"][-1])
        cpos, look = cam_at(shot, t)
        if allowed("camera", t):
            continue
        for q, lo, hi in solid:
            if inside(cpos, lo, hi, 0.15):
                report(("ci", id(q)), t, f"{{t0:.1f}}-{{t1:.1f}}s: camera at {[round(v, 1) for v in cpos]} is inside a {q['s']} at {q['p']} ({shot.get('note', '')})")
                break
        boxes = []
        for cid, p in pos.items():
            s = cast[cid].get("scale", 1)
            boxes.append((cid, [p[0] - 0.9 * s, p[1], p[2] - 0.6 * s], [p[0] + 0.9 * s, p[1] + BODY_H * s, p[2] + 0.6 * s]))
        for cid, lo, hi in boxes:
            if inside(cpos, lo, hi, 0.2):
                report(("cc_in", cid), t, f"{{t0:.1f}}-{{t1:.1f}}s: camera is inside {cid} ({shot.get('note', '')})")
        # line of sight: camera -> 85% of the way to the look point
        L = math.dist(cpos, look)
        end = [c + (l - c) * 0.85 for c, l in zip(cpos, look)]
        if L > 0.5:
            for q, lo, hi in solid:
                if "txt" in q:
                    continue
                f = seg_hits_box(cpos, end, lo, hi)
                if f is not None and not inside(look, lo, hi, 0.3):
                    report(("los", id(q)), t, f"{{t0:.1f}}-{{t1:.1f}}s: a {q['s']} {q['m']} at {q['p']} size {q['z']} blocks the camera's view ({shot.get('note', '')})")
                    break
            for cid, lo, hi in boxes:
                f = seg_hits_box(cpos, end, lo, hi)
                if f is not None and f * L < 6.0 and not inside(look, lo, hi, 0.4):
                    report(("losc", cid), t, f"{{t0:.1f}}-{{t1:.1f}}s: {cid} is right in front of the camera, blocking the view ({shot.get('note', '')})")
    for key, (a, b, msg) in last.items():
        probs.append(msg.format(t0=a, t1=b))
    # de-duplicate, keep order
    seen, out = set(), []
    for p in probs:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


if __name__ == "__main__":
    d = sys.argv[1]
    probs = run(d)
    with open(os.path.join(d, "qa.json"), "w") as f:
        json.dump({"problems": probs, "pass": not probs}, f, indent=1)
    for p in probs:
        print("QA:", p)
    print("QA PASS" if not probs else f"QA FAIL ({len(probs)} problems)")
    sys.exit(1 if probs else 0)
