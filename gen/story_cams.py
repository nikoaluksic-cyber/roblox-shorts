"""Camera positions from the shot list, so the map keeps them clear of random trees."""
import json, os
def spots():
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "preview", "story.json")
    if not os.path.exists(p):
        return []
    d = json.load(open(p))
    out = []
    for s in d["shots"]:
        if "keys" in s:
            out += [k["pos"] for k in s["keys"] if k["pos"][1] < 40]
        else:
            out += [s["from"]["pos"], s["to"]["pos"]]
    return [o for o in out if o[1] < 60]
