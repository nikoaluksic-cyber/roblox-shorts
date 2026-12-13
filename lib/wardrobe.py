"""Detailed Roblox-avatar clothing, hair and accessories (the reference channels' characters are dressed with care:
shoes, belts, layered tops, logos, real hairstyles, glasses, bags...).  Everything is R6 body-part local:
  Torso 2x2x1 (front is -Z), arms/legs 1x2x1 (y -1 = hand / foot end), Head: centre at 0, face on -Z, top y ~0.6.

    from wardrobe import *
    ava = dressed("Ava", skin="a", scale=0.8, top=hoodie((150, 80, 210), strings=(250, 250, 250)),
                  bottom=jeans((60, 80, 140)), shoes=sneakers((250, 250, 250), (240, 70, 110)),
                  hair=ponytail((120, 70, 35)), extras=[bow((240, 70, 110)), watch((40, 40, 45))])

Every top/bottom/hair function returns a dict or a part list; dressed() assembles a cast entry for storykit.
Use 4+ details per named character and vary them across the cast.  Never put two held props in one hand.
"""
from storykit import P, SKIN

ARMS = ("Left Arm", "Right Arm")
LEGS = ("Left Leg", "Right Leg")
WHITE = (250, 250, 250)
BLACK = (25, 25, 30)


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


# ------------------------------------------------------------------ tops: return {"shirt", "arms", "parts", "sleeves"}
def tshirt(c, graphic=None, collar=None, sleeve_len=0.75):
    """short sleeves (skin arms below the sleeve). graphic: list of parts from logo_*()"""
    parts = [P(a, "Block", [1.04, sleeve_len, 1.04], [0, 1 - sleeve_len / 2, 0], c) for a in ARMS]
    parts.append(P("Torso", "Block", [0.9, 0.14, 0.06], [0, 0.93, -0.52], collar or shade(c, 0.8)))
    return {"shirt": c, "arms": None, "parts": parts + (graphic or []), "skin_arms": True}


def longsleeve(c, graphic=None, cuffs=None):
    parts = [P(a, "Block", [1.04, 0.16, 1.04], [0, -0.62, 0], cuffs or shade(c, 0.82)) for a in ARMS]
    parts.append(P("Torso", "Block", [0.9, 0.14, 0.06], [0, 0.93, -0.52], shade(c, 0.8)))
    return {"shirt": c, "arms": c, "parts": parts + (graphic or []), "hands": True}


def hoodie(c, strings=WHITE, pocket=True, hood=True, graphic=None):
    parts = [P(a, "Block", [1.05, 0.2, 1.05], [0, -0.6, 0], shade(c, 0.85)) for a in ARMS]
    if hood:
        parts += [P("Torso", "Block", [1.7, 0.45, 0.6], [0, 1.05, 0.38], shade(c, 0.9)),
                  P("Torso", "Block", [1.3, 0.9, 0.25], [0, 0.65, 0.62], shade(c, 0.9))]
    parts += [P("Torso", "Block", [0.08, 0.75, 0.05], [-0.25, 0.48, -0.53], strings), P("Torso", "Block", [0.08, 0.75, 0.05], [0.25, 0.48, -0.53], strings),
              P("Torso", "Ball", [0.14, 0.14, 0.14], [-0.25, 0.08, -0.55], strings), P("Torso", "Ball", [0.14, 0.14, 0.14], [0.25, 0.08, -0.55], strings)]
    if pocket:
        parts += [P("Torso", "Block", [1.3, 0.5, 0.05], [0, -0.48, -0.53], shade(c, 0.85)), P("Torso", "Block", [1.3, 0.05, 0.06], [0, -0.23, -0.54], shade(c, 0.7))]
    return {"shirt": c, "arms": c, "parts": parts + (graphic or []), "hands": True}


