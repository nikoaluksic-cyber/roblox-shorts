"""Shared geometry helpers. Conventions: Y up, 1 unit = 1 stud, yaw degrees (0 = faces -Z, 90 = faces -X, 180 = faces +Z).
Euler angles follow Roblox CFrame.Angles order: R = Rx(a) * Ry(b) * Rz(c)."""
import math


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, u):
    return a + (b - a) * u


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
