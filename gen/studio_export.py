"""Export map.json -> Rojo model files so the whole map exists as real, editable Parts in Studio.

  studio/src/workspace/Map.model.json   static parts (+ signs, lamps) and the live group parts
  studio/src/shared/GroupData.json      animation data for the live groups (tree growth, plane, clock, fish)

Run after gen/map.py:  python3 gen/studio_export.py
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(open(os.path.join(ROOT, 'preview', 'map.json')))


def rot_matrix(r):
    """CFrame.Angles(rx, ry, rz) == Rx * Ry * Rz (rows)."""
    rx, ry, rz = (math.radians(a) for a in (r or [0, 0, 0]))
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    Ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    Rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]
    mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return [[round(v, 6) for v in row] for row in mm(mm(Rx, Ry), Rz)]


def cframe(p, r):
    return {"CFrame": {"CFrame": {"position": [round(v, 4) for v in p], "orientation": rot_matrix(r)}}}


def part_json(p, name, pos=None, size=None):
    pos = pos or p['p']
    size = size or p['z']
    props = {
        "Anchored": True,
        "CanCollide": False,
        "CanTouch": False,
        "CanQuery": False,
        "Size": [round(max(v, 0.001), 4) for v in size],
        "Color": {"Color3uint8": [int(c) for c in p['c']]},
        "Material": p['m'] if not p.get('cloud') else 'SmoothPlastic',
        "TopSurface": "Smooth",
        "BottomSurface": "Smooth",
        "CastShadow": not p.get('cloud') and not p.get('t'),
    }
    props.update(cframe(pos, p.get('r')))
    if p['s'] != 'Block':
        props["Shape"] = p['s']
    if p.get('t'):
        props["Transparency"] = p['t']
    children = []
    if p.get('light'):
        L = p['light']
        children.append({"name": "Light", "className": "PointLight",
                         "properties": {"Color": {"Color3uint8": L['color']}, "Range": L['range'], "Brightness": L['brightness'], "Shadows": False}})
    if p.get('txt'):
        T = p['txt']
        children.append({
            "name": "Sign", "className": "SurfaceGui",
            "properties": {"Face": "Front", "SizingMode": "PixelsPerStud", "PixelsPerStud": 60, "LightInfluence": 1},
            "children": [{
                "name": "Text", "className": "TextLabel",
                "properties": {"Size": {"UDim2": [[0.94, 0], [0.86, 0]]}, "Position": {"UDim2": [[0.03, 0], [0.07, 0]]},
                               "BackgroundTransparency": 1, "Text": T['text'], "TextScaled": True,
                               "Font": "FredokaOne", "TextColor3": {"Color3uint8": T['color']}}}]})
    out = {"name": name, "className": "Part", "properties": props}
    if children:
        out["children"] = children
    return out


def folder(name, children):
    return {"name": name, "className": "Folder", "children": children}


def main():
    static_by = {}
    groups = {}
    for p in MAP['parts']:
        if p.get('g'):
            groups.setdefault(p['g'], []).append(p)
            continue
        cat = 'Clouds' if p.get('cloud') else 'Signs' if p.get('txt') else 'Lamps' if p.get('light') else p['m']
        static_by.setdefault(cat, []).append(p)

    static_folders = []
    for cat, ps in sorted(static_by.items()):
        static_folders.append(folder(cat, [part_json(p, f"{cat}{i}") for i, p in enumerate(ps)]))

    group_folders, gdata = [], {}
    for gid, ps in groups.items():
        spec = MAP['groups'][gid]
        items, kids = [], []
        for i, p in enumerate(ps):
            name = f"{gid}_{i}"
            item = {"name": name, "gr": p.get('gr', 'move'), "p": p['p'], "z": p['z'], "r": p.get('r', [0, 0, 0]), "t": p.get('t', 0)}
            items.append(item)
            # initial (t = 0) state so the map looks right in edit mode
            if spec['type'] == 'tree':
                _, H, k = spec['track'][0]
                bx, _, bz = spec['base']
                if item['gr'] == 'trunk':
                    kids.append(part_json(p, name, pos=[bx, H / 2, bz], size=[H, spec['d0'] * k, spec['d0'] * k]))
                elif item['gr'] == 'top':
                    kids.append(part_json(p, name, pos=[bx + p['p'][0] * k, H + p['p'][1] * k, bz + p['p'][2] * k], size=[v * k for v in p['z']]))
                else:
                    kids.append(part_json(p, name))
            else:
                kids.append(part_json(p, name))
        group_folders.append(folder(gid, kids))
        gdata[gid] = {"spec": spec, "items": items}

    model = {"className": "Folder", "children": [folder("Static", static_folders), folder("Groups", group_folders)]}
    os.makedirs(os.path.join(ROOT, 'studio', 'src', 'workspace'), exist_ok=True)
    json.dump(model, open(os.path.join(ROOT, 'studio', 'src', 'workspace', 'Map.model.json'), 'w'), separators=(',', ':'))
    json.dump(gdata, open(os.path.join(ROOT, 'studio', 'src', 'shared', 'GroupData.json'), 'w'), separators=(',', ':'))
    print('static', sum(len(v) for v in static_by.values()), 'group parts', sum(len(v) for v in groups.values()))


if __name__ == '__main__':
    main()