def jacket(c, inner=WHITE, zip_c=(200, 200, 205), graphic=None):
    """open jacket over a shirt: inner panel, lapels, zip edges, cuffs"""
    parts = [P("Torso", "Block", [0.8, 1.95, 0.05], [0, 0, -0.52], inner),
             P("Torso", "Block", [0.07, 1.95, 0.07], [-0.42, 0, -0.53], zip_c), P("Torso", "Block", [0.07, 1.95, 0.07], [0.42, 0, -0.53], zip_c),
             P("Torso", "Block", [0.35, 0.5, 0.07], [-0.55, 0.72, -0.54], shade(c, 0.85), [0, 0, -18]),
             P("Torso", "Block", [0.35, 0.5, 0.07], [0.55, 0.72, -0.54], shade(c, 0.85), [0, 0, 18])]
    parts += [P(a, "Block", [1.05, 0.2, 1.05], [0, -0.6, 0], shade(c, 0.8)) for a in ARMS]
    return {"shirt": c, "arms": c, "parts": parts + (graphic or []), "hands": True}


def buttoned(c, buttons=WHITE, collar=WHITE, tie=None, pocket=True, short=False):
    """button-up shirt (office, teacher, mayor)"""
    parts = [P("Torso", "Block", [0.4, 0.3, 0.07], [-0.24, 0.88, -0.53], collar, [0, 0, -25]),
             P("Torso", "Block", [0.4, 0.3, 0.07], [0.24, 0.88, -0.53], collar, [0, 0, 25])]
    parts += [P("Torso", "Ball", [0.12, 0.12, 0.08], [0, y, -0.53], buttons) for y in (0.45, 0.0, -0.45)] if not tie else []
    if tie:
        parts += [P("Torso", "Block", [0.22, 0.2, 0.06], [0, 0.78, -0.55], tie), P("Torso", "Block", [0.26, 1.2, 0.05], [0, 0.05, -0.55], tie)]
    if pocket:
        parts.append(P("Torso", "Block", [0.4, 0.35, 0.05], [0.5, 0.4, -0.53], shade(c, 0.88)))
    if short:
        return {"shirt": c, "arms": None, "parts": parts + [P(a, "Block", [1.04, 0.7, 1.04], [0, 0.65, 0], c) for a in ARMS], "skin_arms": True}
    return {"shirt": c, "arms": c, "parts": parts + [P(a, "Block", [1.04, 0.16, 1.04], [0, -0.62, 0], shade(c, 0.85)) for a in ARMS],
            "hands": True}


def overalls(c, shirt):
    t = tshirt(shirt)
    t["parts"] += [P("Torso", "Block", [1.3, 1.1, 0.06], [0, -0.45, -0.52], c), P("Torso", "Block", [0.18, 1.0, 0.06], [-0.55, 0.45, -0.53], c),
                   P("Torso", "Block", [0.18, 1.0, 0.06], [0.55, 0.45, -0.53], c), P("Torso", "Ball", [0.14, 0.14, 0.08], [-0.55, 0.0, -0.56], (230, 200, 60)),
                   P("Torso", "Ball", [0.14, 0.14, 0.08], [0.55, 0.0, -0.56], (230, 200, 60)), P("Torso", "Block", [0.5, 0.35, 0.05], [0, -0.35, -0.56], shade(c, 0.85))]
    return t


def dress_top(c, belt=None):
    """a dress: torso + skirt flare over the upper legs"""
    parts = [P("Torso", "Block", [2.3, 0.9, 1.3], [0, -1.3, 0], c), P("Torso", "Block", [2.15, 0.15, 1.15], [0, -0.78, 0], belt or shade(c, 0.8)),
             P("Torso", "Block", [0.9, 0.14, 0.06], [0, 0.93, -0.52], shade(c, 0.8))]
    parts += [P(a, "Block", [1.04, 0.5, 1.04], [0, 0.75, 0], c) for a in ARMS]
    return {"shirt": c, "arms": None, "parts": parts, "skin_arms": True}


# ------------------------------------------------------------------ shirt graphics (front of the torso)
def logo_stripes(c, n=2):
    return [P("Torso", "Block", [2.02, 0.2, 1.02], [0, 0.35 - i * 0.45, 0], c) for i in range(n)]


def logo_circle(c, inner=None):
    out = [P("Torso", "Cylinder", [0.06, 0.9, 0.9], [0, 0.2, -0.52], c, [0, 90, 0])]
    if inner:
        out.append(P("Torso", "Block", [0.35, 0.35, 0.07], [0, 0.2, -0.55], inner, [0, 0, 45]))
    return out


