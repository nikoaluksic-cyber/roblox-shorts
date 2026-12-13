"""Classic-Roblox-style face expressions as simple shapes (shared by Studio + preview).
Coordinates: x,y in [-1, 1] across the 1.1-stud face plane, y up.  Angles in degrees, counter-clockwise, 0 = +x.
Shapes: ell (filled ellipse), arc (stroke), rect (rotated box).  colour "skin" = the character's skin colour.
Shapes tagged "eye" are swapped for lines when blinking and shifted when looking left/right.
"""
B = [12, 12, 14]          # near-black like Roblox faces
W = [255, 255, 255]
TEAR = [110, 190, 255]
SK = "skin"


def ell(x, y, rx, ry, c=B, eye=False):
    d = {"k": "ell", "x": x, "y": y, "rx": rx, "ry": ry, "c": c}
    if eye:
        d["eye"] = True
    return d


def arc(x, y, r, a0, a1, w=0.08, c=B, eye=False):
    d = {"k": "arc", "x": x, "y": y, "r": r, "a0": a0, "a1": a1, "w": w, "c": c}
    if eye:
        d["eye"] = True
    return d


def rect(x, y, w, h, rot=0, c=B, eye=False):
    d = {"k": "rect", "x": x, "y": y, "w": w, "h": h, "rot": rot, "c": c}
    if eye:
        d["eye"] = True
    return d


def eyes(rx=0.1, ry=0.17, y=0.14, sep=0.3, shine=False):
    out = [ell(-sep, y, rx, ry, eye=True), ell(sep, y, rx, ry, eye=True)]
    if shine:
        out += [ell(-sep + rx * 0.35, y + ry * 0.4, rx * 0.35, ry * 0.3, W, eye=True), ell(sep + rx * 0.35, y + ry * 0.4, rx * 0.35, ry * 0.3, W, eye=True)]
    return out


def happy_eyes(y=0.1):
    return [arc(-0.3, y, 0.13, 20, 160, 0.075, eye=True), arc(0.3, y, 0.13, 20, 160, 0.075, eye=True)]


def lids(cover=0.5, y=0.14, ry=0.17):
    # skin rectangles over the top part of each eye (half-closed)
    h = ry * 2 * cover + 0.02
    return [rect(-0.3, y + ry - h / 2 + 0.01, 0.26, h, 0, SK, eye=True), rect(0.3, y + ry - h / 2 + 0.01, 0.26, h, 0, SK, eye=True)]


def open_mouth(y=-0.24, rx=0.32, ry=0.22, tongue=True):
    out = [ell(0, y, rx, ry), rect(0, y + ry * 0.55, rx * 2.2, ry * 1.1, 0, SK)]
    if tongue:
        out.append(ell(0, y - ry * 0.55, rx * 0.45, ry * 0.28, [230, 90, 100]))
    return out


FACES = {
    "smile": eyes() + [arc(0, 0.0, 0.42, 205, 335)],
    "neutral": eyes() + [rect(0, -0.36, 0.32, 0.07)],
    "happy": eyes(shine=True) + open_mouth(-0.2, 0.3, 0.2),
    "laugh": happy_eyes() + open_mouth(-0.22, 0.36, 0.26) + [ell(-0.48, -0.02, 0.05, 0.08, TEAR), ell(0.48, -0.02, 0.05, 0.08, TEAR)],
    "nervous": eyes() + [rect(-0.3, 0.42, 0.24, 0.055, -14), rect(0.3, 0.42, 0.24, 0.055, 14),
                         arc(-0.13, -0.34, 0.09, 200, 340, 0.06), arc(0.05, -0.3, 0.09, 20, 160, 0.06), arc(0.23, -0.34, 0.09, 200, 340, 0.06),
                         ell(0.66, 0.42, 0.07, 0.12, TEAR)],
    "smug": eyes() + lids(0.5) + [rect(-0.3, 0.38, 0.26, 0.055, 6), rect(0.3, 0.36, 0.26, 0.055, -10), arc(0.14, -0.1, 0.27, 215, 320, 0.075)],
    "shocked": eyes(0.13, 0.21, 0.16, shine=True) + [rect(-0.3, 0.52, 0.24, 0.055, 8), rect(0.3, 0.52, 0.24, 0.055, -8), ell(0, -0.4, 0.14, 0.2)],
    "angry": eyes(0.1, 0.13, 0.12) + [rect(-0.28, 0.33, 0.3, 0.07, -22), rect(0.28, 0.33, 0.3, 0.07, 22), arc(0, -0.6, 0.27, 40, 140, 0.08)],
    "sad": eyes() + [rect(-0.3, 0.42, 0.24, 0.055, -16), rect(0.3, 0.42, 0.24, 0.055, 16), arc(0, -0.62, 0.25, 40, 140, 0.075)],
    "determined": eyes(0.1, 0.15, 0.12) + [rect(-0.29, 0.34, 0.27, 0.065, -15), rect(0.29, 0.34, 0.27, 0.065, 15), arc(0, -0.02, 0.34, 220, 320, 0.08)],
    "tired": eyes() + lids(0.62) + [arc(-0.3, -0.06, 0.12, 200, 340, 0.04, [120, 110, 140]), arc(0.3, -0.06, 0.12, 200, 340, 0.04, [120, 110, 140]),
                                    rect(0, -0.38, 0.26, 0.06, -4)],
}
FACES["crumbs"] = FACES["nervous"] + [rect(-0.25, -0.5, 0.07, 0.07, 20, [170, 115, 60]), rect(0.18, -0.48, 0.06, 0.06, -15, [170, 115, 60]),
                                     rect(0.32, -0.56, 0.08, 0.07, 30, [150, 95, 50]), rect(-0.05, -0.55, 0.05, 0.05, 0, [170, 115, 60]),
                                     rect(-0.38, -0.36, 0.06, 0.06, 0, [150, 95, 50])]
