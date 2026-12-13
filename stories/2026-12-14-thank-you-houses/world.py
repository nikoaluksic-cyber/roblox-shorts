"""Shared layout for 'Thank You Houses' (used by map.py and story.py).
Street runs along X at z = 0. North houses (z < 0) face +Z, south houses (z > 0) face -Z (the street)."""
STREET_HALF = 7.0          # road half width
WALK_N, WALK_S = -10.0, 10.0   # sidewalk centre lines

POP = (22.0, -28.0)        # neighbour's house that pops bigger (centre x, z); front at z = -21
POP_BASE = (22.0, 0.0, -21.0)
MANSION = (-58.0, -36.0, 44.0, 28.0, 24.0)   # x, z, w, d, h  (front at z = -22)
MAIL = (78.0, -38.0, 50.0, 32.0, 36.0)       # mailman's giant house (front at z = -22)
MAILBOX = (60.0, -15.0)
SHED = (0.0, 22.0)          # Leo's shed centre; door faces the street (-Z)
SHED_W, SHED_D, SHED_H = 5.0, 4.5, 4.2
SHED_FRONT = SHED[1] - SHED_D / 2       # 19.75: the shed grows backwards from its front wall
CAT_TREE = (30.0, 15.0)
LADDER_X, LADDER_Z0 = 30.5, 7.0   # ladder centre x and base z (leans 8 deg toward +Z)
CAT = (28.8, 6.85, 9.2)           # on the branch tip, clear of the leaf balls
BIKE = (-12.0, -12.5)
GROCERY_HOUSE = (-48.0, 28.0)

# shed growth k(t): three pulses on "grew, and grew, and GREW"
GROW = [(0.0, 1.0), (23.75, 1.0), (24.35, 2.6), (24.86, 2.6), (25.35, 5.5), (25.54, 5.5), (26.3, 13.0), (60.0, 13.0)]
POP_GROW = [(0.0, 1.0), (3.66, 1.0), (3.80, 1.22), (3.95, 1.16), (60.0, 1.16)]


def shed_k(t):
    for (t0, k0), (t1, k1) in zip(GROW, GROW[1:]):
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0) if t1 > t0 else 1
            u = u * u * (3 - 2 * u)
            return k0 + (k1 - k0) * u
    return GROW[-1][1]