def logo_star(c):
    """five points around a small centre (blocks pushed outward along each point's angle)"""
    import math
    out = [P("Torso", "Ball", [0.3, 0.3, 0.05], [0, 0.25, -0.53], c)]
    for a in (0, 72, 144, 216, 288):
        r = math.radians(a)
        out.append(P("Torso", "Block", [0.14, 0.34, 0.05], [-math.sin(r) * 0.2, 0.25 + math.cos(r) * 0.2, -0.535], c, [0, 0, a]))
    return out


def logo_heart(c):
    return [P("Torso", "Ball", [0.38, 0.38, 0.06], [-0.15, 0.32, -0.53], c), P("Torso", "Ball", [0.38, 0.38, 0.06], [0.15, 0.32, -0.53], c),
            P("Torso", "Block", [0.38, 0.38, 0.06], [0, 0.17, -0.53], c, [0, 0, 45])]


def logo_number(c, bg=WHITE):
    """a race bib / jersey number patch (plain coloured block with a bar 'number')"""
    return [P("Torso", "Block", [1.0, 0.75, 0.05], [0, 0.15, -0.53], bg), P("Torso", "Block", [0.14, 0.5, 0.06], [-0.12, 0.15, -0.55], c),
            P("Torso", "Block", [0.14, 0.5, 0.06], [0.14, 0.15, -0.55], c)]


# ------------------------------------------------------------------ bottoms
def jeans(c, cuffs=True):
    parts = []
    for i, a in enumerate(LEGS):
        sx = -0.51 if i == 0 else 0.51
        parts.append(P(a, "Block", [0.05, 1.8, 0.5], [sx, 0.05, 0], shade(c, 0.82)))         # outer seam
        parts.append(P(a, "Block", [0.4, 0.3, 0.05], [0, 0.6, 0.52], shade(c, 0.85)))         # back pocket
        if cuffs:
            parts.append(P(a, "Block", [1.04, 0.16, 1.04], [0, -0.55, 0], shade(c, 1.15)))
    return {"pants": c, "parts": parts}


def shorts(c, skin_legs=True):
    return {"pants": c, "parts": [P(a, "Block", [1.04, 0.9, 1.04], [0, 0.55, 0], c) for a in LEGS], "skin_legs": skin_legs}


def track_pants(c, stripe=WHITE):
    return {"pants": c, "parts": [P(a, "Block", [0.06, 1.9, 0.2], [(-0.51 if i == 0 else 0.51), 0.0, 0], stripe) for i, a in enumerate(LEGS)]}


def slacks(c):
    return {"pants": c, "parts": [P(a, "Block", [0.04, 1.8, 0.04], [0, 0.05, -0.51], shade(c, 0.8)) for a in LEGS]}


def belt(c=(60, 40, 30), buckle=(230, 200, 80)):
    return [P("Torso", "Block", [2.04, 0.18, 1.04], [0, -0.9, 0], c), P("Torso", "Block", [0.32, 0.2, 0.06], [0, -0.9, -0.53], buckle)]


# ------------------------------------------------------------------ shoes
def sneakers(c, accent=None, sole=WHITE):
    out = []
    for a in LEGS:
        out += [P(a, "Block", [1.06, 0.36, 1.16], [0, -0.82, -0.06], c), P(a, "Block", [1.08, 0.12, 1.2], [0, -0.96, -0.06], sole)]
        if accent:
            out.append(P(a, "Block", [1.08, 0.1, 0.6], [0, -0.78, -0.1], accent))
    return out


def boots(c):
    return [P(a, "Block", [1.08, 0.6, 1.14], [0, -0.72, -0.05], c) for a in LEGS] + \
           [P(a, "Block", [1.1, 0.12, 1.18], [0, -0.96, -0.05], shade(c, 0.6)) for a in LEGS]


def dress_shoes(c=BLACK):
    return [P(a, "Block", [1.05, 0.3, 1.18], [0, -0.85, -0.08], c) for a in LEGS]


