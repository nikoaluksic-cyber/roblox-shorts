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


# ------------------------------------------------------------------ 36 more expressions (48 in total)
RED = [215, 40, 50]
PINK = [255, 140, 160]
GREEN = [120, 190, 90]
GOLD = [255, 205, 40]


def brows(ly=0.42, ry=0.42, lr=0, rr=0, w=0.26, h=0.055):
    """two eyebrows; positive lr tilts the left brow's outer end up"""
    return [rect(-0.3, ly, w, h, lr), rect(0.3, ry, w, h, -rr)]


def closed_eyes(y=0.12):
    """content / sleeping: downward arcs"""
    return [arc(-0.3, y + 0.08, 0.12, 200, 340, 0.07, eye=True), arc(0.3, y + 0.08, 0.12, 200, 340, 0.07, eye=True)]


def squint_eyes(y=0.13):
    return [rect(-0.3, y, 0.24, 0.07, -8, eye=True), rect(0.3, y, 0.24, 0.07, 8, eye=True)]


def x_eye(x, y=0.13, s=0.22, w=0.06):
    return [rect(x, y, s, w, 45, eye=True), rect(x, y, s, w, -45, eye=True)]


def heart(x, y, s=0.13, c=RED):
    return [ell(x - s * 0.45, y + s * 0.2, s * 0.55, s * 0.55, c, eye=True), ell(x + s * 0.45, y + s * 0.2, s * 0.55, s * 0.55, c, eye=True),
            rect(x, y - s * 0.25, s * 1.15, s * 1.15, 45, c, eye=True)]


def star(x, y, s=0.16, c=GOLD):
    # four-point sparkle
    return [rect(x, y, s * 0.32, s * 2.2, 0, c, eye=True), rect(x, y, s * 2.2, s * 0.32, 0, c, eye=True),
            rect(x, y, s * 0.28, s * 1.2, 45, c, eye=True), rect(x, y, s * 0.28, s * 1.2, -45, c, eye=True)]


def blush(c=PINK):
    return [ell(-0.52, -0.12, 0.13, 0.07, c), ell(0.52, -0.12, 0.13, 0.07, c)]


def sweat(x=0.62, y=0.4):
    return [ell(x, y, 0.07, 0.12, TEAR)]


def teeth_grin(y=-0.22, rx=0.4, ry=0.2):
    return [ell(0, y, rx, ry), rect(0, y + ry * 0.55, rx * 2.2, ry * 1.1, 0, SK), rect(0, y - ry * 0.12, rx * 1.5, ry * 0.45, 0, W)]


def wavy_mouth(y=-0.34, w=0.06):
    return [arc(-0.18, y, 0.09, 20, 160, w), arc(0.0, y, 0.09, 200, 340, w), arc(0.18, y, 0.09, 20, 160, w)]


def side_eyes(dx=0.1, rx=0.1, ry=0.17, y=0.14):
    return [ell(-0.3, y, rx * 1.6, ry, W), ell(0.3, y, rx * 1.6, ry, W),
            ell(-0.3 + dx, y, rx * 0.8, ry * 0.85, eye=True), ell(0.3 + dx, y, rx * 0.8, ry * 0.85, eye=True)]


