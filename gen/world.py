"""Shared world geometry for "Truth Trees" (the treehouse story).

Everything that both the map and the shot list need to agree on lives here:
positions of the important trees, the slide path, Max's tree growth curve, part helpers.
Conventions: Y up, 1 unit = 1 stud, yaw degrees (0 = faces -Z, 90 = faces -X, 180 = faces +Z).
"""
import math

# ------------------------------------------------------------------ key places
PLAZA = (0.0, 0.0)            # soapbox at the centre of the plaza
SOAPBOX_TOP = 1.5
MAX_TREE = (14.0, -14.0)      # Max's tiny tree
T1 = (-34.0, -14.0, 22.0)     # (x, z, height) treehouse where a neighbour waves
T2 = (-24.0, 18.0, 18.0)      # tree that grows a little when its owner tells the truth
T2_GROW = (4.36, 4.95, 5.0)   # start, end, extra height
MAYOR_TREE = (-55.0, -55.0, 170.0, 14.0)  # x, z, height, trunk diameter
BAKER_TREE = (55.0, -40.0, 40.0, 3.5)
KIDS_TREE = (50.0, 45.0, 55.0, 4.0)
SCHOOL_FRONT_Z = 34.0
PICNIC = (-14.0, -14.0)       # picnic table centre
CLOUD_Y = (120, 145)

# Max's tree: tiny model scaled by k, trunk height H
MAX_H0, MAX_H1 = 2.4, 232.0
MAX_K1 = 6.0
GROW_T0, GROW_T1 = 35.17, 37.25
MAX_TRUNK_D0 = 0.7


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def max_tree_state(t):
    """(H, k) of Max's tree at time t."""
    u = (t - GROW_T0) / (GROW_T1 - GROW_T0)
    if u <= 0:
        return MAX_H0, 1.0
    # height: slow start, very fast middle, ease into the end
    H = MAX_H0 + (MAX_H1 - MAX_H0) * smooth(u) ** 1.15
    k = 1.0 + (MAX_K1 - 1.0) * smooth(min(1.0, u / 0.35))
    return H, k


def max_tree_track():
    """Sampled growth keyframes for the engine: [t, H, k]."""
    out = [[0.0, MAX_H0, 1.0]]
    n = 26
    for i in range(n + 1):
        t = GROW_T0 + (GROW_T1 - GROW_T0) * i / n
        H, k = max_tree_state(t)
        out.append([round(t, 3), round(H, 3), round(k, 4)])
    return out


# Max's tiny treehouse, in LOCAL units relative to the top of the trunk (multiply by k).
TINY = {
    "platform_r": 1.5, "platform_t": 0.2,
    "house": (1.8, 1.5, 1.8),
}


def max_top_y(t):
    H, k = max_tree_state(t)
    return H + k * TINY["platform_t"]


# ------------------------------------------------------------------ slide path (baker's tree)
def slide_point(s):
    """s in 0..1 -> (x, y, z) of the slide's centre line (top surface)."""
    bx, bz, bh, bd = BAKER_TREE
    x0 = bx + bd / 2 + 5.0
    L = 360.0
    x = x0 + L * s
    z = bz - 70.0 * math.sin(math.pi * s * 1.25) + 25 * s
    y = (bh + 0.5) * (1 - s) ** 1.25 + 0.6
    return (x, y, z)


SLIDE_N = 120


# ------------------------------------------------------------------ rotation helpers
def euler_from_basis(right, up, back):
    """Columns of a rotation matrix -> Euler (deg) for R = Rx(a) Ry(b) Rz(c) (Roblox CFrame.Angles order)."""
    R = [[right[0], up[0], back[0]], [right[1], up[1], back[1]], [right[2], up[2], back[2]]]
    b = math.asin(max(-1.0, min(1.0, R[0][2])))
    c = math.atan2(-R[0][1], R[0][0])
    a = math.atan2(-R[1][2], R[2][2])
    return [math.degrees(a), math.degrees(b), math.degrees(c)]


def norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return [c / l for c in v]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def look_euler(direction, up=(0, 1, 0)):
    """Euler for a part whose -Z (front) points along `direction`."""
    back = norm([-c for c in direction])
    right = norm(cross(up, back))
    up2 = cross(back, right)
    return euler_from_basis(right, up2, back), right, up2


def yaw_towards(frm, to):
    fx, fz = to[0] - frm[0], to[1] - frm[1]
    return math.degrees(math.atan2(-fx, -fz))


def _rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def _mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def euler_matrix(e):
    a, b, c = (math.radians(v) for v in e)
    return _mm(_mm(_rx(a), _ry(b)), _rz(c))


def yaw_then(yaw, e):
    """Euler for Ry(yaw) * R(e)."""
    M = _mm(_ry(math.radians(yaw)), euler_matrix(e))
    cols = [[M[i][j] for i in range(3)] for j in range(3)]
    return euler_from_basis(cols[0], cols[1], cols[2])