# ------------------------------------------------------------------ hair (Head local)
def _cap(c):
    return [P("Head", "Block", [1.32, 0.34, 1.32], [0, 0.56, 0.02], c), P("Head", "Block", [1.32, 0.95, 0.30], [0, 0.17, 0.52], c),
            P("Head", "Block", [0.26, 0.6, 1.2], [-0.56, 0.28, 0.08], c), P("Head", "Block", [0.26, 0.6, 1.2], [0.56, 0.28, 0.08], c)]


def bangs(c, style="side"):
    if style == "straight":
        return [P("Head", "Block", [1.3, 0.28, 0.25], [0, 0.44, -0.53], c)]
    if style == "spiky":
        return [P("Head", "Block", [0.4, 0.38, 0.25], [x, 0.42, -0.55], c, [0, 0, r]) for x, r in ((-0.4, 18), (0.0, -8), (0.38, -22))]
    return [P("Head", "Block", [0.9, 0.3, 0.25], [-0.18, 0.45, -0.53], c, [0, 0, -12]), P("Head", "Block", [0.5, 0.42, 0.24], [0.4, 0.36, -0.53], c, [0, 0, 20])]


def hair_side_part(c, hi=None):
    return _cap(c) + bangs(c) + ([P("Head", "Block", [0.5, 0.1, 1.0], [-0.25, 0.74, 0.0], hi)] if hi else [])


def hair_spiky(c, tips=None):
    out = _cap(c) + bangs(c, "spiky")
    for x, z, rx, rz in ((-0.4, 0.1, -10, 20), (0.0, -0.15, -20, 0), (0.4, 0.1, -10, -20), (-0.2, 0.4, 20, 10), (0.25, 0.4, 20, -12)):
        out.append(P("Head", "Block", [0.45, 0.55, 0.45], [x, 0.82, z], tips or c, [rx, 45, rz]))
    return out


def ponytail(c, tie=(240, 70, 110)):
    return _cap(c) + bangs(c, "side") + [P("Head", "Block", [0.4, 0.2, 0.4], [0, 0.45, 0.72], tie),
                                         P("Head", "Block", [0.42, 0.8, 0.38], [0, 0.05, 0.78], c, [-8, 0, 0]),
                                         P("Head", "Ball", [0.5, 0.5, 0.45], [0, -0.35, 0.82], c)]


def pigtails(c, tie=(80, 160, 240)):
    out = _cap(c) + bangs(c, "straight")
    for sx in (-1, 1):
        out += [P("Head", "Block", [0.25, 0.25, 0.25], [sx * 0.72, 0.25, 0.25], tie), P("Head", "Ball", [0.55, 0.8, 0.55], [sx * 0.85, -0.2, 0.25], c)]
    return out


def long_hair(c, bang="side"):
    return _cap(c) + bangs(c, bang) + [P("Head", "Block", [1.4, 1.6, 0.35], [0, -0.3, 0.55], c),
                                       P("Head", "Block", [0.3, 1.4, 0.9], [-0.62, -0.2, 0.2], c), P("Head", "Block", [0.3, 1.4, 0.9], [0.62, -0.2, 0.2], c)]


def bun(c):
    return _cap(c) + bangs(c, "side") + [P("Head", "Ball", [0.7, 0.7, 0.7], [0, 0.78, 0.4], c)]


def curly(c):
    out = _cap(c)
    for x, y, z in ((-0.5, 0.6, -0.3), (0, 0.72, -0.35), (0.5, 0.6, -0.3), (-0.55, 0.65, 0.25), (0, 0.8, 0.2), (0.55, 0.65, 0.25),
                    (-0.65, 0.2, 0.3), (0.65, 0.2, 0.3), (0, 0.4, 0.62)):
        out.append(P("Head", "Ball", [0.6, 0.55, 0.6], [x, y, z], c))
    return out


def afro(c):
    return [P("Head", "Ball", [1.9, 1.5, 1.8], [0, 0.55, 0.15], c)]


def buzz(c):
    return [P("Head", "Block", [1.28, 0.16, 1.28], [0, 0.6, 0.02], c), P("Head", "Block", [1.27, 0.7, 0.2], [0, 0.25, 0.55], c)]