FACES.update({
    "grin": eyes(shine=True) + teeth_grin(),
    "smirk": eyes() + brows(0.4, 0.44, 0, 10) + [arc(0.16, -0.08, 0.26, 220, 310, 0.075)],
    "wink": [ell(-0.3, 0.14, 0.1, 0.17, eye=True), arc(0.3, 0.06, 0.12, 20, 160, 0.075)] + [arc(0, 0.0, 0.42, 205, 335)],
    "cheeky": happy_eyes() + [arc(0, -0.05, 0.38, 210, 330, 0.08), ell(0.1, -0.42, 0.12, 0.13, [230, 90, 100])],
    "suspicious": squint_eyes() + brows(0.36, 0.36, -10, -10) + [rect(0.12, -0.36, 0.28, 0.06, 8)],
    "confused": eyes() + brows(0.52, 0.38, 12, -6) + wavy_mouth(),
    "scared": eyes(0.12, 0.2, 0.15, shine=True) + brows(0.48, 0.48, -18, -18) + wavy_mouth(-0.38, 0.07) + sweat(),
    "crying": eyes() + brows(0.42, 0.42, -16, -16) + [arc(0, -0.62, 0.25, 40, 140, 0.075),
                                                     rect(-0.3, -0.18, 0.08, 0.5, 0, TEAR), rect(0.3, -0.18, 0.08, 0.5, 0, TEAR)],
    "sobbing": closed_eyes() + brows(0.4, 0.4, -18, -18) + open_mouth(-0.3, 0.3, 0.22, False) +
               [rect(-0.38, -0.12, 0.09, 0.46, 0, TEAR), rect(0.38, -0.12, 0.09, 0.46, 0, TEAR)],
    "furious": eyes(0.09, 0.12, 0.1) + [rect(-0.28, 0.3, 0.32, 0.09, -28), rect(0.28, 0.3, 0.32, 0.09, 28)] + teeth_grin(-0.32, 0.32, 0.16) +
               [ell(-0.52, -0.12, 0.13, 0.07, [240, 110, 100]), ell(0.52, -0.12, 0.13, 0.07, [240, 110, 100])],
    "disgusted": squint_eyes() + brows(0.36, 0.4, -14, 6) + [arc(0, -0.55, 0.22, 50, 130, 0.07), ell(0.05, -0.46, 0.09, 0.1, [230, 90, 100])],
    "bored": eyes() + lids(0.55) + [rect(0.05, -0.36, 0.3, 0.06, -6)],
    "sleepy": eyes() + lids(0.8) + [ell(0, -0.36, 0.08, 0.1)],
    "sleeping": closed_eyes(0.06) + [ell(0, -0.34, 0.07, 0.07), rect(0.55, 0.52, 0.18, 0.045), rect(0.55, 0.36, 0.18, 0.045),
                                    rect(0.55, 0.44, 0.2, 0.045, 52)],
    "love": heart(-0.3, 0.14) + heart(0.3, 0.14) + [arc(0, -0.02, 0.4, 210, 330, 0.08)] + blush(),
    "starstruck": star(-0.3, 0.14) + star(0.3, 0.14) + open_mouth(-0.24, 0.26, 0.18),
    "dizzy": [arc(-0.3, 0.14, 0.14, 0, 300, 0.05, eye=True), arc(-0.3, 0.14, 0.07, 120, 420, 0.05, eye=True),
              arc(0.3, 0.14, 0.14, 0, 300, 0.05, eye=True), arc(0.3, 0.14, 0.07, 120, 420, 0.05, eye=True)] + wavy_mouth(),
    "evil": eyes(0.1, 0.13, 0.12) + [rect(-0.28, 0.32, 0.3, 0.07, -25), rect(0.28, 0.32, 0.3, 0.07, 25)] + teeth_grin(-0.2, 0.42, 0.22),
    "blush": eyes(shine=True) + [arc(0, 0.0, 0.38, 210, 330, 0.07)] + blush(),
    "shy": [ell(-0.3, 0.06, 0.09, 0.14, eye=True), ell(0.3, 0.06, 0.09, 0.14, eye=True)] + brows(0.36, 0.36, -10, -10) +
           [arc(0, -0.12, 0.2, 230, 310, 0.06)] + blush(),
    "proud": closed_eyes(0.1) + brows(0.44, 0.44, 6, 6) + [arc(0, -0.02, 0.36, 215, 325, 0.08)],
    "cool": [rect(-0.3, 0.14, 0.42, 0.24, 0, eye=False), rect(0.3, 0.14, 0.42, 0.24), rect(0, 0.2, 0.3, 0.06),
             rect(-0.36, 0.2, 0.1, 0.06, 0, W)] + [arc(0.1, -0.08, 0.26, 220, 310, 0.075)],
    "nerd": [arc(-0.3, 0.14, 0.2, 0, 360, 0.05), arc(0.3, 0.14, 0.2, 0, 360, 0.05), rect(0, 0.16, 0.2, 0.05)] + eyes(0.07, 0.11) +
            [arc(0, 0.0, 0.36, 210, 330, 0.07), rect(-0.05, -0.33, 0.09, 0.12, 0, W), rect(0.05, -0.33, 0.09, 0.12, 0, W)],
    "amazed": eyes(0.12, 0.2, 0.15, shine=True) + brows(0.54, 0.54, 8, 8) + [ell(0, -0.36, 0.16, 0.2), ell(0, -0.42, 0.08, 0.08, [230, 90, 100])],
    "whistle": [ell(-0.26, 0.2, 0.09, 0.15, eye=True), ell(0.34, 0.2, 0.09, 0.15, eye=True)] + brows(0.46, 0.46, 6, 6) +
               [ell(0.12, -0.32, 0.08, 0.08), ell(0.12, -0.32, 0.04, 0.04, SK), ell(0.5, -0.18, 0.05, 0.05, [80, 80, 90])],
    "worried": eyes() + brows(0.44, 0.44, -18, -18) + [arc(0, -0.55, 0.2, 50, 130, 0.065)] + sweat(-0.62, 0.42),
    "awkward": side_eyes(0.1) + [rect(0.05, -0.34, 0.36, 0.06, 0)] + sweat(),
    "annoyed": eyes() + lids(0.5) + brows(0.36, 0.36, -6, -6) + [rect(0.05, -0.36, 0.3, 0.06, 10)],
    "skeptical": [ell(-0.3, 0.14, 0.1, 0.17, eye=True), rect(0.3, 0.13, 0.24, 0.07, 0, eye=True)] + brows(0.5, 0.34, 10, -4) +
                 [rect(0.08, -0.36, 0.3, 0.06, -10)],
    "sick": eyes() + lids(0.45) + wavy_mouth(-0.36) + [ell(-0.52, -0.12, 0.13, 0.07, GREEN), ell(0.52, -0.12, 0.13, 0.07, GREEN), sweat()[0]],
    "hungry": eyes(shine=True) + brows(0.48, 0.48, 6, 6) + open_mouth(-0.24, 0.3, 0.2) + [rect(0.2, -0.5, 0.07, 0.2, 0, TEAR), ell(0.2, -0.6, 0.06, 0.06, TEAR)],
    "yelling": eyes(0.1, 0.13, 0.12) + [rect(-0.28, 0.32, 0.3, 0.07, -22), rect(0.28, 0.32, 0.3, 0.07, 22)] + open_mouth(-0.34, 0.3, 0.26),
    "relieved": closed_eyes(0.1) + brows(0.42, 0.42, -8, -8) + [arc(0, 0.0, 0.36, 215, 325, 0.075)] + sweat(),
    "mischievous": side_eyes(-0.1) + brows(0.4, 0.4, -12, -12) + [arc(-0.12, -0.08, 0.26, 230, 320, 0.075)],
    "dead": x_eye(-0.3) + x_eye(0.3) + [rect(0, -0.34, 0.36, 0.06), ell(0.1, -0.42, 0.09, 0.11, [230, 90, 100])],
    "gasp": eyes(0.11, 0.18, 0.15, shine=True) + brows(0.5, 0.5, 4, 4) + [ell(0, -0.36, 0.1, 0.13)],
})
FACES["sneeze"] = squint_eyes(0.16) + brows(0.42, 0.42, -12, -12) + open_mouth(-0.3, 0.3, 0.2, False) + \
    [ell(-0.1, -0.62, 0.05, 0.05, TEAR), ell(0.15, -0.66, 0.04, 0.04, TEAR), ell(0.32, -0.58, 0.05, 0.05, TEAR)]