def bald_ring(c):
    return [P("Head", "Block", [1.28, 0.45, 0.25], [0, 0.0, 0.56], c), P("Head", "Block", [0.2, 0.45, 1.0], [-0.6, 0.05, 0.1], c),
            P("Head", "Block", [0.2, 0.45, 1.0], [0.6, 0.05, 0.1], c)]


# ------------------------------------------------------------------ hats & head accessories
def cap_hat(c, brim=None, backwards=False, logo=None):
    bz = 0.85 if backwards else -0.85
    out = [P("Head", "Block", [1.36, 0.42, 1.36], [0, 0.66, 0.0], c), P("Head", "Block", [1.2, 0.1, 0.6], [0, 0.48, bz], brim or c),
           P("Head", "Ball", [0.18, 0.12, 0.18], [0, 0.88, 0], brim or c)]
    if logo and not backwards:
        out.append(P("Head", "Block", [0.35, 0.25, 0.04], [0, 0.66, -0.69], logo))
    return out


def beanie(c, pom=WHITE, band=None):
    return [P("Head", "Block", [1.36, 0.55, 1.36], [0, 0.62, 0.0], c), P("Head", "Block", [1.4, 0.22, 1.4], [0, 0.38, 0.0], band or shade(c, 0.8)),
            P("Head", "Ball", [0.4, 0.4, 0.4], [0, 1.0, 0], pom)]


def top_hat(c=BLACK, band=(170, 30, 30)):
    return [P("Head", "Cylinder", [1.2, 1.15, 1.15], [0, 1.05, 0], c, [0, 0, 90]), P("Head", "Cylinder", [0.1, 1.7, 1.7], [0, 0.5, 0], c, [0, 0, 90]),
            P("Head", "Cylinder", [0.18, 1.18, 1.18], [0, 0.62, 0], band, [0, 0, 90])]


def helmet(c, stripe=WHITE):
    return [P("Head", "Ball", [1.4, 0.95, 1.4], [0, 0.48, 0], c), P("Head", "Block", [0.22, 0.4, 1.3], [0, 0.82, 0], stripe),
            P("Head", "Block", [0.9, 0.1, 0.3], [0, 0.22, -0.68], shade(c, 0.7))]


def headphones(c=BLACK, cups=(240, 70, 70)):
    return [P("Head", "Block", [1.45, 0.14, 0.3], [0, 0.72, 0.0], c), P("Head", "Block", [0.14, 0.6, 0.3], [-0.72, 0.42, 0], c),
            P("Head", "Block", [0.14, 0.6, 0.3], [0.72, 0.42, 0], c), P("Head", "Block", [0.22, 0.5, 0.5], [-0.72, 0.05, 0], cups),
            P("Head", "Block", [0.22, 0.5, 0.5], [0.72, 0.05, 0], cups)]


def glasses(c=BLACK, round_=False):
    out = []
    for sx in (-0.3, 0.3):
        out += [P("Head", "Block", [0.36, 0.04, 0.03], [sx, 0.3, -0.655], c), P("Head", "Block", [0.36, 0.04, 0.03], [sx, 0.0, -0.655], c),
                P("Head", "Block", [0.04, 0.3, 0.03], [sx - 0.17, 0.15, -0.655], c), P("Head", "Block", [0.04, 0.3, 0.03], [sx + 0.17, 0.15, -0.655], c)]
    out.append(P("Head", "Block", [0.2, 0.04, 0.03], [0, 0.22, -0.66], c))
    return out


def sunglasses(c=BLACK):
    return [P("Head", "Block", [0.4, 0.24, 0.04], [-0.28, 0.15, -0.65], c), P("Head", "Block", [0.4, 0.24, 0.04], [0.28, 0.15, -0.65], c),
            P("Head", "Block", [1.18, 0.05, 0.04], [0, 0.22, -0.65], c)]


def bow(c):
    return [P("Head", "Block", [0.28, 0.28, 0.2], [0.55, 0.68, 0.2], c, [0, 0, 30]), P("Head", "Block", [0.28, 0.28, 0.2], [0.75, 0.6, 0.2], c, [0, 0, -30]),
            P("Head", "Ball", [0.16, 0.16, 0.16], [0.65, 0.64, 0.2], shade(c, 0.8))]


def mustache(c):
    return [P("Head", "Block", [0.3, 0.09, 0.04], [-0.14, -0.06, -0.65], c, [0, 0, 12]), P("Head", "Block", [0.3, 0.09, 0.04], [0.14, -0.06, -0.65], c, [0, 0, -12])]


def beard(c):
    """chin-strap beard under the mouth (never covers the face decal's mouth)"""
    return [P("Head", "Block", [1.0, 0.2, 0.2], [0, -0.52, -0.52], c), P("Head", "Block", [0.16, 0.6, 0.7], [-0.6, -0.25, -0.12], c),
            P("Head", "Block", [0.16, 0.6, 0.7], [0.6, -0.25, -0.12], c)]


# ------------------------------------------------------------------ body accessories
def backpack(c, strap=None, pocket=None):
    strap = strap or shade(c, 0.7)
    return [P("Torso", "Block", [1.5, 1.6, 0.6], [0, 0.0, 0.8], c), P("Torso", "Block", [1.1, 0.6, 0.2], [0, -0.35, 1.15], pocket or shade(c, 0.85)),
            P("Torso", "Block", [0.2, 1.5, 0.06], [-0.6, 0.25, -0.53], strap), P("Torso", "Block", [0.2, 1.5, 0.06], [0.6, 0.25, -0.53], strap)]


def watch(c=BLACK, face=(200, 220, 240), arm="Left Arm"):
    return [P(arm, "Block", [1.05, 0.16, 1.05], [0, -0.55, 0], c), P(arm, "Block", [0.3, 0.2, 0.06], [0, -0.55, -0.53], face)]


def scarf(c, stripe=None):
    return [P("Torso", "Block", [1.9, 0.35, 1.1], [0, 0.88, 0], c), P("Torso", "Block", [0.4, 0.9, 0.08], [0.45, 0.35, -0.56], stripe or c)]


def necklace(c=(230, 200, 80)):
    return [P("Torso", "Block", [0.9, 0.06, 0.04], [0, 0.85, -0.53], c), P("Torso", "Ball", [0.18, 0.18, 0.06], [0, 0.6, -0.54], c)]


def apron(c, pocket=None):
    return [P("Torso", "Block", [1.5, 1.7, 0.05], [0, -0.1, -0.53], c), P("Torso", "Block", [0.7, 0.4, 0.06], [0, -0.35, -0.56], pocket or shade(c, 0.85)),
            P("Torso", "Block", [0.12, 0.5, 0.05], [-0.5, 0.85, -0.53], c), P("Torso", "Block", [0.12, 0.5, 0.05], [0.5, 0.85, -0.53], c)]


def badge(c=(230, 200, 80)):
    return [P("Torso", "Block", [0.3, 0.35, 0.05], [-0.5, 0.45, -0.54], c, [0, 0, 10])]


# ------------------------------------------------------------------ assemble
def dressed(name, skin="a", scale=1.0, top=None, bottom=None, shoes=None, hair=None, extras=()):
    """build a storykit cast entry with layered clothing.  top: tshirt()/hoodie()/...; bottom: jeans()/shorts()/..."""
    sk = SKIN[skin] if isinstance(skin, str) else list(skin)
    top = top or tshirt((200, 60, 60))
    bottom = bottom or jeans((60, 80, 140))
    parts = list(top["parts"]) + list(bottom["parts"]) + list(shoes or sneakers(WHITE)) + list(hair or []) + [p for e in extras for p in e]
    if top.get("hands"):
        parts += [P(a, "Block", [1.01, 0.38, 1.01], [0, -0.81, 0], sk) for a in ARMS]
    arms = top["arms"] if top.get("arms") else sk
    pants = bottom["pants"]
    if bottom.get("skin_legs"):
        pants = sk
        parts = [p for p in parts]
    return {"name": name, "scale": scale, "skin": list(sk), "shirt": list(top["shirt"]), "arms": list(arms), "pants": list(pants),
            "parts": parts}