# a huge yawn: eyes squeezed shut, tall open mouth
FACES["yawn"] = closed_eyes(0.1) + brows(0.46, 0.46, 10, 10) + [ell(0, -0.42, 0.17, 0.27), ell(0, -0.56, 0.09, 0.07, [230, 90, 100])]

# a giant burp: eyes squeezed, mouth wide open
FACES["burp"] = closed_eyes(0.12) + brows(0.44, 0.44, -12, -12) + open_mouth(-0.33, 0.34, 0.27)
# blown off eyebrows: wide eyes, no brows, small round mouth
FACES["nobrows"] = eyes(0.13, 0.21, 0.16, shine=True) + [ell(0, -0.4, 0.12, 0.15)]
# cheeks puffed, holding a burp in
FACES["puffed"] = eyes(0.12, 0.2, 0.15) + brows(0.46, 0.46, 12, 12) + [ell(-0.5, -0.24, 0.2, 0.16, (245, 150, 150)), ell(0.5, -0.24, 0.2, 0.16, (245, 150, 150)), rect(0, -0.36, 0.2, 0.05)]

# shadow people: glowing white eyes on a black head
_SW = [235, 238, 255]
FACES["shadow"] = [ell(-0.3, 0.14, 0.12, 0.19, _SW), ell(0.3, 0.14, 0.12, 0.19, _SW)]
FACES["shadow_grin"] = [ell(-0.3, 0.16, 0.13, 0.1, _SW), ell(0.3, 0.16, 0.13, 0.1, _SW), rect(-0.3, 0.33, 0.28, 0.06, -18, _SW), rect(0.3, 0.33, 0.28, 0.06, 18, _SW),
                        arc(0, -0.12, 0.42, 200, 340, 0.1, _SW)]
FACES["shadow_shock"] = [ell(-0.3, 0.16, 0.15, 0.22, _SW), ell(0.3, 0.16, 0.15, 0.22, _SW), ell(0, -0.42, 0.13, 0.18, _SW)]
FACES["shadow_yawn"] = [arc(-0.3, 0.1, 0.13, 20, 160, 0.07, _SW), arc(0.3, 0.1, 0.13, 20, 160, 0.07, _SW), ell(0, -0.42, 0.17, 0.27, _SW)]
